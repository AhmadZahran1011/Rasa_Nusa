
import pandas as pd
import streamlit as st
from pathlib import Path

# ==========================================
# PATH CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DIR = BASE_DIR / "data" / "processed"


# ==========================================
# LOAD PROCESSED DATA
# ==========================================

@st.cache_data
def load_dashboard_data():

    files = {
        "orders": "orders_clean.csv",
        "items": "order_items_clean.csv",
        "daily_sales": "daily_sales.csv",
        "branch_performance": "branch_performance.csv",
        "menu_performance": "menu_performance.csv",
        "channel_performance": "channel_performance.csv",
        "hourly_performance": "hourly_performance.csv"
    }

    data = {}

    for key, filename in files.items():

        file_path = PROCESSED_DIR / filename

        if not file_path.exists():

            raise FileNotFoundError(
                f"File tidak ditemukan: {file_path}. "
                "Jalankan python src/data_processing.py terlebih dahulu."
            )

        data[key] = pd.read_csv(file_path)

    # ======================================
    # LOAD ADDITIONAL RAW DATA
    # ======================================

    raw_files = {
        "menu": "menu.csv",
        "branches": "branches.csv",
        "inventory": "inventory.csv",
        "tables": "tables.csv",
        "feedback": "feedback.csv"
    }

    for key, filename in raw_files.items():

        file_path = RAW_DIR / filename

        if not file_path.exists():

            raise FileNotFoundError(
                f"File raw tidak ditemukan: {file_path}"
            )

        data[key] = pd.read_csv(file_path)

    # ======================================
    # DATE CONVERSION
    # ======================================

    data["orders"]["order_datetime"] = pd.to_datetime(
        data["orders"]["order_datetime"],
        errors="coerce"
    )

    data["orders"]["order_date"] = pd.to_datetime(
        data["orders"]["order_date"],
        errors="coerce"
    )

    data["daily_sales"]["order_date"] = pd.to_datetime(
        data["daily_sales"]["order_date"],
        errors="coerce"
    )

    data["feedback"]["feedback_date"] = pd.to_datetime(
        data["feedback"]["feedback_date"],
        errors="coerce"
    )

    return data


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    data = load_dashboard_data()

    for name, dataframe in data.items():

        print(
            f"{name:20} "
            f"{len(dataframe):>8,} rows"
        )

    print("\nData loading successfully!")
