# ============================================================
# RASA NUSA - FOOD COST & PROFIT ANALYTICS (7_Food_Cost_Profit.py)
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
    page_title="Food Cost & Profit | RASA NUSA",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DESIGN SYSTEM & FOOD COST CSS (RASA NUSA IDENTITY)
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
    padding-left: 1.7rem !important;
    padding-right: 1.7rem !important;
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

/* ===== 4 TOP KPI CARDS ===== */
.fc-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 15px;
    padding: 15px 16px;
    box-shadow: 0 2px 8px rgba(24, 61, 50, 0.03);
    display: flex;
    align-items: center;
    gap: 13px;
    height: 100%;
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}

.fc-kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(24, 61, 50, 0.06);
}

.fc-kpi-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
}

.fc-kpi-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: #68756E;
}

.fc-kpi-val {
    font-size: 1.32rem;
    font-weight: 800;
    color: #183D32;
    line-height: 1.2;
    margin-top: 2px;
}

.fc-kpi-delta {
    font-size: 0.70rem;
    font-weight: 700;
    margin-top: 4px;
}

/* ===== MENU ITEM PERFORMANCE TABLE ===== */
.menu-perf-header {
    display: grid;
    grid-template-columns: 1.75fr 1fr 0.9fr 0.9fr 0.85fr 0.75fr;
    gap: 8px;
    padding: 8px 12px 10px 12px;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #68756E;
    border-bottom: 1px solid #EAECE7;
    margin-bottom: 6px;
}

.menu-perf-row {
    display: grid;
    grid-template-columns: 1.75fr 1fr 0.9fr 0.9fr 0.85fr 0.75fr;
    gap: 8px;
    align-items: center;
    padding: 10px 12px;
    border-radius: 11px;
    border-bottom: 1px solid #F2F4F0;
    font-size: 0.80rem;
    transition: background 0.14s ease;
}

.menu-perf-row:hover {
    background: #F9FAF7;
}

.menu-item-cell {
    display: flex;
    align-items: center;
    gap: 10px;
}

.menu-item-icon {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: #F4F2EB;
    border: 1px solid #E5E7DF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
}

.margin-pill {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 800;
    text-align: center;
}

