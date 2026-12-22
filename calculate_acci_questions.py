
from pathlib import Path
import pandas as pd
import numpy as np

# =====================================================
# 1. PATHS AND SETTINGS
# =====================================================

BASE = Path(__file__).resolve().parent
RAW = BASE / "data" / "raw"
PROCESSED = BASE / "data" / "processed"
REPORTS = BASE / "reports"

REPORTS.mkdir(exist_ok=True)

LAUNCH = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")

# =====================================================
# 2. LOAD DATA
# =====================================================

print("Loading datasets...")

raw = pd.read_csv(RAW / "orders.csv")
df = pd.read_csv(PROCESSED / "orders_cleaned.csv")
stores = pd.read_csv(RAW / "stores.csv")
rider_costs = pd.read_csv(RAW / "cost_rider_by_hour.csv")
experiment = pd.read_csv(RAW / "experiment_assignment.csv")

cost_sheet = pd.read_json(RAW / "cost_sheet.json", typ="series")

# Remove test orders
df = df[
    df["is_test"].astype(str).str.lower().isin(["false", "0"])
].copy()

# Convert cleaned timestamps to IST
df["created_at_ist"] = pd.to_datetime(
    df["created_at_ist"],
    errors="coerce",
    utc=True
).dt.tz_convert("Asia/Kolkata")

# Normalize city names
df["city"] = df["city"].str.strip().str.title()
df["hour"] = df["created_at_ist"].dt.hour

# Define night
df["is_night"] = df["hour"].between(0, 3)

# =====================================================
# 3. DELIVERED ORDERS SINCE LAUNCH
# =====================================================

delivered = df[
    df["status"].eq("DELIVERED")
].copy()

delivered = delivered[
    delivered["created_at_ist"] >= LAUNCH
].copy()

delivered["is_night"] = delivered["hour"].between(0, 3)

day_orders = delivered[~delivered["is_night"]].copy()
night_orders = delivered[delivered["is_night"]].copy()

# =====================================================
# 4. LINK REFUND ROWS TO ORIGINAL ORDERS
# =====================================================

refunds = df[
    df["status"].eq("REFUNDED")
].copy()

# Refund IDs have -R suffix
refunds["original_order_id"] = (
    refunds["order_id"].astype(str).str.replace(
        r"-R$", "", regex=True
    )
)

original_lookup = delivered.copy()

# Use all delivered orders for matching, not only since-launch orders
all_delivered = df[
    df["status"].eq("DELIVERED")
].copy()

original_lookup = all_delivered[
    ["order_id", "city", "created_at_ist", "hour"]
].drop_duplicates("order_id")

refunds = refunds.merge(
    original_lookup,
    left_on="original_order_id",
    right_on="order_id",
    how="left",
    suffixes=("_refund", "_original"),
    indicator=True
)

unmatched = (refunds["_merge"] != "both").sum()

print("\nUnmatched refund records:", unmatched)

if unmatched > 0:
    raise ValueError(
        "Some refunds could not be linked to original delivered orders. "
        "Inspect refund order IDs before continuing."
    )

refunds["city"] = refunds["city_original"]
refunds["original_hour"] = refunds["hour_original"]

refunds["is_night"] = refunds["original_hour"].between(0, 3)

refunds_since = refunds[
    refunds["created_at_ist_original"] >= LAUNCH
].copy()

# =====================================================
# 5. Q1 - DELIVERED ORDERS
# =====================================================

q1 = len(df[df["status"].eq("DELIVERED")])

# =====================================================
# 6. Q2 - NET GMV BY CITY
# =====================================================

city_gmv = (
    delivered.groupby("city")["gmv"].sum()
    + refunds_since.groupby("city")["gmv"].sum()
)

city_gmv = city_gmv.fillna(0).sort_values(ascending=False)

# =====================================================
# 7. Q3 - NIGHT ORDER SHARE
# =====================================================

q3 = len(night_orders) / len(delivered) * 100

# =====================================================
# 8. Q4 - AVERAGE ORDER VALUE
# =====================================================

q4_night = night_orders["gmv"].mean()
q4_day = day_orders["gmv"].mean()

# =====================================================
# 9. Q5 - ON-TIME PERCENTAGE
# =====================================================

