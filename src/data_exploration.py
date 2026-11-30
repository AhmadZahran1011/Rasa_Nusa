
import pandas as pd
from pathlib import Path

# ==========================================
# PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

orders = pd.read_csv(DATA_DIR / "orders.csv")
items = pd.read_csv(DATA_DIR / "order_items.csv")
menu = pd.read_csv(DATA_DIR / "menu.csv")
branches = pd.read_csv(DATA_DIR / "branches.csv")
inventory = pd.read_csv(DATA_DIR / "inventory.csv")
feedback = pd.read_csv(DATA_DIR / "feedback.csv")

# ==========================================
# 1. MISSING VALUE PER COLUMN
# ==========================================

print("\n=== MISSING VALUES ORDERS ===")

missing_orders = pd.DataFrame({
    "Missing": orders.isnull().sum(),
    "Percentage": (
        orders.isnull().sum() / len(orders) * 100
    ).round(2)
})

print(missing_orders)

# ==========================================
# 2. TABLE ID CHECK BY CHANNEL
# ==========================================

print("\n=== TABLE ID BY CHANNEL ===")

table_check = orders.groupby("channel").agg(
    total_orders=("order_id", "count"),
    table_id_missing=("table_id", lambda x: x.isnull().sum()),
    table_id_available=("table_id", lambda x: x.notnull().sum())
)

print(table_check)

# ==========================================
# 3. ORDER STATUS
# ==========================================

print("\n=== ORDER STATUS ANALYSIS ===")

status_summary = orders.groupby("order_status").agg(
    total_orders=("order_id", "count"),
    revenue=("revenue", "sum"),
    cost=("total_cost", "sum"),
    profit=("profit", "sum")
)

print(status_summary)

# ==========================================
# 4. REVENUE BY BRANCH
# ==========================================

print("\n=== BRANCH REVENUE ===")

branch_summary = orders[
    orders["order_status"] == "Completed"
].groupby("branch_name").agg(
    total_orders=("order_id", "count"),
    revenue=("revenue", "sum"),
    cost=("total_cost", "sum"),
    profit=("profit", "sum")
).sort_values("revenue", ascending=False)

print(branch_summary)

# ==========================================
# 5. REVENUE BY CHANNEL
# ==========================================

print("\n=== CHANNEL REVENUE ===")

channel_summary = orders[
    orders["order_status"] == "Completed"
].groupby("channel").agg(
    total_orders=("order_id", "count"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum")
).sort_values("revenue", ascending=False)

print(channel_summary)

# ==========================================
# 6. MENU ANALYSIS
# ==========================================

print("\n=== MENU ANALYSIS ===")

menu_summary = items[
    items["item_revenue"] > 0
].groupby("menu_name").agg(
    total_quantity=("quantity", "sum"),
    revenue=("item_revenue", "sum"),
    cost=("item_cost", "sum"),
    profit=("item_profit", "sum")
).sort_values("revenue", ascending=False)

print(menu_summary.head(10))

# ==========================================
# 7. DATE ANALYSIS
# ==========================================

orders["order_datetime"] = pd.to_datetime(
    orders["order_datetime"]
)

print("\n=== DATE RANGE ===")

print("Start:", orders["order_datetime"].min())
print("End:", orders["order_datetime"].max())

# ==========================================
# 8. TIME ANALYSIS
# ==========================================

print("\n=== ORDERS BY HOUR ===")

hour_summary = orders[
    orders["order_status"] == "Completed"
].groupby("hour").agg(
    total_orders=("order_id", "count"),
    revenue=("revenue", "sum")
)

print(hour_summary)

# ==========================================
# 9. PREPARATION TIME
# ==========================================

print("\n=== PREPARATION TIME ===")

completed_orders = orders[
    orders["order_status"] == "Completed"
]

print(
    completed_orders[
        "preparation_time_minutes"
    ].describe()
)

# ==========================================
# 10. CUSTOMER FEEDBACK
# ==========================================

print("\n=== CUSTOMER FEEDBACK ===")

print("Average Rating:", feedback["rating"].mean())

print(
    feedback["rating"].value_counts().sort_index()
)

# ==========================================
# 11. INVENTORY
# ==========================================

print("\n=== INVENTORY ANALYSIS ===")

print(
    inventory.groupby("stock_status").size()
)

# ==========================================
# 12. SAVE EXPLORATION RESULTS
# ==========================================

OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

branch_summary.to_csv(
    OUTPUT_DIR / "branch_summary.csv"
)

channel_summary.to_csv(
    OUTPUT_DIR / "channel_summary.csv"
)

menu_summary.to_csv(
    OUTPUT_DIR / "menu_summary.csv"
)

hour_summary.to_csv(
    OUTPUT_DIR / "hour_summary.csv"
)

print("\nExploration completed successfully!")
print("Summary data saved to:", OUTPUT_DIR)
