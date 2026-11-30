# ============================================================
# RASA NUSA - TABLES & CAPACITY ANALYSIS
# ============================================================

import html
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.data_loader import load_dashboard_data


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Tables | RASA NUSA",
    page_icon="🪑",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CONSISTENT DESIGN SYSTEM & TABLES CSS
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
    max-width: 1560px;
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

/* ===== KPI STATUS CARDS (RESTORA STYLE) ===== */
.tbl-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 16px;
    padding: 16px 18px;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.tbl-kpi-top {
    display: flex;
    align-items: center;
    gap: 12px;
}

.tbl-kpi-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
}

.tbl-kpi-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: #68756E;
}

.tbl-kpi-val {
    font-size: 1.42rem;
    font-weight: 800;
    color: #183D32;
    line-height: 1.15;
    margin-top: 2px;
}

.tbl-kpi-val span {
    font-size: 0.88rem;
    font-weight: 600;
    color: #8C9891;
}

.tbl-bar-row {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 14px;
}

.tbl-track {
    flex: 1;
    height: 6px;
    background: #EDF1EC;
    border-radius: 999px;
    overflow: hidden;
}

.tbl-fill {
    height: 100%;
    border-radius: 999px;
}

.tbl-pct {
    font-size: 0.74rem;
    font-weight: 700;
    color: #68756E;
    min-width: 36px;
    text-align: right;
}

/* ===== FLOOR PLAN GRID CARDS ===== */
.floor-arena {
    background: #F7F6F1;
    border: 1px dashed #D6DDD4;
    border-radius: 14px;
    padding: 16px;
    margin-top: 8px;
}

.floor-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(118px, 1fr));
    gap: 12px;
}

.table-tile {
    background: #FFFFFF;
    border: 1.5px solid #E2E7DF;
    border-radius: 14px;
    padding: 12px 10px;
    text-align: center;
    box-shadow: 0 2px 6px rgba(24, 61, 50, 0.04);
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}

.table-tile:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 14px rgba(24, 61, 50, 0.08);
}

.tile-badge {
    width: 44px;
    height: 36px;
    border-radius: 10px;
    margin: 0 auto 7px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.92rem;
    color: #FFFFFF;
}

.tile-meta {
    font-size: 0.74rem;
    font-weight: 700;
    color: #183D32;
}

.tile-sub {
    font-size: 0.69rem;
    color: #68756E;
    margin-top: 2px;
}

.legend-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    margin-top: 12px;
    padding-top: 10px;
    border-top: 1px solid #EAECE7;
    font-size: 0.76rem;
    font-weight: 600;
    color: #4A5951;
}

.legend-dot {
    display: inline-block;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    margin-right: 6px;
}

/* ===== SECTION HEADINGS ===== */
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

/* ===== FILTERS ===== */
div[data-testid="stSelectbox"] label {
    color: #4A5951 !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.03em;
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


def classify_table_status(val):
    s = str(val).strip().lower()
    if s in ["occupied", "terisi", "in use", "busy", "seated"]:
        return "Occupied"
    if s in ["available", "tersedia", "free", "open", "empty"]:
        return "Available"
    if s in ["cleaning", "reserved", "booked", "dibersihkan", "reservasi"]:
        return "Reserved / Cleaning"
    return "Out of Service"


def status_visual_style(group_name):
    mapping = {
        "Occupied": ("#D49A35", "#FDF4E3", "#B77E1E"),
        "Available": ("#237A57", "#E8F3EE", "#1E6B4B"),
        "Reserved / Cleaning": ("#3B7A8C", "#EAF3F6", "#2B6272"),
        "Out of Service": ("#8A968F", "#F1F3F2", "#5F6B64"),
    }
    return mapping.get(group_name, ("#237A57", "#E8F3EE", "#1E6B4B"))


def style_plotly(fig, height=300):
    fig.update_layout(
        height=height,
        margin=dict(l=8, r=12, t=20, b=16),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Plus Jakarta Sans, Arial, sans-serif",
            size=11.5,
            color="#475569"
        ),
        hoverlabel=dict(
            bgcolor="#183D32",
            font_size=12,
            font_color="#FFFFFF"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        )
    )
    fig.update_xaxes(showgrid=False, linecolor="#E5E9E4", tickfont=dict(size=11, color="#64748B"))
    fig.update_yaxes(gridcolor="#F0F3EF", zeroline=False, tickfont=dict(size=11, color="#64748B"))
    return fig


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


