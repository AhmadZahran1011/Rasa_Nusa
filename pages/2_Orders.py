import streamlit as st
from src.data_loader import load_dashboard_data
from src.orders_page import render_orders_page

st.set_page_config(
    page_title="Orders | RASA NUSA",
    page_icon="🍲",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}
.stApp { background-color: #F4F2EB; }
.block-container {
    padding-top: 1.25rem !important;
    padding-bottom: 1.5rem !important;
    padding-left: 1.75rem !important;
    padding-right: 1.75rem !important;
    max-width: 1560px;
}
section[data-testid="stSidebar"] {
    background-color: #183D32;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}
section[data-testid="stSidebar"] * { color: #FFFFFF; }
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] {
    border-radius: 10px;
    margin: 3px 0;
    padding: 9px 12px;
}
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"] {
    background-color: #D49A35 !important;
    color: #183D32 !important;
    font-weight: 700 !important;
}
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"] * {
    color: #183D32 !important;
}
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
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.html("""
    <div style="padding: 6px 4px 14px 4px; border-bottom: 1px solid rgba(255,255,255,0.12); margin-bottom: 10px;">
        <div style="display:flex; align-items:center; gap:10px;">
            <div style="width:36px; height:36px; background:#D49A35; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:18px; color:#183D32; font-weight:800;">🍲</div>
            <div>
                <div style="font-size:16px; font-weight:800; letter-spacing:0.6px; color:#FFFFFF; line-height:1.1;">RASA NUSA</div>
                <div style="font-size:11px; color:#B8CEC2; margin-top:2px;">Manage · Serve · Grow</div>
            </div>
        </div>
    </div>
    """)

@st.cache_data
def get_data():
    return load_dashboard_data()

try:
    dashboard_data = get_data()
    orders_df = dashboard_data["orders"]
    render_orders_page(orders_df)
except FileNotFoundError as e:
    st.error("Dataset belum tersedia.")
    st.exception(e)
except Exception as e:
    st.error("Terjadi kesalahan saat membuka halaman Orders.")
    st.exception(e)