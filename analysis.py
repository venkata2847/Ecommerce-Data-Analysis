
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders
os.makedirs("Outputs", exist_ok=True)
os.makedirs("Visualizations", exist_ok=True)

# =====================================
# STEP 1: LOAD DATASET
# =====================================

df = pd.read_excel("Dataset/online_retail.xlsx")

print("ORIGINAL DATASET SHAPE:", df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# =====================================
# STEP 2: DATA CLEANING
# =====================================

df = df.drop_duplicates()
df = df.dropna(subset=["Description"])

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df["CustomerID"] = (
    df["CustomerID"].astype("Int64").astype("string")
)

print("\nCLEANED DATASET SHAPE:", df.shape)

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nCLEANED DATA PREVIEW:")
print(df.head())

df.to_csv("Outputs/cleaned_ecommerce_data.csv", index=False)

print("\nSUCCESS: Cleaned dataset saved!")


# =====================================
# STEP 3: BUSINESS KPI ANALYSIS
# =====================================

total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["StockCode"].nunique()
total_quantity = df["Quantity"].sum()

average_order_value = total_revenue / total_orders
average_product_price = df["UnitPrice"].mean()

print("\n========== E-COMMERCE BUSINESS KPIs ==========")

print(f"Total Revenue: £{total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Products: {total_products:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Order Value: £{average_order_value:,.2f}")
print(f"Average Product Price: £{average_product_price:,.2f}")

print("==============================================")


# =====================================
# STEP 4: PRODUCT ANALYSIS
# =====================================

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

top_revenue_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 BEST-SELLING PRODUCTS ==========")
print(top_products)

print("\n========== TOP 10 PRODUCTS BY REVENUE ==========")
print(top_revenue_products)

top_products.to_csv("Outputs/top_10_products_quantity.csv")
top_revenue_products.to_csv("Outputs/top_10_products_revenue.csv")

print("\nProduct analysis saved successfully!")


# =====================================
# STEP 5: COUNTRY-WISE SALES ANALYSIS
# =====================================

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

country_orders = (
    df.groupby("Country")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
)

top_countries = country_revenue.head(10)
top_order_countries = country_orders.head(10)

print("\n========== REVENUE BY COUNTRY ==========")
print(country_revenue)

print("\n========== ORDERS BY COUNTRY ==========")
print(country_orders)

print("\n========== TOP 10 COUNTRIES BY REVENUE ==========")
print(top_countries)

print("\n========== TOP 10 COUNTRIES BY ORDERS ==========")
print(top_order_countries)

country_revenue.to_csv("Outputs/country_revenue.csv")
country_orders.to_csv("Outputs/country_orders.csv")
top_countries.to_csv("Outputs/top_10_countries_revenue.csv")
top_order_countries.to_csv("Outputs/top_10_countries_orders.csv")

print("\nCountry analysis saved successfully!")


# =====================================
# STEP 6: MONTHLY SALES ANALYSIS
# =====================================

df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = df.groupby("YearMonth")["Revenue"].sum()
monthly_orders = df.groupby("YearMonth")["InvoiceNo"].nunique()
monthly_quantity = df.groupby("YearMonth")["Quantity"].sum()

print("\n========== MONTHLY REVENUE ==========")
print(monthly_revenue)

print("\n========== MONTHLY ORDERS ==========")
print(monthly_orders)

print("\n========== MONTHLY QUANTITY ==========")
print(monthly_quantity)

print("\nHighest Revenue Month:", monthly_revenue.idxmax())
print("Lowest Revenue Month:", monthly_revenue.idxmin())

monthly_revenue.to_csv("Outputs/monthly_revenue.csv")
monthly_orders.to_csv("Outputs/monthly_orders.csv")
monthly_quantity.to_csv("Outputs/monthly_quantity.csv")

print("\nMonthly analysis completed successfully!")


# =====================================
# STEP 7: DATA VISUALIZATION
# =====================================

# 1. Monthly Revenue Trend
plt.figure(figsize=(12, 6))
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("Visualizations/monthly_revenue.png")
plt.close()

# 2. Top 10 Products by Quantity
plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("Visualizations/top_10_products.png")
plt.close()

# 3. Top 10 Countries by Revenue
plt.figure(figsize=(12, 6))
top_countries.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("Visualizations/top_10_countries.png")
plt.close()

# 4. Revenue Distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["Revenue"], bins=50, kde=True)
plt.title("Revenue Distribution")
plt.xlabel("Revenue (£)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("Visualizations/revenue_distribution.png")
plt.close()

# 5. Monthly Orders Trend
plt.figure(figsize=(12, 6))
monthly_orders.plot(kind="line", marker="o")
plt.title("Monthly Orders Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("Visualizations/monthly_orders.png")
plt.close()

print("\nStep 7: Visualizations created successfully!")


# =====================================
# STEP 8: CUSTOMER ANALYSIS
# =====================================

customer_df = df.dropna(subset=["CustomerID"]).copy()

customer_revenue = (
    customer_df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

customer_orders = (
    customer_df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
)

repeat_customers = customer_orders[customer_orders > 1]

print("\n========== TOP 10 CUSTOMERS BY REVENUE ==========")
print(customer_revenue.head(10))

print("\n========== TOP 10 CUSTOMERS BY ORDERS ==========")
print(customer_orders.head(10))

print("\n========== CUSTOMER SUMMARY ==========")
print("Total Identified Customers:", len(customer_orders))
print("Repeat Customers:", len(repeat_customers))
print("One-Time Customers:", (customer_orders == 1).sum())

average_customer_spending = customer_revenue.mean()

print("\nAverage Customer Spending: £",
      round(average_customer_spending, 2))

customer_revenue.head(10).to_csv("Outputs/top_10_customers_revenue.csv")
customer_orders.head(10).to_csv("Outputs/top_10_customers_orders.csv")
customer_revenue.to_csv("Outputs/customer_revenue.csv")
customer_orders.to_csv("Outputs/customer_orders.csv")

print("\nCustomer analysis saved successfully!")


# =====================================
# STEP 9: PRODUCT PERFORMANCE ANALYSIS
# =====================================

product_revenue = (
    df.groupby(["StockCode", "Description"])["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

product_quantity = (
    df.groupby(["StockCode", "Description"])["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

product_avg_price = (
    df.groupby(["StockCode", "Description"])["UnitPrice"]
    .mean()
    .sort_values(ascending=False)
)

product_summary = (
    df.groupby(["StockCode", "Description"])
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Average_Price=("UnitPrice", "mean"),
        Total_Transactions=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values(by="Total_Revenue", ascending=False)
)

print("\n========== TOP 10 PRODUCTS BY REVENUE ==========")
print(product_revenue.head(10))

print("\n========== TOP 10 PRODUCTS BY QUANTITY ==========")
print(product_quantity.head(10))

print("\n========== TOP 10 PRODUCTS BY AVERAGE PRICE ==========")
print(product_avg_price.head(10))

print("\n========== PRODUCT PERFORMANCE SUMMARY ==========")
print(product_summary.head(10))

product_revenue.to_csv("Outputs/product_revenue.csv")
product_quantity.to_csv("Outputs/product_quantity.csv")
product_avg_price.to_csv("Outputs/product_average_price.csv")

product_summary.to_csv(
    "Outputs/product_performance_summary.csv",
    index=False
)

print("\nProduct performance analysis saved successfully!")


# =====================================
# STEP 10: TRANSACTION ANALYSIS
# =====================================

total_transactions = df["InvoiceNo"].nunique()

print("\n========== TRANSACTION SUMMARY ==========")
print("Total Transactions:", total_transactions)

invoice_quantity = (
    df.groupby("InvoiceNo")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

invoice_revenue = (
    df.groupby("InvoiceNo")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 INVOICES BY QUANTITY ==========")
print(invoice_quantity.head(10))

print("\n========== TOP 10 INVOICES BY REVENUE ==========")
print(invoice_revenue.head(10))

average_items_per_order = (
    df.groupby("InvoiceNo")["Quantity"].sum().mean()
)

average_transaction_value = invoice_revenue.mean()

print("\nAverage Items Per Order:", round(average_items_per_order, 2))
print("Average Transaction Value: £",
      round(average_transaction_value, 2))

transaction_summary = (
    df.groupby("InvoiceNo")
    .agg(
        Order_Revenue=("Revenue", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Order_Date=("InvoiceDate", "min"),
        Country=("Country", "first")
    )
    .reset_index()
)

print("\n========== TRANSACTION DATA ==========")
print(transaction_summary.head(10))

invoice_quantity.to_csv("Outputs/invoice_quantity.csv")
invoice_revenue.to_csv("Outputs/invoice_revenue.csv")

transaction_summary.to_csv(
    "Outputs/transaction_summary.csv",
    index=False
)

print("\nTransaction analysis saved successfully!")


# =====================================
# STEP 11: ADVANCED VISUALIZATION
# =====================================

# 1. Top 10 Customers by Revenue
plt.figure(figsize=(12, 6))
customer_revenue.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig("Visualizations/top_10_customers.png")
plt.close()

# 2. Top 10 Products by Revenue
plt.figure(figsize=(12, 7))
product_revenue.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("Visualizations/top_10_products_revenue.png")
plt.close()

# 3. Top 10 Countries by Revenue
plt.figure(figsize=(12, 6))
top_countries.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("Visualizations/country_revenue_analysis.png")
plt.close()

# 4. Customer Order Distribution
plt.figure(figsize=(10, 6))
sns.histplot(customer_orders, bins=30, kde=True)
plt.title("Customer Order Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("Visualizations/customer_order_distribution.png")
plt.close()

# 5. Monthly Quantity Sold
plt.figure(figsize=(12, 6))
monthly_quantity.plot(kind="bar")
plt.title("Monthly Quantity Sold")
plt.xlabel("Month")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Visualizations/monthly_quantity.png")
plt.close()

print("\nAdvanced visualizations created successfully!")


# =====================================
# STEP 12: BUSINESS INSIGHTS
# =====================================

print("\n========== BUSINESS INSIGHTS ==========")

best_country = country_revenue.idxmax()
best_product = product_revenue.index[0][1]
best_customer = customer_revenue.idxmax()
best_month = monthly_revenue.idxmax()

repeat_percentage = (
    len(repeat_customers) / len(customer_orders)
) * 100

print("Best Revenue Country:", best_country)
print("Best Revenue Product:", best_product)
print("Top Customer ID:", best_customer)
print("Best Sales Month:", best_month)

print("Repeat Customer Percentage:",
      round(repeat_percentage, 2), "%")

print("Average Order Value: £",
      round(average_order_value, 2))

print("Total Business Revenue: £",
      round(total_revenue, 2))

print("\nBusiness insights generated successfully!")


# =====================================
# STEP 13: FINAL BUSINESS REPORT
# =====================================

with open(
    "Outputs/business_insights_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("E-COMMERCE DATA ANALYSIS REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write(f"Total Revenue: £{total_revenue:,.2f}\n")
    file.write(f"Total Orders: {total_orders:,}\n")
    file.write(f"Identified Customers: {total_customers:,}\n")
    file.write(f"Total Products: {total_products:,}\n")
    file.write(f"Total Quantity Sold: {total_quantity:,}\n")
    file.write(f"Average Order Value: £{average_order_value:,.2f}\n")
    file.write(f"Average Product Price: £{average_product_price:,.2f}\n\n")

    file.write("BUSINESS INSIGHTS\n")
    file.write("-" * 30 + "\n")

    file.write(f"Best Revenue Country: {best_country}\n")
    file.write(f"Best Revenue Product: {best_product}\n")
    file.write(f"Top Customer ID: {best_customer}\n")
    file.write(f"Best Sales Month: {best_month}\n")

    file.write(
        f"Repeat Customer Percentage: {repeat_percentage:.2f}%\n"
    )

    file.write("\nTOP 10 PRODUCTS BY REVENUE\n")
    file.write(top_revenue_products.to_string())

    file.write("\n\nTOP 10 COUNTRIES BY REVENUE\n")
    file.write(top_countries.to_string())

print("\nFinal business report generated successfully!")
print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
