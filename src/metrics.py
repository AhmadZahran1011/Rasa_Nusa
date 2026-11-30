
import pandas as pd


# ==========================================
# KPI CALCULATION ENGINE
# ==========================================

def calculate_kpis(
    orders,
    inventory=None,
    feedback=None
):
    """
    Menghitung KPI utama dashboard RASA NUSA.
    """

    orders = orders.copy()

    # ======================================
    # FILTER COMPLETED & CANCELLED
    # ======================================

    completed = orders[
        orders["order_status"] == "Completed"
    ]

    cancelled = orders[
        orders["order_status"] == "Cancelled"
    ]

    total_orders = len(orders)

    completed_orders = len(completed)

    cancelled_orders = len(cancelled)

    # ======================================
    # REVENUE
    # ======================================

    total_revenue = completed["revenue"].sum()

    total_cost = completed["total_cost"].sum()

    gross_profit = total_revenue - total_cost

    # ======================================
    # AVERAGE ORDER VALUE
    # ======================================

    average_order_value = (
        total_revenue / completed_orders
        if completed_orders > 0
        else 0
    )

    # ======================================
    # PROFIT MARGIN
    # ======================================

    gross_profit_margin = (
        gross_profit / total_revenue * 100
        if total_revenue > 0
        else 0
    )

    # ======================================
    # FOOD COST
    # ======================================

    food_cost_percentage = (
        total_cost / total_revenue * 100
        if total_revenue > 0
        else 0
    )

    # ======================================
    # CANCELLATION
    # ======================================

    cancellation_rate = (
        cancelled_orders / total_orders * 100
        if total_orders > 0
        else 0
    )

    # ======================================
    # PREPARATION TIME
    # ======================================

    average_preparation_time = (
        completed["preparation_time_minutes"].mean()
        if completed_orders > 0
        else 0
    )

    # ======================================
    # DELAYED ORDERS
    # ======================================

    delayed_orders = (
        completed["delayed_order"].astype(str).str.lower()
        == "true"
    ).sum()

    delayed_order_rate = (
        delayed_orders / completed_orders * 100
        if completed_orders > 0
        else 0
    )

    # ======================================
    # INVENTORY
    # ======================================

    low_stock_items = 0

    inventory_value = 0

    if inventory is not None and not inventory.empty:

        low_stock_items = (
            inventory["stock_status"] == "Low Stock"
        ).sum()

        inventory_value = (
            inventory["stock_value"].sum()
        )

    # ======================================
    # CUSTOMER RATING
    # ======================================

    average_rating = 0

    total_feedback = 0

    if feedback is not None and not feedback.empty:

        average_rating = feedback["rating"].mean()

        total_feedback = len(feedback)

    # ======================================
    # RETURN KPI
    # ======================================

    return {
        "total_revenue": total_revenue,
        "total_orders": completed_orders,
        "all_orders": total_orders,
        "cancelled_orders": cancelled_orders,
        "average_order_value": average_order_value,
        "total_cost": total_cost,
        "gross_profit": gross_profit,
        "gross_profit_margin": gross_profit_margin,
        "food_cost_percentage": food_cost_percentage,
        "cancellation_rate": cancellation_rate,
        "average_preparation_time": average_preparation_time,
        "delayed_orders": delayed_orders,
        "delayed_order_rate": delayed_order_rate,
        "low_stock_items": low_stock_items,
        "inventory_value": inventory_value,
        "average_rating": average_rating,
        "total_feedback": total_feedback
    }


# ==========================================
# FILTER DATA
# ==========================================

def filter_orders(
    orders,
    start_date=None,
    end_date=None,
    selected_branches=None
):

    filtered = orders.copy()

    # Date filter
    if start_date is not None:

        filtered = filtered[
            filtered["order_date"]
            >= pd.Timestamp(start_date)
        ]

    if end_date is not None:

        filtered = filtered[
            filtered["order_date"]
            <= pd.Timestamp(end_date)
        ]

    # Branch filter
    if selected_branches:

        filtered = filtered[
            filtered["branch_name"].isin(
                selected_branches
            )
        ]

    return filtered


# ==========================================
# FILTER FEEDBACK
# ==========================================

def filter_feedback(
    feedback,
    branches,
    start_date=None,
    end_date=None,
    selected_branches=None
):

    filtered = feedback.copy()

    # Date
    if start_date is not None:

        filtered = filtered[
            filtered["feedback_date"]
            >= pd.Timestamp(start_date)
        ]

    if end_date is not None:

        filtered = filtered[
            filtered["feedback_date"]
            <= pd.Timestamp(end_date)
        ]

    # Branch mapping
    if selected_branches:

        selected_branch_ids = branches[
            branches["branch_name"].isin(
                selected_branches
            )
        ]["branch_id"].tolist()

        filtered = filtered[
            filtered["branch_id"].isin(
                selected_branch_ids
            )
        ]

    return filtered


# ==========================================
# FORMAT CURRENCY
# ==========================================

def format_rupiah(value):

    value = float(value)

    return f"Rp {value:,.0f}".replace(",", ".")


# ==========================================
# FORMAT PERCENTAGE
# ==========================================

def format_percentage(value):

    return f"{value:.2f}%"


# ==========================================
# FORMAT NUMBER
# ==========================================

def format_number(value):

    return f"{value:,.0f}".replace(",", ".")


# ==========================================
# FORMAT DECIMAL
# ==========================================

def format_decimal(value, decimal=1):

    return f"{value:,.{decimal}f}".replace(",", ".")
