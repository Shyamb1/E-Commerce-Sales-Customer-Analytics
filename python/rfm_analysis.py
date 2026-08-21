import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD CLEANED DATA
# ==========================================

df = pd.read_csv("data/cleaned_online_retail.csv")

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create TotalSales column
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

print("Dataset loaded successfully!")
print("Shape:", df.shape)


# ==========================================
# 2. CREATE REFERENCE DATE
# ==========================================

# One day after the latest transaction
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("\nReference Date:", reference_date)


# ==========================================
# 3. CALCULATE RFM METRICS
# ==========================================

rfm = df.groupby("CustomerID").agg(
    Recency=(
        "InvoiceDate",
        lambda x: (reference_date - x.max()).days
    ),
    
    Frequency=(
        "InvoiceNo",
        "nunique"
    ),
    
    Monetary=(
        "TotalSales",
        "sum"
    )
).reset_index()


# ==========================================
# 4. DISPLAY RESULTS
# ==========================================

print("\nRFM Analysis Completed!")

print("\nFirst 10 Customers:")
print(rfm.head(10))

print("\nRFM Summary:")
print(rfm.describe())

# ==========================================
# 5. CREATE RFM SCORES
# ==========================================

# Recency: Lower value is better
rfm["R_Score"] = pd.qcut(
    rfm["Recency"],
    q=5,
    labels=[5, 4, 3, 2, 1]
)

# Frequency: Higher value is better
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    q=5,
    labels=[1, 2, 3, 4, 5]
)

# Monetary: Higher value is better
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"],
    q=5,
    labels=[1, 2, 3, 4, 5]
)

# Convert scores to integers
rfm["R_Score"] = rfm["R_Score"].astype(int)
rfm["F_Score"] = rfm["F_Score"].astype(int)
rfm["M_Score"] = rfm["M_Score"].astype(int)


# ==========================================
# 6. CREATE COMBINED RFM SCORE
# ==========================================

rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

print("\nRFM Scores Created Successfully!")

print("\nFirst 10 Customers with RFM Scores:")
print(
    rfm[
        [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "R_Score",
            "F_Score",
            "M_Score",
            "RFM_Score"
        ]
    ].head(10)
)

# ==========================================
# 7. CUSTOMER SEGMENTATION
# ==========================================

def segment_customer(row):
    
    if (
        row["R_Score"] >= 4
        and row["F_Score"] >= 4
        and row["M_Score"] >= 4
    ):
        return "Champions"
    
    elif (
        row["R_Score"] >= 3
        and row["F_Score"] >= 3
    ):
        return "Loyal Customers"
    
    elif (
        row["R_Score"] >= 4
        and row["F_Score"] <= 2
    ):
        return "Potential Loyalists"
    
    elif (
        row["R_Score"] <= 2
        and row["F_Score"] >= 3
    ):
        return "At Risk"
    
    elif (
        row["R_Score"] <= 2
        and row["F_Score"] <= 2
    ):
        return "Lost Customers"
    
    else:
        return "Others"


rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)


# ==========================================
# 8. SEGMENT SUMMARY
# ==========================================

segment_summary = (
    rfm["Customer_Segment"]
    .value_counts()
)

print("\nCustomer Segmentation Completed!")

print("\nCustomer Segment Summary:")
print(segment_summary)


print("\nFirst 10 Customers with Segments:")
print(
    rfm[
        [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Customer_Segment"
        ]
    ].head(10)
)

# ==========================================
# 9. CUSTOMER SEGMENT VISUALIZATION
# ==========================================

plt.figure(figsize=(10, 6))

segment_summary.plot(kind="bar")

plt.title("Customer Segmentation Based on RFM Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/customer_segments.png")

plt.show()

# ==========================================
# 10. SAVE RFM DATASET
# ==========================================

rfm.to_csv(
    "data/customer_rfm.csv",
    index=False
)

print("\nRFM dataset saved successfully!")
print("File: data/customer_rfm.csv")