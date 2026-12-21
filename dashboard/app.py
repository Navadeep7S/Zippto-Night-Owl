
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Zippto | Night Owl Analytics",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PROFESSIONAL CSS DESIGN
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #0B1120;
        color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #263449;
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #F8FAFC;
        margin-bottom: 0px;
    }

    .subtitle {
        color: #94A3B8;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 21px;
        font-weight: 700;
        color: #E2E8F0;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #18243A, #202D46);
        border: 1px solid #34445F;
        border-radius: 12px;
        padding: 18px;
    }

    div[data-testid="stMetricLabel"] {
        color: #A5B4CC;
    }

    div[data-testid="stMetricValue"] {
        color: #F8FAFC;
        font-weight: 700;
    }

    div[data-testid="stMetricDelta"] {
        font-size: 12px;
    }

    .info-card {
        background: #18243A;
        border: 1px solid #34445F;
        padding: 17px;
        border-radius: 12px;
        margin-bottom: 12px;
    }

    .footer {
        text-align: center;
        color: #64748B;
        font-size: 12px;
        padding: 25px;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. FILE PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
RAW_DIR = BASE_DIR / "data" / "raw"

# =====================================================
# 4. LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        DATA_DIR / "unit_economics_orders.csv"
    )

    experiment = pd.read_csv(
        RAW_DIR / "experiment_assignment.csv"
    )

    # Convert timestamps to IST
    df["created_at_ist"] = pd.to_datetime(
        df["created_at_ist"],
        utc=True
    ).dt.tz_convert("Asia/Kolkata")

    experiment["assigned_at"] = pd.to_datetime(
        experiment["assigned_at"]
    )

    # Merge experiment information
    df = df.merge(
        experiment[
            ["customer_id", "experiment_group", "assigned_at"]
        ],
        on="customer_id",
        how="left"
    )

    # Identify orders placed after experiment assignment
    df["post_assignment"] = (
        df["assigned_at"].notna()
        & (
            df["created_at_ist"].dt.tz_localize(None)
            >= df["assigned_at"]
        )
    )

    # Remove test orders
    df = df[
        df["is_test"].astype(str).str.lower().isin(
            ["false", "0"]
        )
    ].copy()

    # Time dimensions
    df["order_date"] = df["created_at_ist"].dt.date

    df["week"] = (
        df["created_at_ist"]
        .dt.tz_localize(None)
        .dt.to_period("W")
        .dt.start_time
        .dt.date
    )

    df["hour"] = df["created_at_ist"].dt.hour

    df["hour_band"] = df["hour"].apply(
        lambda h: "Night (00:00–03:59)"
        if 0 <= h <= 3
        else "Daytime (04:00–23:59)"
    )

    return df


df = load_data()

# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.markdown("## 🌙 ZIP P T O")
st.sidebar.caption("NIGHT OWL ANALYTICS")
st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")

city_options = ["All Cities"] + sorted(
    df["city"].dropna().unique().tolist()
)

selected_city = st.sidebar.selectbox(
    "📍 Select City",
    city_options
)

hour_options = ["All Hours"] + sorted(
    df["hour_band"].dropna().unique().tolist()
)

selected_hour = st.sidebar.selectbox(
    "🕒 Time Period",
    hour_options
)

week_options = ["All Weeks"] + sorted(
    df["week"].dropna().astype(str).unique().tolist()
)

selected_week = st.sidebar.selectbox(
    "📅 Select Week",
    week_options
)

group_options = ["All Groups", "control", "free_delivery"]

selected_group = st.sidebar.selectbox(
    "🧪 Experiment Group",
    group_options
)

st.sidebar.divider()

st.sidebar.caption(
    "Data period: 03 Aug 2026 – 23 Nov 2026"
)

st.sidebar.caption(
    "Project: Zippto Night Owl | Data Analytics"
)

# =====================================================
# 6. APPLY FILTERS
# =====================================================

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
    filtered = filtered[
        filtered["week"].astype(str) == selected_week
    ]

# Experiment-group view includes only post-assignment orders
if selected_group != "All Groups":
    filtered = filtered[
        (filtered["experiment_group"] == selected_group)
        & (filtered["post_assignment"])
    ]

