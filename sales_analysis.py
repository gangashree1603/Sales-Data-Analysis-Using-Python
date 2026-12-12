
# ==========================================
# SALES DATA ANALYSIS USING PYTHON
# ==========================================

# 1. Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# 2. Load Dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

print("\nFirst 5 Rows:")
print(df.head())

# 3. Understand Dataset

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nStatistical Summary:")
print(df.describe())

# 4. Data Cleaning

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="mixed"
)

# Handle missing values in relevant columns
df = df.dropna(subset=[
    "Order Date", "Sales", "Product Name", "City"
])

print("\nData Cleaning Completed!")

# 5. Monthly Sales Analysis

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# 6. Top Selling Products

product_sales = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Selling Products:")
print(product_sales.head(10))

# 7. Sales by City

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Cities by Sales:")
print(city_sales.head(10))


# 7A. Profit Analysis

total_profit = df["Profit"].sum()

category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal Profit:", round(total_profit, 2))

print("\nProfit by Category:")
print(category_profit)

# Top 10 Profitable Products

product_profit = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Profitable Products:")
print(product_profit.head(10))

# Profit by Category Visualization

plt.figure(figsize=(9, 5))

category_profit.plot(kind="bar")

plt.title("Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()


# 8. Monthly Sales Visualization

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# 9. Top 10 Products Visualization

plt.figure(figsize=(12, 6))

product_sales.head(10).sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Selling Products")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# 10. City Sales Visualization

plt.figure(figsize=(12, 6))

city_sales.head(10).sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Cities by Sales")
plt.xlabel("Total Sales")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("city_sales.png")
plt.show()

# 11. Business Insights

print("\n========== BUSINESS INSIGHTS ==========")

print("Total Sales:", round(df["Sales"].sum(), 2))

print("Total Orders:", df["Order ID"].nunique())

print("Best Selling Product:", product_sales.index[0])

print("Highest Sales City:", city_sales.index[0])

print("Best Sales Month:", monthly_sales.idxmax())

# 12. Export Cleaned Dataset

df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned dataset exported successfully!")

print("\nPROJECT COMPLETED SUCCESSFULLY!")
