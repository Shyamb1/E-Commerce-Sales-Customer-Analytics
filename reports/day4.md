# Day 4 - SQL Business Analysis

## Objective

The objective of Day 4 was to perform business analysis on the cleaned e-commerce dataset using SQL.

The cleaned CSV dataset was loaded into a SQLite database, and SQL queries were used to answer important business questions.

## Tools Used

- Python
- Pandas
- SQLite
- SQL

## Database Setup

The cleaned dataset was converted into a SQLite database.

**Database:** `ecommerce.db`

**Table:** `online_retail`

**Total Records:** 392,692

## SQL Analysis Performed

### 1. Total Transactions

Total transactions analyzed:

**392,692**

### 2. Total Revenue

Total revenue generated:

**8,887,208.89**

### 3. Unique Customers

Total unique customers:

**4,338**

### 4. Total Countries

The business had customers from:

**37 countries**

### 5. Top Countries by Revenue

The highest revenue-generating country was:

**United Kingdom — 7,285,024.64**

Other major revenue-generating countries included:

- Netherlands
- EIRE
- Germany
- France
- Australia

### 6. Top Products by Revenue

The highest revenue-generating products included:

1. PAPER CRAFT, LITTLE BIRDIE
2. REGENCY CAKESTAND 3 TIER
3. WHITE HANGING HEART T-LIGHT HOLDER
4. JUMBO BAG RED RETROSPOT
5. MEDIUM CERAMIC TOP STORAGE JAR

### 7. Top Customers by Revenue

The highest-value customer was:

**Customer ID: 14646**

Revenue generated:

**280,206.02**

### 8. Monthly Sales Analysis

Monthly revenue was analyzed from December 2010 to December 2011.

The highest revenue month was:

**November 2011 — 1,156,205.61**

Sales increased significantly during:

- September 2011
- October 2011
- November 2011

### 9. Average Order Value

The average revenue generated per unique invoice was:

**479.56**

## Key SQL Concepts Used

The following SQL concepts were practiced:

- `SELECT`
- `COUNT()`
- `COUNT(DISTINCT)`
- `SUM()`
- `ROUND()`
- `GROUP BY`
- `ORDER BY`
- `LIMIT`
- `strftime()`

## Files Created

- `python/create_database.py`
- `python/run_sql.py`
- `sql/analysis.sql`
- `reports/day4.md`

## Conclusion

SQL analysis was successfully performed on the cleaned e-commerce dataset.

The SQL results were also validated against the Python EDA results, ensuring consistency between both analysis approaches.

This SQL layer can later be integrated as a data analysis tool for the planned AI-powered E-Commerce Analytics Agent.

## Next Step

The next phase of the project will focus on:

**Customer Analysis and RFM Segmentation**

This will help identify:

- High-value customers
- Loyal customers
- At-risk customers
- Recent customers
- Customer purchasing behavior