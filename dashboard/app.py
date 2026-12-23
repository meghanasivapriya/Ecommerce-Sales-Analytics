
import streamlit as st
import pandas as pd
import plotly.express as px

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    h1 {
        color: #183153;
        font-weight: 700;
    }

    h2, h3 {
        color: #24476B;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E1E7EF;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.04);
    }

    [data-testid="stSidebar"] {
        background-color: #EDF2F8;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: white;
        border-radius: 12px;
        padding: 8px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    h1 {
        color: #183153;
        font-weight: 700;
    }

    h2, h3 {
        color: #24476B;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E1E7EF;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.04);
    }

    [data-testid="stSidebar"] {
        background-color: #EDF2F8;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: white;
        border-radius: 12px;
        padding: 8px;
    }
</style>
""", unsafe_allow_html=True)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "Sample_Superstore.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE, encoding="cp1252")
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        format="%m/%d/%Y"
    )
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df

df = load_data()

# Dashboard title
st.title("E-commerce Sales & Business Analytics")
st.caption("Sales performance, profitability and regional trends")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

filtered_df = df[
    (df["Year"].isin(selected_years)) &
    (df["Category"].isin(selected_categories))
]

if filtered_df.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# KPI metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Units Sold", f"{total_quantity:,}")

st.divider()

# Sales and profit by category
left, right = st.columns(2)

with left:
    st.subheader("Sales by Category")
    category_sales = (
        filtered_df.groupby("Category", as_index=False)["Sales"]
        .sum()
    )
    fig = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Category-wise Sales"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Profit by Category")
    category_profit = (
        filtered_df.groupby("Category", as_index=False)["Profit"]
        .sum()
    )
    fig = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        color="Category",
        title="Category-wise Profit"
    )
    st.plotly_chart(fig, use_container_width=True)

# Monthly sales trend
st.subheader("Monthly Sales Trend")

monthly = (
    filtered_df.groupby("Month", as_index=False)["Sales"]
    .sum()
    .sort_values("Month")
)

fig = px.line(
    monthly,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance"
)
st.plotly_chart(fig, use_container_width=True)

# Regional performance
st.subheader("Regional Performance")

regional = (
    filtered_df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

fig = px.bar(
    regional,
    x="Region",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales and Profit by Region"
)
st.plotly_chart(fig, use_container_width=True)

# Detailed data
with st.expander("View Dataset"):
    st.dataframe(filtered_df, use_container_width=True)



# Business Insights
st.divider()
st.header("Business Insights")

best_category = (
    filtered_df.groupby("Category")["Profit"].sum().idxmax()
)

worst_category = (
    filtered_df.groupby("Category")["Profit"].sum().idxmin()
)

best_region = (
    filtered_df.groupby("Region")["Profit"].sum().idxmax()
)

loss_subcategories = (
    filtered_df.groupby("Sub-Category")["Profit"].sum()
)

worst_subcategory = loss_subcategories.idxmin()
worst_subcategory_profit = loss_subcategories.min()

st.markdown(f"""
- **Most profitable category:** {best_category}
- **Least profitable category:** {worst_category}
- **Most profitable region:** {best_region}
- **Biggest loss-making sub-category:** {worst_subcategory}
  (Profit: ${worst_subcategory_profit:,.2f})
""")
