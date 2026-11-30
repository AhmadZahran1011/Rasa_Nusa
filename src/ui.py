
import streamlit as st
from html import escape


# ==========================================
# CUSTOM CSS
# ==========================================

def apply_custom_style():

    css = """
    <style>

    /* Main application */
    .stApp {
        background-color: #F7F3EA;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #244638;
    }

    [data-testid="stSidebar"] * {
        color: #F7F3EA;
    }

    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.2);
    }

    /* Headings */
    h1, h2, h3 {
        color: #244638 !important;
    }

    /* KPI Cards */
    .kpi-card {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #E8E1D5;
        box-shadow: 0 3px 12px rgba(36,70,56,0.05);
        min-height: 145px;
        box-sizing: border-box;
        font-family: sans-serif;
    }

    .kpi-title {
        font-size: 14px;
        color: #758176;
        margin-bottom: 10px;
    }

    .kpi-value {
        font-size: 26px;
        font-weight: 700;
        color: #244638;
        margin-bottom: 8px;
        word-break: break-word;
    }

    .kpi-description {
        font-size: 12px;
        color: #879187;
    }

    /* Section title */
    .section-title {
        color: #244638;
        font-size: 22px;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 5px;
    }

    /* Brand */
    .brand-title {
        font-size: 27px;
        font-weight: 800;
        letter-spacing: 2px;
        color: #F7F3EA;
    }

    .brand-subtitle {
        font-size: 11px;
        color: #C8D4C7;
        letter-spacing: 1px;
    }

    /* Business insight */
    .insight-box {
        background-color: #E7EFE5;
        border-left: 5px solid #879B7D;
        padding: 16px 18px;
        border-radius: 10px;
        color: #244638;
    }

    </style>
    """

    # Render CSS through st.html
    st.html(css)


# ==========================================
# BRAND HEADER
# ==========================================

def brand_header():

    html = """
    <div style="
        display:flex;
        align-items:center;
        gap:15px;
        padding:8px 0 22px 0;
        font-family:sans-serif;
    ">

        <div style="
            font-size:45px;
            background:#E8DCC7;
            padding:8px;
            border-radius:15px;
        ">
            🍲
        </div>

        <div>
            <div style="
                font-size:32px;
                font-weight:800;
                color:#244638;
                letter-spacing:2px;
            ">
                RASA NUSA
            </div>

            <div style="
                font-size:13px;
                color:#879187;
            ">
                Restaurant Performance & Sales Analytics
            </div>
        </div>

    </div>
    """

    # IMPORTANT: use st.html, not st.markdown
    st.html(html)


# ==========================================
# KPI CARD
# ==========================================

def kpi_card(title, value, description=""):

    # Escape text to prevent accidental HTML interpretation
    safe_title = escape(str(title))
    safe_value = escape(str(value))
    safe_description = escape(str(description))

    html = f"""
    <div class="kpi-card">

        <div class="kpi-title">
            {safe_title}
        </div>

        <div class="kpi-value">
            {safe_value}
        </div>

        <div class="kpi-description">
            {safe_description}
        </div>

    </div>
    """

    # IMPORTANT: use st.html, not st.markdown
    st.html(html)


# ==========================================
# SECTION HEADER
# ==========================================

def section_header(title, subtitle=None):

    # Use native Streamlit text for the title
    st.markdown(
        f"### {title}"
    )

    if subtitle:
        st.caption(subtitle)