try:
    dashboard_data = get_dashboard_data()
    tables = dashboard_data["tables"].copy()
    branches = dashboard_data.get("branches", pd.DataFrame()).copy()
except Exception as e:
    st.error("Gagal memuat dataset Tables.")
    st.exception(e)
    st.stop()


# ============================================================
# DETECT COLUMNS
# ============================================================

branch_column = find_col(tables, ["branch_name", "branch_id", "branch", "nama_cabang", "cabang"])
status_column = find_col(tables, ["table_status", "status", "availability", "occupancy_status"])
capacity_column = find_col(tables, ["capacity", "seats", "seat_capacity", "max_capacity"])
table_id_column = find_col(tables, ["table_number", "table_no", "table_name", "table_id", "id"])
area_column = find_col(tables, ["area", "zone", "floor", "section", "lokasi"])

if capacity_column:
    tables[capacity_column] = pd.to_numeric(tables[capacity_column], errors="coerce").fillna(0)

if status_column:
    tables["_StatusGroup"] = tables[status_column].apply(classify_table_status)
else:
    tables["_StatusGroup"] = "Available"


# ============================================================
# HEADER & TOP FILTER BAR
# ============================================================

st.html("""
<div style="margin-bottom: 12px;">
    <div style="font-size:11px; font-weight:700; letter-spacing:1.8px; color:#237A57; text-transform:uppercase;">
        ● RASA NUSA FLOOR &amp; SEATING
    </div>
    <h1 style="font-size:1.65rem; font-weight:800; color:#183D32; letter-spacing:-0.02em; margin:2px 0 3px 0;">
        Tables &amp; Capacity Management
    </h1>
    <div style="font-size:0.84rem; color:#68756E;">
        Analisis kapasitas kursi, tingkat okupansi meja, dan distribusi tata ruang cabang restoran RASA NUSA.
    </div>
</div>
""")

filtered_tables = tables.copy()

with st.container(border=True):
    f1, f2, f3 = st.columns([1.1, 1.1, 1])

    with f1:
        if branch_column:
            branch_values = sorted(filtered_tables[branch_column].dropna().astype(str).unique().tolist())
            selected_branch = st.selectbox("Branch", ["All Branches"] + branch_values, key="tbl_branch_filter")
            if selected_branch != "All Branches":
                filtered_tables = filtered_tables[filtered_tables[branch_column].astype(str) == selected_branch]
        else:
            selected_branch = "All Branches"
            st.selectbox("Branch", ["All Branches"], disabled=True)

    with f2:
        if status_column:
            status_values = sorted(filtered_tables[status_column].dropna().astype(str).unique().tolist())
            selected_status = st.selectbox("Table Status", ["All Statuses"] + status_values, key="tbl_status_filter")
            if selected_status != "All Statuses":
                filtered_tables = filtered_tables[filtered_tables[status_column].astype(str) == selected_status]
        else:
            selected_status = "All Statuses"
            st.selectbox("Table Status", ["All Statuses"], disabled=True)

    with f3:
        if area_column:
            area_values = sorted(filtered_tables[area_column].dropna().astype(str).unique().tolist())
            selected_area = st.selectbox("Area / Zone", ["All Areas"] + area_values, key="tbl_area_filter")
            if selected_area != "All Areas":
                filtered_tables = filtered_tables[filtered_tables[area_column].astype(str) == selected_area]
        else:
            selected_area = "All Areas"
            st.selectbox("Area / Zone", ["All Areas"], disabled=True)


# ============================================================
# 4 STATUS SUMMARY KPI CARDS (TERINSPIRASI RESTORA TABLES)
# ============================================================

total_tbl = len(filtered_tables)
denom = max(total_tbl, 1)

occ_cnt = int((filtered_tables["_StatusGroup"] == "Occupied").sum())
avail_cnt = int((filtered_tables["_StatusGroup"] == "Available").sum())
res_cnt = int((filtered_tables["_StatusGroup"] == "Reserved / Cleaning").sum())
total_seats = int(filtered_tables[capacity_column].sum()) if capacity_column else 0
avg_seats = float(filtered_tables[capacity_column].mean()) if (capacity_column and total_tbl > 0) else 0.0

occ_pct = (occ_cnt / denom) * 100
avail_pct = (avail_cnt / denom) * 100
res_pct = (res_cnt / denom) * 100

