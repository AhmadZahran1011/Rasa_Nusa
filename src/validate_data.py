import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

orders = pd.read_csv(DATA_DIR / "orders.csv")
items = pd.read_csv(DATA_DIR / "order_items.csv")
menu = pd.read_csv(DATA_DIR / "menu.csv")
branches = pd.read_csv(DATA_DIR / "branches.csv")
inventory = pd.read_csv(DATA_DIR / "inventory.csv")
feedback = pd.read_csv(DATA_DIR / "feedback.csv")

print("=" * 50)
print("RASA NUSA DATA VALIDATION")
print("=" * 50)

print("\n1. JUMLAH DATA")
print(f"Orders       : {len(orders):,}")
print(f"Order Items  : {len(items):,}")
print(f"Menu         : {len(menu):,}")
print(f"Branches     : {len(branches):,}")
print(f"Inventory    : {len(inventory):,}")
print(f"Feedback     : {len(feedback):,}")

print("\n2. DUPLICATE CHECK")
print("Duplicate Orders:", orders["order_id"].duplicated().sum())
print("Duplicate Menu:", menu["menu_id"].duplicated().sum())

print("\n3. MISSING VALUES")
print("Orders missing:", orders.isnull().sum().sum())
print("Menu missing:", menu.isnull().sum().sum())

print("\n4. ORDER STATUS")
print(orders["order_status"].value_counts())

print("\n5. CHANNEL DISTRIBUTION")
print(orders["channel"].value_counts())

print("\n6. BRANCH DISTRIBUTION")
print(orders["branch_name"].value_counts())

print("\n7. REVENUE CHECK")

completed = orders[
    orders["order_status"] == "Completed"
]

cancelled = orders[
    orders["order_status"] == "Cancelled"
]

print(
    "Completed Revenue:",
    f"Rp {completed['revenue'].sum():,.0f}"
)

print(
    "Cancelled Revenue:",
    f"Rp {cancelled['revenue'].sum():,.0f}"
)

print("\n8. FOOD COST")

total_revenue = completed["revenue"].sum()
total_cost = completed["total_cost"].sum()

food_cost_percentage = (
    total_cost / total_revenue * 100
    if total_revenue > 0 else 0
)

print(f"Revenue: Rp {total_revenue:,.0f}")
print(f"Food Cost: Rp {total_cost:,.0f}")
print(f"Food Cost Percentage: {food_cost_percentage:.2f}%")

print("\n9. INVENTORY ALERT")
print(
    inventory["stock_status"].value_counts()
)

print("\n10. FEEDBACK")
print(feedback["rating"].value_counts().sort_index())

print("\nVALIDATION COMPLETED")