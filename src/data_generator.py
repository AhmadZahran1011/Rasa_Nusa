
import pandas as pd
import numpy as np
from faker import Faker
from pathlib import Path
import random

# =====================================================
# CONFIGURATION
# =====================================================

fake = Faker("id_ID")

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
Faker.seed(SEED)

N_ORDERS = 5000

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# 1. BRANCH DATA
# =====================================================

branches = pd.DataFrame([
    {
        "branch_id": "BR001",
        "branch_name": "RASA NUSA Padang",
        "city": "Padang",
        "province": "Sumatera Barat",
        "latitude": -0.9471,
        "longitude": 100.4172,
        "capacity": 60
    },
    {
        "branch_id": "BR002",
        "branch_name": "RASA NUSA Bukittinggi",
        "city": "Bukittinggi",
        "province": "Sumatera Barat",
        "latitude": -0.3050,
        "longitude": 100.3692,
        "capacity": 45
    },
    {
        "branch_id": "BR003",
        "branch_name": "RASA NUSA Payakumbuh",
        "city": "Payakumbuh",
        "province": "Sumatera Barat",
        "latitude": -0.2200,
        "longitude": 100.6300,
        "capacity": 40
    }
])

# =====================================================
# 2. MENU DATA
# =====================================================

menu_records = [
    # Makanan utama
    ("MN001", "Rendang Daging", "Makanan Utama", 35000, 18000, "Hot Kitchen"),
    ("MN002", "Ayam Pop", "Makanan Utama", 28000, 14000, "Hot Kitchen"),
    ("MN003", "Dendeng Balado", "Makanan Utama", 32000, 16500, "Hot Kitchen"),
    ("MN004", "Gulai Tunjang", "Makanan Utama", 33000, 17500, "Hot Kitchen"),
    ("MN005", "Gulai Ayam", "Makanan Utama", 27000, 13500, "Hot Kitchen"),
    ("MN006", "Ikan Bakar Padang", "Makanan Utama", 38000, 20500, "Grill Station"),
    ("MN007", "Ayam Bakar Padang", "Makanan Utama", 30000, 15000, "Grill Station"),
    ("MN008", "Sate Padang", "Makanan Utama", 25000, 12000, "Hot Kitchen"),
    ("MN009", "Soto Padang", "Makanan Utama", 26000, 13000, "Hot Kitchen"),
    ("MN010", "Nasi Goreng Rendang", "Makanan Utama", 29000, 14500, "Wok Station"),
    ("MN011", "Nasi Kapau", "Makanan Utama", 32000, 16500, "Hot Kitchen"),
    ("MN012", "Ayam Goreng Lengkuas", "Makanan Utama", 27000, 13500, "Hot Kitchen"),

    # Lauk dan tambahan
    ("MN013", "Perkedel Kentang", "Lauk Tambahan", 8000, 3500, "Hot Kitchen"),
    ("MN014", "Telur Balado", "Lauk Tambahan", 9000, 4000, "Hot Kitchen"),
    ("MN015", "Sambal Ijo", "Lauk Tambahan", 5000, 1800, "Cold Station"),
    ("MN016", "Kerupuk Jangek", "Lauk Tambahan", 7000, 3000, "Cold Station"),
    ("MN017", "Sayur Nangka", "Lauk Tambahan", 10000, 4500, "Hot Kitchen"),
    ("MN018", "Gulai Pakis", "Lauk Tambahan", 10000, 4500, "Hot Kitchen"),

    # Minuman
    ("MN019", "Teh Talua", "Minuman", 15000, 7000, "Beverage"),
    ("MN020", "Es Teh Manis", "Minuman", 8000, 2500, "Beverage"),
    ("MN021", "Teh Hangat", "Minuman", 7000, 2000, "Beverage"),
    ("MN022", "Kopi Minang", "Minuman", 12000, 5000, "Beverage"),
    ("MN023", "Es Jeruk", "Minuman", 12000, 5000, "Beverage"),
    ("MN024", "Jus Alpukat", "Minuman", 16000, 8000, "Beverage"),
    ("MN025", "Air Mineral", "Minuman", 6000, 2500, "Beverage"),

    # Dessert dan snack
    ("MN026", "Pisang Kapik", "Dessert", 12000, 5000, "Dessert"),
    ("MN027", "Kue Padang", "Dessert", 10000, 4500, "Dessert"),
    ("MN028", "Lamang Tapai", "Dessert", 15000, 7000, "Dessert"),
    ("MN029", "Bubur Kampiun", "Dessert", 18000, 9000, "Dessert"),
    ("MN030", "Sala Lauak", "Snack", 12000, 5000, "Hot Kitchen"),
]

menu = pd.DataFrame(
    menu_records,
    columns=[
        "menu_id",
        "menu_name",
        "category",
        "selling_price",
        "ingredient_cost",
        "station"
    ]
)

menu["gross_profit_per_item"] = (
    menu["selling_price"] - menu["ingredient_cost"]
)

