# ============================================================
# RASA NUSA - DASHBOARD
# Restaurant Performance & Sales Analytics
# ============================================================

import base64
import html
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.data_loader import load_dashboard_data


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Dashboard | RASA NUSA",
    page_icon="🍲",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# IMAGE LOADER HELPER (LOCAL BASE64 + FALLBACK URL)
# ============================================================

def get_banner_image_src():
    """
    Mengambil gambar lokal dari assets/hero_banner.(jpg|jpeg|png|webp)
    sebagai base64, atau menggunakan foto kuliner resolusi tinggi sebagai fallback.
    """
    candidates = [
        Path("assets/hero_banner.jpg"),
        Path("assets/hero_banner.jpeg"),
        Path("assets/hero_banner.png"),
        Path("assets/hero_banner.webp"),
    ]
    for img_path in candidates:
        if img_path.exists():
            mime = "image/png" if img_path.suffix.lower() == ".png" else "image/jpeg"
            encoded = base64.b64encode(img_path.read_bytes()).decode("utf-8")
            return f"data:{mime};base64,{encoded}"

    # Fallback foto hidangan restoran dengan pencahayaan hangat serupa referensi
    return (
        "https://images.unsplash.com/photo-1544025162-d76694265947"
        "?auto=format&fit=crop&w=1600&q=85"
    )


# ============================================================
# CUSTOM DESIGN SYSTEM & UI/UX CSS
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

/* ===== GLOBAL & TYPOGRAPHY ===== */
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

/* ===== HERO BANNER (PHOTO + GRADIENT OVERLAY LIKE REFERENCE) ===== */
.rasa-hero-banner {
    position: relative;
    border-radius: 18px;
    min-height: 195px;
    padding: 28px 32px;
    margin: 12px 0 8px 0;
    background-size: cover;
    background-position: right center;
    background-repeat: no-repeat;
    display: flex;
    flex-direction: column;
    justify-content: center;
    overflow: hidden;
    box-shadow: 0 10px 26px rgba(24, 61, 50, 0.14);
}

.rasa-hero-content {
    position: relative;
    z-index: 2;
    max-width: 62%;
}

.rasa-hero-brand {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: #F6D58E;
    margin-bottom: 6px;
}

.rasa-hero-title {
    font-size: 30px;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.18;
    letter-spacing: -0.02em;
    margin: 0;
}

.rasa-hero-title span {
    color: #F6D58E;
}

.rasa-hero-subtitle {
    font-size: 13.5px;
    color: #E3EFE8;
    margin-top: 7px;
    font-weight: 400;
}

.rasa-hero-meta {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px;
    margin-top: 16px;
}

.rasa-hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(255, 255, 255, 0.13);
    border: 1px solid rgba(255, 255, 255, 0.22);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    color: #FFFFFF;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
}

/* ===== SECTION HEADERS ===== */
.section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 1.15rem 0 0.65rem 0;
}

.section-title {
    color: #183D32;
    font-size: 1.05rem;
    font-weight: 750;
    letter-spacing: -0.01em;
    margin: 0;
}

.section-subtitle {
    color: #68756E;
    font-size: 0.78rem;
    font-weight: 500;
}

/* ===== UNIFIED CARD CONTAINERS (CHARTS & FILTERS) ===== */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E3E7E0 !important;
    border-radius: 16px !important;
    padding: 16px 18px !important;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    transition: box-shadow 0.2s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 6px 18px rgba(24, 61, 50, 0.06);
}

[data-testid="stPlotlyChart"] {
    background-color: transparent !important;
    border: none !important;
    padding: 0 !important;
}

.chart-card-header {
    margin-bottom: 4px;
}

.chart-card-title {
    color: #183D32;
    font-size: 0.98rem;
    font-weight: 700;
    margin: 0;
}

.chart-card-caption {
    color: #718078;
    font-size: 0.76rem;
    margin-top: 2px;
}

/* ===== CUSTOM PRIMARY KPI CARDS ===== */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(24, 61, 50, 0.07);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
}

