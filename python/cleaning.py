import pandas as pd

# Load the raw dataset
df = pd.read_csv("data/online_retail.csv")

print("Raw dataset loaded successfully!")
print("Shape:", df.shape)

# Check duplicate rows
duplicate_count = df.duplicated().sum()

print("Duplicate rows:", duplicate_count)

# Remove duplicate rows
df = df.drop_duplicates()

print("Duplicates removed successfully!")
print("New shape:", df.shape)

# Check missing values
print("\nMissing values after removing duplicates:")
print(df.isnull().sum())

# Check rows with CustomerID
customer_id_missing = df["CustomerID"].isnull().sum()
customer_id_available = df["CustomerID"].notnull().sum()

print("\nCustomerID analysis:")
print("Missing CustomerID:", customer_id_missing)
print("Available CustomerID:", customer_id_available)

# Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

print("\nMissing CustomerID rows removed!")
print("New shape:", df.shape)

# Check missing Description rows
missing_description = df[df["Description"].isnull()]

print("\nMissing Description analysis:")
print("Rows with missing Description:", len(missing_description))
print("Unique StockCodes:", missing_description["StockCode"].nunique())
print(missing_description[["StockCode", "Description"]].head(10))

# Check negative quantities
negative_quantity = (df["Quantity"] < 0).sum()

print("\nNegative Quantity Analysis:")
print("Negative quantity rows:", negative_quantity)

# Check cancelled invoices
cancelled_invoices = df["InvoiceNo"].astype(str).str.startswith("C").sum()

print("\nCancelled Invoice Analysis:")
print("Cancelled invoice rows:", cancelled_invoices)

# Remove cancelled transactions
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

print("\nCancelled transactions removed!")
print("New shape:", df.shape)

# Check invalid UnitPrice values
zero_price = (df["UnitPrice"] == 0).sum()
negative_price = (df["UnitPrice"] < 0).sum()

print("\nUnitPrice Analysis:")
print("Zero UnitPrice rows:", zero_price)
print("Negative UnitPrice rows:", negative_price)

# Remove transactions with zero UnitPrice
df = df[df["UnitPrice"] > 0]

print("\nZero-price transactions removed!")
print("New shape:", df.shape)

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nData types after conversion:")
print(df.dtypes)

# Final validation
print("\nFinal Validation:")

print("Shape:", df.shape)

print("Missing values:")
print(df.isnull().sum())

print("Duplicate rows:", df.duplicated().sum())

print("Negative quantities:", (df["Quantity"] < 0).sum())

print("Zero/negative UnitPrice:", (df["UnitPrice"] <= 0).sum())

# Save cleaned dataset
output_path = "data/cleaned_online_retail.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", output_path)