st.html('<div style="height: 12px;"></div>')
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.html(f"""
    <div class="tbl-kpi-card">
        <div class="tbl-kpi-top">
            <div class="tbl-kpi-icon" style="background:#FDF4E3; color:#D49A35;">🍽️</div>
            <div>
                <div class="tbl-kpi-label">Occupied Tables</div>
                <div class="tbl-kpi-val">{occ_cnt:,} <span>/ {total_tbl:,}</span></div>
            </div>
        </div>
        <div class="tbl-bar-row">
            <div class="tbl-track"><div class="tbl-fill" style="width:{occ_pct:.1f}%; background:#D49A35;"></div></div>
            <div class="tbl-pct">{occ_pct:.0f}%</div>
        </div>
    </div>
    """)

with k2:
    st.html(f"""
    <div class="tbl-kpi-card">
        <div class="tbl-kpi-top">
            <div class="tbl-kpi-icon" style="background:#E8F3EE; color:#237A57;">🪑</div>
            <div>
                <div class="tbl-kpi-label">Available Tables</div>
                <div class="tbl-kpi-val">{avail_cnt:,} <span>/ {total_tbl:,}</span></div>
            </div>
        </div>
        <div class="tbl-bar-row">
            <div class="tbl-track"><div class="tbl-fill" style="width:{avail_pct:.1f}%; background:#237A57;"></div></div>
            <div class="tbl-pct">{avail_pct:.0f}%</div>
        </div>
    </div>
    """)

with k3:
    st.html(f"""
    <div class="tbl-kpi-card">
        <div class="tbl-kpi-top">
            <div class="tbl-kpi-icon" style="background:#EAF3F6; color:#3B7A8C;">✨</div>
            <div>
                <div class="tbl-kpi-label">Reserved / Cleaning</div>
                <div class="tbl-kpi-val">{res_cnt:,} <span>/ {total_tbl:,}</span></div>
            </div>
        </div>
        <div class="tbl-bar-row">
            <div class="tbl-track"><div class="tbl-fill" style="width:{res_pct:.1f}%; background:#3B7A8C;"></div></div>
            <div class="tbl-pct">{res_pct:.0f}%</div>
        </div>
    </div>
    """)

with k4:
    st.html(f"""
    <div class="tbl-kpi-card">
        <div class="tbl-kpi-top">
            <div class="tbl-kpi-icon" style="background:#EBF4F0; color:#183D32;">👥</div>
            <div>
                <div class="tbl-kpi-label">Total Seating Capacity</div>
                <div class="tbl-kpi-val">{total_seats:,} <span>seats</span></div>
            </div>
        </div>
        <div class="tbl-bar-row">
            <div style="font-size:0.75rem; color:#68756E; font-weight:600;">
                Rata-rata <strong style="color:#183D32;">{avg_seats:.1f} kursi</strong> / meja
            </div>
        </div>
    </div>
    """)


# ============================================================
# VISUAL FLOOR GRID + RIGHT TABLE INSPECTOR (RESTORA STYLE)
# ============================================================

st.html('<div style="height: 14px;"></div>')

