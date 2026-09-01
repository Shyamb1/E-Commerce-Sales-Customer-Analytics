import streamlit as st
import plotly.express as px

from tools.analytics_tools import (
    load_sales_data,
    get_customer_segments,
    get_segment_revenue,
    get_top_customers
)
# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="E-Commerce Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📊 Dashboard Filters")

st.sidebar.write(
    "Use the filter below to explore the sales data."
)


# ==========================================
# COUNTRY FILTER
# ==========================================

sales_data = load_sales_data()

countries = sorted(sales_data["Country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "🌍 Select Country",
    ["All Countries"] + countries
)


# ==========================================
# SIDEBAR INFORMATION
# ==========================================

st.sidebar.divider()

st.sidebar.subheader("📌 Project Information")

st.sidebar.write(
    "E-Commerce Sales & Customer Analytics"
)

st.sidebar.write(
    "Built using Python, Pandas, SQL, Streamlit, and Plotly."
)

# ==========================================
# FILTER SALES DATA
# ==========================================

if selected_country == "All Countries":
    filtered_data = sales_data
else:
    filtered_data = sales_data[
        sales_data["Country"] == selected_country
    ]
    
# ==========================================
# DASHBOARD TITLE
# ==========================================

st.title("📊 E-Commerce Sales & Customer Analytics")

st.write(
    "Interactive dashboard for analyzing sales, customers, products, and customer segments."
)
st.info(f"🌍 Viewing data for: {selected_country}")


# ==========================================
# FILTERED KEY PERFORMANCE INDICATORS
# ==========================================

total_revenue = filtered_data["TotalSales"].sum()

total_customers = filtered_data["CustomerID"].nunique()

total_transactions = len(filtered_data)

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Total Revenue",
    f"£{total_revenue:,.2f}"
)

col2.metric(
    "👥 Total Customers",
    f"{total_customers:,}"
)

col3.metric(
    "🧾 Total Transactions",
    f"{total_transactions:,}"
)

# ==========================================
# SALES ANALYSIS
# ==========================================

st.header("📈 Sales Analysis")

monthly_sales = (
    filtered_data.groupby(
        filtered_data["InvoiceDate"].dt.to_period("M")
    )["TotalSales"]
    .sum()
)
top_countries = (
    filtered_data.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Sales Trend")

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
    
with col2:

    if selected_country == "All Countries":
        country_chart_title = "Top 10 Countries by Revenue"
    else:
        country_chart_title = f"Revenue for {selected_country}"

    st.subheader(country_chart_title)

    top_countries_df = top_countries.reset_index()
    top_countries_df.columns = ["Country", "Total Sales"]

    fig_countries = px.bar(
        top_countries_df,
        x="Country",
        y="Total Sales",
        title=country_chart_title
    )

    st.plotly_chart(
        fig_countries,
        use_container_width=True
    )

# ==========================================
# PRODUCT & CUSTOMER ANALYSIS
# ==========================================

st.header("🛍️ Product & Customer Analysis")
st.caption(
    "Customer segmentation metrics are based on the overall RFM customer analysis."
)

top_products = (
    filtered_data.groupby("Description")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
customer_segments = get_customer_segments()
segment_revenue = get_segment_revenue()


col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 10 Products by Revenue")

    top_products_df = top_products.reset_index()
    top_products_df.columns = ["Product", "Total Sales"]

    fig_products = px.bar(
        top_products_df,
        x="Total Sales",
        y="Product",
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    st.plotly_chart(
        fig_products,
        use_container_width=True
    )

with col2:
    st.subheader("👥 Customer Segments")

    customer_segments_df = customer_segments.reset_index()
    customer_segments_df.columns = [
        "Customer Segment",
        "Number of Customers"
    ]

    fig_segments = px.bar(
        customer_segments_df,
        x="Customer Segment",
        y="Number of Customers",
        title="Customer Distribution by Segment"
    )

    st.plotly_chart(
        fig_segments,
        use_container_width=True
    )


# ==========================================
# CUSTOMER SEGMENT REVENUE
# ==========================================

st.subheader("💰 Revenue by Customer Segment")

segment_revenue_df = segment_revenue.reset_index()
segment_revenue_df.columns = [
    "Customer Segment",
    "Total Revenue"
]

fig_segment_revenue = px.bar(
    segment_revenue_df,
    x="Customer Segment",
    y="Total Revenue",
    title="Revenue by Customer Segment"
)

st.plotly_chart(
    fig_segment_revenue,
    use_container_width=True
)

# ==========================================
# TOP CUSTOMERS
# ==========================================

st.header("🏆 Top Customers")

top_customers = get_top_customers(10)

st.dataframe(
    top_customers,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# BUSINESS INSIGHTS & RECOMMENDATIONS
# ==========================================

st.header("💡 Business Insights & Recommendations")

st.subheader("📊 Key Insights")

st.write(
    "🥇 Champions are the highest revenue-generating customer segment."
)

st.write(
    "👥 Lost Customers represent the largest customer segment."
)

st.write(
    "💰 Champions have the highest average customer value."
)


st.subheader("🎯 Business Recommendations")

st.write(
    "⭐ Champions: Provide loyalty rewards and personalized offers to retain high-value customers."
)

st.write(
    "🤝 Loyal Customers: Use cross-selling and upselling strategies to increase customer value."
)

st.write(
    "📈 Potential Loyalists: Encourage repeat purchases through targeted promotions."
)

st.write(
    "⚠️ At Risk Customers: Launch re-engagement campaigns and special offers."
)

st.write(
    "🔄 Lost Customers: Use win-back campaigns to attempt customer reactivation."
)