# =====================================================
# 7. KPI CALCULATIONS
# =====================================================

delivered = filtered[
    filtered["status"] == "DELIVERED"
]

total_orders = len(filtered)

delivered_orders = len(delivered)

total_gmv = delivered["gmv"].sum()

aov = (
    total_gmv / delivered_orders
    if delivered_orders > 0 else 0
)

net_revenue = filtered["net_revenue"].sum()

contribution = filtered["contribution"].sum()

contribution_margin = (
    contribution / net_revenue * 100
    if net_revenue != 0 else 0
)

cancelled = (
    filtered["status"] == "CANCELLED"
).sum()

refunded = (
    filtered["status"] == "REFUNDED"
).sum()

leakage_rate = (
    (cancelled + refunded) / total_orders * 100
    if total_orders > 0 else 0
)

if delivered_orders > 0:

    customer_orders = (
        delivered.groupby("customer_id")
        .size()
    )

    repeat_rate = (
        (customer_orders >= 2).mean() * 100
    )

    on_time_rate = (
        (
            delivered["delivered_minutes"]
            <= delivered["promised_minutes"]
        ).mean() * 100
    )

else:
    repeat_rate = 0
    on_time_rate = 0

# =====================================================
# 8. DASHBOARD HEADER
# =====================================================

st.markdown(
    '<div class="main-title">🌙 ZIP P T O | Night Owl</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Night Delivery Performance, Customer Behaviour & Profitability'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# 9. KPI CARDS
# =====================================================

st.markdown(
    '<div class="section-title">📊 Business Performance Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Delivered Orders",
    f"{delivered_orders:,}"
)

c3.metric(
    "Delivered GMV",
    f"₹{total_gmv / 100000:.2f} L"
)

c4.metric(
    "Average Order Value",
    f"₹{aov:,.2f}"
)

c5, c6, c7, c8 = st.columns(4)

c5.metric(
    "Net Revenue",
    f"₹{net_revenue / 100000:.2f} L"
)

c6.metric(
    "Total Contribution",
    f"₹{contribution / 100000:.2f} L"
)

c7.metric(
    "Contribution Margin",
    f"{contribution_margin:.2f}%"
)

c8.metric(
    "On-Time Delivery",
    f"{on_time_rate:.2f}%"
)

c9, c10 = st.columns(2)

c9.metric(
    "Repeat Customer Rate",
    f"{repeat_rate:.2f}%"
)

c10.metric(
    "Cancel + Refund Rate",
    f"{leakage_rate:.2f}%"
)

st.divider()

# =====================================================
# 10. DAILY ORDER TREND
# =====================================================

st.markdown(
    '<div class="section-title">📈 Order Trends</div>',
    unsafe_allow_html=True
)

daily = (
    filtered.groupby("order_date")
    .agg(
        total_orders=("order_id", "count")
    )
    .reset_index()
)

fig1 = px.line(
    daily,
    x="order_date",
    y="total_orders",
    title="Daily Order Volume",
    markers=True,
    template="plotly_dark"
)

fig1.update_traces(
    line=dict(width=3, color="#A78BFA"),
    marker=dict(size=5)
)

fig1.update_layout(
    paper_bgcolor="#0B1120",
    plot_bgcolor="#111827",
    margin=dict(l=15, r=15, t=50, b=15)
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# =====================================================
# 11. CITY PERFORMANCE
# =====================================================

st.markdown(
    '<div class="section-title">🏙️ City Performance</div>',
    unsafe_allow_html=True
)

city_data = (
    filtered.groupby("city")
    .agg(
        orders=("order_id", "count"),
        contribution=("contribution", "sum"),
        revenue=("net_revenue", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig2 = px.bar(
        city_data,
        x="city",
        y="orders",
        title="Orders by City",
        text_auto=True,
        template="plotly_dark"
    )

    fig2.update_traces(
        marker_color="#8B5CF6"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

with col2:

    fig3 = px.bar(
        city_data,
        x="city",
        y="contribution",
        title="Contribution by City",
        text_auto=".2s",
        template="plotly_dark"
    )

    fig3.update_traces(
        marker_color="#22C55E"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# =====================================================
# 12. HOURLY ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">🕒 Hourly Performance Analysis</div>',
    unsafe_allow_html=True
)

hourly = (
    filtered.groupby("hour")
    .agg(
        orders=("order_id", "count"),
        contribution=("contribution", "sum")
    )
    .reset_index()
)

fig4 = px.bar(
    hourly,
    x="hour",
    y="orders",
    title="Order Distribution by Hour",
    text_auto=True,
    template="plotly_dark"
)

fig4.update_traces(
    marker_color="#38BDF8"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

fig5 = px.bar(
    hourly,
    x="hour",
    y="contribution",
    title="Hourly Contribution Profitability",
    template="plotly_dark"
)

fig5.add_hline(
    y=0,
    line_dash="dash",
    line_color="white"
)

fig5.update_traces(
    marker_color="#F59E0B"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# =====================================================
# 13. ORDER STATUS ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">📦 Order Status Analysis</div>',
    unsafe_allow_html=True
)

status_data = (
    filtered["status"]
    .value_counts()
    .reset_index()
)

status_data.columns = [
    "status",
    "orders"
]

fig6 = px.pie(
    status_data,
    names="status",
    values="orders",
    hole=0.55,
    title="Order Status Distribution",
    template="plotly_dark"
)

fig6.update_layout(
    paper_bgcolor="#0B1120"
)

st.plotly_chart(
    fig6,
    use_container_width=True
)

# =====================================================
# 14. EXPERIMENT ANALYSIS
# =====================================================

st.markdown(
    '<div class="section-title">🧪 Free Delivery Experiment</div>',
    unsafe_allow_html=True
)

# Use all assigned customers, including customers with zero orders
experiment_customers = df[
    df["experiment_group"].isin(
        ["control", "free_delivery"]
    )
][
    ["customer_id", "experiment_group"]
].drop_duplicates()

experiment_orders = df[
    (df["post_assignment"])
    & (df["status"] == "DELIVERED")
].copy()

experiment_summary = (
    experiment_orders.groupby("customer_id")
    .agg(
        delivered_orders=("order_id", "count"),
        delivered_gmv=("gmv", "sum"),
        contribution=("contribution", "sum")
    )
    .reset_index()
)

experiment_customer_data = experiment_customers.merge(
    experiment_summary,
    on="customer_id",
    how="left"
)

experiment_customer_data[
    ["delivered_orders", "delivered_gmv", "contribution"]
] = experiment_customer_data[
    ["delivered_orders", "delivered_gmv", "contribution"]
].fillna(0)

experiment_results = (
    experiment_customer_data.groupby("experiment_group")
    .agg(
        customers=("customer_id", "nunique"),
        orders_per_customer=("delivered_orders", "mean"),
        gmv_per_customer=("delivered_gmv", "mean"),
        contribution_per_customer=("contribution", "mean")
    )
    .reset_index()
)

if not experiment_results.empty:

    fig7 = px.bar(
        experiment_results,
        x="experiment_group",
        y="orders_per_customer",
        title="Delivered Orders per Assigned Customer",
        text_auto=".3f",
        template="plotly_dark"
    )

    fig7.update_traces(
        marker_color=["#64748B", "#A78BFA"]
    )

    st.plotly_chart(
        fig7,
        use_container_width=True
    )

    st.dataframe(
        experiment_results,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 15. ORDER DATA TABLE
# =====================================================

st.markdown(
    '<div class="section-title">📋 Detailed Order Records</div>',
    unsafe_allow_html=True
)

display_columns = [
    "order_id",
    "customer_id",
    "city",
    "status",
    "created_at_ist",
    "gmv",
    "net_revenue",
    "contribution"
]

st.dataframe(
    filtered[display_columns].sort_values(
        "created_at_ist",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# =====================================================
# 16. DOWNLOAD FILTERED DATA
# =====================================================

csv_data = filtered.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv_data,
    file_name="zippto_filtered_orders.csv",
    mime="text/csv"
)

# =====================================================
# 17. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        ZIP P T O | NIGHT OWL ANALYTICS<br>
        Built with Python • Pandas • Plotly • Streamlit<br>
        Data Analyst Portfolio Project | 2026
    </div>
    """,
    unsafe_allow_html=True
)
