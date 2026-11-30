
from data_loader import load_dashboard_data
from metrics import calculate_kpis, format_rupiah

# ==========================================
# LOAD DATA
# ==========================================

data = load_dashboard_data()

orders = data["orders"]
inventory = data["inventory"]
feedback = data["feedback"]

# ==========================================
# CALCULATE KPI
# ==========================================

kpis = calculate_kpis(
    orders=orders,
    inventory=inventory,
    feedback=feedback
)

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("=" * 50)
print("RASA NUSA KPI ENGINE TEST")
print("=" * 50)

print("Total Revenue       :", format_rupiah(kpis["total_revenue"]))
print("Completed Orders    :", kpis["total_orders"])
print("All Orders         :", kpis["all_orders"])
print("Cancelled Orders   :", kpis["cancelled_orders"])
print("Average Order Value:", format_rupiah(kpis["average_order_value"]))
print("Total Cost         :", format_rupiah(kpis["total_cost"]))
print("Gross Profit       :", format_rupiah(kpis["gross_profit"]))
print("Gross Margin       :", f'{kpis["gross_profit_margin"]:.2f}%')
print("Food Cost          :", f'{kpis["food_cost_percentage"]:.2f}%')
print("Cancellation Rate   :", f'{kpis["cancellation_rate"]:.2f}%')
print("Average Prep Time  :", f'{kpis["average_preparation_time"]:.2f} min')
print("Delayed Orders     :", kpis["delayed_orders"])
print("Delayed Rate       :", f'{kpis["delayed_order_rate"]:.2f}%')
print("Low Stock Items    :", kpis["low_stock_items"])
print("Inventory Value    :", format_rupiah(kpis["inventory_value"]))
print("Average Rating     :", f'{kpis["average_rating"]:.2f}/5')
print("Total Feedback     :", kpis["total_feedback"])

print("\nKPI Engine testing completed!")