if not filtered_tables.empty:
    floor_col, inspector_col = st.columns([1.85, 1])

    with floor_col:
        with st.container(border=True):
            top_f1, top_f2 = st.columns([1.7, 1])
            with top_f1:
                st.html("""
                <div class="sec-title">Visual Table Floor Map</div>
                <div class="sec-sub">Pemetaan visual status dan kapasitas setiap meja pada cabang terpilih</div>
                """)
            with top_f2:
                max_tiles = st.slider(
                    "Jumlah meja tampil",
                    min_value=8,
                    max_value=48,
                    value=min(24, max(8, len(filtered_tables))),
                    step=4,
                    key="tbl_grid_limit"
                )

            tiles_html = ['<div class="floor-arena"><div class="floor-grid">']
            display_grid_df = filtered_tables.head(max_tiles).reset_index(drop=True)

            for idx, row in display_grid_df.iterrows():
                if table_id_column and pd.notna(row[table_id_column]):
                    t_label = str(row[table_id_column])
                else:
                    t_label = f"T-{idx + 1:02d}"

                grp = row["_StatusGroup"]
                main_clr, _, _ = status_visual_style(grp)

                seats_txt = f"{int(row[capacity_column])} seats" if capacity_column else "Standard"
                br_sub = str(row[branch_column])[:16] if (branch_column and pd.notna(row[branch_column])) else grp

                tiles_html.append(f"""
                <div class="table-tile">
                    <div class="tile-badge" style="background:{main_clr};">
                        {html.escape(t_label)}
                    </div>
                    <div class="tile-meta">{html.escape(seats_txt)}</div>
                    <div class="tile-sub">{html.escape(br_sub)}</div>
                </div>
                """)

            tiles_html.append("""
            </div>
            <div class="legend-strip">
                <div><span class="legend-dot" style="background:#D49A35;"></span>Occupied</div>
                <div><span class="legend-dot" style="background:#237A57;"></span>Available</div>
                <div><span class="legend-dot" style="background:#3B7A8C;"></span>Reserved / Cleaning</div>
                <div><span class="legend-dot" style="background:#8A968F;"></span>Out of Service</div>
            </div>
            </div>
            """)

            st.html("".join(tiles_html))

    with inspector_col:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Table Quick Inspector</div>
            <div class="sec-sub">Pilih meja untuk memeriksa spesifikasi detail</div>
            """)

            if table_id_column:
                table_options = filtered_tables[table_id_column].astype(str).tolist()
                selected_tbl_id = st.selectbox("Pilih Nomor / ID Meja", table_options, key="tbl_inspector_select")
                sel_row = filtered_tables[filtered_tables[table_id_column].astype(str) == selected_tbl_id].iloc[0]
            else:
                idx_options = [f"Table #{i+1}" for i in range(len(filtered_tables))]
                selected_tbl_id = st.selectbox("Pilih Meja", idx_options, key="tbl_inspector_select")
                sel_idx = idx_options.index(selected_tbl_id)
                sel_row = filtered_tables.iloc[sel_idx]

            sel_grp = sel_row["_StatusGroup"]
            m_clr, bg_clr, txt_clr = status_visual_style(sel_grp)
            raw_status = str(sel_row[status_column]) if status_column else sel_grp
            sel_seats = int(sel_row[capacity_column]) if capacity_column else 0
            sel_branch_txt = str(sel_row[branch_column]) if branch_column else "-"
            sel_area_txt = str(sel_row[area_column]) if area_column else "Main Dining Area"

            st.html(f"""
            <div style="
                background: #F9FAF8;
                border: 1px solid #E5E9E2;
                border-radius: 14px;
                padding: 15px;
                margin-top: 8px;
            ">
                <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:12px;">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <div style="width:38px; height:38px; border-radius:10px; background:{m_clr}; color:#FFF; display:flex; align-items:center; justify-content:center; font-weight:800;">
                            🪑
                        </div>
                        <div style="font-size:1.05rem; font-weight:800; color:#183D32;">
                            {html.escape(str(selected_tbl_id))}
                        </div>
                    </div>
                    <span style="background:{bg_clr}; color:{txt_clr}; padding:4px 11px; border-radius:999px; font-size:0.74rem; font-weight:700;">
                        {html.escape(raw_status)}
                    </span>
                </div>

                <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; font-size:0.80rem; border-top:1px solid #EAECE7; padding-top:12px;">
                    <div>
                        <div style="color:#718078; font-size:0.72rem;">Kapasitas Kursi</div>
                        <div style="font-weight:700; color:#183D32; margin-top:2px;">👥 {sel_seats} Guests</div>
                    </div>
                    <div>
                        <div style="color:#718078; font-size:0.72rem;">Zona / Area</div>
                        <div style="font-weight:700; color:#183D32; margin-top:2px;">📍 {html.escape(sel_area_txt)}</div>
                    </div>
                    <div style="grid-column: span 2;">
                        <div style="color:#718078; font-size:0.72rem;">Cabang Restoran</div>
                        <div style="font-weight:700; color:#183D32; margin-top:2px;">🏪 {html.escape(sel_branch_txt)}</div>
                    </div>
                </div>
            </div>
            """)

            # Ringkasan singkat di bawah inspector
            st.html(f"""
            <div style="
                margin-top: 12px;
                background: linear-gradient(145deg, #FFFFFF 0%, #EEF6F1 100%);
                border: 1px solid #D4E5DB;
                border-radius: 13px;
                padding: 13px 15px;
                font-size: 0.78rem;
                color: #183D32;
            ">
                <strong>💡 Capacity Insight:</strong> Terdapat <strong>{avail_cnt} meja tersedia</strong> dengan total kapasitas <strong>{total_seats:,} kursi</strong> pada cakupan filter aktif ({len(branches):,} cabang terdaftar).
            </div>
            """)


# ============================================================
# ANALYTICAL CHARTS (STATUS, BRANCH, CAPACITY)
# ============================================================

st.html('<div style="height: 14px;"></div>')

if not filtered_tables.empty:
    c1, c2, c3 = st.columns(3)

    # Chart 1: Status Distribution
    with c1:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Table Status Distribution</div>
            <div class="sec-sub">Proporsi ketersediaan meja saat ini</div>
            """)
            if status_column:
                status_data = filtered_tables[status_column].value_counts().reset_index()
                status_data.columns = ["Status", "Count"]
                fig_status = px.pie(
                    status_data,
                    names="Status",
                    values="Count",
                    hole=0.58,
                    color_discrete_sequence=["#237A57", "#D49A35", "#183D32", "#589E7E", "#8A968F"]
                )
                fig_status.update_traces(
                    textposition="inside",
                    textinfo="percent",
                    textfont=dict(color="#FFFFFF", size=11),
                    marker=dict(line=dict(color="#FFFFFF", width=2))
                )
                fig_status = style_plotly(fig_status, height=285)
                st.plotly_chart(fig_status, use_container_width=True)
            else:
                st.info("Kolom status meja tidak tersedia.")

    # Chart 2: Tables by Branch
    with c2:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Tables by Branch</div>
            <div class="sec-sub">Jumlah unit meja per cabang restoran</div>
            """)
            if branch_column:
                branch_data = filtered_tables[branch_column].value_counts().reset_index()
                branch_data.columns = ["Branch", "Tables"]
                fig_branch = px.bar(
                    branch_data,
                    x="Branch",
                    y="Tables",
                    text="Tables",
                    color_discrete_sequence=["#237A57"]
                )
                fig_branch.update_traces(marker_cornerradius=6, textposition="outside", cliponaxis=False)
                fig_branch.update_layout(xaxis_title="", yaxis_title="")
                fig_branch = style_plotly(fig_branch, height=285)
                st.plotly_chart(fig_branch, use_container_width=True)
            else:
                st.info("Kolom cabang tidak tersedia.")

    # Chart 3: Capacity Distribution
    with c3:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Seating Capacity Mix</div>
            <div class="sec-sub">Distribusi ukuran meja berdasarkan jumlah kursi</div>
            """)
            if capacity_column:
                cap_counts = (
                    filtered_tables[capacity_column]
                    .astype(int)
                    .value_counts()
                    .sort_index()
                    .reset_index()
                )
                cap_counts.columns = ["Seats", "Tables"]
                cap_counts["SeatLabel"] = cap_counts["Seats"].astype(str) + " Seats"

                fig_capacity = px.bar(
                    cap_counts,
                    x="SeatLabel",
                    y="Tables",
                    text="Tables",
                    color_discrete_sequence=["#D49A35"]
                )
                fig_capacity.update_traces(marker_cornerradius=6, textposition="outside", cliponaxis=False)
                fig_capacity.update_layout(xaxis_title="", yaxis_title="")
                fig_capacity = style_plotly(fig_capacity, height=285)
                st.plotly_chart(fig_capacity, use_container_width=True)
            else:
                st.info("Kolom kapasitas tidak tersedia.")


# ============================================================
# TABLE DETAILS DATAFRAME & DATASET INFO
# ============================================================

st.html('<div style="height: 14px;"></div>')

with st.container(border=True):
    st.html("""
    <div class="sec-title">Table Details Directory</div>
    <div class="sec-sub">Daftar lengkap seluruh unit meja sesuai filter yang diterapkan</div>
    """)
    cols_clean = [c for c in filtered_tables.columns if not c.startswith("_")]
    st.dataframe(
        filtered_tables[cols_clean],
        use_container_width=True,
        hide_index=True
    )

st.html('<div style="height: 10px;"></div>')

with st.expander("Dataset Information"):
    st.write("Dataset dimensions:", tables.shape)
    st.write("Dataset columns:", tables.columns.tolist())
    st.write("Missing values:")
    st.dataframe(
        tables.isnull().sum().reset_index().rename(columns={"index": "Column", 0: "Missing"}),
        use_container_width=True,
        hide_index=True
    )