# Day 2 - Python Data Cleaning

## Dataset
Online Retail Dataset

## Cleaning Steps

### 1. Duplicate Rows
- Original rows: 541,909
- Duplicate rows: 5,268
- Rows after removing duplicates: 536,641

### 2. Missing CustomerID
- Missing CustomerID: 135,037
- Available CustomerID: 401,604
- Rows with missing CustomerID were removed because CustomerID is required for customer and RFM analysis.

### 3. Missing Description
- Initially missing Description: 1,454
- After removing rows with missing CustomerID: 0

### 4. Cancelled Transactions
- Negative quantity rows: 8,872
- Cancelled invoice rows: 8,872
- Cancelled transactions were removed from the main sales dataset.

### 5. UnitPrice Validation
- Zero UnitPrice rows: 40
- Negative UnitPrice rows: 0
- Zero-price transactions were removed.

### 6. Data Type Conversion
- InvoiceDate was converted from object to datetime64.

## Final Dataset

- Final rows: 392,692
- Final columns: 8
- Missing values: 0
- Duplicate rows: 0
- Negative quantities: 0
- Invalid UnitPrice values: 0

## Output
The cleaned dataset was saved as:

`data/cleaned_online_retail.csv`

## Conclusion
The raw e-commerce transaction data was cleaned and validated successfully.
The cleaned dataset is ready for Exploratory Data Analysis (EDA).