menu["food_cost_percentage"] = (
    menu["ingredient_cost"] / menu["selling_price"] * 100
).round(2)

# =====================================================
# 3. TABLE DATA
# =====================================================

table_records = []

for _, branch in branches.iterrows():

    branch_id = branch["branch_id"]
    capacity = branch["capacity"]

    for number in range(1, capacity + 1):

        table_records.append({
            "table_id": f"{branch_id}-T{number:02d}",
            "branch_id": branch_id,
            "table_number": number,
            "seat_capacity": random.choice([2, 2, 4, 4, 6])
        })

tables = pd.DataFrame(table_records)

# =====================================================
# 4. INVENTORY DATA
# =====================================================

ingredients = [
    ("ING001", "Daging Sapi", "Kg", 25, 10, 160000),
    ("ING002", "Ayam", "Kg", 40, 15, 45000),
    ("ING003", "Ikan", "Kg", 20, 8, 55000),
    ("ING004", "Beras", "Kg", 100, 30, 15000),
    ("ING005", "Cabai Merah", "Kg", 15, 5, 45000),
    ("ING006", "Cabai Hijau", "Kg", 12, 4, 35000),
    ("ING007", "Bawang Merah", "Kg", 20, 6, 40000),
    ("ING008", "Bawang Putih", "Kg", 15, 5, 35000),
    ("ING009", "Santan", "Liter", 30, 10, 20000),
    ("ING010", "Telur", "Kg", 20, 7, 30000),
    ("ING011", "Minyak Goreng", "Liter", 30, 10, 18000),
    ("ING012", "Kentang", "Kg", 20, 6, 18000),
    ("ING013", "Sayuran", "Kg", 20, 7, 20000),
    ("ING014", "Gula", "Kg", 15, 5, 17000),
    ("ING015", "Kopi", "Kg", 5, 2, 120000),
]

inventory_records = []

for _, branch in branches.iterrows():

    for ingredient in ingredients:

        ingredient_id, name, unit, stock, minimum, price = ingredient

        current_stock = max(
            0,
            round(stock * random.uniform(0.15, 1.4), 2)
        )

        inventory_records.append({
            "branch_id": branch["branch_id"],
            "ingredient_id": ingredient_id,
            "ingredient_name": name,
            "unit": unit,
            "current_stock": current_stock,
            "minimum_stock": minimum,
            "unit_cost": price,
            "stock_value": current_stock * price,
            "stock_status": (
                "Low Stock"
                if current_stock < minimum
                else "Normal"
            )
        })

inventory = pd.DataFrame(inventory_records)

# =====================================================
# 5. ORDER GENERATION
# =====================================================

menu_ids = menu["menu_id"].tolist()

branch_probabilities = [0.50, 0.30, 0.20]

channel_probabilities = [0.55, 0.25, 0.20]

channels = ["Dine-in", "Takeaway", "Delivery"]

payment_methods = [
    "Cash",
    "QRIS",
    "Debit Card",
    "E-Wallet"
]

payment_probabilities = [0.25, 0.40, 0.20, 0.15]

order_records = []
item_records = []
feedback_records = []

start_date = pd.Timestamp("2025-01-01")
end_date = pd.Timestamp("2025-12-31")

