-- ==========================================
-- E-COMMERCE SQL ANALYSIS
-- ==========================================


-- 1. View first 10 records

SELECT *
FROM online_retail
LIMIT 10;


-- 2. Total number of transactions

SELECT COUNT(*) AS total_transactions
FROM online_retail;


-- 3. Total revenue

SELECT 
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail;


-- 4. Total unique customers

SELECT 
    COUNT(DISTINCT CustomerID) AS unique_customers
FROM online_retail;


-- 5. Total countries

SELECT 
    COUNT(DISTINCT Country) AS total_countries
FROM online_retail;

-- 6. Top 10 countries by revenue

SELECT
    Country,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;

-- 7. Top 10 products by revenue

SELECT
    Description,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY Description
ORDER BY total_revenue DESC
LIMIT 10;

-- 8. Top 10 customers by revenue

SELECT
    CustomerID,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;

-- 9. Monthly sales analysis

SELECT
    strftime('%Y-%m', InvoiceDate) AS month,
    ROUND(SUM(Quantity * UnitPrice), 2) AS total_revenue
FROM online_retail
GROUP BY month
ORDER BY month;

-- 10. Average order value

SELECT
    ROUND(
        SUM(Quantity * UnitPrice) /
        COUNT(DISTINCT InvoiceNo),
        2
    ) AS average_order_value
FROM online_retail;