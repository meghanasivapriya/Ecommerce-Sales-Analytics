import csv

file_path = "data/Sample_Superstore.csv"

with open(file_path, encoding="cp1252", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Total records:", len(rows))
print("Total columns:", len(reader.fieldnames))
print("Column names:", reader.fieldnames)

print("\nMissing values:")
for column in reader.fieldnames:
    missing = sum(1 for row in rows if not row[column].strip())
    if missing:
        print(column, ":", missing)

print("\nSales range:")
sales = [float(row["Sales"]) for row in rows]
print("Minimum sales:", min(sales))
print("Maximum sales:", max(sales))

print("\nProfit range:")
profits = [float(row["Profit"]) for row in rows]
print("Minimum profit:", min(profits))
print("Maximum profit:", max(profits))