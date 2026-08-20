import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_online_retail.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Cleaned dataset loaded successfully!")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())
# Create TotalSales column
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

print("\nTotalSales column created successfully!")

print("\nTotal Revenue:")
print(df["TotalSales"].sum())

# Revenue by country
def get_top_countries(data, n=10):
    """
    Returns top N countries by total revenue.
    """
    return (
        data.groupby("Country")["TotalSales"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


# Get top 10 countries
top_countries = get_top_countries(df, 10)

print("\nTop 10 Countries by Revenue:")
print(top_countries)
def get_top_products(data, n=10):
    """
    Returns top N products by total revenue.
    """
    return (
        data.groupby("Description")["TotalSales"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


# Get top 10 products by revenue
top_products = get_top_products(df, 10)

print("\nTop 10 Products by Revenue:")
print(top_products)

def get_top_customers(data, n=10):
    """
    Returns top N customers by total revenue.
    """
    return (
        data.groupby("CustomerID")["TotalSales"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


# Get top 10 customers
top_customers = get_top_customers(df, 10)

print("\nTop 10 Customers by Revenue:")
print(top_customers)

def get_monthly_sales(data):
    """
    Returns total revenue for each month.
    """
    monthly_sales = (
        data.groupby(
            data["InvoiceDate"].dt.to_period("M")
        )["TotalSales"]
        .sum()
    )

    return monthly_sales


# Get monthly sales
monthly_sales = get_monthly_sales(df)

print("\nMonthly Sales:")
print(monthly_sales)

import matplotlib.pyplot as plt

# Monthly Sales Trend Visualization
plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/monthly_sales_trend.png")
plt.show()

# Top 10 Countries by Revenue Visualization
plt.figure(figsize=(10, 6))

top_countries.plot(kind="bar")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/top_countries_revenue.png")
plt.show()

# Top 10 Products by Revenue Visualization
plt.figure(figsize=(12, 6))

top_products.plot(kind="bar")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.xticks(rotation=75)

plt.tight_layout()
plt.savefig("reports/top_products_revenue.png")
plt.show()

# Top 10 Customers by Revenue Visualization
plt.figure(figsize=(12, 6))

top_customers.plot(kind="bar")

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/top_customers_revenue.png")
plt.show()