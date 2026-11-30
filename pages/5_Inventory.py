# ============================================================
# RASA NUSA - INVENTORY & STOCK MANAGEMENT (5_Inventory.py)
# ============================================================

import html
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from src.data_loader import load_dashboard_data


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Inventory | RASA NUSA",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DESIGN SYSTEM & INVENTORY CSS (RASA NUSA IDENTITY)
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background-color: #F4F2EB;
}

.block-container {
    padding-top: 1.25rem !important;
    padding-bottom: 1.5rem !important;
    padding-left: 1.75rem !important;
    padding-right: 1.75rem !important;
    max-width: 1580px;
}

/* ===== SIDEBAR ===== */
section[data-testid="stSidebar"] {
    background-color: #183D32;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

section[data-testid="stSidebar"] .stMarkdown p {
    color: #D6E4DC;
}

section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] {
    border-radius: 10px;
    margin: 3px 0;
    padding: 9px 12px;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover {
    background-color: rgba(255, 255, 255, 0.10);
}

section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"] {
    background-color: #D49A35 !important;
    color: #183D32 !important;
    font-weight: 700 !important;
}

section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"] * {
    color: #183D32 !important;
}

/* ===== CARD CONTAINERS ===== */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E3E7E0 !important;
    border-radius: 16px !important;
    padding: 16px 18px !important;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
}

[data-testid="stPlotlyChart"] {
    background-color: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* ===== 4 TOP SOFT-TINTED KPI CARDS (RESTORA STYLE) ===== */
.inv-kpi-card {
    border-radius: 16px;
    padding: 18px 20px;
    display: flex;
    align-items: center;
    gap: 15px;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.03);
    transition: transform 0.16s ease, box-shadow 0.16s ease;
    height: 100%;
}

.inv-kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 7px 18px rgba(24, 61, 50, 0.065);
}

.inv-kpi-icon {
    width: 46px;
    height: 46px;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    flex-shrink: 0;
}

.inv-kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: #5C6B63;
}

.inv-kpi-val {
    font-size: 1.50rem;
    font-weight: 800;
    color: #183D32;
    line-height: 1.18;
    margin-top: 2px;
}

.inv-kpi-sub {
    font-size: 0.72rem;
    font-weight: 600;
    margin-top: 4px;
}

/* ===== INVENTORY TABLE ROWS ===== */
.inv-col-header {
    display: grid;
    grid-template-columns: 1.65fr 1fr 0.9fr 1fr 0.95fr;
    gap: 10px;
    padding: 8px 14px 10px 14px;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #68756E;
    border-bottom: 1px solid #EAECE7;
    margin-bottom: 8px;
}

.inv-row {
    display: grid;
    grid-template-columns: 1.65fr 1fr 0.9fr 1fr 0.95fr;
    gap: 10px;
    align-items: center;
    padding: 11px 14px;
    border-radius: 12px;
    border: 1px solid #EEF1EC;
    background: #FFFFFF;
    margin-bottom: 7px;
    transition: all 0.15s ease;
}

.inv-row:hover {
    border-color: #237A57;
    background: #FAFBF9;
    transform: translateX(2px);
}

.inv-item-cell {
    display: flex;
    align-items: center;
    gap: 11px;
}

.inv-item-avatar {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: #F2F5F1;
    border: 1px solid #E3E8E1;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
    flex-shrink: 0;
}

.inv-item-name {
    font-size: 0.86rem;
    font-weight: 700;
    color: #183D32;
    line-height: 1.2;
}

.inv-item-unit {
    font-size: 0.72rem;
    color: #7A8780;
    margin-top: 2px;
}

.inv-text-main {
    font-size: 0.82rem;
    font-weight: 700;
    color: #183D32;
}

.inv-text-sub {
    font-size: 0.73rem;
    color: #68756E;
}

.stock-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
}

