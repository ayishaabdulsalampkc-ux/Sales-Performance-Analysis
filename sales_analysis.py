import pandas as pd

df = pd.read_excel("sales_data.xlsx", sheet_name="Sheet1")

print("===== SALES PERFORMANCE ANALYSIS =====")

# Total Sales
print("\nTotal Sales:")
print(df["sales"].sum())

# Sales by Product
print("\nSales by Product:")
print(df.groupby("Product")["sales"].sum())

# Sales by Region
print("\nSales by Region:")
print(df.groupby("Region")["sales"].sum())
