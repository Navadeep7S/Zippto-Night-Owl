
from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
RAW_DIR = BASE_DIR / "data" / "raw"
DASHBOARD_DIR = BASE_DIR / "dashboard"

print("Loading datasets...")

# Load data
df = pd.read_csv(DATA_DIR / "unit_economics_orders.csv")
experiment = pd.read_csv(RAW_DIR / "experiment_assignment.csv")

# Remove test orders
df = df[
    df["is_test"].astype(str).str.lower().isin(["false", "0"])
].copy()

# Convert timestamps to IST
df["created_at_ist"] = (
    pd.to_datetime(df["created_at_ist"], utc=True)
    .dt.tz_convert("Asia/Kolkata")
)

experiment["assigned_at"] = pd.to_datetime(
    experiment["assigned_at"]
)

# Merge experiment details
df = df.merge(
    experiment[["customer_id", "experiment_group", "assigned_at"]],
    on="customer_id",
    how="left"
)

# Identify post-assignment orders
df["post_assignment"] = (
    df["assigned_at"].notna()
    & (
        df["created_at_ist"].dt.tz_localize(None)
        >= df["assigned_at"]
    )
)

# Create time fields
df["order_date"] = df["created_at_ist"].dt.strftime("%Y-%m-%d")

df["week"] = (
    df["created_at_ist"]
    .dt.tz_localize(None)
    .dt.to_period("W")
    .dt.start_time
    .dt.strftime("%Y-%m-%d")
)

df["hour"] = df["created_at_ist"].dt.hour

df["hour_band"] = df["hour"].apply(
    lambda h: "Night (00:00–03:59)"
    if 0 <= h <= 3
    else "Daytime (04:00–23:59)"
)

# Calculate order-level flags
df["is_delivered"] = df["status"].eq("DELIVERED")
df["is_cancelled"] = df["status"].eq("CANCELLED")
df["is_refunded"] = df["status"].eq("REFUNDED")

df["on_time_flag"] = (
    df["is_delivered"]
    & df["delivered_minutes"].notna()
    & df["promised_minutes"].notna()
    & (df["delivered_minutes"] <= df["promised_minutes"])
)

df["delivered_with_time"] = (
    df["is_delivered"]
    & df["delivered_minutes"].notna()
    & df["promised_minutes"].notna()
)

# Aggregate data without customer/order identifiers
group_columns = [
    "order_date",
    "week",
    "city",
    "hour",
    "hour_band",
    "status",
    "experiment_group",
    "post_assignment"
]

cloud_data = (
    df.groupby(group_columns, dropna=False)
    .agg(
        total_orders=("status", "size"),
        delivered_orders=("is_delivered", "sum"),
        delivered_gmv=("gmv", lambda x: x[df.loc[x.index, "is_delivered"]].sum()),
        net_revenue=("net_revenue", "sum"),
        contribution=("contribution", "sum"),
        cancelled_orders=("is_cancelled", "sum"),
        refunded_orders=("is_refunded", "sum"),
        on_time_orders=("on_time_flag", "sum"),
        delivered_with_time=("delivered_with_time", "sum")
    )
    .reset_index()
)

# Save aggregated order data
orders_output = DASHBOARD_DIR / "cloud_orders_aggregated.csv"
cloud_data.to_csv(orders_output, index=False)

# Build customer-level experiment results locally
assigned_customers = experiment[
    ["customer_id", "experiment_group"]
].drop_duplicates()

post_delivered = df[
    (df["post_assignment"]) & (df["status"] == "DELIVERED")
].copy()

customer_summary = (
    post_delivered.groupby("customer_id")
    .agg(
        delivered_orders=("order_id", "count"),
        delivered_gmv=("gmv", "sum"),
        net_revenue=("net_revenue", "sum"),
        contribution=("contribution", "sum")
    )
    .reset_index()
)

experiment_customers = assigned_customers.merge(
    customer_summary,
    on="customer_id",
    how="left"
)

experiment_customers[
    ["delivered_orders", "delivered_gmv", "net_revenue", "contribution"]
] = experiment_customers[
    ["delivered_orders", "delivered_gmv", "net_revenue", "contribution"]
].fillna(0)

experiment_summary = (
    experiment_customers.groupby("experiment_group")
    .agg(
        customers=("customer_id", "nunique"),
        orders_per_customer=("delivered_orders", "mean"),
        gmv_per_customer=("delivered_gmv", "mean"),
        net_revenue_per_customer=("net_revenue", "mean"),
        contribution_per_customer=("contribution", "mean")
    )
    .reset_index()
)

# Save experiment summary without customer identifiers
experiment_output = DASHBOARD_DIR / "cloud_experiment_summary.csv"
experiment_summary.to_csv(experiment_output, index=False)

print("\nCloud data created successfully!")
print(f"Aggregated orders: {len(cloud_data):,} rows")
print(f"Experiment groups: {len(experiment_summary)}")
print(f"\nSaved: {orders_output}")
print(f"Saved: {experiment_output}")
