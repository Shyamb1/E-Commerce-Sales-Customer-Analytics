from tools.analytics_tools import (
    get_total_revenue,
    get_total_customers,
    get_total_transactions,
    get_top_countries,
    get_top_products,
    get_customer_segments,
    get_segment_revenue,
    get_top_customers,
    get_monthly_sales
)

print("=" * 50)
print("TESTING ANALYTICS TOOLS")
print("=" * 50)

print("\nTotal Revenue:")
print(get_total_revenue())

print("\nTotal Customers:")
print(get_total_customers())

print("\nTotal Transactions:")
print(get_total_transactions())

print("\nTop 5 Countries:")
print(get_top_countries(5))

print("\nTop 5 Products:")
print(get_top_products(5))

print("\nCustomer Segments:")
print(get_customer_segments())

print("\nRevenue by Customer Segment:")
print(get_segment_revenue())

print("\nTop 5 Customers:")
print(get_top_customers(5))

print("\nMonthly Sales:")
print(get_monthly_sales())