for i in range(1, N_ORDERS + 1):

    order_id = f"ORD{i:06d}"

    # Tanggal transaksi
    date = start_date + pd.Timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )

    # Pola jam makan
    meal_period = random.choices(
        ["Breakfast", "Lunch", "Dinner"],
        weights=[0.15, 0.50, 0.35],
        k=1
    )[0]

    if meal_period == "Breakfast":
        hour = random.randint(7, 10)

    elif meal_period == "Lunch":
        hour = random.randint(11, 14)

    else:
        hour = random.randint(17, 21)

    minute = random.randint(0, 59)

    order_datetime = date.replace(
        hour=hour,
        minute=minute
    )

    # Cabang
    branch_index = np.random.choice(
        len(branches),
        p=branch_probabilities
    )

    branch = branches.iloc[branch_index]

    branch_id = branch["branch_id"]

    # Channel
    channel = random.choices(
        channels,
        weights=channel_probabilities,
        k=1
    )[0]

    # Table
    if channel == "Dine-in":

        available_tables = tables[
            tables["branch_id"] == branch_id
        ]

        table = available_tables.sample(
            random_state=random.randint(0, 999999)
        ).iloc[0]

        table_id = table["table_id"]

    else:
        table_id = None

    # Status
    order_status = random.choices(
        ["Completed", "Cancelled"],
        weights=[0.96, 0.04],
        k=1
    )[0]

    # Waktu persiapan
    preparation_time = max(
        5,
        int(np.random.normal(25, 10))
    )

    if hour in [12, 13, 18, 19]:
        preparation_time += random.randint(3, 12)

    delayed_order = preparation_time > 45

    # Pemilihan item
    number_of_items = random.randint(1, 5)

    selected_menu = random.choices(
        menu_ids,
        k=number_of_items
    )

    order_revenue = 0
    order_cost = 0

    for menu_id in selected_menu:

        menu_item = menu[
            menu["menu_id"] == menu_id
        ].iloc[0]

        quantity = random.choices(
            [1, 2, 3],
            weights=[0.70, 0.25, 0.05],
            k=1
        )[0]

        if order_status == "Completed":
            item_revenue = menu_item["selling_price"] * quantity
            item_cost = menu_item["ingredient_cost"] * quantity
        else:
            item_revenue = 0
            item_cost = 0

        order_revenue += item_revenue
        order_cost += item_cost

        item_records.append({
            "order_id": order_id,
            "menu_id": menu_id,
            "menu_name": menu_item["menu_name"],
            "category": menu_item["category"],
            "quantity": quantity,
            "unit_price": menu_item["selling_price"],
            "unit_cost": menu_item["ingredient_cost"],
            "item_revenue": item_revenue,
            "item_cost": item_cost,
            "item_profit": item_revenue - item_cost
        })

    # Revenue & cost
    if order_status == "Cancelled":

        order_revenue = 0
        order_cost = 0

    order_profit = order_revenue - order_cost

    payment_method = random.choices(
        payment_methods,
        weights=payment_probabilities,
        k=1
    )[0]

    order_records.append({
        "order_id": order_id,
        "order_datetime": order_datetime,
        "order_date": order_datetime.date(),
        "year": order_datetime.year,
        "month": order_datetime.month,
        "month_name": order_datetime.strftime("%B"),
        "day_name": order_datetime.strftime("%A"),
        "hour": order_datetime.hour,
        "meal_period": meal_period,
        "branch_id": branch_id,
        "branch_name": branch["branch_name"],
        "city": branch["city"],
        "channel": channel,
        "table_id": table_id,
        "payment_method": payment_method,
        "order_status": order_status,
        "preparation_time_minutes": preparation_time,
        "delayed_order": delayed_order,
        "total_items": number_of_items,
        "revenue": order_revenue,
        "total_cost": order_cost,
        "profit": order_profit
    })

    # Customer feedback
    if order_status == "Completed" and random.random() < 0.35:

        rating = random.choices(
            [1, 2, 3, 4, 5],
            weights=[0.03, 0.05, 0.12, 0.35, 0.45],
            k=1
        )[0]

        comments = {
            1: [
                "Pelayanan kurang memuaskan",
                "Pesanan terlalu lama",
                "Makanan kurang sesuai"
            ],
            2: [
                "Perlu peningkatan pelayanan",
                "Rasa kurang konsisten"
            ],
            3: [
                "Cukup baik",
                "Pengalaman biasa saja"
            ],
            4: [
                "Makanan enak dan pelayanan baik",
                "Pengalaman menyenangkan"
            ],
            5: [
                "Rasa autentik dan sangat lezat",
                "Pelayanan sangat baik",
                "Pasti akan kembali"
            ]
        }

        feedback_records.append({
            "feedback_id": f"FB{i:06d}",
            "order_id": order_id,
            "branch_id": branch_id,
            "rating": rating,
            "feedback_text": random.choice(comments[rating]),
            "feedback_date": order_datetime.date()
        })

# =====================================================
# 6. CREATE DATAFRAMES
# =====================================================

orders = pd.DataFrame(order_records)

order_items = pd.DataFrame(item_records)

feedback = pd.DataFrame(feedback_records)

# =====================================================
# 7. SAVE DATASETS
# =====================================================

datasets = {
    "branches.csv": branches,
    "menu.csv": menu,
    "orders.csv": orders,
    "order_items.csv": order_items,
    "tables.csv": tables,
    "inventory.csv": inventory,
    "feedback.csv": feedback
}

for filename, dataframe in datasets.items():

    output_path = RAW_DATA_DIR / filename

    dataframe.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print(
        f"Saved: {filename} | "
        f"{len(dataframe):,} rows"
    )

# =====================================================
# 8. SUMMARY
# =====================================================

print("\n" + "=" * 50)
print("RASA NUSA DATA GENERATION COMPLETED")
print("=" * 50)

print(f"Total Orders       : {len(orders):,}")
print(f"Total Order Items  : {len(order_items):,}")
print(f"Total Menu         : {len(menu):,}")
print(f"Total Branches     : {len(branches):,}")
print(f"Total Tables       : {len(tables):,}")
print(f"Total Inventory    : {len(inventory):,}")
print(f"Total Feedback     : {len(feedback):,}")

completed_orders = orders[
    orders["order_status"] == "Completed"
]

print(
    f"Total Revenue      : "
    f"Rp {completed_orders['revenue'].sum():,.0f}"
)

print(
    f"Total Profit       : "
    f"Rp {completed_orders['profit'].sum():,.0f}"
)

print("\nDataset tersimpan di:", RAW_DATA_DIR)