.m-high { background: #E6F4ED; color: #1E6B4B; }
.m-mid  { background: #FDF3E1; color: #B47816; }
.m-low  { background: #FDECEC; color: #B93838; }

/* ===== RIGHT PANEL WIDGETS ===== */
.smart-insight-item {
    padding: 11px 0;
    border-bottom: 1px dashed #E6DEC8;
}

.smart-insight-item:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.prog-row {
    margin-bottom: 11px;
}

.prog-row:last-child {
    margin-bottom: 0;
}

.sec-title {
    font-size: 1.00rem;
    font-weight: 750;
    color: #183D32;
    margin: 0;
}

.sec-sub {
    font-size: 0.75rem;
    color: #68756E;
    margin-top: 2px;
    margin-bottom: 8px;
}

@media (max-width: 960px) {
    .menu-perf-header { display: none; }
    .menu-perf-row { grid-template-columns: 1fr 1fr; }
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


def format_compact_rupiah(value):
    try:
        v = float(value)
        if abs(v) >= 1_000_000_000:
            return f"Rp {v / 1_000_000_000:.2f} M"
        if abs(v) >= 1_000_000:
            return f"Rp {v / 1_000_000:.1f} Jt"
        return f"Rp {v:,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"


def is_completed(val):
    return str(val).strip().lower() in ["completed", "complete", "selesai", "success"]


def style_plotly(fig, height=275):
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
    fig.update_xaxes(showgrid=False, linecolor="#E5E9E4", tickfont=dict(size=10.5, color="#64748B"))
    fig.update_yaxes(gridcolor="#F0F3EF", zeroline=False, tickfont=dict(size=10.5, color="#64748B"))
    return fig


def infer_category(name_str):
    s = str(name_str).lower()
    if any(k in s for k in ["ikan", "salmon", "udang", "cumi", "kakap", "seafood"]):
        return "Seafood"
    if any(k in s for k in ["sapi", "rendang", "ayam", "bebek", "daging", "iga", "steak"]):
        return "Main Course"
    if any(k in s for k in ["nasi", "mie", "kwetiau", "pasta", "soto", "sop"]):
        return "Rice & Noodles"
    if any(k in s for k in ["es ", "jus", "kopi", "teh", "drink", "latte"]):
        return "Beverages"
    return "Signature Menu"


# ============================================================
# LOAD & PREPARE DATA
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


try:
    dashboard_data = get_dashboard_data()
    orders = dashboard_data["orders"].copy()
    menu_perf = dashboard_data.get("menu_performance", pd.DataFrame()).copy()
    menu_master = dashboard_data.get("menu", pd.DataFrame()).copy()
except Exception as e:
    st.error("Gagal memuat dataset Food Cost & Profit.")
    st.exception(e)
    st.stop()

if orders.empty:
    st.warning("Data Orders tidak ditemukan.")
    st.stop()

date_col = find_col(orders, ["order_datetime", "order_date", "date", "tanggal"])
branch_col = find_col(orders, ["branch_name", "branch", "nama_cabang", "cabang"])
status_col = find_col(orders, ["status", "order_status"])
revenue_col = find_col(orders, ["revenue", "total_amount", "order_total", "grand_total", "total_price", "total", "amount"])
cost_col = find_col(orders, ["total_cost", "food_cost", "cost", "cogs"])
profit_col = find_col(orders, ["profit", "gross_profit"])

if date_col:
    orders[date_col] = pd.to_datetime(orders[date_col], errors="coerce")

for col in [revenue_col, cost_col, profit_col]:
    if col and col in orders.columns:
        orders[col] = pd.to_numeric(orders[col], errors="coerce").fillna(0)


# ============================================================
# HEADER & TOP CONTROLS
# ============================================================

h_left, h_right = st.columns([1.45, 1.25])

with h_left:
    st.html("""
    <div>
        <div style="font-size:11px; font-weight:700; letter-spacing:1.8px; color:#237A57; text-transform:uppercase;">
            ● RASA NUSA UNIT ECONOMICS
        </div>
        <h1 style="font-size:1.68rem; font-weight:800; color:#183D32; margin:2px 0 3px 0; line-height:1.15;">
            Food Cost &amp; Profit Analysis
        </h1>
        <div style="font-size:0.84rem; color:#68756E;">
            Lacak biaya bahan baku (COGS), analisis margin laba, dan optimalkan harga setiap item menu.
        </div>
    </div>
    """)

filtered_orders = orders.copy()
prev_orders = pd.DataFrame()

with h_right:
    c1, c2, c3 = st.columns([1.25, 1.05, 0.95])

    with c1:
        if date_col and orders[date_col].notna().any():
            min_d = orders[date_col].min().date()
            max_d = orders[date_col].max().date()
            sel_dates = st.date_input(
                "Periode Analisis",
                value=(min_d, max_d),
                min_value=min_d,
                max_value=max_d,
                key="fc_date_filter"
            )
            if isinstance(sel_dates, tuple) and len(sel_dates) == 2:
                s_d, e_d = sel_dates
                filtered_orders = filtered_orders[filtered_orders[date_col].dt.date.between(s_d, e_d)]
                span = max((e_d - s_d).days + 1, 1)
                prev_e = s_d - pd.Timedelta(days=1)
                prev_s = prev_e - pd.Timedelta(days=span - 1)
                prev_orders = orders[orders[date_col].dt.date.between(prev_s, prev_e)]
            elif hasattr(sel_dates, "year"):
                filtered_orders = filtered_orders[filtered_orders[date_col].dt.date == sel_dates]
                prev_orders = orders[orders[date_col].dt.date == (sel_dates - pd.Timedelta(days=1))]

    with c2:
        if branch_col:
            b_opts = ["All Branches"] + sorted(orders[branch_col].dropna().astype(str).unique().tolist())
            sel_branch = st.selectbox("Cabang", b_opts, key="fc_branch_filter")
            if sel_branch != "All Branches":
                filtered_orders = filtered_orders[filtered_orders[branch_col].astype(str) == sel_branch]
                if not prev_orders.empty:
                    prev_orders = prev_orders[prev_orders[branch_col].astype(str) == sel_branch]
        else:
            sel_branch = "All Branches"
            st.selectbox("Cabang", ["All Branches"], disabled=True)

    with c3:
        st.html('<div style="height: 26px;"></div>')
        export_csv = filtered_orders.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Export Report",
            data=export_csv,
            file_name="rasa_nusa_food_cost_profit.csv",
            mime="text/csv",
            use_container_width=True
        )


# ============================================================
# CALCULATE FINANCIAL & COST METRICS
# ============================================================

def extract_financials(df_in):
    if df_in is None or df_in.empty:
        return {"sales": 0.0, "cost": 0.0, "profit": 0.0, "margin": 0.0, "fc_ratio": 0.0}

    comp = df_in[df_in[status_col].apply(is_completed)] if status_col else df_in
    if comp.empty:
        comp = df_in

    sales = float(comp[revenue_col].sum()) if revenue_col else 0.0
    if cost_col:
        cost = float(comp[cost_col].sum())
    elif profit_col:
        cost = max(sales - float(comp[profit_col].sum()), 0.0)
    else:
        cost = sales * 0.34  # Benchmark HPP standar restoran 34%

    profit = float(comp[profit_col].sum()) if profit_col else (sales - cost)
    margin = ((profit / sales) * 100) if sales > 0 else 0.0
    fc_ratio = ((cost / sales) * 100) if sales > 0 else 0.0

    return {"sales": sales, "cost": cost, "profit": profit, "margin": margin, "fc_ratio": fc_ratio}


curr_fin = extract_financials(filtered_orders)
prev_fin = extract_financials(prev_orders)

if prev_orders.empty and date_col and not filtered_orders.empty and filtered_orders[date_col].nunique() > 1:
    u_dates = sorted(filtered_orders[date_col].dt.date.unique())
    mid = len(u_dates) // 2
    f_first = extract_financials(filtered_orders[filtered_orders[date_col].dt.date.isin(u_dates[:mid])])
    f_second = extract_financials(filtered_orders[filtered_orders[date_col].dt.date.isin(u_dates[mid:])])
    sales_d = ((f_second["sales"] - f_first["sales"]) / f_first["sales"] * 100) if f_first["sales"] > 0 else 0.0
    cost_d = ((f_second["cost"] - f_first["cost"]) / f_first["cost"] * 100) if f_first["cost"] > 0 else 0.0
    margin_d = f_second["margin"] - f_first["margin"]
    fc_ratio_d = f_second["fc_ratio"] - f_first["fc_ratio"]
    period_tag = "vs. prior half"
else:
    sales_d = ((curr_fin["sales"] - prev_fin["sales"]) / prev_fin["sales"] * 100) if prev_fin["sales"] > 0 else 0.0
    cost_d = ((curr_fin["cost"] - prev_fin["cost"]) / prev_fin["cost"] * 100) if prev_fin["cost"] > 0 else 0.0
    margin_d = curr_fin["margin"] - prev_fin["margin"]
    fc_ratio_d = curr_fin["fc_ratio"] - prev_fin["fc_ratio"]
    period_tag = "vs. prev period"


def trend_tag(val, lower_is_better=False, is_pp=False):
    unit = "pp" if is_pp else "%"
    up = val >= 0
    good = (not up) if lower_is_better else up
    clr = "#237A57" if good else "#B93838"
    sym = "↑" if up else "↓"
    return f'<span style="color:{clr};">{sym} {abs(val):.1f}{unit}</span> <span style="color:#8A968F; font-weight:500;">{period_tag}</span>'


# ============================================================
# PREPARE MENU ITEM PERFORMANCE DATAFRAME
# ============================================================

menu_df = pd.DataFrame()
if not menu_perf.empty:
    menu_df = menu_perf.copy()
elif not menu_master.empty:
    menu_df = menu_master.copy()

if not menu_df.empty:
    m_name_c = find_col(menu_df, ["menu_name", "menu", "product_name", "item_name", "nama_menu"])
    m_cat_c = find_col(menu_df, ["category", "menu_category", "kategori"])
    m_rev_c = find_col(menu_df, ["revenue", "total_revenue", "sales", "total_sales"])
    m_qty_c = find_col(menu_df, ["quantity", "qty", "total_quantity", "sold", "units_sold"])
    m_price_c = find_col(menu_df, ["selling_price", "price", "unit_price", "harga_jual"])
    m_cost_c = find_col(menu_df, ["food_cost", "unit_cost", "cost", "hpp"])
    m_tot_cost_c = find_col(menu_df, ["total_cost", "cogs"])

    if not m_name_c:
        menu_df["_MenuName"] = [f"Menu RASA NUSA #{i+1}" for i in range(len(menu_df))]
        m_name_c = "_MenuName"

    if not m_cat_c:
        menu_df["_Category"] = menu_df[m_name_c].apply(infer_category)
        m_cat_c = "_Category"

    if m_rev_c:
        menu_df[m_rev_c] = pd.to_numeric(menu_df[m_rev_c], errors="coerce").fillna(0)
    if m_qty_c:
        menu_df[m_qty_c] = pd.to_numeric(menu_df[m_qty_c], errors="coerce").fillna(1).replace(0, 1)

    if m_price_c:
        menu_df["_SellPrice"] = pd.to_numeric(menu_df[m_price_c], errors="coerce").fillna(0)
    elif m_rev_c and m_qty_c:
        menu_df["_SellPrice"] = menu_df[m_rev_c] / menu_df[m_qty_c]
    elif m_rev_c:
        menu_df["_SellPrice"] = menu_df[m_rev_c]
    else:
        menu_df["_SellPrice"] = 45000.0

    if m_cost_c:
        menu_df["_UnitCost"] = pd.to_numeric(menu_df[m_cost_c], errors="coerce").fillna(0)
    elif m_tot_cost_c and m_qty_c:
        menu_df["_UnitCost"] = pd.to_numeric(menu_df[m_tot_cost_c], errors="coerce").fillna(0) / menu_df[m_qty_c]
    else:
        # Simulasi realistis rasio HPP per item (26% - 46%) berdasarkan hash nama menu
        menu_df["_UnitCost"] = [
            round(float(p) * (0.26 + ((abs(hash(str(n))) % 21) / 100.0)), -2)
            for n, p in zip(menu_df[m_name_c], menu_df["_SellPrice"])
        ]

    menu_df["_TotalItemCost"] = (
        pd.to_numeric(menu_df[m_tot_cost_c], errors="coerce").fillna(0)
        if m_tot_cost_c
        else (menu_df["_UnitCost"] * (menu_df[m_qty_c] if m_qty_c else 10))
    )

    menu_df["_MarginPct"] = menu_df.apply(
        lambda r: (((r["_SellPrice"] - r["_UnitCost"]) / r["_SellPrice"]) * 100) if r["_SellPrice"] > 0 else 0.0,
        axis=1
    )


# ============================================================
# MAIN ASYMMETRIC LAYOUT: LEFT ANALYTICS (72%) + RIGHT INSIGHTS (28%)
# ============================================================

st.html('<div style="height: 10px;"></div>')
main_left, main_right = st.columns([2.45, 1])

# ============================================================
# KOLOM KIRI: 4 KPI + SALES VS COST + COST BREAKDOWN + MENU TABLE
# ============================================================
with main_left:
    # 1. Top 4 KPI Cards
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.html(f"""
        <div class="fc-kpi-card">
            <div class="fc-kpi-icon" style="background:#FDF4E3; color:#D49A35;">💰</div>
            <div>
                <div class="fc-kpi-label">Total Food Sales</div>
                <div class="fc-kpi-val">{format_compact_rupiah(curr_fin['sales'])}</div>
                <div class="fc-kpi-delta">{trend_tag(sales_d)}</div>
            </div>
        </div>
        """)

    with k2:
        st.html(f"""
        <div class="fc-kpi-card">
            <div class="fc-kpi-icon" style="background:#E8F3EE; color:#237A57;">🧾</div>
            <div>
                <div class="fc-kpi-label">Total Food Cost</div>
                <div class="fc-kpi-val">{format_compact_rupiah(curr_fin['cost'])}</div>
                <div class="fc-kpi-delta">{trend_tag(cost_d, lower_is_better=True)}</div>
            </div>
        </div>
        """)

    with k3:
        st.html(f"""
        <div class="fc-kpi-card">
            <div class="fc-kpi-icon" style="background:#EBF4F0; color:#183D32;">📈</div>
            <div>
                <div class="fc-kpi-label">Overall Profit Margin</div>
                <div class="fc-kpi-val">{curr_fin['margin']:.1f}%</div>
                <div class="fc-kpi-delta">{trend_tag(margin_d, is_pp=True)}</div>
            </div>
        </div>
        """)

    with k4:
        st.html(f"""
        <div class="fc-kpi-card">
            <div class="fc-kpi-icon" style="background:#FDECEC; color:#B93838;">⚖️</div>
            <div>
                <div class="fc-kpi-label">Food Cost Ratio</div>
                <div class="fc-kpi-val">{curr_fin['fc_ratio']:.1f}%</div>
                <div class="fc-kpi-delta">{trend_tag(fc_ratio_d, lower_is_better=True, is_pp=True)}</div>
            </div>
        </div>
        """)

    # ------------------------------------------------------------
    # ROW 2: SALES VS. FOOD COST + COST & PROFIT BREAKDOWN
    # ------------------------------------------------------------
    st.html('<div style="height: 12px;"></div>')
    c_line, c_donut = st.columns([1.5, 1])

    with c_line:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Sales vs. Food Cost</div>
            <div class="sec-sub">Perbandingan tren harian pendapatan kotor dan beban bahan baku</div>
            """)

            comp_ord = filtered_orders[filtered_orders[status_col].apply(is_completed)] if status_col else filtered_orders
            if comp_ord.empty:
                comp_ord = filtered_orders

            if date_col and revenue_col and not comp_ord.empty and comp_ord[date_col].notna().any():
                daily_fc = comp_ord.copy()
                daily_fc["Day"] = daily_fc[date_col].dt.date
                daily_fc["_RowCost"] = (
                    daily_fc[cost_col]
                    if cost_col
                    else (daily_fc[revenue_col] * (curr_fin["fc_ratio"] / 100.0))
                )

                agg_fc = (
                    daily_fc.groupby("Day")
                    .agg(Sales=(revenue_col, "sum"), Cost=("_RowCost", "sum"))
                    .reset_index()
                    .sort_values("Day")
                )

                fig_dual = go.Figure()
                fig_dual.add_trace(
                    go.Scatter(
                        x=agg_fc["Day"],
                        y=agg_fc["Sales"],
                        name="Food Sales",
                        mode="lines+markers",
                        line=dict(color="#D49A35", width=3, shape="spline"),
                        marker=dict(size=6, color="#D49A35"),
                        fill="tozeroy",
                        fillcolor="rgba(212, 154, 53, 0.11)",
                        hovertemplate="<b>%{x}</b><br>Food Sales: Rp %{y:,.0f}<extra></extra>"
                    )
                )
                fig_dual.add_trace(
                    go.Scatter(
                        x=agg_fc["Day"],
                        y=agg_fc["Cost"],
                        name="Food Cost",
                        mode="lines+markers",
                        line=dict(color="#183D32", width=2.5, shape="spline"),
                        marker=dict(size=5, color="#183D32"),
                        hovertemplate="<b>%{x}</b><br>Food Cost: Rp %{y:,.0f}<extra></extra>"
                    )
                )

                fig_dual.update_yaxes(tickprefix="Rp ", tickformat=",")
                fig_dual = style_plotly(fig_dual, height=275)
                st.plotly_chart(fig_dual, use_container_width=True)
            else:
                st.info("Data tanggal atau penjualan tidak tersedia.")

    with c_donut:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Revenue &amp; Cost Structure</div>
            <div class="sec-sub">Proporsi HPP, operasional estimasi, dan laba bersih</div>
            """)

            ingredients_cost = curr_fin["cost"]
            ops_est = curr_fin["sales"] * 0.14
            net_profit_est = max(curr_fin["sales"] - ingredients_cost - ops_est, 0.0)

            labels_cb = ["Ingredients (COGS)", "Kitchen & Packaging", "Net Operating Profit"]
            vals_cb = [ingredients_cost, ops_est, net_profit_est]
            colors_cb = ["#D49A35", "#3B7A8C", "#237A57"]
            tot_cb = max(sum(vals_cb), 1.0)

            fig_cb = go.Figure(
                go.Pie(
                    labels=labels_cb,
                    values=vals_cb,
                    hole=0.67,
                    marker=dict(colors=colors_cb, line=dict(color="#FFFFFF", width=2.5)),
                    textinfo="none",
                    hovertemplate="<b>%{label}</b><br>Rp %{value:,.0f} (%{percent})<extra></extra>"
                )
            )
            fig_cb.add_annotation(
                text=f"<b>{format_compact_rupiah(ingredients_cost)}</b><br><span style='font-size:10.5px;color:#68756E;'>Total Food Cost</span>",
                x=0.5, y=0.5,
                showarrow=False,
                font=dict(size=13.5, color="#183D32")
            )
            fig_cb.update_layout(
                height=185,
                margin=dict(l=4, r=4, t=4, b=4),
                paper_bgcolor="rgba(0,0,0,0)",
                showlegend=False
            )
            st.plotly_chart(fig_cb, use_container_width=True)

            cb_leg = []
            for lbl, val, clr in zip(labels_cb, vals_cb, colors_cb):
                pct = (val / tot_cb) * 100
                cb_leg.append(f"""
                <div style="display:flex; justify-content:space-between; align-items:center; font-size:0.75rem; padding:3px 2px;">
                    <div style="display:flex; align-items:center; gap:7px;">
                        <span style="width:8px; height:8px; border-radius:50%; background:{clr}; display:inline-block;"></span>
                        <span style="font-weight:600; color:#183D32;">{lbl}</span>
                    </div>
                    <span style="font-weight:700; color:#4A5951;">{pct:.0f}% <span style="font-weight:500; color:#7A8780;">({format_compact_rupiah(val)})</span></span>
                </div>
                """)
            st.html("".join(cb_leg))

    # ------------------------------------------------------------
    # ROW 3: MENU ITEM PERFORMANCE TABLE
    # ------------------------------------------------------------
    st.html('<div style="height: 12px;"></div>')
    with st.container(border=True):
        m_top1, m_top2, m_top3 = st.columns([1.2, 1.3, 1])

        with m_top1:
            st.html("""
            <div class="sec-title">Menu Item Performance</div>
            <div class="sec-sub">Analisis HPP, harga jual, dan margin laba per item</div>
            """)

        with m_top2:
            margin_filter = st.radio(
                "Filter Margin",
                ["All Items", "Top Profit", "Low Margin"],
                horizontal=True,
                label_visibility="collapsed",
                key="fc_menu_pill"
            )

        with m_top3:
            menu_search = st.text_input(
                "Cari menu",
                placeholder="🔍 Cari item menu...",
                label_visibility="collapsed",
                key="fc_menu_search"
            ).strip().lower()

        if not menu_df.empty:
            disp_menu = menu_df.copy()

            if menu_search:
                disp_menu = disp_menu[
                    disp_menu[m_name_c].astype(str).str.lower().str.contains(menu_search, na=False)
                    | disp_menu[m_cat_c].astype(str).str.lower().str.contains(menu_search, na=False)
                ]

            if margin_filter == "Top Profit":
                disp_menu = disp_menu.sort_values("_MarginPct", ascending=False)
            elif margin_filter == "Low Margin":
                disp_menu = disp_menu.sort_values("_MarginPct", ascending=True)

            st.html("""
            <div class="menu-perf-header">
                <div>Item</div>
                <div>Category</div>
                <div>Food Cost</div>
                <div>Selling Price</div>
                <div>Profit Margin</div>
                <div>Status</div>
            </div>
            """)

            rows_html = []
            for _, mrow in disp_menu.head(8).iterrows():
                item_name = str(mrow[m_name_c])
                item_cat = str(mrow[m_cat_c])
                f_cost = float(mrow["_UnitCost"])
                s_price = float(mrow["_SellPrice"])
                m_pct = float(mrow["_MarginPct"])

                if m_pct >= 65:
                    pill_c, st_txt, st_clr = "m-high", "Optimal ↗", "#237A57"
                elif m_pct >= 52:
                    pill_c, st_txt, st_clr = "m-mid", "Healthy →", "#B47816"
                else:
                    pill_c, st_txt, st_clr = "m-low", "Low Margin ↘", "#B93838"

                rows_html.append(f"""
                <div class="menu-perf-row">
                    <div class="menu-item-cell">
                        <div class="menu-item-icon">🍲</div>
                        <div style="font-weight:700; color:#183D32;">{html.escape(item_name)}</div>
                    </div>
                    <div style="color:#68756E; font-weight:600; font-size:0.76rem;">{html.escape(item_cat)}</div>
                    <div style="font-weight:600; color:#4A5951;">{format_rupiah(f_cost)}</div>
                    <div style="font-weight:700; color:#183D32;">{format_rupiah(s_price)}</div>
                    <div><span class="margin-pill {pill_c}">{m_pct:.0f}%</span></div>
                    <div style="font-size:0.74rem; font-weight:700; color:{st_clr};">{st_txt}</div>
                </div>
                """)
            st.html("".join(rows_html))
        else:
            st.info("Data kinerja menu belum tersedia.")


# ============================================================
# KOLOM KANAN: SMART INSIGHTS + COST DRIVERS + CATEGORY MARGINS
# ============================================================
with main_right:
    # 1. Smart Insights Card (Soft Warm Tint seperti Restora Food Cost & Profit)
    low_menu_name = "Menu Pilihan"
    low_menu_margin = 48.0
    high_cost_name = "Menu Utama"

    if not menu_df.empty:
        lowest_row = menu_df.sort_values("_MarginPct", ascending=True).iloc[0]
        low_menu_name = str(lowest_row[m_name_c])
        low_menu_margin = float(lowest_row["_MarginPct"])

        highest_cost_row = menu_df.sort_values("_TotalItemCost", ascending=False).iloc[0]
        high_cost_name = str(highest_cost_row[m_name_c])

    st.html(f"""
    <div style="
        background: linear-gradient(155deg, #FFFDF8 0%, #FDF4E3 100%);
        border: 1px solid #EFE0C2;
        border-radius: 16px;
        padding: 18px 18px;
        box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    ">
        <div style="display:flex; align-items:center; gap:9px; margin-bottom:8px;">
            <span style="
                width:28px; height:28px; border-radius:8px;
                background:#D49A35; color:#FFFFFF;
                display:flex; align-items:center; justify-content:center;
                font-size:14px;
            ">💡</span>
            <span style="font-size:0.98rem; font-weight:800; color:#183D32;">Smart Insights</span>
        </div>

        <div class="smart-insight-item">
            <div style="font-size:0.81rem; font-weight:700; color:#183D32;">↗ Primary Cost Driver</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                <strong>{html.escape(high_cost_name)}</strong> menyumbang porsi beban HPP terbesar. Evaluasi negosiasi pemasok bahan baku utama.
            </div>
        </div>

        <div class="smart-insight-item">
            <div style="font-size:0.81rem; font-weight:700; color:#B93838;">⚠ Low Margin Alert</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                <strong>{html.escape(low_menu_name)}</strong> memiliki margin terendah (<strong>{low_menu_margin:.0f}%</strong>). Pertimbangkan penyesuaian porsi atau harga jual.
            </div>
        </div>

        <div class="smart-insight-item">
            <div style="font-size:0.81rem; font-weight:700; color:#237A57;">🌿 COGS Efficiency</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                Rasio Food Cost keseluruhan berada di level <strong>{curr_fin['fc_ratio']:.1f}%</strong> dengan margin kotor <strong>{curr_fin['margin']:.1f}%</strong>.
            </div>
        </div>
    </div>
    """)

    st.html('<div style="height: 12px;"></div>')

    # 2. Top Cost Drivers Card
    with st.container(border=True):
        st.html("""
        <div class="sec-title">Top Cost Drivers</div>
        <div class="sec-sub">5 item dengan total beban HPP tertinggi</div>
        """)

        if not menu_df.empty:
            top_cost_df = menu_df.sort_values("_TotalItemCost", ascending=False).head(5)
            tot_all_cost = max(menu_df["_TotalItemCost"].sum(), 1.0)

            cost_bars = []
            for _, crow in top_cost_df.iterrows():
                c_name = str(crow[m_name_c])
                c_val = float(crow["_TotalItemCost"])
                c_share = (c_val / tot_all_cost) * 100
                bar_w = min(max(c_share * 2.2, 12), 100)

                cost_bars.append(f"""
                <div class="prog-row">
                    <div style="display:flex; justify-content:space-between; font-size:0.77rem; margin-bottom:4px;">
                        <span style="font-weight:700; color:#183D32;">{html.escape(c_name[:20])}</span>
                        <span style="color:#68756E; font-weight:600;">{format_compact_rupiah(c_val)} · <strong>{c_share:.0f}%</strong></span>
                    </div>
                    <div style="width:100%; height:6px; background:#EDF1EC; border-radius:999px; overflow:hidden;">
                        <div style="width:{bar_w:.1f}%; height:100%; background:#D49A35; border-radius:999px;"></div>
                    </div>
                </div>
                """)
            st.html("".join(cost_bars))
        else:
            st.info("Data biaya item tidak tersedia.")

    st.html('<div style="height: 12px;"></div>')

    # 3. Profit Margin by Category Card
    with st.container(border=True):
        st.html("""
        <div class="sec-title">Profit Margin by Category</div>
        <div class="sec-sub">Rata-rata margin keuntungan tiap kategori menu</div>
        """)

        if not menu_df.empty:
            cat_margin = (
                menu_df.groupby(m_cat_c)["_MarginPct"]
                .mean()
                .reset_index()
                .sort_values("_MarginPct", ascending=False)
                .head(5)
            )

            cat_bars = []
            for _, cmrow in cat_margin.iterrows():
                cat_lbl = str(cmrow[m_cat_c])
                m_val = float(cmrow["_MarginPct"])
                bar_clr = "#237A57" if m_val >= 62 else "#D49A35"

                cat_bars.append(f"""
                <div class="prog-row">
                    <div style="display:flex; justify-content:space-between; font-size:0.77rem; margin-bottom:4px;">
                        <span style="font-weight:700; color:#183D32;">{html.escape(cat_lbl)}</span>
                        <span style="font-weight:800; color:{bar_clr};">{m_val:.0f}%</span>
                    </div>
                    <div style="width:100%; height:6px; background:#EDF1EC; border-radius:999px; overflow:hidden;">
                        <div style="width:{min(max(m_val, 0), 100):.1f}%; height:100%; background:{bar_clr}; border-radius:999px;"></div>
                    </div>
                </div>
                """)
            st.html("".join(cat_bars))
        else:
            st.info("Data kategori tidak tersedia.")