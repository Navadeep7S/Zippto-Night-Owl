
from pathlib import Path
import pandas as pd
import json

BASE_DIR = Path(__file__).resolve().parent
RAW = BASE_DIR / "data" / "raw"
PROCESSED = BASE_DIR / "data" / "processed"

print("=" * 60)
print("ZIPPTO ACCI DATA AUDIT")
print("=" * 60)

orders = pd.read_csv(RAW / "orders.csv", nrows=5)

print("\n1. RAW ORDERS COLUMNS")
print(orders.columns.tolist())

print("\nRAW ORDERS SAMPLE")
print(orders.head(3).to_string())

cleaned = pd.read_csv(PROCESSED / "orders_cleaned.csv", nrows=5)

print("\n2. CLEANED ORDERS COLUMNS")
print(cleaned.columns.tolist())

print("\nCLEANED ORDERS SAMPLE")
print(cleaned.head(3).to_string())


unit = pd.read_csv(PROCESSED / "unit_economics_orders.csv", nrows=5)

print("\n3. UNIT ECONOMICS COLUMNS")
print(unit.columns.tolist())


stores = pd.read_csv(RAW / "stores.csv")

print("\n4. STORE DATA")
print(stores.to_string(index=False))

rider_cost = pd.read_csv(RAW / "cost_rider_by_hour.csv")

print("\n5. RIDER COST DATA")
print(rider_cost.to_string(index=False))

with open(RAW / "cost_sheet.json", "r") as file:
    costs = json.load(file)

print("\n6. COST SHEET")
print(json.dumps(costs, indent=4))


experiment = pd.read_csv(RAW / "experiment_assignment.csv")

print("\n7. EXPERIMENT DATA")
print("Shape:", experiment.shape)
print("Columns:", experiment.columns.tolist())
print("\nExperiment groups:")
print(experiment["experiment_group"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("AUDIT COMPLETED")
print("=" * 60)
