# ============================================================
# RASA NUSA - KITCHEN DISPLAY & OPERATIONS (4_Kitchen.py)
# ============================================================

import html
import streamlit as st
import pandas as pd

from src.data_loader import load_dashboard_data


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Kitchen | RASA NUSA",
    page_icon="👨‍🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DESIGN SYSTEM & KITCHEN KDS CSS (RASA NUSA IDENTITY)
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
    padding-top: 1.2rem !important;
    padding-bottom: 1.5rem !important;
    padding-left: 1.65rem !important;
    padding-right: 1.65rem !important;
    max-width: 1600px;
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
    padding: 15px 16px !important;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
}

/* ===== STATION KANBAN COLUMNS ===== */
.station-lane {
    border-radius: 16px;
    padding: 12px;
    min-height: 520px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.station-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 4px 4px 10px 4px;
    margin-bottom: 8px;
}

.station-title-wrap {
    display: flex;
    align-items: center;
    gap: 8px;
}

.station-icon {
    width: 28px;
    height: 28px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    color: #FFFFFF;
    font-weight: 700;
}

.station-name {
    font-size: 0.88rem;
    font-weight: 800;
    color: #183D32;
}

.station-count {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 2px 9px;
    border-radius: 999px;
    background: #FFFFFF;
    color: #183D32;
    border: 1px solid rgba(24, 61, 50, 0.12);
}

/* ===== TICKET CARD INSIDE STATION ===== */
.kds-ticket {
    background: #FFFFFF;
    border: 1px solid #E6EAE3;
    border-radius: 13px;
    padding: 11px 12px;
    margin-bottom: 9px;
    box-shadow: 0 2px 6px rgba(24, 61, 50, 0.04);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.kds-ticket:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(24, 61, 50, 0.08);
}

.kds-ticket-selected {
    border: 2px solid #D49A35 !important;
    background: #FFFDF9 !important;
}

.kds-ticket-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 4px;
}

.kds-order-id {
    font-size: 0.86rem;
    font-weight: 800;
    color: #183D32;
}

.kds-time-badge {
    font-size: 0.70rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 7px;
}

.kds-meta {
    font-size: 0.72rem;
    color: #68756E;
    margin-bottom: 8px;
    padding-bottom: 7px;
    border-bottom: 1px dashed #EAECE7;
}

.kds-item-row {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 6px;
    margin-bottom: 6px;
    font-size: 0.77rem;
}

.kds-item-name {
    font-weight: 700;
    color: #24332C;
    line-height: 1.25;
}

.kds-item-note {
    font-size: 0.69rem;
    color: #84918A;
}

.kds-item-qty {
    font-weight: 800;
    color: #183D32;
    background: #F2F5F2;
    padding: 1px 6px;
    border-radius: 5px;
    font-size: 0.71rem;
    flex-shrink: 0;
}

.station-done-pill {
    background: rgba(255, 255, 255, 0.85);
    border: 1px dashed #CBD5CE;
    border-radius: 11px;
    padding: 9px 12px;
    text-align: center;
    font-size: 0.75rem;
    font-weight: 700;
    color: #237A57;
    margin-top: 6px;
}

