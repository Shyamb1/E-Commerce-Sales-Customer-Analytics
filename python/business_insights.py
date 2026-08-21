import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD RFM DATASET
# ==========================================

rfm = pd.read_csv("data/customer_rfm.csv")

print("RFM dataset loaded successfully!")
print("Shape:", rfm.shape)

print("\nFirst 5 rows:")
print(rfm.head())


# ==========================================
# 2. CUSTOMER COUNT BY SEGMENT
# ==========================================

segment_count = (
    rfm.groupby("Customer_Segment")
    .size()
    .sort_values(ascending=False)
)

print("\nCustomer Count by Segment:")
print(segment_count)


# ==========================================
# 3. TOTAL REVENUE BY SEGMENT
# ==========================================

segment_revenue = (
    rfm.groupby("Customer_Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal Revenue by Segment:")
print(segment_revenue)


# ==========================================
# 4. AVERAGE REVENUE PER CUSTOMER
# ==========================================

average_customer_value = (
    rfm.groupby("Customer_Segment")["Monetary"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Revenue per Customer:")
print(average_customer_value)


# ==========================================
# 5. TOP PERFORMING SEGMENT
# ==========================================

top_segment = segment_revenue.idxmax()
top_segment_revenue = segment_revenue.max()

print("\nTop Performing Segment:")
print("Segment:", top_segment)
print("Total Revenue:", round(top_segment_revenue, 2))


# ==========================================
# 6. BUSINESS INSIGHTS
# ==========================================

print("\n" + "=" * 50)
print("BUSINESS INSIGHTS")
print("=" * 50)

print(
    f"\n1. The highest revenue-generating segment is "
    f"'{top_segment}' with total revenue of "
    f"{top_segment_revenue:.2f}."
)

largest_segment = segment_count.idxmax()
largest_segment_customers = segment_count.max()

print(
    f"\n2. The largest customer segment is "
    f"'{largest_segment}' with "
    f"{largest_segment_customers} customers."
)

highest_avg_segment = average_customer_value.idxmax()
highest_avg_value = average_customer_value.max()

print(
    f"\n3. Customers in the '{highest_avg_segment}' segment "
    f"have the highest average customer value of "
    f"{highest_avg_value:.2f}."
)


# ==========================================
# 7. BUSINESS RECOMMENDATIONS
# ==========================================

print("\n" + "=" * 50)
print("BUSINESS RECOMMENDATIONS")
print("=" * 50)

print(
    "\n1. Champions: Provide loyalty rewards and personalized "
    "offers to retain high-value customers."
)

print(
    "\n2. Loyal Customers: Use cross-selling and upselling "
    "strategies to increase customer value."
)

print(
    "\n3. Potential Loyalists: Encourage repeat purchases "
    "through targeted promotions."
)

print(
    "\n4. At Risk Customers: Launch re-engagement campaigns "
    "and special offers."
)

print(
    "\n5. Lost Customers: Use win-back campaigns to attempt "
    "customer reactivation."
)

# ==========================================
# 8. BUSINESS INSIGHT VISUALIZATIONS
# ==========================================

# Customer count by segment
plt.figure(figsize=(10, 6))

segment_count.plot(kind="bar")

plt.title("Customer Count by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/customer_count_by_segment.png")
plt.show()


# Total revenue by segment
plt.figure(figsize=(10, 6))

segment_revenue.plot(kind="bar")

plt.title("Total Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/revenue_by_segment.png")
plt.show()


# Average customer value by segment
plt.figure(figsize=(10, 6))

average_customer_value.plot(kind="bar")

plt.title("Average Customer Value by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Average Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/average_customer_value.png")
plt.show()

# ==========================================
# 9. GENERATE AUTOMATED BUSINESS INSIGHT REPORT
# ==========================================

report = f"""
E-COMMERCE BUSINESS INSIGHT REPORT
==================================

CUSTOMER OVERVIEW
-----------------
Total Customers: {len(rfm)}

CUSTOMER SEGMENTS
-----------------
"""

for segment, count in segment_count.items():
    report += f"{segment}: {count} customers\n"


report += f"""

REVENUE ANALYSIS
----------------
Top Revenue Segment: {top_segment}
Revenue: {top_segment_revenue:.2f}

Highest Average Customer Value:
Segment: {highest_avg_segment}
Average Customer Value: {highest_avg_value:.2f}

Largest Customer Segment:
Segment: {largest_segment}
Customers: {largest_segment_customers}


KEY BUSINESS INSIGHTS
---------------------
1. {top_segment} customers generate the highest total revenue.

2. {largest_segment} is the largest customer segment,
   indicating a significant opportunity for customer
   re-engagement.

3. {highest_avg_segment} customers have the highest
   average customer value and should be prioritized
   for retention.

RECOMMENDATIONS
---------------
1. Retain Champions using loyalty rewards and personalized offers.

2. Increase Loyal Customer value using cross-selling and upselling.

3. Convert Potential Loyalists into repeat customers through
   targeted promotions.

4. Re-engage At Risk customers with special offers.

5. Run win-back campaigns for Lost Customers.
"""


# Save automated report
with open(
    "reports/business_insight_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)


print("\nAutomated business insight report created successfully!")
print("File: reports/business_insight_report.txt")