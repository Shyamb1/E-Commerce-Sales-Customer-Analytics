# Day 3 - Exploratory Data Analysis (EDA)

## Objective

The objective of Day 3 was to perform exploratory data analysis on the cleaned e-commerce dataset and identify important business insights related to sales, countries, products, customers, and monthly revenue trends.

## Dataset

- Final cleaned records: 392,692
- Number of columns: 8
- Analysis performed using Python, Pandas, and Matplotlib.

## Feature Engineering

A new column called `TotalSales` was created:

`TotalSales = Quantity × UnitPrice`

This column was used to calculate revenue across different business dimensions.

## Key Analysis Performed

### 1. Total Revenue

Total Revenue:

**8,887,208.89**

### 2. Top Countries by Revenue

The highest revenue-generating country was:

1. United Kingdom
2. Netherlands
3. EIRE
4. Germany
5. France

The United Kingdom generated significantly higher revenue compared to other countries.

### 3. Top Products by Revenue

The highest revenue-generating products included:

1. PAPER CRAFT, LITTLE BIRDIE
2. REGENCY CAKESTAND 3 TIER
3. WHITE HANGING HEART T-LIGHT HOLDER
4. JUMBO BAG RED RETROSPOT
5. MEDIUM CERAMIC TOP STORAGE JAR

### 4. Top Customers by Revenue

The analysis identified the highest-value customers based on total revenue.

Top customer:

**Customer ID: 14646**

Revenue:

**280,206.02**

### 5. Monthly Sales Trend

Monthly revenue was analyzed from December 2010 to December 2011.

The highest revenue month was:

**November 2011 — 1,156,205.61**

Sales showed strong growth during September, October, and November.

## Visualizations Created

The following charts were generated:

- Monthly Sales Trend
- Top 10 Countries by Revenue
- Top 10 Products by Revenue
- Top 10 Customers by Revenue

## Reusable Analytics Functions

The EDA code includes reusable functions:

- `get_top_countries()`
- `get_top_products()`
- `get_top_customers()`
- `get_monthly_sales()`

These functions are designed to be reused later as analytical tools for the planned AI-powered e-commerce analytics agent.

## Conclusion

Exploratory Data Analysis successfully identified important patterns in sales, customers, products, countries, and monthly revenue.

The project is now ready for the next phase:

**SQL Analysis and Customer/RFM Analysis.**