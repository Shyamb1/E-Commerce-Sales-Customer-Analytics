import streamlit as st

from tools.analytics_tools import (
    get_total_revenue,
    get_total_customers,
    get_total_transactions,
    get_monthly_sales,
    get_top_countries,
    get_top_products,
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
# DASHBOARD TITLE
# ==========================================

st.title("📊 E-Commerce Sales & Customer Analytics")

st.write(
    "Interactive dashboard for analyzing sales, customers, products, and customer segments."
)


# ==========================================
# KEY PERFORMANCE INDICATORS
# ==========================================

total_revenue = get_total_revenue()
total_customers = get_total_customers()
total_transactions = get_total_transactions()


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

monthly_sales = get_monthly_sales()
top_countries = get_top_countries(10)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Sales Trend")

    st.line_chart(monthly_sales)

with col2:
    st.subheader("Top 10 Countries by Revenue")

    st.bar_chart(top_countries)

# ==========================================
# PRODUCT & CUSTOMER ANALYSIS
# ==========================================

st.header("🛍️ Product & Customer Analysis")

top_products = get_top_products(10)
customer_segments = get_customer_segments()
segment_revenue = get_segment_revenue()


col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 10 Products by Revenue")
    st.bar_chart(top_products)

with col2:
    st.subheader("👥 Customer Segments")
    st.bar_chart(customer_segments)


# ==========================================
# CUSTOMER SEGMENT REVENUE
# ==========================================

st.subheader("💰 Revenue by Customer Segment")

st.bar_chart(segment_revenue)

# ==========================================
# TOP CUSTOMERS
# ==========================================

st.header("🏆 Top Customers")

top_customers = get_top_customers(10)

st.dataframe(
    top_customers,
    use_container_width=True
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