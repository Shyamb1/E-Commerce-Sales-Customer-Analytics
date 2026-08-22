# Day 8 - Streamlit Dashboard and Project Documentation

## Objective

The objective of Day 8 was to build an interactive Streamlit dashboard using the reusable analytics tools created on Day 7.

The dashboard was designed to present important sales and customer analytics in a simple and visual format. The project documentation was also completed by creating a comprehensive `README.md` file.

---

## Dashboard Development

An interactive dashboard was developed using **Streamlit**.

The dashboard uses the reusable analytics functions created in Day 7 from:

```text
tools/analytics_tools.py

---

## Reusing Analytics Functions

The Streamlit dashboard was connected to the reusable analytics module created during Day 7.

The analytics functions were imported from:

```python
from tools.analytics_tools import (
    get_total_revenue,
    get_total_customers,
    get_total_transactions,
    get_monthly_sales,
    get_top_countries,
    get_top_products,
    get_customer_segments,
    get_segment_revenue
)
```

Using reusable functions helped separate the business logic from the dashboard interface.

This approach improves:

- Code reusability
- Code organization
- Maintainability
- Scalability

The dashboard can now access the required analytics without duplicating the data processing logic.

---

## Dashboard Layout and Visualizations

The Streamlit dashboard was organized into different sections to present the analysis clearly.

### Key Performance Indicators

Three key metrics were displayed at the top of the dashboard:

- 💰 Total Revenue
- 👥 Total Customers
- 🧾 Total Transactions

Streamlit columns were used to display these metrics in a structured layout.

```python
col1, col2, col3 = st.columns(3)
```

### Sales Analysis

The sales analysis section included:

- Monthly Sales Trend
- Top Countries by Revenue

A line chart was used to visualize monthly sales performance, while a bar chart was used to compare revenue across countries.

### Product and Customer Analysis

The dashboard also included:

- 🛍️ Top Products by Revenue
- 👥 Customer Segmentation
- 💰 Revenue by Customer Segment

Bar charts were used to visualize and compare product performance and customer segments.

The visualizations help users quickly understand sales trends, customer behavior, and the major contributors to business revenue.

---

## README and Project Documentation

The project documentation was completed by creating and updating the `README.md` file.

The README provides a complete overview of the project, including:

- Project objective
- Technologies used
- Project workflow
- Project structure
- Data cleaning process
- SQL analysis
- RFM customer analysis
- Customer segmentation
- Revenue by customer segment
- Top customers
- Monthly sales analysis
- Key business metrics
- Top countries and products
- Business insights
- Business recommendations
- Streamlit dashboard features
- Instructions for running the project
- Future improvements

The documentation was written using **Markdown** so that it can be displayed properly on GitHub.

The README also explains how to run the project locally using:

```bash
pip install -r requirements.txt
```

and:

```bash
streamlit run app.py
```

This documentation makes the project easier to understand, use, and reproduce.

---

## Testing and Final Results

The Streamlit dashboard was tested after connecting it with the reusable analytics functions.

The dashboard successfully displayed:

- Total Revenue: £8,887,208.89
- Total Customers: 4,338
- Total Transactions: 392,692
- Monthly Sales Trend
- Top Countries by Revenue
- Top Products by Revenue
- Customer Segmentation
- Revenue by Customer Segment

The analytics functions created during Day 7 were successfully integrated into the dashboard.

The project components, including data analysis, customer segmentation, business insights, reusable analytics tools, Streamlit dashboard, and project documentation, were organized into a complete end-to-end Data Analytics project.

---

## Key Learnings

Through Day 8, the following concepts were learned:

- Building an interactive dashboard using Streamlit
- Using reusable Python functions inside a dashboard
- Displaying Key Performance Indicators (KPIs)
- Creating line charts and bar charts with Streamlit
- Organizing a dashboard into multiple analytical sections
- Separating analytics logic from the user interface
- Writing project documentation using Markdown
- Creating a professional README file for GitHub
- Documenting an end-to-end Data Analytics project

---

## Conclusion

Day 8 focused on integrating the reusable analytics tools into an interactive Streamlit dashboard and completing the project documentation.

The dashboard provides a clear overview of sales performance, customer behavior, product performance, and customer segmentation.

The `README.md` file was also completed to document the complete project workflow, technologies, analysis, insights, recommendations, and instructions for running the project.

With the completion of Day 8, the E-Commerce Sales & Customer Analytics project now includes:

- Data Cleaning
- Exploratory Data Analysis
- SQL Analysis
- RFM Customer Analysis
- Customer Segmentation
- Business Insights and Recommendations
- Reusable Analytics Tools
- Interactive Streamlit Dashboard
- Complete Project Documentation

The project is now organized as a complete end-to-end Data Analytics project and is ready to be pushed to GitHub.