def on_time_percentage(data):
    on_time = (
        data["delivered_minutes"].notna()
        & data["promised_minutes"].notna()
        & (
            data["delivered_minutes"]
            <= data["promised_minutes"]
        )
    )
    return on_time.sum() / len(data) * 100

q5_night = on_time_percentage(night_orders)
q5_day = on_time_percentage(day_orders)

# =====================================================
# 10. Q6 - CONTRIBUTION PER ORDER
# =====================================================

gross_margin = float(cost_sheet["gross_margin_on_goods"])
packaging_cost = float(cost_sheet["packaging_cost_per_order"])
store_cost = float(
    cost_sheet["night_store_cost_per_store_per_night_inr"]
)

# Rider cost by hour
rider_costs["hour"] = rider_costs["hour"].astype(int)

rider_map = rider_costs.set_index(
    "hour"
)["rider_cost_per_order"]

delivered["rider_cost"] = (
    delivered["hour"].map(rider_map)
)

if delivered["rider_cost"].isna().any():
    raise ValueError("Missing rider cost for some delivery hours.")

# Net revenue
delivered["net_revenue"] = (
    gross_margin * (delivered["gmv"] - delivered["discount"])
    + delivered["delivery_fee"]
)

# Contribution before night store cost
delivered["contribution_before_store"] = (
    delivered["net_revenue"]
    - delivered["rider_cost"]
    - packaging_cost
)

night_delivered = delivered[
    delivered["is_night"]
].copy()

day_delivered = delivered[
    ~delivered["is_night"]
].copy()

# Count all calendar nights since launch through last data date
last_date = df["created_at_ist"].max().date()

night_dates = pd.date_range(
    start=LAUNCH.date(),
    end=last_date,
    freq="D"
)
print("Launch date:", LAUNCH.date())
print("Last date:", last_date)
print("Calendar nights:", len(night_dates))

enabled_stores = stores[
    stores["night_enabled"].astype(str).str.lower().isin(
        ["true", "1"]
    )
].copy()

total_store_nights = len(enabled_stores) * len(night_dates)

total_night_store_cost = total_store_nights * store_cost

# Day contribution per delivered order
q6_day = (
    day_delivered["contribution_before_store"].sum()
    / len(day_delivered)
)

# Night contribution per delivered order
q6_night = (
    night_delivered["contribution_before_store"].sum()
    - total_night_store_cost
) / len(night_delivered)

# =====================================================
# 11. Q7 - CITY WITH MOST NEGATIVE NIGHT
#     CONTRIBUTION PER ORDER
# =====================================================

city_night = (
    night_delivered.groupby("city")
    .agg(
        orders=("order_id", "count"),
        contribution_before_store=(
            "contribution_before_store", "sum"
        )
    )
)

enabled_by_city = (
    enabled_stores.groupby("city")["store_id"].nunique()
)

city_night["enabled_stores"] = (
    enabled_by_city.reindex(city_night.index).fillna(0)
)

city_night["store_cost"] = (
    city_night["enabled_stores"]
    * len(night_dates)
    * store_cost
)

city_night["contribution_per_order"] = (
    city_night["contribution_before_store"]
    - city_night["store_cost"]
) / city_night["orders"]

city_night = city_night.sort_values(
    "contribution_per_order"
)

worst_city = city_night.index[0]
worst_city_value = city_night.iloc[0]["contribution_per_order"]

# =====================================================
# 12. Q8 - NIGHT REPEAT RATE
# =====================================================

night_customer_orders = (
    night_delivered.groupby("customer_id")["order_id"]
    .count()
)

q8_customers = len(night_customer_orders)

q8_repeat_customers = (
    night_customer_orders >= 2
).sum()

q8 = q8_repeat_customers / q8_customers * 100

# =====================================================
# 13. Q9 - REFUND RATE
# =====================================================

refunds_since["refund_gmv"] = (
    refunds_since["gmv"].abs()
)

night_refund_gmv = refunds_since.loc[
    refunds_since["is_night"], "refund_gmv"
].sum()

day_refund_gmv = refunds_since.loc[
    ~refunds_since["is_night"], "refund_gmv"
].sum()

night_gmv = night_orders["gmv"].sum()
day_gmv = day_orders["gmv"].sum()

q9_night = night_refund_gmv / night_gmv * 100
q9_day = day_refund_gmv / day_gmv * 100

