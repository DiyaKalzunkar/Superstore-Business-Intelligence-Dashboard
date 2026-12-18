from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "data" / "processed" / "superstore_cleaned.csv"

st.set_page_config(page_title="Superstore BI Dashboard", page_icon="📊", layout="wide")
st.title("📊 Superstore Business Intelligence Dashboard")
st.caption("Interactive sales, profit, customer and regional performance analysis")

uploaded = st.sidebar.file_uploader("Upload your own cleaned Superstore CSV (optional)", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
elif DEFAULT.exists():
    df = pd.read_csv(DEFAULT)
else:
    st.error("Cleaned data not found. Run: python scripts/analyze_superstore.py")
    st.stop()

required = ["Sales", "Profit", "Order ID", "Customer ID", "Category", "Region", "Order Date"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error(f"Missing required columns: {', '.join(missing)}")
    st.stop()

df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
st.sidebar.header("Dashboard Filters")
categories = st.sidebar.multiselect("Category", sorted(df["Category"].dropna().unique()), default=sorted(df["Category"].dropna().unique()))
regions = st.sidebar.multiselect("Region", sorted(df["Region"].dropna().unique()), default=sorted(df["Region"].dropna().unique()))
segments = st.sidebar.multiselect("Customer Segment", sorted(df["Segment"].dropna().unique()) if "Segment" in df else [], default=sorted(df["Segment"].dropna().unique()) if "Segment" in df else [])
date_min, date_max = df["Order Date"].min().date(), df["Order Date"].max().date()
date_range = st.sidebar.date_input("Order date range", (date_min, date_max), min_value=date_min, max_value=date_max)

filtered = df[df["Category"].isin(categories) & df["Region"].isin(regions)].copy()
if "Segment" in filtered and segments:
    filtered = filtered[filtered["Segment"].isin(segments)]
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[filtered["Order Date"].dt.date.between(date_range[0], date_range[1])]

sales = filtered["Sales"].sum()
profit = filtered["Profit"].sum()
margin = profit / sales if sales else 0
k1,k2,k3,k4 = st.columns(4)
k1.metric("Total Sales", f"${sales:,.2f}")
k2.metric("Total Profit", f"${profit:,.2f}")
k3.metric("Distinct Orders", f"{filtered['Order ID'].nunique():,}")
k4.metric("Profit Margin", f"{margin:.1%}")

left,right = st.columns(2)
with left:
    cat = filtered.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    st.plotly_chart(px.bar(cat, x="Category", y="Sales", title="Sales by Category", text_auto=".2s"), use_container_width=True)
with right:
    reg = filtered.groupby("Region", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    st.plotly_chart(px.bar(reg, x="Region", y="Sales", title="Sales by Region", text_auto=".2s"), use_container_width=True)

left,right = st.columns(2)
with left:
    trend = filtered.assign(Month=filtered["Order Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False)["Sales"].sum()
    st.plotly_chart(px.line(trend, x="Month", y="Sales", title="Monthly Sales Trend", markers=True), use_container_width=True)
with right:
    prof = filtered.groupby("Category", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    st.plotly_chart(px.bar(prof, x="Category", y="Profit", title="Profit by Category", color="Profit", color_continuous_scale="RdYlGn"), use_container_width=True)

if "Customer Name" in filtered.columns:
    top = filtered.groupby("Customer Name", as_index=False)["Sales"].sum().nlargest(10, "Sales")
    st.plotly_chart(px.bar(top.sort_values("Sales"), x="Sales", y="Customer Name", orientation="h", title="Top 10 Customers by Sales"), use_container_width=True)

with st.expander("View filtered order data"):
    st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_superstore.csv", "text/csv")
