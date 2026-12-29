
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="InsightIQ Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    df = pd.read_excel("data/processed/superstore_cleaned.xlsx")

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    df["order_date"] = pd.to_datetime(df["order_date"])

    if "order_year" not in df.columns:
        df["order_year"] = df["order_date"].dt.year

    if "order_month" not in df.columns:
        df["order_month"] = df["order_date"].dt.month

    return df


df = load_data()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #07152E;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #102548;
}

[data-testid="stMetric"] {
    background-color: #142D4E;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #24466E;
}

[data-testid="stMetricLabel"] {
    color: #B9D4F0;
}

[data-testid="stMetricValue"] {
    color: white;
}

h1, h2, h3 {
    color: white !important;
}

.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("📊 InsightIQ")
st.sidebar.markdown("### Dashboard Filters")

regions = ["All"] + sorted(df["region"].dropna().unique().tolist())
categories = ["All"] + sorted(df["category"].dropna().unique().tolist())
years = sorted(df["order_year"].dropna().unique().tolist())

selected_region = st.sidebar.selectbox(
    "Select Region", regions
)

selected_category = st.sidebar.selectbox(
    "Select Category", categories
)

selected_year = st.sidebar.selectbox(
    "Select Year", ["All"] + years
)

# ---------------- FILTER DATA ----------------

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["order_year"] == selected_year
    ]

# ---------------- HEADER ----------------

st.title("INSIGHTIQ – SUPERSTORE SALES ANALYTICS")
st.caption("Business Intelligence Dashboard")
st.divider()

# ---------------- KPI CALCULATIONS ----------------

total_sales = filtered_df["sales"].sum()
total_profit = filtered_df["profit"].sum()
total_orders = filtered_df["order_id"].nunique()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)

# ---------------- KPI CARDS ----------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Total Sales", f"{total_sales:,.2f}")
c2.metric("📈 Total Profit", f"{total_profit:,.2f}")
c3.metric("📦 Total Orders", f"{total_orders:,}")
c4.metric("🎯 Profit Margin", f"{profit_margin:.2f}%")

st.markdown("---")

# ---------------- CHART THEME ----------------

chart_colors = [
    "#2196F3",
    "#00C9A7",
    "#FF9F43",
    "#A78BFA",
    "#F06292"
]

# ---------------- SALES BY CATEGORY ----------------

left, right = st.columns(2)

with left:
    st.subheader("Sales by Product Category")

    category_sales = (
        filtered_df.groupby("category", as_index=False)["sales"]
        .sum()
    )

    fig1 = px.bar(
        category_sales,
        x="category",
        y="sales",
        color="category",
        color_discrete_sequence=chart_colors
    )

    fig1.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        xaxis_title="Category",
        yaxis_title="Sales"
    )

    st.plotly_chart(fig1, use_container_width=True)

# ---------------- PROFIT BY REGION ----------------

with right:
    st.subheader("Profit by Region")

    region_profit = (
        filtered_df.groupby("region", as_index=False)["profit"]
        .sum()
    )

    fig2 = px.bar(
        region_profit,
        x="region",
        y="profit",
        color="region",
        color_discrete_sequence=chart_colors
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )

    st.plotly_chart(fig2, use_container_width=True)

# ---------------- MONTHLY SALES TREND ----------------

left, right = st.columns(2)

with left:
    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        filtered_df.groupby("order_month")["sales"]
        .sum()
        .reset_index()
        .sort_values("order_month")
    )

    monthly_sales["Month"] = monthly_sales["order_month"].apply(
        lambda x: pd.Timestamp(2000, int(x), 1).strftime("%b")
    )

    fig3 = px.line(
        monthly_sales,
        x="Month",
        y="sales",
        markers=True
    )

    fig3.update_traces(
        line_color="#2196F3",
        line_width=3
    )

    fig3.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig3, use_container_width=True)

# ---------------- SALES BY CUSTOMER SEGMENT ----------------

with right:
    st.subheader("Sales by Customer Segment")

    segment_sales = (
        filtered_df.groupby("segment", as_index=False)["sales"]
        .sum()
    )

    fig4 = px.pie(
        segment_sales,
        names="segment",
        values="sales",
        hole=0.55,
        color_discrete_sequence=chart_colors
    )

    fig4.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ---------------- SALES DISTRIBUTION ----------------

st.subheader("Sales Distribution by Category")

fig5 = px.pie(
    category_sales,
    names="category",
    values="sales",
    hole=0,
    color_discrete_sequence=chart_colors
)

fig5.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    height=400
)

st.plotly_chart(fig5, use_container_width=True)

# ---------------- TOP 10 PRODUCTS ----------------

st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("product_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig6 = px.bar(
    top_products,
    x="sales",
    y="product_name",
    orientation="h",
    color="sales",
    color_continuous_scale="Blues"
)

fig6.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig6, use_container_width=True)

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>InsightIQ | Superstore Sales Analytics "
    "| Built with Python, Streamlit & Plotly</center>",
    unsafe_allow_html=True
)
