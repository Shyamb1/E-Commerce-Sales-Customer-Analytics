import pandas as pd

df = pd.read_csv("data/online_retail.csv")

print("Dataset loaded successfully!")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDate Range:")
print("Start Date:", df["InvoiceDate"].min())
print("End Date:", df["InvoiceDate"].max())