.st-instock { background: #E6F4ED; color: #1E6B4B; }
.st-low { background: #FDF3E1; color: #B47816; }
.st-critical { background: #FDECEC; color: #B93838; }
.st-out { background: #EFEFEF; color: #5A625E; }

/* ===== RIGHT PANEL LEGEND & ACTIVITY ===== */
.legend-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 6px 2px;
    font-size: 0.79rem;
    border-bottom: 1px dashed #EFF2ED;
}

.legend-row:last-child {
    border-bottom: none;
}

.activity-item {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
    padding: 9px 0;
    border-bottom: 1px solid #F1F3EF;
}

.activity-item:last-child {
    border-bottom: none;
}

.sec-title {
    font-size: 1.02rem;
    font-weight: 750;
    color: #183D32;
    margin: 0;
}

.sec-sub {
    font-size: 0.76rem;
    color: #68756E;
    margin-top: 2px;
    margin-bottom: 8px;
}

@media (max-width: 960px) {
    .inv-col-header { display: none; }
    .inv-row { grid-template-columns: 1fr 1fr; }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR BRANDING
# ============================================================

with st.sidebar:
    st.html("""
    <div style="padding: 6px 4px 14px 4px; border-bottom: 1px solid rgba(255,255,255,0.12); margin-bottom: 10px;">
        <div style="display:flex; align-items:center; gap:10px;">
            <div style="
                width: 36px; height: 36px;
                background: #D49A35;
                border-radius: 10px;
                display: flex; align-items: center; justify-content: center;
                font-size: 18px; color: #183D32; font-weight: 800;
            ">🍲</div>
            <div>
                <div style="font-size: 16px; font-weight: 800; letter-spacing: 0.6px; color: #FFFFFF; line-height: 1.1;">
                    RASA NUSA
                </div>
                <div style="font-size: 11px; color: #B8CEC2; margin-top: 2px;">
                    Manage · Serve · Grow
                </div>
            </div>
        </div>
    </div>
    """)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def find_col(df, candidates):
    if df is None or df.empty:
        return None
    normalized = {
        str(col).strip().lower().replace(" ", "_"): col
        for col in df.columns
    }
    for cand in candidates:
        key = cand.strip().lower().replace(" ", "_")
        if key in normalized:
            return normalized[key]
    return None


def format_rupiah(value):
    try:
        return f"Rp {float(value):,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"


def category_emoji(cat_name):
    s = str(cat_name).lower()
    if any(k in s for k in ["meat", "daging", "beef", "sapi", "ayam", "chicken", "poultry"]):
        return "🥩"
    if any(k in s for k in ["seafood", "ikan", "fish", "udang", "shrimp", "cum", "laut"]):
        return "🐟"
    if any(k in s for k in ["produce", "sayur", "veg", "buah", "fruit", "rempah", "herb", "bumbu"]):
        return "🥬"
    if any(k in s for k in ["dairy", "susu", "keju", "cheese", "telur", "egg", "mentega", "butter"]):
        return "🧀"
    if any(k in s for k in ["beverage", "drink", "minum", "kopi", "teh", "sirup"]):
        return "🥤"
    return "🌾"


def classify_stock_status(row, stock_col, min_col, raw_status_col):
    qty = float(row[stock_col]) if stock_col else 0.0
    min_qty = float(row[min_col]) if (min_col and pd.notna(row[min_col])) else 10.0

    if raw_status_col and pd.notna(row[raw_status_col]):
        raw_s = str(row[raw_status_col]).strip().lower()
        if "out" in raw_s or "habis" in raw_s:
            return "Out of Stock"
        if "crit" in raw_s or "kritis" in raw_s:
            return "Critical"
        if "low" in raw_s or "rendah" in raw_s or "menipis" in raw_s:
            return "Low Stock"
        if "in stock" in raw_s or "aman" in raw_s or "available" in raw_s:
            return "In Stock"

    if qty <= 0:
        return "Out of Stock"
    if qty <= max(min_qty * 0.45, 3):
        return "Critical"
    if qty <= min_qty:
        return "Low Stock"
    return "In Stock"


def build_fallback_inventory():
    """Fallback bahan baku khas restoran RASA NUSA jika tabel inventory belum ada di dataset."""
    data = [
        ("Daging Sapi Has Dalam", "Meat & Poultry", 14, "kg", 15, 135000, "Cabang Pusat"),
        ("Beras Pandan Wangi", "Dry Goods", 85, "kg", 30, 16500, "Cabang Pusat"),
        ("Santan Kelapa Murni", "Dairy & Liquids", 18, "L", 20, 24000, "Cabang Pusat"),
        ("Cabai Merah Keriting", "Produce & Spices", 4, "kg", 12, 52000, "Cabang Pusat"),
        ("Fillet Ikan Kakap", "Seafood", 7, "kg", 10, 88000, "Cabang Sudirman"),
        ("Ayam Kampung Segar", "Meat & Poultry", 26, "ekor", 15, 65000, "Cabang Sudirman"),
        ("Bawang Merah & Putih", "Produce & Spices", 22, "kg", 10, 38000, "Cabang Sudirman"),
        ("Minyak Goreng Kelapa", "Dry Goods", 32, "L", 15, 21000, "Cabang Sudirman"),
        ("Daun Kemangi & Serai", "Produce & Spices", 2, "ikat", 10, 12000, "Cabang Andalas"),
        ("Telur Ayam Negeri", "Dairy & Liquids", 40, "tray", 15, 54000, "Cabang Andalas"),
        ("Udang Windu Segar", "Seafood", 0, "kg", 8, 115000, "Cabang Andalas"),
        ("Gula Aren Organik", "Dry Goods", 19, "kg", 10, 32000, "Cabang Andalas"),
    ]
    return pd.DataFrame(
        data,
        columns=["item_name", "category", "current_stock", "unit", "reorder_level", "unit_cost", "branch_name"]
    )


# ============================================================
# LOAD & PREPARE DATA
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


try:
    dashboard_data = get_dashboard_data()
    inv_raw = pd.DataFrame()
    for key in ["inventory", "ingredients", "stock", "inventory_items"]:
        if key in dashboard_data and isinstance(dashboard_data[key], pd.DataFrame) and not dashboard_data[key].empty:
            inv_raw = dashboard_data[key].copy()
            break

    if inv_raw.empty:
        inv_raw = build_fallback_inventory()
except Exception as e:
    st.error("Gagal memuat dataset Inventory.")
    st.exception(e)
    st.stop()

df = inv_raw.copy()

# Deteksi kolom dinamis
name_col = find_col(df, ["item_name", "ingredient_name", "name", "material_name", "nama_bahan", "item", "product_name"])
cat_col = find_col(df, ["category", "item_category", "kategori", "type", "group"])
stock_col = find_col(df, ["current_stock", "stock", "quantity", "qty", "stok", "available_stock", "stock_qty"])
unit_col = find_col(df, ["unit", "satuan", "uom", "measure"])
min_col = find_col(df, ["reorder_level", "min_stock", "minimum_stock", "safety_stock", "batas_minimum"])
cost_col = find_col(df, ["unit_cost", "cost", "price", "unit_price", "harga_satuan"])
val_col = find_col(df, ["total_value", "stock_value", "value", "nilai_stok"])
branch_col = find_col(df, ["branch_name", "branch", "nama_cabang", "cabang"])
status_col = find_col(df, ["status", "stock_status"])
updated_col = find_col(df, ["last_updated", "updated_at", "date", "tanggal"])

if not name_col:
    df["_item_name"] = [f"Bahan Baku #{i+1}" for i in range(len(df))]
    name_col = "_item_name"

if not cat_col:
    df["_category"] = "General Stock"
    cat_col = "_category"

if stock_col:
    df[stock_col] = pd.to_numeric(df[stock_col], errors="coerce").fillna(0)
else:
    df["_stock"] = 15
    stock_col = "_stock"

if min_col:
    df[min_col] = pd.to_numeric(df[min_col], errors="coerce").fillna(10)
else:
    df["_min_stock"] = 10
    min_col = "_min_stock"

if cost_col:
    df[cost_col] = pd.to_numeric(df[cost_col], errors="coerce").fillna(0)

if val_col:
    df["_TotalValue"] = pd.to_numeric(df[val_col], errors="coerce").fillna(0)
elif cost_col:
    df["_TotalValue"] = df[stock_col] * df[cost_col]
else:
    df["_TotalValue"] = df[stock_col] * 25000

df["_StockStatus"] = df.apply(lambda r: classify_stock_status(r, stock_col, min_col, status_col), axis=1)


# ============================================================
# HEADER & TOP ACTION / FILTER BAR
# ============================================================

hdr_c1, hdr_c2 = st.columns([1.8, 1])

with hdr_c1:
    st.html("""
    <div style="display:flex; align-items:center; gap:13px; margin-bottom:6px;">
        <div style="
            width: 44px; height: 44px; border-radius: 13px;
            background: #FDF4E3; border: 1px solid #EFE0C2;
            display: flex; align-items: center; justify-content: center;
            font-size: 22px;
        ">📦</div>
        <div>
            <h1 style="font-size:1.68rem; font-weight:800; color:#183D32; margin:0; line-height:1.15;">
                Inventory Management
            </h1>
            <div style="font-size:0.84rem; color:#68756E; margin-top:2px;">
                Pantau ketersediaan stok bahan baku, nilai persediaan, dan cegah kehabisan stok · RASA NUSA
            </div>
        </div>
    </div>
    """)

with hdr_c2:
    act1, act2 = st.columns([1.15, 1])
    filtered_df = df.copy()

    with act1:
        if branch_col:
            b_list = ["All Branches"] + sorted(df[branch_col].dropna().astype(str).unique().tolist())
            sel_branch = st.selectbox("Cabang", b_list, label_visibility="collapsed", key="inv_branch_filter")
            if sel_branch != "All Branches":
                filtered_df = filtered_df[filtered_df[branch_col].astype(str) == sel_branch]
        else:
            sel_branch = "All Branches"

    with act2:
        csv_bytes = filtered_df[[c for c in filtered_df.columns if not c.startswith("_")]].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇ Download Report",
            data=csv_bytes,
            file_name="rasa_nusa_inventory_report.csv",
            mime="text/csv",
            use_container_width=True
        )


# ============================================================
# 4 TOP KPI CARDS (TERINSPIRASI RESTORA INVENTORY CARDS)
# ============================================================

total_items = len(filtered_df)
in_stock_cnt = int((filtered_df["_StockStatus"] == "In Stock").sum())
low_stock_cnt = int((filtered_df["_StockStatus"] == "Low Stock").sum())
critical_cnt = int((filtered_df["_StockStatus"] == "Critical").sum())
out_stock_cnt = int((filtered_df["_StockStatus"] == "Out of Stock").sum())
total_inv_value = float(filtered_df["_TotalValue"].sum())

st.html('<div style="height: 8px;"></div>')
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.html(f"""
    <div class="inv-kpi-card" style="background: linear-gradient(145deg, #FFFFFF 0%, #F7F5EE 100%); border: 1px solid #E5E3D8;">
        <div class="inv-kpi-icon" style="background:#FDF4E3; color:#D49A35;">📦</div>
        <div>
            <div class="inv-kpi-label">Total Items</div>
            <div class="inv-kpi-val">{total_items:,}</div>
            <div class="inv-kpi-sub" style="color:#237A57;">● {in_stock_cnt} item stok aman</div>
        </div>
    </div>
    """)

with k2:
    st.html(f"""
    <div class="inv-kpi-card" style="background: linear-gradient(145deg, #FFFFFF 0%, #FDF2F2 100%); border: 1px solid #F2D8D8;">
        <div class="inv-kpi-icon" style="background:#DC4C4C; color:#FFFFFF;">▲</div>
        <div>
            <div class="inv-kpi-label">Low Stock</div>
            <div class="inv-kpi-val">{low_stock_cnt:,}</div>
            <div class="inv-kpi-sub" style="color:#B93838;">Perlu restock segera</div>
        </div>
    </div>
    """)

with k3:
    urgent_cnt = critical_cnt + out_stock_cnt
    st.html(f"""
    <div class="inv-kpi-card" style="background: linear-gradient(145deg, #FFFFFF 0%, #FDF7EC 100%); border: 1px solid #EFE0C2;">
        <div class="inv-kpi-icon" style="background:#D49A35; color:#FFFFFF;">⚡</div>
        <div>
            <div class="inv-kpi-label">Critical / Out of Stock</div>
            <div class="inv-kpi-val">{urgent_cnt:,}</div>
            <div class="inv-kpi-sub" style="color:#B47816;">{critical_cnt} kritis · {out_stock_cnt} habis</div>
        </div>
    </div>
    """)

with k4:
    st.html(f"""
    <div class="inv-kpi-card" style="background: linear-gradient(145deg, #FFFFFF 0%, #EEF6F1 100%); border: 1px solid #D4E5DB;">
        <div class="inv-kpi-icon" style="background:#237A57; color:#FFFFFF;">💰</div>
        <div>
            <div class="inv-kpi-label">Total Stock Value</div>
            <div class="inv-kpi-val" style="font-size:1.32rem;">{format_rupiah(total_inv_value)}</div>
            <div class="inv-kpi-sub" style="color:#237A57;">Valuasi aset persediaan</div>
        </div>
    </div>
    """)


# ============================================================
# MAIN 2-COLUMN LAYOUT: INVENTORY ITEMS (LEFT) + OVERVIEW (RIGHT)
# ============================================================

st.html('<div style="height: 14px;"></div>')
left_inv, right_inv = st.columns([2.1, 1])

# ------------------------------------------------------------
# KOLOM KIRI: INVENTORY ITEMS LIST DENGAN CATEGORY PILLS
# ------------------------------------------------------------
with left_inv:
    with st.container(border=True):
        top_l1, top_l2 = st.columns([1.4, 1])
        with top_l1:
            st.html("""
            <div class="sec-title">Inventory Items</div>
            <div class="sec-sub">Daftar stok bahan baku berdasarkan kategori dan status ketersediaan</div>
            """)
        with top_l2:
            search_item = st.text_input(
                "Cari bahan",
                placeholder="🔍 Cari bahan baku atau kategori...",
                label_visibility="collapsed",
                key="inv_search_box"
            ).strip().lower()

        # Bangun Category Filter Pills dengan Counter (Terinspirasi Restora)
        cat_counts = filtered_df[cat_col].value_counts()
        top_cats = cat_counts.head(5).index.tolist()
        cat_pills = [f"All Items ({len(filtered_df)})"] + [
            f"{c} ({int(cat_counts[c])})" for c in top_cats
        ]

        selected_cat_pill = st.radio(
            "Kategori Stok",
            cat_pills,
            horizontal=True,
            label_visibility="collapsed",
            key="inv_cat_pills"
        )

        chosen_cat = selected_cat_pill.rsplit(" (", 1)[0]
        table_df = filtered_df.copy()

        if chosen_cat != "All Items":
            table_df = table_df[table_df[cat_col].astype(str) == chosen_cat]

        if search_item:
            table_df = table_df[
                table_df[name_col].astype(str).str.lower().str.contains(search_item, na=False)
                | table_df[cat_col].astype(str).str.lower().str.contains(search_item, na=False)
            ]

        # Urutkan agar item Critical & Low Stock muncul di atas untuk kemudahan pemantauan
        priority_order = {"Out of Stock": 0, "Critical": 1, "Low Stock": 2, "In Stock": 3}
        table_df["_Priority"] = table_df["_StockStatus"].map(priority_order).fillna(4)
        table_df = table_df.sort_values(["_Priority", name_col])

        view_opt1, view_opt2 = st.columns([1.6, 1])
        with view_opt1:
            st.html("""
            <div class="inv-col-header">
                <div>Item</div>
                <div>Category</div>
                <div>Current Stock</div>
                <div>Status</div>
                <div>Min. Threshold</div>
            </div>
            """)
        with view_opt2:
            show_full_df = st.toggle("Tampilan Tabel Lengkap", value=False, key="inv_toggle_df")

        if table_df.empty:
            st.info("Tidak ada item inventaris yang sesuai dengan filter.")
        elif show_full_df:
            clean_cols = [c for c in table_df.columns if not c.startswith("_")]
            st.dataframe(table_df[clean_cols], use_container_width=True, height=450, hide_index=True)
        else:
            max_items = st.slider(
                "Jumlah item ditampilkan",
                min_value=6,
                max_value=30,
                value=min(10, max(6, len(table_df))),
                key="inv_rows_slider"
            )

            rows_html = []
            for _, row in table_df.head(max_items).iterrows():
                i_name = str(row[name_col])
                i_cat = str(row[cat_col])
                i_unit = str(row[unit_col]) if (unit_col and pd.notna(row[unit_col])) else "unit"
                i_qty = float(row[stock_col])
                i_min = float(row[min_col])
                st_label = row["_StockStatus"]

                qty_fmt = f"{int(i_qty):,}" if i_qty.is_integer() else f"{i_qty:,.1f}"
                min_fmt = f"{int(i_min):,}" if i_min.is_integer() else f"{i_min:,.1f}"

                if st_label == "In Stock":
                    pill_cls, pill_icon = "st-instock", "●"
                elif st_label == "Low Stock":
                    pill_cls, pill_icon = "st-low", "▲"
                elif st_label == "Critical":
                    pill_cls, pill_icon = "st-critical", "⚠"
                else:
                    pill_cls, pill_icon = "st-out", "✕"

                emoji_icon = category_emoji(i_cat)

                rows_html.append(f"""
                <div class="inv-row">
                    <div class="inv-item-cell">
                        <div class="inv-item-avatar">{emoji_icon}</div>
                        <div>
                            <div class="inv-item-name">{html.escape(i_name)}</div>
                            <div class="inv-item-unit">{html.escape(i_unit)}</div>
                        </div>
                    </div>
                    <div class="inv-text-sub" style="font-weight:600;">{html.escape(i_cat)}</div>
                    <div class="inv-text-main">{qty_fmt} {html.escape(i_unit)}</div>
                    <div>
                        <span class="stock-pill {pill_cls}">{pill_icon} {html.escape(st_label)}</span>
                    </div>
                    <div class="inv-text-sub">Min: {min_fmt} {html.escape(i_unit)}</div>
                </div>
                """)

            st.html("".join(rows_html))


# ------------------------------------------------------------
# KOLOM KANAN: STOCK OVERVIEW DONUT + ACTIVITY + ACTION NEEDED
# ------------------------------------------------------------
with right_inv:
    # 1. Stock Overview Donut Card
    with st.container(border=True):
        st.html("""
        <div class="sec-title">Stock Overview</div>
        <div class="sec-sub">Komposisi kesehatan seluruh item inventaris</div>
        """)

        status_order = ["In Stock", "Low Stock", "Critical", "Out of Stock"]
        status_colors = ["#237A57", "#D49A35", "#DC4C4C", "#94A39B"]
        counts_list = [int((filtered_df["_StockStatus"] == s).sum()) for s in status_order]
        denom = max(sum(counts_list), 1)

        fig_donut = go.Figure(
            data=[
                go.Pie(
                    labels=status_order,
                    values=counts_list,
                    hole=0.68,
                    marker=dict(colors=status_colors, line=dict(color="#FFFFFF", width=2.5)),
                    textinfo="none",
                    hovertemplate="<b>%{label}</b><br>Jumlah: %{value} item (%{percent})<extra></extra>"
                )
            ]
        )

        fig_donut.add_annotation(
            text=f"<b>{total_items}</b><br><span style='font-size:11px;color:#68756E;'>Total Items</span>",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=20, color="#183D32")
        )

        fig_donut.update_layout(
            height=210,
            margin=dict(l=5, r=5, t=5, b=5),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )

        st.plotly_chart(fig_donut, use_container_width=True)

        legend_items_html = []
        for lbl, clr, cnt in zip(status_order, status_colors, counts_list):
            pct = (cnt / denom) * 100
            legend_items_html.append(f"""
            <div class="legend-row">
                <div style="display:flex; align-items:center; gap:8px;">
                    <span style="width:9px; height:9px; border-radius:50%; background:{clr}; display:inline-block;"></span>
                    <span style="font-weight:600; color:#183D32;">{lbl}</span>
                </div>
                <span style="font-weight:700; color:#4A5951;">{cnt} <span style="font-weight:500; color:#7A8780;">({pct:.0f}%)</span></span>
            </div>
            """)
        st.html("".join(legend_items_html))

    st.html('<div style="height: 12px;"></div>')

    # 2. Priority Stock Watchlist (Terinspirasi Recent Activity di Restora)
    with st.container(border=True):
        st.html("""
        <div class="sec-title">Stock Watchlist</div>
        <div class="sec-sub">Pemantauan item dengan prioritas restock tertinggi</div>
        """)

        watch_df = filtered_df.sort_values(["_Priority", stock_col]).head(4)
        act_html = []
        for _, wrow in watch_df.iterrows():
            w_name = str(wrow[name_col])
            w_qty = float(wrow[stock_col])
            w_unit = str(wrow[unit_col]) if (unit_col and pd.notna(wrow[unit_col])) else "unit"
            w_stat = wrow["_StockStatus"]
            q_str = f"{int(w_qty):,}" if w_qty.is_integer() else f"{w_qty:,.1f}"

            if w_stat in ["Critical", "Out of Stock"]:
                ic_bg, ic_txt, ic_sym = "#FDECEC", "#B93838", "!"
            elif w_stat == "Low Stock":
                ic_bg, ic_txt, ic_sym = "#FDF3E1", "#B47816", "▲"
            else:
                ic_bg, ic_txt, ic_sym = "#E6F4ED", "#1E6B4B", "✓"

            act_html.append(f"""
            <div class="activity-item">
                <div style="display:flex; align-items:center; gap:10px;">
                    <div style="
                        width:28px; height:28px; border-radius:50%;
                        background:{ic_bg}; color:{ic_txt};
                        display:flex; align-items:center; justify-content:center;
                        font-size:12px; font-weight:800; flex-shrink:0;
                    ">{ic_sym}</div>
                    <div>
                        <div style="font-size:0.81rem; font-weight:700; color:#183D32;">{html.escape(w_name)}</div>
                        <div style="font-size:0.71rem; color:#718078;">Sisa stok: {q_str} {html.escape(w_unit)}</div>
                    </div>
                </div>
                <span style="font-size:0.70rem; font-weight:700; color:{ic_txt};">{html.escape(w_stat)}</span>
            </div>
            """)
        st.html("".join(act_html))

    st.html('<div style="height: 12px;"></div>')

    # 3. Action Needed Callout Card (Terinspirasi "Action Needed" di pojok kanan bawah)
    urgent_items = filtered_df[filtered_df["_StockStatus"].isin(["Out of Stock", "Critical", "Low Stock"])].sort_values(["_Priority", stock_col])

    if not urgent_items.empty:
        top_urgent = urgent_items.iloc[0]
        u_name = str(top_urgent[name_col])
        u_qty = float(top_urgent[stock_col])
        u_unit = str(top_urgent[unit_col]) if (unit_col and pd.notna(top_urgent[unit_col])) else "unit"
        u_qty_str = f"{int(u_qty):,}" if u_qty.is_integer() else f"{u_qty:,.1f}"

        st.html(f"""
        <div style="
            background: linear-gradient(145deg, #FFFBF3 0%, #FDF2DC 100%);
            border: 1px solid #EED8AE;
            border-radius: 16px;
            padding: 18px 20px;
            box-shadow: 0 3px 12px rgba(24, 61, 50, 0.04);
        ">
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:8px;">
                <div style="
                    width:30px; height:30px; border-radius:9px;
                    background:#D49A35; color:#FFFFFF;
                    display:flex; align-items:center; justify-content:center;
                    font-weight:800; font-size:14px;
                ">▲</div>
                <div style="font-size:0.95rem; font-weight:800; color:#183D32;">Action Needed</div>
            </div>
            <div style="font-size:0.80rem; color:#4A5951; line-height:1.5;">
                Stok <strong>{html.escape(u_name)}</strong> tersisa <strong>{u_qty_str} {html.escape(u_unit)}</strong>. Segera lakukan pengadaan ulang untuk menghindari kendala operasional dapur.
            </div>
        </div>
        """)
    else:
        st.html("""
        <div style="
            background: linear-gradient(145deg, #FFFFFF 0%, #EAF5EF 100%);
            border: 1px solid #CFE3D7;
            border-radius: 16px;
            padding: 18px 20px;
        ">
            <div style="font-size:0.95rem; font-weight:800; color:#183D32; margin-bottom:4px;">✓ All Stock Healthy</div>
            <div style="font-size:0.80rem; color:#4A5951;">Seluruh persediaan bahan baku berada di atas batas minimum.</div>
        </div>
        """)