/* ===== RIGHT INSPECTOR PANEL (RESTORA STYLE IN RASA NUSA PALETTE) ===== */
.inspector-hero {
    background: linear-gradient(135deg, #183D32 0%, #245747 100%);
    border-radius: 14px;
    padding: 15px 16px;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
}

.stepper-wrap {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    text-align: center;
    margin: 12px 0 14px 0;
    padding-bottom: 12px;
    border-bottom: 1px solid #EAECE7;
}

.step-circle {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    margin: 0 auto 4px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    font-weight: 700;
}

.step-label {
    font-size: 0.69rem;
    font-weight: 700;
}

/* ===== BOTTOM PERFORMANCE STRIP ===== */
.perf-strip {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 16px;
    padding: 14px 20px;
    margin-top: 14px;
    display: grid;
    grid-template-columns: 1.2fr 1fr 1fr 1fr 1fr;
    align-items: center;
    gap: 12px;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
}

@media (max-width: 1024px) {
    .perf-strip {
        grid-template-columns: 1fr 1fr;
    }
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


def assign_kitchen_station(text_val):
    """Memetakan kategori/menu ke 5 stasiun dapur RASA NUSA."""
    s = str(text_val).lower()
    if any(k in s for k in ["drink", "beverage", "minum", "jus", "juice", "teh", "tea", "kopi", "coffee", "latte", "es "]):
        return "Beverages"
    if any(k in s for k in ["dessert", "cake", "sweet", "manis", "pudding", "ice cream", "pisang", "klepon", "kolak"]):
        return "Desserts"
    if any(k in s for k in ["salad", "sayur", "gado", "pecel", "urap", "lalap", "soup", "soto", "sop", "appetizer", "snack"]):
        return "Sides & Soup"
    if any(k in s for k in ["nasi", "rice", "mie", "noodle", "pasta", "kwetiau", "bihun", "goreng"]):
        return "Wok & Rice"
    return "Main Grill"


def prep_badge_style(minutes):
    if minutes <= 12:
        return "#E6F4ED", "#1E6B4B"
    if minutes <= 20:
        return "#FDF3E1", "#B47816"
    return "#FDECEC", "#B93838"


def normalize_kds_status(val):
    s = str(val).strip().lower()
    if s in ["completed", "complete", "selesai", "success", "delivered"]:
        return "Completed"
    if s in ["ready", "siap", "serving"]:
        return "Ready"
    if s in ["cancelled", "canceled", "cancel", "batal"]:
        return "Cancelled"
    return "In Progress"


# ============================================================
# LOAD & PREPARE DATA
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


try:
    dashboard_data = get_dashboard_data()
    orders_raw = dashboard_data["orders"].copy()
    order_items_raw = dashboard_data.get("order_items", pd.DataFrame()).copy()
    menu_raw = dashboard_data.get("menu", dashboard_data.get("menu_performance", pd.DataFrame())).copy()
except Exception as e:
    st.error("Gagal memuat dataset Kitchen.")
    st.exception(e)
    st.stop()

if orders_raw.empty:
    st.warning("Data pesanan belum tersedia untuk ditampilkan di Kitchen Display.")
    st.stop()

# Session state untuk simulasi tombol "Mark as Ready"
if "kds_ready_ids" not in st.session_state:
    st.session_state["kds_ready_ids"] = set()

df = orders_raw.copy()

order_id_col = find_col(df, ["order_id", "id_order", "id", "invoice_id"])
date_col = find_col(df, ["order_datetime", "order_date", "date", "tanggal", "created_at"])
branch_col = find_col(df, ["branch_name", "branch", "nama_cabang", "cabang"])
channel_col = find_col(df, ["channel", "order_channel", "order_type", "jenis_order"])
table_col = find_col(df, ["table_number", "table_no", "table_id", "table", "meja"])
status_col = find_col(df, ["status", "order_status"])
prep_col = find_col(df, ["prep_time", "preparation_time", "prep_time_minutes", "duration"])
menu_col = find_col(df, ["menu_name", "item_name", "items", "menu", "product_name"])
cat_col = find_col(df, ["category", "menu_category", "station", "kategori"])
qty_col = find_col(df, ["quantity", "qty", "total_items", "item_count"])
notes_col = find_col(df, ["notes", "special_notes", "note", "catatan"])

if date_col:
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

if prep_col:
    df[prep_col] = pd.to_numeric(df[prep_col], errors="coerce").fillna(14)
else:
    # Estimasi deterministik berbasis index jika dataset tidak punya kolom prep_time
    df["_est_prep"] = [(8 + (i * 3) % 21) for i in range(len(df))]
    prep_col = "_est_prep"

# Gabungkan informasi item jika tersedia tabel order_items terpisah
items_lookup = {}
if not order_items_raw.empty and order_id_col:
    oi_oid = find_col(order_items_raw, ["order_id", "id_order", "id"])
    oi_menu = find_col(order_items_raw, ["menu_name", "item_name", "product_name", "menu", "menu_id"])
    oi_qty = find_col(order_items_raw, ["quantity", "qty", "jumlah"])
    oi_cat = find_col(order_items_raw, ["category", "kategori"])

    if oi_oid and oi_menu:
        for oid_val, grp in order_items_raw.groupby(oi_oid):
            item_list = []
            for _, r in grp.iterrows():
                m_name = str(r[oi_menu])
                q_val = int(pd.to_numeric(r[oi_qty], errors="coerce") or 1) if oi_qty else 1
                c_val = str(r[oi_cat]) if (oi_cat and pd.notna(r[oi_cat])) else m_name
                item_list.append({"name": m_name, "qty": q_val, "cat": c_val})
            items_lookup[str(oid_val)] = item_list

# Normalisasi status & stasiun
df["_KDS_Status"] = df[status_col].apply(normalize_kds_status) if status_col else "In Progress"

if order_id_col:
    df["_CleanID"] = df[order_id_col].astype(str)
else:
    df["_CleanID"] = [f"ORD-{i+1:04d}" for i in range(len(df))]

# Terapkan status Ready dari interaksi tombol sesi
df.loc[df["_CleanID"].isin(st.session_state["kds_ready_ids"]), "_KDS_Status"] = "Ready"

def resolve_row_items(row):
    oid_str = row["_CleanID"]
    if oid_str in items_lookup and items_lookup[oid_str]:
        return items_lookup[oid_str]
    if menu_col and pd.notna(row[menu_col]):
        q = int(pd.to_numeric(row[qty_col], errors="coerce") or 1) if qty_col else 1
        c = str(row[cat_col]) if (cat_col and pd.notna(row[cat_col])) else str(row[menu_col])
        return [{"name": str(row[menu_col]), "qty": q, "cat": c}]
    # Fallback jika dataset orders agregat tanpa nama menu
    sample_menus = [
        ("Rendang Sapi Khas", "Main Grill"),
        ("Nasi Goreng Kampung", "Wok & Rice"),
        ("Soto Padang Spesial", "Sides & Soup"),
        ("Es Teh Talua / Jeruk", "Beverages"),
        ("Pisang Kapik Panggang", "Desserts"),
    ]
    pick = sample_menus[hash(oid_str) % len(sample_menus)]
    q = int(pd.to_numeric(row[qty_col], errors="coerce") or 2) if qty_col else 2
    return [{"name": pick[0], "qty": q, "cat": pick[1]}]

df["_ItemsList"] = df.apply(resolve_row_items, axis=1)
df["_Station"] = df["_ItemsList"].apply(lambda lst: assign_kitchen_station(lst[0]["cat"]))


# ============================================================
# TOP HEADER & STATION FILTER BAR
# ============================================================

hdr_left, hdr_right = st.columns([1.8, 1])

with hdr_left:
    st.html("""
    <div style="display:flex; align-items:center; gap:12px; margin-bottom:4px;">
        <div style="
            width: 42px; height: 42px; border-radius: 12px;
            background: #FDF4E3; border: 1px solid #EFE0C2;
            display: flex; align-items: center; justify-content: center;
            font-size: 21px;
        ">👨‍🍳</div>
        <div>
            <h1 style="font-size:1.65rem; font-weight:800; color:#183D32; margin:0; line-height:1.15;">
                Kitchen Orders
            </h1>
            <div style="font-size:0.83rem; color:#68756E; margin-top:2px;">
                Pantau dan kelola antrean dapur per stasiun secara real-time · RASA NUSA
            </div>
        </div>
    </div>
    """)

with hdr_right:
    f_col1, f_col2 = st.columns([1.2, 1])
    with f_col1:
        if branch_col:
            b_opts = ["All Branches"] + sorted(df[branch_col].dropna().astype(str).unique().tolist())
            sel_branch = st.selectbox("Cabang", b_opts, label_visibility="collapsed", key="kds_branch_filter")
            if sel_branch != "All Branches":
                df = df[df[branch_col].astype(str) == sel_branch]
        else:
            sel_branch = "All Branches"

    with f_col2:
        search_kds = st.text_input(
            "Cari",
            placeholder="🔍 Cari #Order / menu...",
            label_visibility="collapsed",
            key="kds_search"
        ).strip().lower()

if date_col and df[date_col].notna().any():
    df = df.sort_values(date_col, ascending=False)

if search_kds:
    df = df[
        df["_CleanID"].str.lower().str.contains(search_kds, na=False)
        | df["_ItemsList"].apply(lambda lst: any(search_kds in it["name"].lower() for it in lst))
    ]

# Ambil batch tiket terbaru agar papan Kanban tetap responsif & terstruktur
board_df = df[df["_KDS_Status"] != "Cancelled"].head(60).copy()
active_df = board_df[board_df["_KDS_Status"].isin(["In Progress", "Ready"])].copy()
if active_df.empty:
    # Jika seluruh data historis berstatus Completed, tampilkan 20 tiket terakhir sebagai simulasi papan KDS
    active_df = board_df.head(20).copy()

stations_meta = [
    ("Main Grill", "🔥", "#D49A35", "#FDF7EC"),
    ("Wok & Rice", "🥘", "#237A57", "#EEF6F1"),
    ("Sides & Soup", "🥗", "#2E7D6B", "#ECF5F3"),
    ("Desserts", "🍮", "#8B6F47", "#F7F3ED"),
    ("Beverages", "🥤", "#3B7A8C", "#EEF5F7"),
]

# Filter Pill Station (Terinspirasi bar pill atas pada Restora Kitchen)
station_counts = {st_name: int((active_df["_Station"] == st_name).sum()) for st_name, *_ in stations_meta}
pill_options = [f"All Stations ({len(active_df)})"] + [
    f"{st_name} ({station_counts[st_name]})" for st_name, *_ in stations_meta
]

selected_pill = st.radio(
    "Filter Stasiun Dapur",
    pill_options,
    horizontal=True,
    label_visibility="collapsed",
    key="kds_station_pills"
)

chosen_station = selected_pill.split(" (")[0]


# ============================================================
# MAIN LAYOUT: KANBAN STATIONS (LEFT) + ORDER INSPECTOR (RIGHT)
# ============================================================

kanban_area, inspector_area = st.columns([2.55, 1])

# Tentukan tiket yang sedang diinspeksi
ticket_ids = active_df["_CleanID"].tolist()
if not ticket_ids:
    st.info("Tidak ada tiket pesanan aktif pada filter ini.")
    st.stop()

if "kds_selected_ticket" not in st.session_state or st.session_state["kds_selected_ticket"] not in ticket_ids:
    st.session_state["kds_selected_ticket"] = ticket_ids[0]

selected_ticket_id = st.session_state["kds_selected_ticket"]

# ------------------------------------------------------------
# KOLOM KIRI: MULTI-COLUMN STATION BOARD
# ------------------------------------------------------------
with kanban_area:
    visible_stations = (
        stations_meta if chosen_station == "All Stations"
        else [s for s in stations_meta if s[0] == chosen_station]
    )

    st_cols = st.columns(len(visible_stations))

    for col_obj, (st_name, st_emoji, accent_clr, lane_bg) in zip(st_cols, visible_stations):
        st_orders = active_df[active_df["_Station"] == st_name]
        done_in_station = int(
            (board_df[(board_df["_Station"] == st_name) & (board_df["_KDS_Status"] == "Completed")]).shape[0]
        )

        with col_obj:
            lane_html = [f"""
            <div class="station-lane" style="background:{lane_bg}; border: 1px solid rgba(24,61,50,0.08);">
                <div>
                    <div class="station-header">
                        <div class="station-title-wrap">
                            <div class="station-icon" style="background:{accent_clr};">{st_emoji}</div>
                            <div class="station-name">{html.escape(st_name)}</div>
                        </div>
                        <span class="station-count">{len(st_orders)}</span>
                    </div>
            """]

            if st_orders.empty:
                lane_html.append("""
                <div style="text-align:center; padding:32px 10px; color:#7A8780; font-size:0.76rem;">
                    Tidak ada antrean aktif
                </div>
                """)
            else:
                for _, row in st_orders.head(5).iterrows():
                    oid = row["_CleanID"]
                    disp_id = oid if oid.startswith("#") else f"#{oid}"
                    prep_min = int(round(float(row[prep_col])))
                    b_bg, b_txt = prep_badge_style(prep_min)

                    if table_col and pd.notna(row[table_col]):
                        loc_txt = f"🪑 Table {row[table_col]}"
                    elif channel_col and pd.notna(row[channel_col]):
                        loc_txt = f"📦 {row[channel_col]}"
                    else:
                        loc_txt = "🍽️ Dine-in"

                    is_sel_cls = "kds-ticket-selected" if oid == selected_ticket_id else ""

                    items_html = []
                    for it in row["_ItemsList"][:3]:
                        items_html.append(f"""
                        <div class="kds-item-row">
                            <div>
                                <div class="kds-item-name">{html.escape(it['name'])}</div>
                                <div class="kds-item-note">· {html.escape(st_name)}</div>
                            </div>
                            <span class="kds-item-qty">x{it['qty']}</span>
                        </div>
                        """)

                    lane_html.append(f"""
                    <div class="kds-ticket {is_sel_cls}">
                        <div class="kds-ticket-top">
                            <span class="kds-order-id">{html.escape(disp_id)}</span>
                            <span class="kds-time-badge" style="background:{b_bg}; color:{b_txt};">
                                {prep_min} min
                            </span>
                        </div>
                        <div class="kds-meta">{html.escape(loc_txt)}</div>
                        {''.join(items_html)}
                    </div>
                    """)

            lane_html.append(f"""
                </div>
                <div class="station-done-pill">
                    ✓ Completed · {done_in_station} orders
                </div>
            </div>
            """)

            st.html("".join(lane_html))

# ------------------------------------------------------------
# KOLOM KANAN: ORDER TICKET INSPECTOR (RESTORA RIGHT PANEL)
# ------------------------------------------------------------
with inspector_area:
    with st.container(border=True):
        # Selector tiket untuk inspeksi detail
        chosen_oid = st.selectbox(
            "Inspeksi Tiket Order",
            options=ticket_ids,
            index=ticket_ids.index(selected_ticket_id),
            format_func=lambda x: x if x.startswith("#") else f"#{x}",
            key="kds_ticket_selector"
        )
        st.session_state["kds_selected_ticket"] = chosen_oid

        sel_row = active_df[active_df["_CleanID"] == chosen_oid].iloc[0]
        disp_oid = chosen_oid if chosen_oid.startswith("#") else f"#{chosen_oid}"
        kds_stat = sel_row["_KDS_Status"]
        prep_val = int(round(float(sel_row[prep_col])))

        if table_col and pd.notna(sel_row[table_col]):
            sub_loc = f"🪑 Table {sel_row[table_col]}"
        else:
            sub_loc = "🪑 Dine-in / Counter"

        sub_ch = str(sel_row[channel_col]) if (channel_col and pd.notna(sel_row[channel_col])) else "Regular Order"
        time_str = sel_row[date_col].strftime("%H:%M") if (date_col and pd.notna(sel_row[date_col])) else "Active"

        # Header Kartu Tiket (RASA NUSA Deep Green + Gold Badge)
        st.html(f"""
        <div class="inspector-hero">
            <div>
                <div style="font-size:11px; color:#D6E8DC; letter-spacing:0.6px;">ACTIVE TICKET</div>
                <div style="font-size:1.25rem; font-weight:800; color:#FFFFFF; margin-top:2px;">
                    Order {html.escape(disp_oid)}
                </div>
            </div>
            <span style="
                background:#D49A35; color:#183D32;
                font-size:0.74rem; font-weight:800;
                padding:5px 11px; border-radius:999px;
            ">
                {html.escape(kds_stat)}
            </span>
        </div>

        <div style="display:flex; justify-content:space-between; font-size:0.76rem; color:#4A5951; font-weight:600; padding:0 2px;">
            <span>{html.escape(sub_loc)}</span>
            <span>• {html.escape(sub_ch)}</span>
            <span>• {prep_val} min</span>
        </div>
        """)

        # 4-Step Progress Tracker (Cooking -> Ready -> Serving -> Delivered)
        is_ready = kds_stat in ["Ready", "Completed"]
        c1_bg, c1_txt = "#D49A35", "#183D32"
        c2_bg, c2_txt = ("#237A57", "#FFFFFF") if is_ready else ("#EEF1EE", "#8A968F")

        st.html(f"""
        <div class="stepper-wrap">
            <div>
                <div class="step-circle" style="background:{c1_bg}; color:{c1_txt};">👨‍🍳</div>
                <div class="step-label" style="color:#183D32;">Cooking</div>
            </div>
            <div>
                <div class="step-circle" style="background:{c2_bg}; color:{c2_txt};">🛎️</div>
                <div class="step-label" style="color:{'#183D32' if is_ready else '#8A968F'};">Ready</div>
            </div>
            <div>
                <div class="step-circle" style="background:#EEF1EE; color:#8A968F;">🍽️</div>
                <div class="step-label" style="color:#8A968F;">Serving</div>
            </div>
            <div>
                <div class="step-circle" style="background:#EEF1EE; color:#8A968F;">✓</div>
                <div class="step-label" style="color:#8A968F;">Delivered</div>
            </div>
        </div>
        """)

        # Daftar Item Pesanan
        st.html('<div style="font-size:0.82rem; font-weight:800; color:#183D32; margin-bottom:8px;">Order Items</div>')

        total_qty_ticket = 0
        items_detail_html = []
        for it in sel_row["_ItemsList"]:
            total_qty_ticket += it["qty"]
            items_detail_html.append(f"""
            <div style="
                display:flex; align-items:center; justify-content:space-between;
                padding:8px 10px; border-radius:10px;
                background:#F8F9F6; border:1px solid #EAECE7; margin-bottom:6px;
            ">
                <div>
                    <div style="font-size:0.80rem; font-weight:700; color:#183D32;">{html.escape(it['name'])}</div>
                    <div style="font-size:0.70rem; color:#718078;">Station: {html.escape(sel_row['_Station'])}</div>
                </div>
                <span style="font-size:0.78rem; font-weight:800; color:#237A57;">x{it['qty']}</span>
            </div>
            """)

        st.html("".join(items_detail_html))

        note_text = (
            str(sel_row[notes_col])
            if (notes_col and pd.notna(sel_row[notes_col]) and str(sel_row[notes_col]).strip())
            else "Standar penyajian RASA NUSA · Tanpa catatan tambahan."
        )

        st.html(f"""
        <div style="display:flex; justify-content:space-between; font-size:0.80rem; font-weight:700; color:#183D32; padding:8px 2px; border-top:1px solid #EAECE7; margin-top:6px;">
            <span>Total Items</span>
            <span>{total_qty_ticket}</span>
        </div>

        <div style="margin-top:6px;">
            <div style="font-size:0.76rem; font-weight:700; color:#183D32; margin-bottom:4px;">Special Notes</div>
            <div style="background:#F7F8F5; border:1px solid #E5E9E2; border-radius:10px; padding:9px 11px; font-size:0.74rem; color:#5B6961;">
                📝 {html.escape(note_text)}
            </div>
        </div>

        <div style="
            margin-top:12px;
            background: linear-gradient(145deg, #FFFBF2 0%, #FDF3DF 100%);
            border: 1px solid #EED9AF;
            border-radius: 12px;
            padding: 12px 14px;
            display: flex; align-items: center; gap: 12px;
        ">
            <div style="
                width: 36px; height: 36px; border-radius: 50%;
                background: #D49A35; color: #FFFFFF;
                display: flex; align-items: center; justify-content: center;
                font-size: 16px; font-weight: 800; flex-shrink: 0;
            ">⏱</div>
            <div>
                <div style="font-size:0.71rem; font-weight:700; color:#9C6812;">Estimated Prep Time</div>
                <div style="font-size:1.15rem; font-weight:800; color:#183D32; line-height:1.15;">{prep_val} min</div>
                <div style="font-size:0.69rem; color:#7A8780;">Order masuk: {html.escape(time_str)}</div>
            </div>
        </div>
        """)

        st.html('<div style="height: 10px;"></div>')

        if st.button("✓ Mark as Ready", use_container_width=True, type="primary", key="btn_mark_ready"):
            st.session_state["kds_ready_ids"].add(chosen_oid)
            st.rerun()


# ============================================================
# BOTTOM KITCHEN PERFORMANCE BAR (TERINSPIRASI RESTORA FOOTER)
# ============================================================

avg_prep_all = float(board_df[prep_col].mean()) if not board_df.empty else 0.0
delayed_orders = int((board_df[prep_col] > 20).sum()) if not board_df.empty else 0
on_time_orders = len(board_df) - delayed_orders
on_time_pct = (on_time_orders / max(len(board_df), 1)) * 100

st.html(f"""
<div class="perf-strip">
    <div style="display:flex; align-items:center; gap:11px;">
        <div style="
            width: 38px; height: 38px; border-radius: 11px;
            background: #183D32; color: #F6D58E;
            display: flex; align-items: center; justify-content: center;
            font-size: 17px;
        ">🔥</div>
        <div>
            <div style="font-size:0.92rem; font-weight:800; color:#183D32; line-height:1.15;">Kitchen</div>
            <div style="font-size:0.92rem; font-weight:800; color:#183D32; line-height:1.15;">Performance</div>
        </div>
    </div>

    <div>
        <div style="font-size:0.73rem; color:#68756E; font-weight:600;">⏱ Avg. Prep Time</div>
        <div style="font-size:1.15rem; font-weight:800; color:#183D32; margin-top:2px;">{avg_prep_all:.0f} min</div>
    </div>

    <div>
        <div style="font-size:0.73rem; color:#68756E; font-weight:600;">✅ On Time Orders</div>
        <div style="font-size:1.15rem; font-weight:800; color:#237A57; margin-top:2px;">{on_time_pct:.0f}%</div>
    </div>

    <div>
        <div style="font-size:0.73rem; color:#68756E; font-weight:600;">⚠️ Delayed Orders (&gt;20m)</div>
        <div style="font-size:1.15rem; font-weight:800; color:#B93838; margin-top:2px;">{delayed_orders}</div>
    </div>

    <div style="text-align:right;">
        <span style="
            background:#E8F3EE; color:#237A57;
            font-size:0.76rem; font-weight:800;
            padding:5px 11px; border-radius:999px;
        ">
            ● {len(active_df)} Active Tickets
        </span>
    </div>
</div>
""")