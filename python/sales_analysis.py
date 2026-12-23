import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = "../data/Sample_Superstore.csv"
df = pd.read_csv(file_path, encoding="cp1252")

# Convert order date
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

# Basic business metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

print("ECOMMERCE SALES ANALYSIS")
print("------------------------")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Quantity Sold: {total_quantity:,}")

# Category performance
category_sales = df.groupby("Category")["Sales"].sum().sort_values()

category_sales.plot(kind="barh", title="Sales by Category")
plt.xlabel("Sales ($)")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()


# 2. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum().sort_values()

category_profit.plot(kind="barh", title="Profit by Category")
plt.xlabel("Profit ($)")
plt.tight_layout()
plt.savefig("category_profit.png")
plt.show()


# 3. Monthly Sales Trend
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

monthly_sales.plot(figsize=(12, 5), title="Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()


# 4. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum().sort_values()

region_profit.plot(kind="bar", title="Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig("region_profit.png")
plt.show()