.kpi-icon-badge {
    width: 38px;
    height: 38px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.kpi-pill {
    font-size: 0.70rem;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 999px;
}

.kpi-label {
    color: #68756E;
    font-size: 0.80rem;
    font-weight: 600;
    margin-bottom: 4px;
}

.kpi-value {
    color: #183D32;
    font-size: 1.50rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.2;
}

.kpi-footer {
    margin-top: 12px;
    padding-top: 10px;
    border-top: 1px solid #F0F3EE;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.75rem;
    color: #68756E;
}

.kpi-progress-track {
    width: 100%;
    height: 5px;
    background-color: #EBF0EC;
    border-radius: 999px;
    overflow: hidden;
    margin-top: 10px;
}

.kpi-progress-fill {
    height: 100%;
    border-radius: 999px;
}

/* ===== COMPACT SECONDARY METRIC STRIP ===== */
.mini-kpi-card {
    background: #FFFFFF;
    border: 1px solid #E3E7E0;
    border-radius: 13px;
    padding: 13px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 1px 6px rgba(24, 61, 50, 0.025);
}

.mini-kpi-label {
    color: #68756E;
    font-size: 0.76rem;
    font-weight: 600;
}

.mini-kpi-value {
    color: #183D32;
    font-size: 1.12rem;
    font-weight: 800;
    margin-top: 2px;
}

.mini-kpi-tag {
    font-size: 0.70rem;
    font-weight: 600;
    padding: 3px 8px;
    border-radius: 8px;
}

/* ===== FILTERS ===== */
div[data-testid="stSelectbox"] label,
div[data-testid="stDateInput"] label {
    color: #4A5951 !important;
    font-size: 0.76rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

div[data-testid="stSelectbox"],
div[data-testid="stDateInput"] {
    margin-bottom: 0 !important;
}

/* ===== EXPANDER ===== */
details[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E3E7E0 !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(24, 61, 50, 0.03);
}

/* ===== FOOTER ===== */
.dashboard-footer {
    text-align: center;
    color: #718078;
    font-size: 11.5px;
    padding: 18px 0 6px 0;
    margin-top: 10px;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 900px) {
    .block-container {
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
    }

    .rasa-hero-content {
        max-width: 100%;
    }

    .rasa-hero-title {
        font-size: 22px;
    }

    .kpi-value {
        font-size: 1.25rem;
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

def find_column(df, candidates):
    """Mencari kolom berdasarkan beberapa kandidat nama."""
    if df is None or df.empty:
        return None

    normalized = {
        str(col).strip().lower().replace(" ", "_"): col
        for col in df.columns
    }

    for candidate in candidates:
        key = candidate.strip().lower().replace(" ", "_")
        if key in normalized:
            return normalized[key]

    return None


def format_rupiah(value):
    """Format angka menjadi Rupiah."""
    try:
        return f"Rp {float(value):,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"


def format_number(value):
    """Format angka dengan pemisah ribuan."""
    try:
        return f"{int(value):,}".replace(",", ".")
    except (ValueError, TypeError):
        return "0"


def format_percent(value):
    """Format persentase."""
    try:
        return f"{float(value):.2f}%"
    except (ValueError, TypeError):
        return "0.00%"


def normalize_status(value):
    """Normalisasi status order."""
    return str(value).strip().lower()


def is_completed(value):
    value = normalize_status(value)
    return value in ["completed", "complete", "selesai", "success"]


def is_cancelled(value):
    value = normalize_status(value)
    return value in ["cancelled", "canceled", "cancel", "batal"]


def create_empty_chart(message="Tidak ada data yang tersedia"):
    """Membuat chart kosong yang tetap rapi."""
    fig = go.Figure()

    fig.add_annotation(
        text=message,
        x=0.5,
        y=0.5,
        xref="paper",
        yref="paper",
        showarrow=False,
        font=dict(size=13, color="#718078")
    )

    fig.update_layout(
        height=300,
        margin=dict(l=10, r=10, t=15, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )

    return fig


def compact_chart_style(fig, height=315):
    """Style umum grafik dashboard agar bersih dan modern."""
    fig.update_layout(
        height=height,
        margin=dict(l=8, r=12, t=18, b=16),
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

    fig.update_xaxes(
        showgrid=False,
        linecolor="#E5E9E4",
        tickfont=dict(size=11, color="#64748B")
    )

    fig.update_yaxes(
        gridcolor="#F0F3EF",
        zeroline=False,
        tickfont=dict(size=11, color="#64748B")
    )

    return fig


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def get_dashboard_data():
    return load_dashboard_data()


try:
    dashboard_data = get_dashboard_data()

    orders = dashboard_data["orders"].copy()
    daily_sales = dashboard_data.get("daily_sales", pd.DataFrame()).copy()
    branch_performance = dashboard_data.get(
        "branch_performance", pd.DataFrame()
    ).copy()
    menu_performance = dashboard_data.get(
        "menu_performance", pd.DataFrame()
    ).copy()
    channel_performance = dashboard_data.get(
        "channel_performance", pd.DataFrame()
    ).copy()

except Exception as e:
    st.error(f"Gagal memuat data dashboard: {e}")
    st.stop()


# ============================================================
# PREPARE DATA
# ============================================================

if orders.empty:
    st.warning("Data Orders tidak ditemukan.")
    st.stop()


date_col = find_column(
    orders,
    ["order_datetime", "order_date", "date", "tanggal"]
)

branch_col = find_column(
    orders,
    ["branch_name", "branch", "nama_cabang", "cabang"]
)

channel_col = find_column(
    orders,
    ["channel", "order_channel", "order_type", "jenis_order"]
)

status_col = find_column(
    orders,
    ["status", "order_status"]
)

revenue_col = find_column(
    orders,
    ["revenue", "total_amount", "order_total", "grand_total",
     "total_price", "total", "amount"]
)

cost_col = find_column(
    orders,
    ["total_cost", "food_cost", "cost"]
)

profit_col = find_column(
    orders,
    ["profit", "gross_profit"]
)

order_id_col = find_column(
    orders,
    ["order_id", "id_order", "id"]
)

prep_time_col = find_column(
    orders,
    ["prep_time", "preparation_time", "prep_time_minutes"]
)


if date_col:
    orders[date_col] = pd.to_datetime(
        orders[date_col],
        errors="coerce"
    )


for col in [revenue_col, cost_col, profit_col, prep_time_col]:
    if col and col in orders.columns:
        orders[col] = pd.to_numeric(
            orders[col],
            errors="coerce"
        ).fillna(0)


# ============================================================
# UNIFIED FILTER BAR
# ============================================================

filtered_orders = orders.copy()
active_date_label = "All Period"

with st.container(border=True):
    filter_col1, filter_col2, filter_col3 = st.columns([1.4, 1, 1])

    with filter_col1:
        if date_col and orders[date_col].notna().any():
            min_date = orders[date_col].min().date()
            max_date = orders[date_col].max().date()

            selected_dates = st.date_input(
                "Date Range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
                key="dashboard_date_filter"
            )

            if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
                start_date, end_date = selected_dates
                active_date_label = f"{start_date.strftime('%d %b %Y')} – {end_date.strftime('%d %b %Y')}"
                filtered_orders = filtered_orders[
                    filtered_orders[date_col].dt.date.between(
                        start_date,
                        end_date
                    )
                ]
            elif hasattr(selected_dates, "year"):
                active_date_label = selected_dates.strftime("%d %b %Y")
                filtered_orders = filtered_orders[
                    filtered_orders[date_col].dt.date == selected_dates
                ]
        else:
            st.info("Kolom tanggal tidak tersedia.")

    with filter_col2:
        if branch_col:
            branches = sorted(
                orders[branch_col]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_branch = st.selectbox(
                "Branch",
                ["All Branches"] + branches,
                key="dashboard_branch_filter"
            )

            if selected_branch != "All Branches":
                filtered_orders = filtered_orders[
                    filtered_orders[branch_col].astype(str)
                    == selected_branch
                ]
        else:
            selected_branch = "All Branches"
            st.selectbox(
                "Branch",
                ["All Branches"],
                disabled=True
            )

    with filter_col3:
        if channel_col:
            channels = sorted(
                orders[channel_col]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_channel = st.selectbox(
                "Channel",
                ["All Channels"] + channels,
                key="dashboard_channel_filter"
            )

            if selected_channel != "All Channels":
                filtered_orders = filtered_orders[
                    filtered_orders[channel_col].astype(str)
                    == selected_channel
                ]
        else:
            selected_channel = "All Channels"
            st.selectbox(
                "Channel",
                ["All Channels"],
                disabled=True
            )


# ============================================================
# HERO HEADER BANNER WITH BLENDED CULINARY PHOTO
# ============================================================

banner_img_src = get_banner_image_src()

st.html(f"""
<div class="rasa-hero-banner" style="
    background-image:
        linear-gradient(
            90deg,
            rgba(20, 52, 42, 0.98) 0%,
            rgba(24, 61, 50, 0.93) 42%,
            rgba(24, 61, 50, 0.58) 68%,
            rgba(24, 61, 50, 0.14) 100%
        ),
        url('{banner_img_src}');
">
    <div class="rasa-hero-content">
        <div class="rasa-hero-brand">
            <span>●</span> RASA NUSA
        </div>

        <h1 class="rasa-hero-title">
            Restaurant Performance, <span>Dashboard</span>
        </h1>

        <div class="rasa-hero-subtitle">
            Here's what's happening across your restaurant operations &amp; sales today.
        </div>

        <div class="rasa-hero-meta">
            <div class="rasa-hero-badge">
                📅 {html.escape(active_date_label)}
            </div>
            <div class="rasa-hero-badge">
                🏪 {html.escape(selected_branch)} · {html.escape(selected_channel)}
            </div>
        </div>
    </div>
</div>
""")


# ============================================================
# CALCULATE KPI
# ============================================================

if status_col:
    completed_df = filtered_orders[
        filtered_orders[status_col].apply(is_completed)
    ]

    cancelled_df = filtered_orders[
        filtered_orders[status_col].apply(is_cancelled)
    ]

    if completed_df.empty and not filtered_orders.empty:
        completed_df = filtered_orders.copy()
else:
    completed_df = filtered_orders.copy()
    cancelled_df = pd.DataFrame()


if order_id_col:
    total_orders = filtered_orders[order_id_col].nunique()
    completed_orders = completed_df[order_id_col].nunique()
    cancelled_orders = cancelled_df[order_id_col].nunique() if not cancelled_df.empty else 0
else:
    total_orders = len(filtered_orders)
    completed_orders = len(completed_df)
    cancelled_orders = len(cancelled_df)


revenue = completed_df[revenue_col].sum() if revenue_col else 0
total_cost = completed_df[cost_col].sum() if cost_col else 0
gross_profit = completed_df[profit_col].sum() if profit_col else (revenue - total_cost)
average_order_value = (revenue / completed_orders) if completed_orders > 0 else 0
gross_margin = ((gross_profit / revenue) * 100) if revenue > 0 else 0
completion_rate = ((completed_orders / total_orders) * 100) if total_orders > 0 else 0
cancellation_rate = ((cancelled_orders / total_orders) * 100) if total_orders > 0 else 0
food_cost_percentage = ((total_cost / revenue) * 100) if revenue > 0 else 0
avg_prep_time = completed_df[prep_time_col].mean() if (prep_time_col and not completed_df.empty) else 0


# ============================================================
# KEY PERFORMANCE INDICATORS (PRIMARY + SECONDARY)
# ============================================================

st.html("""
<div class="section-header">
    <div>
        <div class="section-title">Key Performance Indicators</div>
    </div>
    <div class="section-subtitle">Ringkasan performa finansial &amp; operasional utama</div>
</div>
""")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.html(f"""
    <div class="kpi-card">
        <div>
            <div class="kpi-top">
                <div class="kpi-icon-badge" style="background:#E8F3EE; color:#237A57;">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="12" y1="1" x2="12" y2="23"></line>
                        <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
                    </svg>
                </div>
                <span class="kpi-pill" style="background:#E8F3EE; color:#237A57;">Net Sales</span>
            </div>
            <div class="kpi-label">Total Revenue</div>
            <div class="kpi-value">{format_rupiah(revenue)}</div>
        </div>
        <div class="kpi-footer">
            <span>Avg. Order Value</span>
            <strong style="color:#183D32;">{format_rupiah(average_order_value)}</strong>
        </div>
    </div>
    """)

with kpi2:
    progress_width = min(max(completion_rate, 0), 100)
    st.html(f"""
    <div class="kpi-card">
        <div>
            <div class="kpi-top">
                <div class="kpi-icon-badge" style="background:#FDF4E3; color:#D49A35;">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                        <polyline points="22 4 12 14.01 9 11.01"></polyline>
                    </svg>
                </div>
                <span class="kpi-pill" style="background:#FDF4E3; color:#B77E1E;">{format_percent(completion_rate)} fulfilled</span>
            </div>
            <div class="kpi-label">Completed Orders</div>
            <div class="kpi-value">{format_number(completed_orders)} <span style="font-size:0.95rem; font-weight:600; color:#8A968F;">/ {format_number(total_orders)}</span></div>
        </div>
        <div>
            <div class="kpi-progress-track">
                <div class="kpi-progress-fill" style="width:{progress_width:.1f}%; background:#D49A35;"></div>
            </div>
        </div>
    </div>
    """)

with kpi3:
    st.html(f"""
    <div class="kpi-card">
        <div>
            <div class="kpi-top">
                <div class="kpi-icon-badge" style="background:#EBF4F0; color:#183D32;">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline>
                        <polyline points="17 6 23 6 23 12"></polyline>
                    </svg>
                </div>
                <span class="kpi-pill" style="background:#EBF4F0; color:#183D32;">Profit</span>
            </div>
            <div class="kpi-label">Gross Profit</div>
            <div class="kpi-value">{format_rupiah(gross_profit)}</div>
        </div>
        <div class="kpi-footer">
            <span>Food Cost</span>
            <strong style="color:#183D32;">{format_rupiah(total_cost)}</strong>
        </div>
    </div>
    """)

with kpi4:
    margin_bar_width = min(max(gross_margin, 0), 100)
    st.html(f"""
    <div class="kpi-card">
        <div>
            <div class="kpi-top">
                <div class="kpi-icon-badge" style="background:#E8F3EE; color:#237A57;">
                    <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path>
                        <path d="M22 12A10 10 0 0 0 12 2v10z"></path>
                    </svg>
                </div>
                <span class="kpi-pill" style="background:#E8F3EE; color:#237A57;">Margin Ratio</span>
            </div>
            <div class="kpi-label">Gross Margin</div>
            <div class="kpi-value">{format_percent(gross_margin)}</div>
        </div>
        <div>
            <div class="kpi-progress-track">
                <div class="kpi-progress-fill" style="width:{margin_bar_width:.1f}%; background:#237A57;"></div>
            </div>
        </div>
    </div>
    """)


# Secondary KPI Strip (Compact)
st.html('<div style="height: 10px;"></div>')

sec1, sec2, sec3, sec4 = st.columns(4)

with sec1:
    st.html(f"""
    <div class="mini-kpi-card">
        <div>
            <div class="mini-kpi-label">Total Orders</div>
            <div class="mini-kpi-value">{format_number(total_orders)}</div>
        </div>
        <span class="mini-kpi-tag" style="background:#F1F4F1; color:#4A5951;">All Status</span>
    </div>
    """)

with sec2:
    st.html(f"""
    <div class="mini-kpi-card">
        <div>
            <div class="mini-kpi-label">Cancelled Orders</div>
            <div class="mini-kpi-value">{format_number(cancelled_orders)}</div>
        </div>
        <span class="mini-kpi-tag" style="background:#FDECEC; color:#B93838;">{format_percent(cancellation_rate)}</span>
    </div>
    """)

with sec3:
    st.html(f"""
    <div class="mini-kpi-card">
        <div>
            <div class="mini-kpi-label">Average Order Value</div>
            <div class="mini-kpi-value">{format_rupiah(average_order_value)}</div>
        </div>
        <span class="mini-kpi-tag" style="background:#E8F3EE; color:#237A57;">Per Order</span>
    </div>
    """)

with sec4:
    st.html(f"""
    <div class="mini-kpi-card">
        <div>
            <div class="mini-kpi-label">Avg. Preparation Time</div>
            <div class="mini-kpi-value">{avg_prep_time:.1f} min</div>
        </div>
        <span class="mini-kpi-tag" style="background:#FDF4E3; color:#B77E1E;">Kitchen</span>
    </div>
    """)


# ============================================================
# SALES OVERVIEW: REVENUE TREND + CHANNEL ANALYSIS
# ============================================================

st.html("""
<div class="section-header">
    <div>
        <div class="section-title">Sales Overview</div>
    </div>
    <div class="section-subtitle">Tren pendapatan harian &amp; distribusi kanal pemesanan</div>
</div>
""")

left_chart, right_chart = st.columns([1.65, 1])

with left_chart:
    with st.container(border=True):
        st.html("""
        <div class="chart-card-header">
            <div class="chart-card-title">Revenue Overview</div>
            <div class="chart-card-caption">Pergerakan total pendapatan dari pesanan selesai</div>
        </div>
        """)

        if date_col and revenue_col and not completed_df.empty:
            trend_df = completed_df.copy()
            trend_df["Dashboard_Date"] = trend_df[date_col].dt.date

            trend_data = (
                trend_df.groupby("Dashboard_Date")[revenue_col]
                .sum()
                .reset_index()
                .sort_values("Dashboard_Date")
            )

            if not trend_data.empty:
                fig_trend = px.area(
                    trend_data,
                    x="Dashboard_Date",
                    y=revenue_col,
                    markers=True
                )

                fig_trend.update_traces(
                    line=dict(color="#237A57", width=2.8),
                    fillcolor="rgba(35, 122, 87, 0.12)",
                    marker=dict(size=5, color="#183D32")
                )

                fig_trend.update_layout(
                    xaxis_title="",
                    yaxis_title="",
                    hovermode="x unified"
                )

                fig_trend.update_yaxes(
                    tickprefix="Rp ",
                    tickformat=","
                )

                fig_trend = compact_chart_style(fig_trend, height=315)
                st.plotly_chart(fig_trend, use_container_width=True)
            else:
                st.plotly_chart(create_empty_chart(), use_container_width=True)
        else:
            st.plotly_chart(
                create_empty_chart("Data revenue atau tanggal tidak tersedia"),
                use_container_width=True
            )

with right_chart:
    with st.container(border=True):
        st.html("""
        <div class="chart-card-header">
            <div class="chart-card-title">Orders by Channel</div>
            <div class="chart-card-caption">Proporsi pesanan berdasarkan saluran transaksi</div>
        </div>
        """)

        if channel_col and not completed_df.empty:
            channel_data = (
                completed_df.groupby(channel_col)
                .size()
                .reset_index(name="Orders")
                .sort_values("Orders", ascending=False)
            )

            rasa_nusa_palette = ["#183D32", "#237A57", "#D49A35", "#589E7E", "#E5B968"]

            fig_channel = px.pie(
                channel_data,
                names=channel_col,
                values="Orders",
                hole=0.60,
                color_discrete_sequence=rasa_nusa_palette
            )

            fig_channel.update_traces(
                textposition="inside",
                textinfo="percent",
                textfont=dict(color="#FFFFFF", size=11.5),
                marker=dict(
                    line=dict(color="#FFFFFF", width=2.5)
                )
            )

            fig_channel.update_layout(
                showlegend=True,
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.15,
                    xanchor="center",
                    x=0.5
                )
            )

            fig_channel = compact_chart_style(fig_channel, height=315)
            st.plotly_chart(fig_channel, use_container_width=True)
        else:
            st.plotly_chart(
                create_empty_chart("Data channel tidak tersedia"),
                use_container_width=True
            )


# ============================================================
# BUSINESS PERFORMANCE: BRANCH + TOP MENU
# ============================================================

st.html("""
<div class="section-header">
    <div>
        <div class="section-title">Business Performance</div>
    </div>
    <div class="section-subtitle">Kontribusi pendapatan per cabang &amp; menu terlaris</div>
</div>
""")

branch_chart_col, menu_chart_col = st.columns(2)

with branch_chart_col:
    with st.container(border=True):
        st.html("""
        <div class="chart-card-header">
            <div class="chart-card-title">Branch Performance</div>
            <div class="chart-card-caption">Perbandingan total pendapatan antar cabang</div>
        </div>
        """)

        if branch_col and revenue_col and not completed_df.empty:
            branch_data = (
                completed_df.groupby(branch_col)[revenue_col]
                .sum()
                .reset_index()
                .sort_values(revenue_col, ascending=True)
            )

            fig_branch = px.bar(
                branch_data,
                x=revenue_col,
                y=branch_col,
                orientation="h",
                text=revenue_col
            )

            fig_branch.update_traces(
                marker_color="#237A57",
                marker_cornerradius=6,
                texttemplate="Rp %{x:,.0f}",
                textposition="outside",
                cliponaxis=False
            )

            fig_branch.update_layout(
                xaxis_title="",
                yaxis_title=""
            )

            fig_branch.update_xaxes(
                tickprefix="Rp ",
                tickformat=","
            )

            fig_branch = compact_chart_style(fig_branch, height=320)
            st.plotly_chart(fig_branch, use_container_width=True)
        else:
            st.plotly_chart(
                create_empty_chart("Data branch tidak tersedia"),
                use_container_width=True
            )

with menu_chart_col:
    with st.container(border=True):
        st.html("""
        <div class="chart-card-header">
            <div class="chart-card-title">Top Menu by Revenue</div>
            <div class="chart-card-caption">8 menu dengan kontribusi penjualan tertinggi</div>
        </div>
        """)

        if not menu_performance.empty:
            menu_name_col = find_column(
                menu_performance,
                ["menu_name", "menu", "product_name", "item_name", "nama_menu"]
            )

            menu_revenue_col = find_column(
                menu_performance,
                ["revenue", "total_revenue", "sales", "total_sales"]
            )

            if menu_name_col and menu_revenue_col:
                top_menu = menu_performance.copy()
                top_menu[menu_revenue_col] = pd.to_numeric(
                    top_menu[menu_revenue_col],
                    errors="coerce"
                ).fillna(0)

                top_menu = (
                    top_menu.sort_values(menu_revenue_col, ascending=False)
                    .head(8)
                    .sort_values(menu_revenue_col, ascending=True)
                )

                fig_menu = px.bar(
                    top_menu,
                    x=menu_revenue_col,
                    y=menu_name_col,
                    orientation="h",
                    text=menu_revenue_col
                )

                fig_menu.update_traces(
                    marker_color="#D49A35",
                    marker_cornerradius=6,
                    texttemplate="Rp %{x:,.0f}",
                    textposition="outside",
                    cliponaxis=False
                )

                fig_menu.update_layout(
                    xaxis_title="",
                    yaxis_title=""
                )

                fig_menu.update_xaxes(
                    tickprefix="Rp ",
                    tickformat=","
                )

                fig_menu = compact_chart_style(fig_menu, height=320)
                st.plotly_chart(fig_menu, use_container_width=True)
            else:
                st.plotly_chart(
                    create_empty_chart("Kolom menu/revenue tidak ditemukan"),
                    use_container_width=True
                )
        else:
            st.plotly_chart(
                create_empty_chart("Data menu tidak tersedia"),
                use_container_width=True
            )


# ============================================================
# BUSINESS INSIGHTS (HIGHLIGHT CARDS)
# ============================================================

st.html("""
<div class="section-header">
    <div>
        <div class="section-title">Business Insights</div>
    </div>
    <div class="section-subtitle">Sorotan otomatis berdasarkan filter aktif</div>
</div>
""")

insight_col1, insight_col2, insight_col3 = st.columns(3)

with insight_col1:
    top_branch_name = "No Data"
    top_branch_revenue = 0

    if branch_col and revenue_col and not completed_df.empty:
        insight_branch = (
            completed_df.groupby(branch_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
        )
        if not insight_branch.empty:
            top_branch_name = str(insight_branch.index[0])
            top_branch_revenue = insight_branch.iloc[0]

    st.html(f"""
    <div style="
        background: linear-gradient(145deg, #FFFFFF 0%, #EEF6F1 100%);
        border: 1px solid #D4E5DB;
        border-radius: 16px;
        padding: 18px 20px;
        min-height: 126px;
        box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    ">
        <div style="display:flex; align-items:center; justify-content:space-between;">
            <span style="font-size:11px; color:#237A57; font-weight:700; letter-spacing:0.6px; text-transform:uppercase;">
                Top Performing Branch
            </span>
            <span style="background:#DDF0E5; color:#183D32; width:28px; height:28px; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:13px;">
                🏆
            </span>
        </div>

        <div style="font-size:20px; font-weight:800; color:#183D32; margin-top:10px;">
            {html.escape(top_branch_name)}
        </div>

        <div style="font-size:13.5px; color:#237A57; font-weight:700; margin-top:4px;">
            {format_rupiah(top_branch_revenue)} <span style="font-weight:500; color:#68756E; font-size:12px;">total revenue</span>
        </div>
    </div>
    """)

with insight_col2:
    top_channel_name = "No Data"
    top_channel_revenue = 0

    if channel_col and revenue_col and not completed_df.empty:
        insight_channel = (
            completed_df.groupby(channel_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
        )
        if not insight_channel.empty:
            top_channel_name = str(insight_channel.index[0])
            top_channel_revenue = insight_channel.iloc[0]

    st.html(f"""
    <div style="
        background: linear-gradient(145deg, #FFFFFF 0%, #FDF7EC 100%);
        border: 1px solid #EFE0C2;
        border-radius: 16px;
        padding: 18px 20px;
        min-height: 126px;
        box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    ">
        <div style="display:flex; align-items:center; justify-content:space-between;">
            <span style="font-size:11px; color:#B77E1E; font-weight:700; letter-spacing:0.6px; text-transform:uppercase;">
                Top Sales Channel
            </span>
            <span style="background:#FAECD1; color:#9C6812; width:28px; height:28px; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:13px;">
                ⚡
            </span>
        </div>

        <div style="font-size:20px; font-weight:800; color:#183D32; margin-top:10px;">
            {html.escape(top_channel_name)}
        </div>

        <div style="font-size:13.5px; color:#B77E1E; font-weight:700; margin-top:4px;">
            {format_rupiah(top_channel_revenue)} <span style="font-weight:500; color:#68756E; font-size:12px;">generated</span>
        </div>
    </div>
    """)

with insight_col3:
    st.html(f"""
    <div style="
        background: linear-gradient(145deg, #FFFFFF 0%, #EEF6F1 100%);
        border: 1px solid #D4E5DB;
        border-radius: 16px;
        padding: 18px 20px;
        min-height: 126px;
        box-shadow: 0 2px 10px rgba(24, 61, 50, 0.035);
    ">
        <div style="display:flex; align-items:center; justify-content:space-between;">
            <span style="font-size:11px; color:#237A57; font-weight:700; letter-spacing:0.6px; text-transform:uppercase;">
                Profitability Health
            </span>
            <span style="background:#DDF0E5; color:#183D32; width:28px; height:28px; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:13px;">
                📊
            </span>
        </div>

        <div style="font-size:20px; font-weight:800; color:#183D32; margin-top:10px;">
            {format_percent(gross_margin)}
        </div>

        <div style="font-size:13.5px; color:#237A57; font-weight:700; margin-top:4px;">
            Gross Margin <span style="font-weight:500; color:#68756E; font-size:12px;">· Food Cost {format_percent(food_cost_percentage)}</span>
        </div>
    </div>
    """)


# ============================================================
# ADDITIONAL INFORMATION
# ============================================================

st.html('<div style="height: 12px;"></div>')

with st.expander("View Additional Metrics"):
    additional1, additional2, additional3 = st.columns(3)

    with additional1:
        st.metric("Food Cost", format_rupiah(total_cost))
        st.metric("Food Cost Percentage", format_percent(food_cost_percentage))

    with additional2:
        st.metric("Average Preparation Time", f"{avg_prep_time:.1f} min")
        st.metric("Average Order Value", format_rupiah(average_order_value))

    with additional3:
        st.metric("Gross Profit", format_rupiah(gross_profit))
        st.metric("Cancellation Rate", format_percent(cancellation_rate))


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="dashboard-footer">
    <strong>RASA NUSA</strong> · Restaurant Performance &amp; Sales Analytics
    <br>
    Dashboard for business monitoring and decision support
</div>
""", unsafe_allow_html=True)