
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW = BASE_DIR / "data" / "raw"
PROCESSED = BASE_DIR / "data" / "processed"

raw = pd.read_csv(RAW / "orders.csv")
cleaned = pd.read_csv(PROCESSED / "orders_cleaned.csv")

print("=" * 60)
print("ACCI DATA VALIDATION")
print("=" * 60)

# Q1: Delivered order count
valid = cleaned[
    cleaned["is_test"].astype(str).str.lower().isin(["false", "0"])
].copy()

print("\n1. CLEANED DATA")
print("Raw rows:", len(raw))
print("Cleaned rows:", len(cleaned))
print("Non-test cleaned rows:", len(valid))
print("Delivered orders:", (valid["status"] == "DELIVERED").sum())

# Q10: Duplicate checks
print("\n2. DUPLICATE CHECKS")
print("Exact duplicate rows in raw:", raw.duplicated().sum())
print("Extra rows from duplicate order IDs:",
      raw.duplicated(subset=["order_id"]).sum())
print("Total rows with duplicated order IDs:",
      raw["order_id"].duplicated(keep=False).sum())
print("Duplicate order IDs remaining in cleaned:",
      cleaned["order_id"].duplicated().sum())

# Q11: UTC timestamp checks
print("\n3. UTC TIMESTAMP CHECK")
created = raw["created_at"].astype(str).str.strip()

utc_mask = created.str.contains(
    r"(Z|[+]00:00)$",
    case=False,
    regex=True,
    na=False
)

print("Raw timestamps explicitly stamped UTC:", utc_mask.sum())
print("Raw rows:", len(raw))

print("\nUTC rows by source system:")
print(raw.loc[utc_mask, "source_system"].value_counts())

# Refund validation
print("\n4. REFUND VALIDATION")
print("Status counts:")
print(valid["status"].value_counts(dropna=False))

refunds = valid[valid["status"] == "REFUNDED"]

print("\nRefund rows:", len(refunds))
print("Refund GMV sum:", refunds["gmv"].sum())
print("Refund GMV absolute sum:", refunds["gmv"].abs().sum())
print("Refund GMV sample:")
print(
    refunds[
        ["order_id", "customer_id", "city", "created_at",
         "gmv", "status"]
    ].head(10).to_string(index=False)
)

# Date coverage
print("\n5. DATE COVERAGE")

timestamps = pd.to_datetime(
    valid["created_at_ist"],
    errors="coerce"
)

print("First IST timestamp:", timestamps.min())
print("Last IST timestamp:", timestamps.max())

launch = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")

since_launch = valid[timestamps >= launch].copy()

print("Rows since launch:", len(since_launch))
print(
    "Delivered orders since launch:",
    (since_launch["status"] == "DELIVERED").sum()
)

# City spelling
print("\n6. CITY VALUES")
print(valid["city"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("VALIDATION COMPLETED")
print("=" * 60)
