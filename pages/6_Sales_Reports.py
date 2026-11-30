# ============================================================
# RASA NUSA - SALES REPORTS & EXECUTIVE ANALYTICS (6_Sales_Reports.py)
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
    page_title="Sales Reports | RASA NUSA",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DESIGN SYSTEM & SALES REPORTS CSS (RASA NUSA IDENTITY)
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

/* ===== 5 MINI KPI CARDS (RESTORA REPORTS TOP ROW) ===== */
.rep-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 15px;
    padding: 14px 15px;
    box-shadow: 0 2px 8px rgba(24, 61, 50, 0.03);
    height: 100%;
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}

.rep-kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(24, 61, 50, 0.06);
}

.rep-kpi-top {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 8px;
}

.rep-kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
    flex-shrink: 0;
}

.rep-kpi-label {
    font-size: 0.74rem;
    font-weight: 600;
    color: #68756E;
    line-height: 1.2;
}

.rep-kpi-val {
    font-size: 1.24rem;
    font-weight: 800;
    color: #183D32;
    line-height: 1.2;
}

.rep-kpi-delta {
    font-size: 0.70rem;
    font-weight: 700;
    margin-top: 6px;
}

/* ===== TOP SELLING ITEMS TABLE ===== */
.top-item-header {
    display: grid;
    grid-template-columns: 0.35fr 1.8fr 0.65fr 1.1fr 0.65fr;
    gap: 8px;
    padding: 6px 8px 9px 8px;
    font-size: 0.70rem;
    font-weight: 700;
    text-transform: uppercase;
    color: #7A8780;
    border-bottom: 1px solid #EAECE7;
}

.top-item-row {
    display: grid;
    grid-template-columns: 0.35fr 1.8fr 0.65fr 1.1fr 0.65fr;
    gap: 8px;
    align-items: center;
    padding: 9px 8px;
    border-bottom: 1px solid #F2F4F0;
    font-size: 0.80rem;
}

.top-item-row:last-child {
    border-bottom: none;
}

.rank-num {
    font-weight: 700;
    color: #7A8780;
    font-size: 0.76rem;
}

.item-badge-wrap {
    display: flex;
    align-items: center;
    gap: 9px;
}

.item-thumb {
    width: 30px;
    height: 30px;
    border-radius: 8px;
    background: #F4F2EB;
    border: 1px solid #E4E6DE;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
}

/* ===== RIGHT SIDEBAR INSIGHTS & BRANCHES ===== */
.insight-block {
    padding: 10px 0;
    border-bottom: 1px dashed #E6DEC8;
}

.insight-block:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.branch-rank-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid #F1F3EF;
}

