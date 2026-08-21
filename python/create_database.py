import pandas as pd
import sqlite3


# Load cleaned dataset
df = pd.read_csv("data/cleaned_online_retail.csv")

# Connect to SQLite database
conn = sqlite3.connect("data/ecommerce.db")

# Store data in SQLite table
df.to_sql(
    "online_retail",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")
print("Table name: online_retail")
print("Rows inserted:", len(df))

# Close connection
conn.close()