
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl | Business Dashboard",
    page_icon="🌙",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

ORDERS_FILE = BASE_DIR / "cloud_orders_aggregated.csv"
EXPERIMENT_FILE = BASE_DIR / "cloud_experiment_summary.csv"


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1020;
    color: #f8fafc;
}

[data-testid="stMetric"] {
    background-color: #171f35;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #293653;
}

h1, h2, h3 {
    color: #f8fafc;
}

.stCaption {
    color: #aab5cc;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    orders = pd.read_csv(ORDERS_FILE)

    experiment = pd.read_csv(EXPERIMENT_FILE)

    orders["order_date"] = pd.to_datetime(
        orders["order_date"]
    )

    orders["week"] = pd.to_datetime(
        orders["week"]
    )

    orders["experiment_group"] = (
        orders["experiment_group"].fillna("Not assigned")
    )

    return orders, experiment


try:
    df, experiment = load_data()

except FileNotFoundError as error:
    st.error(f"Required deployment data file not found: {error}")
    st.stop()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌙 ZIPPTO NIGHT OWL")
st.subheader("Night Delivery Profitability & Business Intelligence")

st.caption(
    "Executive dashboard | Customer behaviour | Unit economics | Experiment analysis"
)

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

cities = ["All Cities"] + sorted(df["city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

hour_bands = ["All Hours"] + sorted(
    df["hour_band"].dropna().unique().tolist()
)

selected_hour = st.sidebar.selectbox(
    "Select Hour Band",
    hour_bands
)

weeks = sorted(df["week"].dropna().unique())

week_labels = ["All Weeks"] + [
    pd.Timestamp(w).strftime("%d %b %Y") for w in weeks
]

selected_week = st.sidebar.selectbox(
    "Select Week",
    week_labels
)

groups = ["All Groups"] + sorted(
    df["experiment_group"].dropna().unique().tolist()
)

selected_group = st.sidebar.selectbox(
    "Experiment Group",
    groups
)


# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered = df.copy()

if selected_city != "All Cities":
    filtered = filtered[
        filtered["city"] == selected_city
    ]

if selected_hour != "All Hours":
    filtered = filtered[
        filtered["hour_band"] == selected_hour
    ]

if selected_week != "All Weeks":
    selected_week_date = pd.to_datetime(
        weeks[week_labels.index(selected_week) - 1]
    )

    filtered = filtered[
        filtered["week"] == selected_week_date
    ]

if selected_group != "All Groups":
    filtered = filtered[
        filtered["experiment_group"] == selected_group
    ]


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = filtered["total_orders"].sum()

delivered_orders = filtered["delivered_orders"].sum()

gmv = filtered["delivered_gmv"].sum()

net_revenue = filtered["net_revenue"].sum()

contribution = filtered["contribution"].sum()

cancelled = filtered["cancelled_orders"].sum()

refunded = filtered["refunded_orders"].sum()

on_time = filtered["on_time_orders"].sum()

delivered_with_time = filtered["delivered_with_time"].sum()

aov = (
    gmv / delivered_orders
    if delivered_orders > 0 else 0
)

margin = (
    contribution / net_revenue * 100
    if net_revenue != 0 else 0
)

on_time_rate = (
    on_time / delivered_with_time * 100
    if delivered_with_time > 0 else 0
)

leakage_rate = (
    (cancelled + refunded) / total_orders * 100
    if total_orders > 0 else 0
)


# --------------------------------------------------
# KPI DISPLAY
# --------------------------------------------------

st.subheader("Business Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{total_orders:,.0f}")
c2.metric("Delivered Orders", f"{delivered_orders:,.0f}")
c3.metric("Delivered GMV", f"₹{gmv:,.0f}")
c4.metric("Average Order Value", f"₹{aov:,.2f}")

c5, c6, c7, c8 = st.columns(4)

c5.metric("Net Revenue", f"₹{net_revenue:,.0f}")
c6.metric("Contribution", f"₹{contribution:,.0f}")
c7.metric("Contribution Margin", f"{margin:.2f}%")
c8.metric("On-Time Delivery", f"{on_time_rate:.2f}%")

st.caption(
    f"Cancellation + refund rate: {leakage_rate:.2f}%"
)

st.divider()


# --------------------------------------------------
# DAILY ORDER TREND
# --------------------------------------------------

st.subheader("📈 Daily Order Trend")

daily = (
    filtered.groupby("order_date", as_index=False)
    ["total_orders"].sum()
)

if not daily.empty:

    fig = px.line(
        daily,
        x="order_date",
        y="total_orders",
        markers=True,
        template="plotly_dark",
        title="Daily Order Volume"
    )

    fig.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No data available for the selected filters.")


# --------------------------------------------------
# CITY PERFORMANCE
# --------------------------------------------------

st.subheader("🏙️ City Performance")

city_data = (
    filtered.groupby("city", as_index=False)
    .agg(
        orders=("total_orders", "sum"),
        revenue=("net_revenue", "sum"),
        contribution=("contribution", "sum")
    )
)

if not city_data.empty:

    fig = px.bar(
        city_data,
        x="city",
        y="contribution",
        color="contribution",
        template="plotly_dark",
        title="Contribution by City"
    )

    fig.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# HOURLY PERFORMANCE
# --------------------------------------------------

st.subheader("🕒 Hourly Performance")

hourly = (
    filtered.groupby("hour", as_index=False)
    .agg(
        orders=("total_orders", "sum"),
        contribution=("contribution", "sum")
    )
    .sort_values("hour")
)

if not hourly.empty:

    fig = px.bar(
        hourly,
        x="hour",
        y="contribution",
        hover_data=["orders"],
        template="plotly_dark",
        title="Hourly Contribution"
    )

    fig.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# ORDER STATUS
# --------------------------------------------------

st.subheader("📦 Order Status Distribution")

status_data = (
    filtered.groupby("status", as_index=False)
    ["total_orders"].sum()
)

if not status_data.empty:

    fig = px.pie(
        status_data,
        names="status",
        values="total_orders",
        hole=0.45,
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# EXPERIMENT ANALYSIS
# --------------------------------------------------

st.divider()

st.subheader("🧪 Free Delivery Experiment")

st.caption(
    "Intent-to-treat summary: all assigned customers, including customers with zero delivered orders. "
    "This section is independent of the dashboard filters."
)

if not experiment.empty:

    st.dataframe(
        experiment.style.format({
            "orders_per_customer": "{:.4f}",
            "gmv_per_customer": "₹{:,.2f}",
            "net_revenue_per_customer": "₹{:,.2f}",
            "contribution_per_customer": "₹{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        experiment,
        x="experiment_group",
        y="contribution_per_customer",
        color="experiment_group",
        template="plotly_dark",
        title="Contribution per Assigned Customer"
    )

    fig.update_layout(
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# AGGREGATED DATA TABLE
# --------------------------------------------------

st.divider()

st.subheader("📋 Aggregated Data")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Aggregated Data",
    data=csv_data,
    file_name="zippto_aggregated_data.csv",
    mime="text/csv"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Zippto Night Owl | Data Analytics Portfolio Project | Built with Python & Streamlit"
)