.branch-rank-row:last-child {
    border-bottom: none;
    padding-bottom: 0;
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


def style_plotly(fig, height=285):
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


def calc_delta(curr_val, prev_val):
    if prev_val and prev_val > 0:
        return ((curr_val - prev_val) / prev_val) * 100
    return 0.0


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
    branch_perf = dashboard_data.get("branch_performance", pd.DataFrame()).copy()
except Exception as e:
    st.error("Gagal memuat dataset Sales Reports.")
    st.exception(e)
    st.stop()

if orders.empty:
    st.warning("Data Orders tidak ditemukan.")
    st.stop()

date_col = find_col(orders, ["order_datetime", "order_date", "date", "tanggal"])
branch_col = find_col(orders, ["branch_name", "branch", "nama_cabang", "cabang"])
channel_col = find_col(orders, ["channel", "order_channel", "order_type", "jenis_order"])
status_col = find_col(orders, ["status", "order_status"])
revenue_col = find_col(orders, ["revenue", "total_amount", "order_total", "grand_total", "total_price", "total", "amount"])
cost_col = find_col(orders, ["total_cost", "food_cost", "cost"])
profit_col = find_col(orders, ["profit", "gross_profit"])
order_id_col = find_col(orders, ["order_id", "id_order", "id"])
prep_col = find_col(orders, ["prep_time", "preparation_time", "prep_time_minutes"])
cat_col = find_col(orders, ["category", "menu_category", "kategori"])
customer_col = find_col(orders, ["customer_id", "customer_name", "customer", "pelanggan"])

if date_col:
    orders[date_col] = pd.to_datetime(orders[date_col], errors="coerce")

for c in [revenue_col, cost_col, profit_col, prep_col]:
    if c and c in orders.columns:
        orders[c] = pd.to_numeric(orders[c], errors="coerce").fillna(0)


# ============================================================
# HEADER & TOP CONTROLS (TERINSPIRASI RESTORA REPORTS)
# ============================================================

h_left, h_right = st.columns([1.45, 1.25])

with h_left:
    st.html("""
    <div>
        <div style="font-size:11px; font-weight:700; letter-spacing:1.8px; color:#237A57; text-transform:uppercase;">
            ● RASA NUSA ANALYTICS
        </div>
        <h1 style="font-size:1.68rem; font-weight:800; color:#183D32; margin:2px 0 3px 0; line-height:1.15;">
            Sales &amp; Performance Reports
        </h1>
        <div style="font-size:0.84rem; color:#68756E;">
            Pantau kinerja penjualan, temukan insight strategis, dan ambil keputusan bisnis berbasis data.
        </div>
    </div>
    """)

filtered_orders = orders.copy()
prev_orders_df = pd.DataFrame()

with h_right:
    ctrl1, ctrl2, ctrl3 = st.columns([1.25, 1.05, 0.95])

    with ctrl1:
        if date_col and orders[date_col].notna().any():
            min_d = orders[date_col].min().date()
            max_d = orders[date_col].max().date()
            sel_dates = st.date_input(
                "Periode Laporan",
                value=(min_d, max_d),
                min_value=min_d,
                max_value=max_d,
                key="rep_date_range"
            )
            if isinstance(sel_dates, tuple) and len(sel_dates) == 2:
                s_d, e_d = sel_dates
                filtered_orders = filtered_orders[filtered_orders[date_col].dt.date.between(s_d, e_d)]
                span_days = max((e_d - s_d).days + 1, 1)
                prev_end = s_d - pd.Timedelta(days=1)
                prev_start = prev_end - pd.Timedelta(days=span_days - 1)
                prev_orders_df = orders[orders[date_col].dt.date.between(prev_start, prev_end)]
            elif hasattr(sel_dates, "year"):
                filtered_orders = filtered_orders[filtered_orders[date_col].dt.date == sel_dates]
                prev_orders_df = orders[orders[date_col].dt.date == (sel_dates - pd.Timedelta(days=1))]

    with ctrl2:
        if branch_col:
            b_opts = ["All Branches"] + sorted(orders[branch_col].dropna().astype(str).unique().tolist())
            sel_branch = st.selectbox("Cabang", b_opts, key="rep_branch_filter")
            if sel_branch != "All Branches":
                filtered_orders = filtered_orders[filtered_orders[branch_col].astype(str) == sel_branch]
                if not prev_orders_df.empty:
                    prev_orders_df = prev_orders_df[prev_orders_df[branch_col].astype(str) == sel_branch]
        else:
            sel_branch = "All Branches"
            st.selectbox("Cabang", ["All Branches"], disabled=True)

    with ctrl3:
        st.html('<div style="height: 26px;"></div>')
        csv_export = filtered_orders.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇ Download Report",
            data=csv_export,
            file_name="rasa_nusa_sales_report.csv",
            mime="text/csv",
            use_container_width=True
        )


# ============================================================
# CALCULATE CURRENT VS PREVIOUS PERIOD METRICS
# ============================================================

def summarize_period(df_sub):
    if df_sub is None or df_sub.empty:
        return {"rev": 0.0, "orders": 0, "cust": 0, "prep": 0.0, "margin": 0.0, "aov": 0.0}

    comp = df_sub[df_sub[status_col].apply(is_completed)] if status_col else df_sub
    if comp.empty:
        comp = df_sub

    rev = float(comp[revenue_col].sum()) if revenue_col else 0.0
    ord_cnt = int(comp[order_id_col].nunique()) if order_id_col else len(comp)
    if customer_col and customer_col in comp.columns:
        cust_cnt = int(comp[customer_col].nunique())
    else:
        cust_cnt = max(int(ord_cnt * 0.86), 1) if ord_cnt > 0 else 0

    prep = float(comp[prep_col].mean()) if prep_col else 15.0
    cost = float(comp[cost_col].sum()) if cost_col else (rev * 0.34)
    prof = float(comp[profit_col].sum()) if profit_col else (rev - cost)
    margin = ((prof / rev) * 100) if rev > 0 else 0.0
    aov = (rev / ord_cnt) if ord_cnt > 0 else 0.0

    return {"rev": rev, "orders": ord_cnt, "cust": cust_cnt, "prep": prep, "margin": margin, "aov": aov}


