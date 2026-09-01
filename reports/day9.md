# Day 9: Interactive Dashboard Improvements

## Objective

The objective of Day 9 was to improve the Streamlit dashboard by adding interactive filters, dynamic key performance indicators (KPIs), and interactive Plotly visualizations.

The dashboard was enhanced to allow users to explore e-commerce sales data based on the selected country.

## Features Added

The following improvements were implemented:

- Professional dashboard sidebar
- Country selection filter
- Dynamic filtered sales data
- Dynamic KPI metrics
- Interactive monthly sales visualization
- Interactive country revenue visualization
- Interactive product revenue visualization
- Interactive customer segmentation visualization
- Interactive customer segment revenue visualization
- Improved Top Customers table
- Project information section in the sidebar

## Country Filter

A country selection filter was added to the Streamlit sidebar to allow users to explore sales data for a specific country.

The available countries are dynamically loaded from the sales dataset.

```python
countries = sorted(sales_data["Country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "🌍 Select Country",
    ["All Countries"] + countries
)

## Dynamic KPI Metrics

The dashboard's key performance indicators (KPIs) were updated to respond dynamically to the selected country.

The following metrics are calculated using the filtered sales dataset:

- Total Revenue
- Total Customers
- Total Transactions

```python
total_revenue = filtered_data["TotalSales"].sum()

total_customers = filtered_data["CustomerID"].nunique()

total_transactions = len(filtered_data)

## Interactive Plotly Visualizations

The dashboard was improved by replacing basic Streamlit charts with interactive Plotly visualizations.

Plotly allows users to interact with charts by:

- Hovering over data points to view detailed values
- Zooming into specific areas of a chart
- Exploring chart data interactively

### Monthly Sales Trend

A Plotly line chart was created to visualize monthly sales performance.

```python
monthly_sales_df = monthly_sales.reset_index()
monthly_sales_df.columns = ["Month", "Total Sales"]

monthly_sales_df["Month"] = monthly_sales_df["Month"].astype(str)

fig = px.line(
    monthly_sales_df,
    x="Month",
    y="Total Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

### Country Revenue Visualization

A Plotly bar chart was used to visualize revenue by country.

The chart title changes dynamically based on the selected country.

```python
if selected_country == "All Countries":
    country_chart_title = "Top 10 Countries by Revenue"
else:
    country_chart_title = f"Revenue for {selected_country}"

fig_countries = px.bar(
    top_countries_df,
    x="Country",
    y="Total Sales",
    title=country_chart_title
)
```

### Product Revenue Visualization

A horizontal Plotly bar chart was created to display the top 10 products by revenue.

```python
fig_products = px.bar(
    top_products_df,
    x="Total Sales",
    y="Product",
    orientation="h",
    title="Top 10 Products by Revenue"
)
```