import sqlite3
import pandas as pd


# Connect to SQLite database
conn = sqlite3.connect("data/ecommerce.db")


# ==========================================
# 1. Total Transactions
# ==========================================

query = """
SELECT COUNT(*) AS total_transactions
FROM online_retail;
"""

result = pd.read_sql_query(query, conn)

print("\nTotal Transactions:")
print(result)


# ==========================================
# 2. Total Revenue
# ==========================================

query = """
SELECT ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail;
"""

result = pd.read_sql_query(query, conn)

print("\nTotal Revenue:")
print(result)


# ==========================================
# 3. Unique Customers
# ==========================================

query = """
SELECT COUNT(DISTINCT CustomerID) AS unique_customers
FROM online_retail;
"""

result = pd.read_sql_query(query, conn)

print("\nUnique Customers:")
print(result)


# ==========================================
# 4. Total Countries
# ==========================================

query = """
SELECT COUNT(DISTINCT Country) AS total_countries
FROM online_retail;
"""

result = pd.read_sql_query(query, conn)

print("\nTotal Countries:")
print(result)

# ==========================================
# 5. Top 10 Countries by Revenue
# ==========================================

query = """
SELECT
    Country,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print("\nTop 10 Countries by Revenue:")
print(result)

# ==========================================
# 6. Top 10 Products by Revenue
# ==========================================

query = """
SELECT
    Description,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY Description
ORDER BY total_revenue DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print("\nTop 10 Products by Revenue:")
print(result)

# ==========================================
# 7. Top 10 Customers by Revenue
# ==========================================

query = """
SELECT
    CustomerID,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;
"""

result = pd.read_sql_query(query, conn)

print("\nTop 10 Customers by Revenue:")
print(result)

# ==========================================
# 8. Monthly Sales Analysis
# ==========================================

query = """
SELECT
    strftime('%Y-%m', InvoiceDate) AS month,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY month
ORDER BY month;
"""

result = pd.read_sql_query(query, conn)

print("\nMonthly Sales:")
print(result)

# ==========================================
# 9. Average Order Value
# ==========================================

query = """
SELECT
    ROUND(
        SUM(Quantity * UnitPrice) /
        COUNT(DISTINCT InvoiceNo),
        2
    ) AS average_order_value
FROM online_retail;
"""

result = pd.read_sql_query(query, conn)

print("\nAverage Order Value:")
print(result)



# Close database connection
conn.close()