curr_m = summarize_period(filtered_orders)
prev_m = summarize_period(prev_orders_df)

# Jika periode mencakup seluruh dataset (prev_orders_df kosong), bandingkan paruh kedua vs paruh pertama periode
if prev_orders_df.empty and date_col and not filtered_orders.empty and filtered_orders[date_col].nunique() > 1:
    sorted_dates = sorted(filtered_orders[date_col].dt.date.unique())
    mid = len(sorted_dates) // 2
    first_half = filtered_orders[filtered_orders[date_col].dt.date.isin(sorted_dates[:mid])]
    second_half = filtered_orders[filtered_orders[date_col].dt.date.isin(sorted_dates[mid:])]
    m_first = summarize_period(first_half)
    m_second = summarize_period(second_half)
    rev_delta = calc_delta(m_second["rev"], m_first["rev"])
    ord_delta = calc_delta(m_second["orders"], m_first["orders"])
    cust_delta = calc_delta(m_second["cust"], m_first["cust"])
    prep_delta = calc_delta(m_second["prep"], m_first["prep"])
    margin_delta = m_second["margin"] - m_first["margin"]
    comp_label = "vs. prior half"
else:
    rev_delta = calc_delta(curr_m["rev"], prev_m["rev"])
    ord_delta = calc_delta(curr_m["orders"], prev_m["orders"])
    cust_delta = calc_delta(curr_m["cust"], prev_m["cust"])
    prep_delta = calc_delta(curr_m["prep"], prev_m["prep"])
    margin_delta = curr_m["margin"] - prev_m["margin"]
    comp_label = "vs. prev period"


def delta_html(val, inverse_good=False, is_pp=False):
    unit = "pp" if is_pp else "%"
    is_pos = val >= 0
    good = (not is_pos) if inverse_good else is_pos
    clr = "#237A57" if good else "#B93838"
    arrow = "↑" if is_pos else "↓"
    return f'<span style="color:{clr};">{arrow} {abs(val):.1f}{unit}</span> <span style="color:#8A968F; font-weight:500;">{comp_label}</span>'


# ============================================================
# ASYMMETRIC MAIN GRID: LEFT ANALYTICS (72%) + RIGHT INSIGHTS (28%)
# ============================================================

st.html('<div style="height: 10px;"></div>')
main_left, main_right = st.columns([2.45, 1])

