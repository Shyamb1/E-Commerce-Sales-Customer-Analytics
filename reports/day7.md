# Day 7 - Reusable Analytics Tools Module

## Objective

The objective of Day 7 was to convert previously developed sales and customer analytics into reusable Python functions.

This improved the project's modularity, maintainability, and scalability.

---

# Work Completed

## 1. Created the Tools Package

A new `tools` package was created:

```text
tools/
├── __init__.py
└── analytics_tools.py

The __init__.py file allows Python to recognize the directory as a package.

All reusable analytics functions were stored in:

tools/analytics_tools.py
2. Data Loading Functions

Two reusable functions were created:

load_sales_data()

This function:

Loads the cleaned sales dataset.
Converts InvoiceDate to datetime.
Creates the TotalSales column.

Formula:

TotalSales = Quantity × UnitPrice
load_rfm_data()

This function loads the customer RFM dataset containing:

CustomerID
Recency
Frequency
Monetary
RFM Scores
Customer Segment
3. Sales Analytics Functions

The following reusable functions were created:

get_total_revenue()
get_total_customers()
get_total_transactions()
get_top_countries(n=10)
get_top_products(n=10)
get_monthly_sales()
Key Results
Total Revenue: £8,887,208.89
Total Customers: 4,338
Total Transactions: 392,692
Top Country
United Kingdom: £7,285,024.64
Top Product
PAPER CRAFT, LITTLE BIRDIE: £168,469.60
Highest Monthly Revenue
November 2011: £1,156,205.61
4. Customer Analytics Functions

The following functions were created:

get_customer_segments()
get_segment_revenue()
get_top_customers(n=10)
Customer Segment Distribution
Lost Customers: 1065
Loyal Customers: 1003
Champions: 957
At Risk: 643
Others: 351
Potential Loyalists: 319

The largest segment was:

Lost Customers
Highest Revenue Segment
Champions: £5,791,640.74
Top Customer
Customer ID: 14646
Total Spending: £280,206.02
Customer Segment: Champions
5. Testing Analytics Tools

A testing script was created:

python/test_tools.py

All reusable functions were imported from:

tools/analytics_tools.py

The following functions were successfully tested:

get_total_revenue()
get_total_customers()
get_total_transactions()
get_top_countries()
get_top_products()
get_customer_segments()
get_segment_revenue()
get_top_customers()
get_monthly_sales()
6. Issues Encountered and Resolved
Module Import Error
Error
ModuleNotFoundError: No module named 'tools'
Solution

Instead of running:

python python/test_tools.py

The script was executed as a module:

python -m python.test_tools

This allowed Python to correctly recognize the project packages.

Duplicate Output

The output was initially printed twice because testing code was accidentally added inside:

tools/analytics_tools.py
Solution

Testing code was removed from analytics_tools.py and kept only inside:

python/test_tools.py
Syntax Error

An incorrect import statement caused:

SyntaxError: Expected one or more names after 'import'
Solution

The incorrect code was removed and analytics_tools.py was cleaned so that it only contains reusable functions.

7. Final Analytics Functions

The final module contains:

load_sales_data()
load_rfm_data()


get_total_revenue()
get_total_customers()
get_total_transactions()


get_top_countries()
get_top_products()


get_customer_segments()
get_segment_revenue()
get_top_customers()


get_monthly_sales()
8. Key Learnings

During Day 7, the following concepts were learned:

Creating reusable Python functions.
Organizing code into modules.
Creating Python packages.
Understanding __init__.py.
Importing functions between modules.
Separating business logic from testing code.
Avoiding code duplication.
Debugging import and syntax errors.
Running Python modules using:
python -m python.test_tools
Conclusion

Day 7 focused on improving the architecture of the E-Commerce Sales & Customer Analytics project.

Previously developed sales and customer analytics were converted into reusable functions and organized inside the tools package.

All functions were successfully tested and can now be reused in Python scripts, Streamlit dashboards, automated reports, and future analytics applications.

The project is now ready for the next stage: integrating these reusable analytics tools into the interactive Streamlit dashboard.