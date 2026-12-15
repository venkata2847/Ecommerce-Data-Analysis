# E-commerce Data Analysis Using Python

## Project Overview
This project focuses on analyzing an online retail dataset to discover meaningful business insights. It uses Python and data analysis libraries to examine sales performance, customer purchasing behaviour, product performance, country-wise revenue, and monthly sales trends.

The project includes data cleaning, exploratory data analysis (EDA), business KPI calculations, data visualization, and automated business reporting.

## Objectives
- Clean and preprocess raw e-commerce data.
- Calculate important business KPIs.
- Identify top-selling and highest-revenue products.
- Analyze country-wise sales performance.
- Understand monthly revenue and order trends.
- Analyze customer purchasing behaviour.
- Generate meaningful business insights through visualizations.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL

## Dataset Information
- **Dataset:** Online Retail Dataset
- **Source:** UCI Machine Learning Repository
- **Original Records:** 541,909
- **Original Columns:** 8
- **Cleaned Records:** 524,878
- **Data Period:** December 2010 – December 2011

**Dataset Link:** https://archive.ics.uci.edu/dataset/352/online+retail

## Project Structure

Ecommerce-Data-Analysis/
├── .github/
├── Dataset/
│   └── online_retail.xlsx
├── Notebooks/
├── Outputs/
│   ├── business_insights_report.txt
│   ├── cleaned_ecommerce_data.csv
│   ├── country_orders.csv
│   ├── country_revenue.csv
│   ├── customer_orders.csv
│   ├── customer_revenue.csv
│   ├── invoice_quantity.csv
│   ├── invoice_revenue.csv
│   ├── monthly_orders.csv
│   ├── monthly_quantity.csv
│   ├── monthly_revenue.csv
│   ├── product_average_price.csv
│   ├── product_performance_summary.csv
│   ├── product_quantity.csv
│   ├── product_revenue.csv
│   ├── top_10_countries_orders.csv
│   ├── top_10_countries_revenue.csv
│   ├── top_10_customers_orders.csv
│   ├── top_10_customers_revenue.csv
│   ├── top_10_products_quantity.csv
│   ├── top_10_products_revenue.csv
│   └── transaction_summary.csv
├── venv/
├── Visualizations/
│   ├── country_revenue_analysis.png
│   ├── customer_order_distribution.png
│   ├── monthly_orders.png
│   ├── monthly_quantity.png
│   ├── monthly_revenue.png
│   ├── revenue_distribution.png
│   ├── top_10_countries.png
│   ├── top_10_customers.png
│   ├── top_10_products_revenue.png
│   └── top_10_products.png
├── .gitignore
├── analysis.py
├── README.md
└── requirements.txt
```

## Analysis Performed

### 1. Data Cleaning
- Identified missing values.
- Removed duplicate records.
- Removed cancelled transactions.
- Removed invalid quantities and prices.
- Created a Revenue column.

### 2. Business KPI Analysis
- Total Revenue
- Total Orders
- Total Customers
- Total Products
- Total Quantity Sold
- Average Order Value
- Average Product Price

### 3. Product Analysis
- Top 10 best-selling products.
- Top 10 products by revenue.
- Product average price analysis.
- Product performance comparison.

### 4. Country Analysis
- Revenue by country.
- Orders by country.
- Top 10 countries by revenue and orders.

### 5. Monthly Sales Analysis
- Monthly revenue trends.
- Monthly order trends.
- Monthly quantity sold.

### 6. Customer Analysis
- Top 10 customers by revenue.
- Top 10 customers by orders.
- Repeat and one-time customer analysis.
- Average customer spending.

### 7. Transaction Analysis
- Total transactions.
- Highest-value invoices.
- Average items per order.
- Average transaction value.

### 8. Data Visualization
Generated charts to present sales trends, product performance, customer distribution, and country-wise revenue.

## Key Business Insights

| Metric | Result |
|---|---:|
| Total Revenue | £10,642,110.80 |
| Total Orders | 19,960 |
| Total Customers | 4,338 |
| Total Products | 3,922 |
| Total Quantity Sold | 5,572,420 |
| Average Order Value | £533.17 |
| Best Revenue Country | United Kingdom |
| Best Revenue Product | DOTCOM POSTAGE |
| Highest Revenue Month | November 2011 |
| Repeat Customer Percentage | 65.58% |

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/venkata2847/Ecommerce-Data-Analysis.git
```

### Step 2: Open the Project Folder

```bash
cd Ecommerce-Data-Analysis
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Download the Dataset

Download the Online Retail dataset from the UCI Machine Learning Repository and place `online_retail.xlsx` inside the `Dataset` folder.

### Step 6: Run the Analysis

```bash
python analysis.py
```

The script generates analysis results, CSV output files, visualizations, and a business insights report.

## Conclusion

This project demonstrates how Python can be used to transform raw e-commerce transaction data into meaningful business insights. The analysis helps understand sales performance, customer behaviour, product demand, and revenue trends to support data-driven business decisions.

## Author
**Avinash Venkata Mani Kanta Dandela**