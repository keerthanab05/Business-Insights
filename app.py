
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Business Insights Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
df = pd.read_csv("sales_data.csv")

# Convert date column into date format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Dashboard heading
st.title("📊 Data Analytics Dashboard")
st.subheader("Business Insights and Sales Performance")
st.write("Analyse sales, profit, products and regional performance.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=list(df["Region"].unique())
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=list(df["Category"].unique())
)

# Filter data
filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
].copy()

if filtered_df.empty:
    st.warning("No data available. Please change your filters.")
    st.stop()

# Calculate business metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# Display KPI cards
st.markdown("### Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# Monthly sales chart
st.subheader("Monthly Sales Analysis")

monthly_sales = (
    filtered_df.groupby(
        filtered_df["Order_Date"].dt.month
    )["Sales"].sum().reset_index()
)

monthly_sales.columns = ["Month", "Sales"]

monthly_sales["Month"] = monthly_sales["Month"].map({
    1: "Jan", 2: "Feb", 3: "Mar",
    4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep",
    10: "Oct", 11: "Nov", 12: "Dec"
})

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# Category and region charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum().reset_index()
    )

    fig2 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("Sales by Region")

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum().reset_index()
    )

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        hole=0.4
    )

    st.plotly_chart(fig3, use_container_width=True)

# Top products
st.subheader("Top Performing Products")

product_sales = (
    filtered_df.groupby("Product")["Sales"]
    .sum().reset_index()
    .sort_values("Sales", ascending=False)
)

fig4 = px.bar(
    product_sales,
    x="Sales",
    y="Product",
    orientation="h",
    title="Product Revenue Comparison"
)

st.plotly_chart(fig4, use_container_width=True)

# Detailed table
st.subheader("Sales Data Details")
st.dataframe(filtered_df, use_container_width=True)

# Business insights
st.subheader("💡 Business Insights")

best_product = product_sales.iloc[0]["Product"]
best_region = region_sales.sort_values(
    "Sales", ascending=False
).iloc[0]["Region"]

st.success(
    f"The best-selling product is {best_product}."
)

st.info(
    f"The highest revenue region is {best_region}."
)

st.write(
    "Business Recommendation: Focus on high-performing "
    "products and regions to improve business growth."
)

st.caption("Business Analytics Project | Python, Pandas, Streamlit and Plotly")
