
import streamlit as st


# ==========================================
# APP CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="RASA NUSA Analytics",
    page_icon="🍲",
    layout="wide"
)


# ==========================================
# MULTI-PAGE NAVIGATION
# ==========================================

pages = [
    st.Page(
        "pages/1_Overview.py",
        title="Dashboard",
        icon="🏠",
        default=True
    ),

    st.Page(
        "pages/2_Orders.py",
        title="Orders",
        icon="📋"
    ),

    st.Page(
        "pages/3_Tables.py",
        title="Tables",
        icon="🪑"
    ),

    st.Page(
        "pages/4_Kitchen.py",
        title="Kitchen",
        icon="👨‍🍳"
    ),

    st.Page(
        "pages/5_Inventory.py",
        title="Inventory",
        icon="📦"
    ),

    st.Page(
        "pages/6_Sales_Reports.py",
        title="Sales Reports",
        icon="📊"
    ),

    st.Page(
        "pages/7_Food_Cost_Profit.py",
        title="Food Cost & Profit",
        icon="💰"
    )
]


# ==========================================
# RUN NAVIGATION
# ==========================================

navigation = st.navigation(
    pages,
    position="sidebar"
)

navigation.run()