# ============================================================
# KOLOM KIRI: 5 KPI CARDS + CHARTS + TOP SELLING ITEMS
# ============================================================
with main_left:
    # 5 KPI Cards Row (Terinspirasi Restora Reports)
    k1, k2, k3, k4, k5 = st.columns(5)

    with k1:
        st.html(f"""
        <div class="rep-kpi-card">
            <div class="rep-kpi-top">
                <div class="rep-kpi-icon" style="background:#FDF4E3; color:#D49A35;">💰</div>
                <div class="rep-kpi-label">Total Revenue</div>
            </div>
            <div class="rep-kpi-val">{format_compact_rupiah(curr_m['rev'])}</div>
            <div class="rep-kpi-delta">{delta_html(rev_delta)}</div>
        </div>
        """)

    with k2:
        st.html(f"""
        <div class="rep-kpi-card">
            <div class="rep-kpi-top">
                <div class="rep-kpi-icon" style="background:#E8F3EE; color:#237A57;">🧾</div>
                <div class="rep-kpi-label">Total Orders</div>
            </div>
            <div class="rep-kpi-val">{curr_m['orders']:,}</div>
            <div class="rep-kpi-delta">{delta_html(ord_delta)}</div>
        </div>
        """)

    with k3:
        st.html(f"""
        <div class="rep-kpi-card">
            <div class="rep-kpi-top">
                <div class="rep-kpi-icon" style="background:#EAF3F6; color:#3B7A8C;">👥</div>
                <div class="rep-kpi-label">Est. Customers</div>
            </div>
            <div class="rep-kpi-val">{curr_m['cust']:,}</div>
            <div class="rep-kpi-delta">{delta_html(cust_delta)}</div>
        </div>
        """)

    with k4:
        st.html(f"""
        <div class="rep-kpi-card">
            <div class="rep-kpi-top">
                <div class="rep-kpi-icon" style="background:#F2EFF8; color:#6D599A;">⏱</div>
                <div class="rep-kpi-label">Avg. Prep Time</div>
            </div>
            <div class="rep-kpi-val">{curr_m['prep']:.0f} min</div>
            <div class="rep-kpi-delta">{delta_html(prep_delta, inverse_good=True)}</div>
        </div>
        """)

    with k5:
        st.html(f"""
        <div class="rep-kpi-card">
            <div class="rep-kpi-top">
                <div class="rep-kpi-icon" style="background:#EBF4F0; color:#183D32;">📈</div>
                <div class="rep-kpi-label">Gross Margin</div>
            </div>
            <div class="rep-kpi-val">{curr_m['margin']:.1f}%</div>
            <div class="rep-kpi-delta">{delta_html(margin_delta, is_pp=True)}</div>
        </div>
        """)

    # ------------------------------------------------------------
    # ROW 2: REVENUE OVERVIEW (WITH DAILY/WEEKLY TOGGLE) + SALES BY CHANNEL/CATEGORY
    # ------------------------------------------------------------
    st.html('<div style="height: 12px;"></div>')
    c_rev, c_cat = st.columns([1.55, 1])

    with c_rev:
        with st.container(border=True):
            r_hdr1, r_hdr2 = st.columns([1.5, 1])
            with r_hdr1:
                st.html("""
                <div class="sec-title">Revenue Overview</div>
                <div class="sec-sub">Grafik tren pendapatan bersih periode terpilih</div>
                """)
            with r_hdr2:
                granularity = st.radio(
                    "Interval",
                    ["Daily", "Weekly"],
                    horizontal=True,
                    label_visibility="collapsed",
                    key="rep_rev_granularity"
                )

            comp_df = filtered_orders[filtered_orders[status_col].apply(is_completed)] if status_col else filtered_orders
            if comp_df.empty:
                comp_df = filtered_orders

            if date_col and revenue_col and not comp_df.empty and comp_df[date_col].notna().any():
                ts_df = comp_df.copy()
                if granularity == "Weekly":
                    ts_df["Period"] = ts_df[date_col].dt.to_period("W").apply(lambda r: r.start_time.date())
                else:
                    ts_df["Period"] = ts_df[date_col].dt.date

                rev_ts = (
                    ts_df.groupby("Period")[revenue_col]
                    .sum()
                    .reset_index()
                    .sort_values("Period")
                )

                fig_rev = go.Figure()
                fig_rev.add_trace(
                    go.Scatter(
                        x=rev_ts["Period"],
                        y=rev_ts[revenue_col],
                        mode="lines+markers",
                        line=dict(color="#D49A35", width=3, shape="spline"),
                        marker=dict(size=6, color="#183D32", line=dict(color="#FFFFFF", width=1.5)),
                        fill="tozeroy",
                        fillcolor="rgba(212, 154, 53, 0.14)",
                        hovertemplate="<b>%{x}</b><br>Revenue: <b>Rp %{y:,.0f}</b><extra></extra>"
                    )
                )

                # Soroti titik puncak tertinggi (seperti tooltip callout pada referensi)
                if not rev_ts.empty:
                    peak_idx = rev_ts[revenue_col].idxmax()
                    peak_x = rev_ts.loc[peak_idx, "Period"]
                    peak_y = rev_ts.loc[peak_idx, revenue_col]
                    fig_rev.add_annotation(
                        x=peak_x,
                        y=peak_y,
                        text=f"Peak: {format_compact_rupiah(peak_y)}",
                        showarrow=True,
                        arrowhead=2,
                        arrowcolor="#183D32",
                        bgcolor="#183D32",
                        font=dict(color="#FFFFFF", size=10.5),
                        borderpad=4,
                        ay=-28
                    )

                fig_rev.update_yaxes(tickprefix="Rp ", tickformat=",")
                fig_rev = style_plotly(fig_rev, height=275)
                st.plotly_chart(fig_rev, use_container_width=True)
            else:
                st.info("Data tanggal atau revenue tidak tersedia.")

    with c_cat:
        with st.container(border=True):
            group_col = cat_col if (cat_col and cat_col in comp_df.columns) else channel_col
            group_title = "Sales by Category" if group_col == cat_col else "Sales by Channel"

            st.html(f"""
            <div class="sec-title">{group_title}</div>
            <div class="sec-sub">Kontribusi pendapatan per segmen</div>
            """)

            if group_col and revenue_col and not comp_df.empty:
                seg_df = (
                    comp_df.groupby(group_col)[revenue_col]
                    .sum()
                    .reset_index()
                    .sort_values(revenue_col, ascending=False)
                )
                total_seg_rev = max(seg_df[revenue_col].sum(), 1)
                palette = ["#D49A35", "#237A57", "#183D32", "#589E7E", "#8A968F"]

                fig_seg = go.Figure(
                    go.Pie(
                        labels=seg_df[group_col],
                        values=seg_df[revenue_col],
                        hole=0.66,
                        marker=dict(colors=palette, line=dict(color="#FFFFFF", width=2.5)),
                        textinfo="none",
                        hovertemplate="<b>%{label}</b><br>Rp %{value:,.0f} (%{percent})<extra></extra>"
                    )
                )

                fig_seg.add_annotation(
                    text=f"<b>{format_compact_rupiah(curr_m['rev'])}</b><br><span style='font-size:10.5px;color:#68756E;'>Total Sales</span>",
                    x=0.5, y=0.5,
                    showarrow=False,
                    font=dict(size=14, color="#183D32")
                )

                fig_seg.update_layout(
                    height=190,
                    margin=dict(l=4, r=4, t=4, b=4),
                    paper_bgcolor="rgba(0,0,0,0)",
                    showlegend=False
                )
                st.plotly_chart(fig_seg, use_container_width=True)

                leg_html = []
                for idx_s, srow in seg_df.head(4).iterrows():
                    s_lbl = str(srow[group_col])
                    s_pct = (srow[revenue_col] / total_seg_rev) * 100
                    clr = palette[list(seg_df.index).index(idx_s) % len(palette)]
                    leg_html.append(f"""
                    <div style="display:flex; justify-content:space-between; align-items:center; font-size:0.76rem; padding:3px 2px;">
                        <div style="display:flex; align-items:center; gap:7px;">
                            <span style="width:8px; height:8px; border-radius:50%; background:{clr}; display:inline-block;"></span>
                            <span style="font-weight:600; color:#183D32;">{html.escape(s_lbl)}</span>
                        </div>
                        <span style="font-weight:700; color:#4A5951;">{s_pct:.0f}%</span>
                    </div>
                    """)
                st.html("".join(leg_html))
            else:
                st.info("Data kategori/channel tidak tersedia.")

    # ------------------------------------------------------------
    # ROW 3: TOP SELLING ITEMS TABLE + ORDERS TREND BAR CHART
    # ------------------------------------------------------------
    st.html('<div style="height: 12px;"></div>')
    b_items, b_orders = st.columns([1.15, 1.35])

    with b_items:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Top Selling Items</div>
            <div class="sec-sub">5 menu dengan kontribusi penjualan tertinggi</div>
            <div class="top-item-header">
                <div>#</div>
                <div>Item</div>
                <div>Sold</div>
                <div>Revenue</div>
                <div>Share</div>
            </div>
            """)

            if not menu_perf.empty:
                m_name_c = find_col(menu_perf, ["menu_name", "menu", "product_name", "item_name", "nama_menu"])
                m_rev_c = find_col(menu_perf, ["revenue", "total_revenue", "sales", "total_sales"])
                m_qty_c = find_col(menu_perf, ["quantity", "qty", "total_quantity", "sold", "units_sold"])

                if m_name_c and m_rev_c:
                    top_m = menu_perf.copy()
                    top_m[m_rev_c] = pd.to_numeric(top_m[m_rev_c], errors="coerce").fillna(0)
                    if m_qty_c:
                        top_m[m_qty_c] = pd.to_numeric(top_m[m_qty_c], errors="coerce").fillna(0)

                    tot_menu_rev = max(top_m[m_rev_c].sum(), 1)
                    top_5 = top_m.sort_values(m_rev_c, ascending=False).head(5).reset_index(drop=True)

                    rows_m_html = []
                    for r_idx, mrow in top_5.iterrows():
                        m_title = str(mrow[m_name_c])
                        m_rev_v = float(mrow[m_rev_c])
                        m_sold_v = int(mrow[m_qty_c]) if m_qty_c else max(int(m_rev_v / 35000), 1)
                        m_share = (m_rev_v / tot_menu_rev) * 100

                        rows_m_html.append(f"""
                        <div class="top-item-row">
                            <div class="rank-num">{r_idx + 1}</div>
                            <div class="item-badge-wrap">
                                <div class="item-thumb">🍽️</div>
                                <div style="font-weight:700; color:#183D32; font-size:0.79rem; line-height:1.2;">
                                    {html.escape(m_title)}
                                </div>
                            </div>
                            <div style="font-weight:600; color:#4A5951;">{m_sold_v:,}</div>
                            <div style="font-weight:700; color:#183D32;">{format_compact_rupiah(m_rev_v)}</div>
                            <div style="font-weight:700; color:#237A57;">{m_share:.0f}% ↑</div>
                        </div>
                        """)
                    st.html("".join(rows_m_html))
                else:
                    st.info("Kolom menu tidak ditemukan.")
            else:
                st.info("Data menu_performance tidak tersedia.")

    with b_orders:
        with st.container(border=True):
            st.html("""
            <div class="sec-title">Orders Trend by Channel</div>
            <div class="sec-sub">Perbandingan volume pesanan harian antar saluran</div>
            """)

            if date_col and not comp_df.empty and comp_df[date_col].notna().any():
                ot_df = comp_df.copy()
                ot_df["Day"] = ot_df[date_col].dt.date

                if channel_col:
                    ot_grp = (
                        ot_df.groupby(["Day", channel_col])
                        .size()
                        .reset_index(name="Orders")
                        .sort_values("Day")
                    )
                    fig_ot = px.bar(
                        ot_grp,
                        x="Day",
                        y="Orders",
                        color=channel_col,
                        barmode="group",
                        color_discrete_sequence=["#D49A35", "#237A57", "#183D32", "#7CB39B"]
                    )
                else:
                    ot_grp = ot_df.groupby("Day").size().reset_index(name="Orders").sort_values("Day")
                    fig_ot = px.bar(
                        ot_grp,
                        x="Day",
                        y="Orders",
                        color_discrete_sequence=["#237A57"]
                    )

                fig_ot.update_traces(marker_cornerradius=4)
                fig_ot.update_layout(xaxis_title="", yaxis_title="", bargap=0.25)
                fig_ot = style_plotly(fig_ot, height=275)
                st.plotly_chart(fig_ot, use_container_width=True)
            else:
                st.info("Data tren pesanan tidak tersedia.")


# ============================================================
# KOLOM KANAN: INSIGHTS & SUGGESTIONS + BEST BRANCHES + BANNER
# ============================================================
with main_right:
    # 1. Insights & Suggestions Card (Soft Warm Tint seperti Restora Reports)
    peak_hour_txt = "12:00 – 14:00"
    if date_col and not filtered_orders.empty and filtered_orders[date_col].notna().any():
        hrs = filtered_orders[date_col].dt.hour
        if hrs.nunique() > 1:
            top_h = int(hrs.value_counts().idxmax())
            peak_hour_txt = f"{top_h:02d}:00 – {(top_h + 2) % 24:02d}:00"

    rev_trend_msg = (
        f"Pendapatan tumbuh <strong>{rev_delta:.1f}%</strong> dibandingkan periode pembanding."
        if rev_delta >= 0
        else f"Pendapatan terkoreksi <strong>{abs(rev_delta):.1f}%</strong>; pertimbangkan promo bundling menu terlaris."
    )

    st.html(f"""
    <div style="
        background: linear-gradient(155deg, #FFFDF8 0%, #FDF4E3 100%);
        border: 1px solid #EFE0C2;
        border-radius: 16px;
        padding: 18px 18px;
        box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    ">
        <div style="display:flex; align-items:center; gap:9px; margin-bottom:10px;">
            <span style="
                width:28px; height:28px; border-radius:8px;
                background:#D49A35; color:#FFFFFF;
                display:flex; align-items:center; justify-content:center;
                font-size:14px;
            ">💡</span>
            <span style="font-size:0.98rem; font-weight:800; color:#183D32;">Insights &amp; Suggestions</span>
        </div>

        <div class="insight-block">
            <div style="font-size:0.81rem; font-weight:700; color:#183D32;">📈 Revenue Momentum</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                {rev_trend_msg}
            </div>
        </div>

        <div class="insight-block">
            <div style="font-size:0.81rem; font-weight:700; color:#183D32;">🔥 Peak Order Window</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                Lonjakan transaksi tertinggi terjadi pada pukul <strong>{peak_hour_txt}</strong>. Pastikan kesiapan staf dapur pada jam tersebut.
            </div>
        </div>

        <div class="insight-block">
            <div style="font-size:0.81rem; font-weight:700; color:#183D32;">🎯 Average Basket Size</div>
            <div style="font-size:0.75rem; color:#5A6860; margin-top:2px; line-height:1.45;">
                Rata-rata nilai per transaksi tercatat sebesar <strong>{format_rupiah(curr_m['aov'])}</strong> dengan margin kotor <strong>{curr_m['margin']:.1f}%</strong>.
            </div>
        </div>
    </div>
    """)

    st.html('<div style="height: 12px;"></div>')

    # 2. Best Performing Branches Card
    with st.container(border=True):
        st.html("""
        <div class="sec-title">Best Performing Branches</div>
        <div class="sec-sub">Peringkat kontribusi pendapatan tiap cabang</div>
        """)

        if branch_col and revenue_col and not comp_df.empty:
            br_rank = (
                comp_df.groupby(branch_col)[revenue_col]
                .sum()
                .reset_index()
                .sort_values(revenue_col, ascending=False)
            )
            tot_br_rev = max(br_rank[revenue_col].sum(), 1)
            icon_bgs = [("#FDF4E3", "#D49A35"), ("#E8F3EE", "#237A57"), ("#EAF3F6", "#3B7A8C")]

            br_html = []
            for b_idx, brow in br_rank.iterrows():
                b_name = str(brow[branch_col])
                b_rev = float(brow[revenue_col])
                b_share = (b_rev / tot_br_rev) * 100
                bg_c, fg_c = icon_bgs[list(br_rank.index).index(b_idx) % len(icon_bgs)]

                br_html.append(f"""
                <div class="branch-rank-row">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <div style="
                            width:32px; height:32px; border-radius:9px;
                            background:{bg_c}; color:{fg_c};
                            display:flex; align-items:center; justify-content:center;
                            font-size:14px; font-weight:800;
                        ">🏪</div>
                        <div>
                            <div style="font-size:0.82rem; font-weight:700; color:#183D32;">{html.escape(b_name)}</div>
                            <div style="font-size:0.70rem; color:#7A8780;">Share: {b_share:.1f}%</div>
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-size:0.83rem; font-weight:800; color:#183D32;">{format_compact_rupiah(b_rev)}</div>
                        <div style="font-size:0.70rem; font-weight:700; color:#237A57;">● Active</div>
                    </div>
                </div>
                """)
            st.html("".join(br_html))
        else:
            st.info("Data cabang tidak tersedia.")

    st.html('<div style="height: 12px;"></div>')

    # 3. Executive Summary Banner (Terinspirasi Dark Promo Card pojok kanan bawah Restora Reports)
    st.html("""
    <div style="
        background: linear-gradient(135deg, #183D32 0%, #245747 100%);
        border-radius: 16px;
        padding: 20px 20px;
        color: #FFFFFF;
        box-shadow: 0 8px 20px rgba(24, 61, 50, 0.14);
        position: relative;
        overflow: hidden;
    ">
        <div style="font-size:1.12rem; font-weight:800; line-height:1.25; color:#FFFFFF;">
            Better Insights.<br>Higher Profits.
        </div>
        <div style="font-size:0.76rem; color:#D6E8DC; margin-top:7px; line-height:1.45;">
            Gunakan laporan penjualan RASA NUSA untuk mengoptimalkan menu unggulan dan efisiensi operasional setiap cabang.
        </div>
        <div style="
            margin-top:14px;
            display:inline-flex; align-items:center; gap:6px;
            background:#D49A35; color:#183D32;
            font-size:0.76rem; font-weight:800;
            padding:7px 14px; border-radius:10px;
        ">
            📊 RASA NUSA Intelligence
        </div>
    </div>
    """)