
import pandas as pd
from pathlib import Path

# ==========================================
# PATH CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# LOAD DATA
# ==========================================

def load_raw_data():

    orders = pd.read_csv(RAW_DIR / "orders.csv")

    items = pd.read_csv(RAW_DIR / "order_items.csv")

    menu = pd.read_csv(RAW_DIR / "menu.csv")

    branches = pd.read_csv(RAW_DIR / "branches.csv")

    inventory = pd.read_csv(RAW_DIR / "inventory.csv")

    tables = pd.read_csv(RAW_DIR / "tables.csv")

    feedback = pd.read_csv(RAW_DIR / "feedback.csv")

    return {
        "orders": orders,
        "items": items,
        "menu": menu,
        "branches": branches,
        "inventory": inventory,
        "tables": tables,
        "feedback": feedback
    }


# ==========================================
# CLEAN ORDERS
# ==========================================

def clean_orders(orders):

    orders = orders.copy()

    # Konversi tanggal
    orders["order_datetime"] = pd.to_datetime(
        orders["order_datetime"],
        errors="coerce"
    )

    orders["order_date"] = pd.to_datetime(
        orders["order_date"],
        errors="coerce"
    )

    # Data kategorikal
    categorical_columns = [
        "branch_name",
        "city",
        "channel",
        "payment_method",
        "order_status",
        "meal_period"
    ]

    for column in categorical_columns:

        if column in orders.columns:

            orders[column] = orders[column].astype("category")

    # Data numerik
    numeric_columns = [
        "hour",
        "preparation_time_minutes",
        "total_items",
        "revenue",
        "total_cost",
        "profit"
    ]

    for column in numeric_columns:

        orders[column] = pd.to_numeric(
            orders[column],
            errors="coerce"
        )

    # Validasi nilai negatif
    orders.loc[
        orders["revenue"] < 0,
        "revenue"
    ] = 0

    orders.loc[
        orders["total_cost"] < 0,
        "total_cost"
    ] = 0

    # Pastikan order cancelled tidak menghasilkan revenue
    cancelled_mask = (
        orders["order_status"] == "Cancelled"
    )

    orders.loc[
        cancelled_mask,
        ["revenue", "total_cost", "profit"]
    ] = 0

    # Profit dihitung kembali
    orders["profit"] = (
        orders["revenue"] - orders["total_cost"]
    )

    # Flag order completed
    orders["is_completed"] = (
        orders["order_status"] == "Completed"
    )

    # Flag order cancelled
    orders["is_cancelled"] = (
        orders["order_status"] == "Cancelled"
    )

    # Hari dalam minggu
    orders["day_name"] = (
        orders["order_datetime"].dt.day_name()
    )

    # Bulan
    orders["month"] = (
        orders["order_datetime"].dt.month
    )

    orders["month_name"] = (
        orders["order_datetime"].dt.month_name()
    )

    # Weekend
    orders["is_weekend"] = (
        orders["order_datetime"].dt.dayofweek >= 5
    )

    # Meal period berdasarkan jam
    orders["meal_period"] = pd.cut(
        orders["hour"],
        bins=[0, 10, 15, 22, 24],
        labels=[
            "Breakfast",
            "Lunch",
            "Dinner",
            "Late Night"
        ],
        right=False
    )

    return orders


# ==========================================
# CLEAN ORDER ITEMS
# ==========================================

def clean_order_items(items):

    items = items.copy()

    numeric_columns = [
        "quantity",
        "unit_price",
        "unit_cost",
        "item_revenue",
        "item_cost",
        "item_profit"
    ]

    for column in numeric_columns:

        items[column] = pd.to_numeric(
            items[column],
            errors="coerce"
        )

    items = items.dropna(
        subset=["order_id", "menu_id"]
    )

    items = items[
        items["quantity"] > 0
    ]

    items["item_profit"] = (
        items["item_revenue"] - items["item_cost"]
    )

    return items


# ==========================================
# PROCESS DATA
# ==========================================

def process_data():

    data = load_raw_data()

    orders = clean_orders(data["orders"])

    items = clean_order_items(data["items"])

    # --------------------------------------
    # Daily sales
    # --------------------------------------

    completed_orders = orders[
        orders["is_completed"]
    ]

    daily_sales = completed_orders.groupby(
        "order_date",
        observed=True
    ).agg(
        total_orders=("order_id", "count"),
        revenue=("revenue", "sum"),
        cost=("total_cost", "sum"),
        profit=("profit", "sum")
    ).reset_index()

    # --------------------------------------
    # Branch performance
    # --------------------------------------

    branch_performance = completed_orders.groupby(
        ["branch_id", "branch_name", "city"],
        observed=True
    ).agg(
        total_orders=("order_id", "count"),
        revenue=("revenue", "sum"),
        cost=("total_cost", "sum"),
        profit=("profit", "sum"),
        avg_preparation_time=(
            "preparation_time_minutes",
            "mean"
        )
    ).reset_index()

    branch_performance["profit_margin"] = (
        branch_performance["profit"]
        / branch_performance["revenue"]
        * 100
    )

    # --------------------------------------
    # Menu performance
    # --------------------------------------

    completed_ids = completed_orders[
        "order_id"
    ]

    completed_items = items[
        items["order_id"].isin(completed_ids)
    ]

    menu_performance = completed_items.groupby(
        ["menu_id", "menu_name", "category"],
        observed=True
    ).agg(
        total_quantity=("quantity", "sum"),
        revenue=("item_revenue", "sum"),
        cost=("item_cost", "sum"),
        profit=("item_profit", "sum")
    ).reset_index()

    menu_performance["profit_margin"] = (
        menu_performance["profit"]
        / menu_performance["revenue"]
        * 100
    )

    # --------------------------------------
    # Channel performance
    # --------------------------------------

    channel_performance = completed_orders.groupby(
        "channel",
        observed=True
    ).agg(
        total_orders=("order_id", "count"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    ).reset_index()

    channel_performance["average_order_value"] = (
        channel_performance["revenue"]
        / channel_performance["total_orders"]
    )

    # --------------------------------------
    # Hourly performance
    # --------------------------------------

    hourly_performance = completed_orders.groupby(
        "hour"
    ).agg(
        total_orders=("order_id", "count"),
        revenue=("revenue", "sum")
    ).reset_index()

    # --------------------------------------
    # Save processed data
    # --------------------------------------

    processed_data = {
        "orders_clean.csv": orders,
        "order_items_clean.csv": items,
        "daily_sales.csv": daily_sales,
        "branch_performance.csv": branch_performance,
        "menu_performance.csv": menu_performance,
        "channel_performance.csv": channel_performance,
        "hourly_performance.csv": hourly_performance
    }

    for filename, dataframe in processed_data.items():

        dataframe.to_csv(
            PROCESSED_DIR / filename,
            index=False,
            encoding="utf-8-sig"
        )

        print(
            f"Saved {filename}: "
            f"{len(dataframe):,} rows"
        )

    print("\nDATA PROCESSING COMPLETED!")

    return processed_data


# ==========================================
# RUN SCRIPT
# ==========================================

if __name__ == "__main__":

    process_data()