# =====================================================
# 14. Q10 - DUPLICATE ROWS REMOVED
# =====================================================

q10 = raw.duplicated(subset=["order_id"]).sum()

# =====================================================
# 15. Q11 - RAW UTC TIMESTAMPS
# =====================================================

created = raw["created_at"].astype(str).str.strip()

utc_mask = created.str.contains(
    r"(?:Z|[+]00:00)$",
    case=False,
    regex=True,
    na=False
)

q11 = utc_mask.sum()

# =====================================================
# 16. Q12 - EXPERIMENT NIGHT ORDERS PER USER
# =====================================================

experiment["assigned_at"] = pd.to_datetime(
    experiment["assigned_at"]
)

experiment_orders = night_delivered.copy()

experiment_orders["created_at_local_naive"] = (
    experiment_orders["created_at_ist"].dt.tz_localize(None)
)

experiment_orders = experiment_orders.merge(
    experiment[["customer_id", "experiment_group", "assigned_at"]],
    on="customer_id",
    how="inner"
)

experiment_orders = experiment_orders[
    experiment_orders["created_at_local_naive"]
    >= experiment_orders["assigned_at"]
]

night_counts = (
    experiment_orders.groupby("customer_id")
    .size()
    .rename("night_orders")
    .reset_index()
)

experiment_users = experiment[
    ["customer_id", "experiment_group"]
].merge(
    night_counts,
    on="customer_id",
    how="left"
)

experiment_users["night_orders"] = (
    experiment_users["night_orders"].fillna(0)
)

experiment_summary = (
    experiment_users.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        night_orders=("night_orders", "sum"),
        night_orders_per_user=("night_orders", "mean")
    )
)

free_rate = experiment_summary.loc[
    "free_delivery", "night_orders_per_user"
]

control_rate = experiment_summary.loc[
    "control", "night_orders_per_user"
]

q12_lift = (free_rate / control_rate - 1) * 100

# =====================================================
# 17. PRINT RESULTS
# =====================================================

print("\n" + "=" * 65)
print("ZIPPTO NIGHT OWL - ACCI 12 QUESTION RESULTS")
print("=" * 65)

print("\nQ1 Delivered orders:", q1)

print("\nQ2 Net GMV by city:")
print(city_gmv.round(2))

print("\nQ3 Night order share:", round(q3, 2), "%")

print("\nQ4 Average GMV:")
print("Night: ₹", round(q4_night, 2))
print("Day:   ₹", round(q4_day, 2))

print("\nQ5 On-time percentage:")
print("Night:", round(q5_night, 2), "%")
print("Day:", round(q5_day, 2), "%")

print("\nQ6 Contribution per order:")
print("Night: ₹", round(q6_night, 2))
print("Day:   ₹", round(q6_day, 2))
print("Number of calendar nights:", len(night_dates))
print("Enabled stores:", len(enabled_stores))
print("Store-nights including zero-order nights:", total_store_nights)
print("Total night store cost: ₹", round(total_night_store_cost, 2))

print("\nQ7 City contribution per night order:")
print(city_night[["orders", "store_cost", "contribution_per_order"]].round(2))
print("Most negative city:", worst_city)
print("Contribution per night order: ₹", round(worst_city_value, 2))

print("\nQ8 Night repeat rate:", round(q8, 2), "%")
print("Night customers:", q8_customers)
print("Repeat night customers:", q8_repeat_customers)

print("\nQ9 Refund rate:")
print("Night:", round(q9_night, 2), "%")
print("Day:", round(q9_day, 2), "%")

print("\nQ10 Duplicate rows removed:", q10)

print("\nQ11 Raw UTC timestamp rows:", q11)

print("\nQ12 Experiment results:")
print(experiment_summary.round(4))
print("Free delivery lift:", round(q12_lift, 2), "%")

# =====================================================
# 18. SAVE DETAILED RESULT TABLES
# =====================================================

city_gmv.rename("net_gmv").to_csv(
    REPORTS / "ACCI_Q2_city_net_gmv.csv"
)

city_night.to_csv(
    REPORTS / "ACCI_Q7_city_contribution.csv"
)

experiment_summary.to_csv(
    REPORTS / "ACCI_Q12_experiment_results.csv"
)

print("\nResult CSV files saved inside reports folder.")

print("\nAUDIT AND CALCULATION COMPLETED.")
