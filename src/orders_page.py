
import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# ORDERS ANALYTICS PAGE
# ==========================================

def render_orders_page(df):

    st.title("📋 Orders Analysis")
    st.caption(
        "Analisis transaksi, status pesanan, channel, "
        "waktu transaksi, dan perilaku order RASA NUSA."
    )

    if df is None or df.empty:
        st.warning("Data orders belum tersedia.")
        return

    data = df.copy()

    # ==========================================
    # DATA PREPARATION
    # ==========================================

    if "order_datetime" in data.columns:
        data["order_datetime"] = pd.to_datetime(
            data["order_datetime"],
            errors="coerce"
        )

    if "order_date" in data.columns:
        data["order_date"] = pd.to_datetime(
            data["order_date"],
            errors="coerce"
        )

    # ==========================================
    # FILTERS
    # ==========================================

    st.subheader("Filter Transaksi")

    col1, col2, col3, col4 = st.columns(4)

    # Date filter
    with col1:

        if "order_date" in data.columns:

            valid_dates = data["order_date"].dropna()

            if not valid_dates.empty:

                min_date = valid_dates.min().date()
                max_date = valid_dates.max().date()

                selected_dates = st.date_input(
                    "Rentang tanggal",
                    value=(min_date, max_date),
                    min_value=min_date,
                    max_value=max_date
                )

                if isinstance(selected_dates, tuple) and len(selected_dates) == 2:

                    start_date, end_date = selected_dates

                    data = data[
                        (data["order_date"].dt.date >= start_date) &
                        (data["order_date"].dt.date <= end_date)
                    ]

    # Branch filter
    with col2:

        if "branch_name" in data.columns:

            branches = ["Semua Cabang"] + sorted(
                data["branch_name"].dropna().unique().tolist()
            )

            selected_branch = st.selectbox(
                "Cabang",
                branches
            )

            if selected_branch != "Semua Cabang":

                data = data[
                    data["branch_name"] == selected_branch
                ]

    # Channel filter
    with col3:

        if "channel" in data.columns:

            channels = ["Semua Channel"] + sorted(
                data["channel"].dropna().unique().tolist()
            )

            selected_channel = st.selectbox(
                "Channel",
                channels
            )

            if selected_channel != "Semua Channel":

                data = data[
                    data["channel"] == selected_channel
                ]

    # Status filter
    with col4:

        if "order_status" in data.columns:

            statuses = ["Semua Status"] + sorted(
                data["order_status"].dropna().unique().tolist()
            )

            selected_status = st.selectbox(
                "Status Pesanan",
                statuses
            )

            if selected_status != "Semua Status":

                data = data[
                    data["order_status"] == selected_status
                ]

    st.divider()

    # ==========================================
    # KPI CALCULATION
    # ==========================================

    total_orders = len(data)

    completed_orders = (
        data["order_status"].eq("Completed").sum()
        if "order_status" in data.columns
        else 0
    )

    cancelled_orders = (
        data["order_status"].eq("Cancelled").sum()
        if "order_status" in data.columns
        else 0
    )

    cancellation_rate = (
        cancelled_orders / total_orders * 100
        if total_orders > 0
        else 0
    )

    total_revenue = (
        data.loc[
            data["order_status"] == "Completed",
            "revenue"
        ].sum()
        if "order_status" in data.columns
        and "revenue" in data.columns
        else 0
    )

    avg_order_value = (
        total_revenue / completed_orders
        if completed_orders > 0
        else 0
    )

    # ==========================================
    # KPI DISPLAY
    # ==========================================

    st.subheader("Order Performance")

    k1, k2, k3, k4 = st.columns(4)

    k1.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

    k2.metric(
        "Completed Orders",
        f"{completed_orders:,}"
    )

    k3.metric(
        "Cancelled Orders",
        f"{cancelled_orders:,}"
    )

    k4.metric(
        "Cancellation Rate",
        f"{cancellation_rate:.2f}%"
    )

    st.divider()

    # ==========================================
    # ORDER TREND
    # ==========================================

    st.subheader("Order Trend")

    if "order_date" in data.columns:

        daily_orders = (
            data.groupby("order_date")
            .size()
            .reset_index(name="total_orders")
        )

        if not daily_orders.empty:

            fig_trend = px.line(
                daily_orders,
                x="order_date",
                y="total_orders",
                markers=True,
                title="Jumlah Order Harian"
            )

            fig_trend.update_layout(
                template="plotly_white",
                xaxis_title="Tanggal",
                yaxis_title="Jumlah Order",
                hovermode="x unified"
            )

            st.plotly_chart(
                fig_trend,
                use_container_width=True
            )

    # ==========================================
    # CHANNEL & STATUS ANALYSIS
    # ==========================================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Orders by Channel")

        if "channel" in data.columns:

            channel_data = (
                data.groupby("channel")
                .size()
                .reset_index(name="orders")
                .sort_values("orders", ascending=False)
            )

            fig_channel = px.bar(
                channel_data,
                x="channel",
                y="orders",
                color="channel",
                text="orders",
                title="Distribusi Order per Channel"
            )

            fig_channel.update_layout(
                template="plotly_white",
                showlegend=False,
                xaxis_title="Channel",
                yaxis_title="Jumlah Order"
            )

            st.plotly_chart(
                fig_channel,
                use_container_width=True
            )

    with col2:

        st.subheader("Order Status")

        if "order_status" in data.columns:

            status_data = (
                data.groupby("order_status")
                .size()
                .reset_index(name="orders")
            )

            fig_status = px.pie(
                status_data,
                names="order_status",
                values="orders",
                hole=0.55,
                title="Distribusi Status Order"
            )

            fig_status.update_layout(
                template="plotly_white"
            )

            st.plotly_chart(
                fig_status,
                use_container_width=True
            )

    st.divider()

    # ==========================================
    # HOURLY ANALYSIS
    # ==========================================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Orders by Hour")

        if "hour" in data.columns:

            hourly_data = (
                data.groupby("hour")
                .size()
                .reset_index(name="orders")
                .sort_values("hour")
            )

            fig_hour = px.bar(
                hourly_data,
                x="hour",
                y="orders",
                text="orders",
                title="Distribusi Order Berdasarkan Jam"
            )

            fig_hour.update_layout(
                template="plotly_white",
                xaxis_title="Jam",
                yaxis_title="Jumlah Order"
            )

            st.plotly_chart(
                fig_hour,
                use_container_width=True
            )

    with col2:

        st.subheader("Orders by Meal Period")

        if "meal_period" in data.columns:

            meal_data = (
                data.groupby("meal_period")
                .size()
                .reset_index(name="orders")
                .sort_values("orders", ascending=False)
            )

            fig_meal = px.bar(
                meal_data,
                x="meal_period",
                y="orders",
                color="meal_period",
                text="orders",
                title="Distribusi Order Berdasarkan Periode Makan"
            )

            fig_meal.update_layout(
                template="plotly_white",
                showlegend=False,
                xaxis_title="Periode Makan",
                yaxis_title="Jumlah Order"
            )

            st.plotly_chart(
                fig_meal,
                use_container_width=True
            )

    st.divider()

    # ==========================================
    # ORDER DETAIL TABLE
    # ==========================================

    st.subheader("Detail Transaksi")

    display_columns = [
        "order_id",
        "order_datetime",
        "branch_name",
        "channel",
        "order_status",
        "total_items",
        "preparation_time_minutes",
        "revenue"
    ]

    available_columns = [
        column for column in display_columns
        if column in data.columns
    ]

    if available_columns:

        display_data = data[available_columns].copy()

        if "revenue" in display_data.columns:

            display_data["revenue"] = display_data["revenue"].apply(
                lambda x: f"Rp {x:,.0f}".replace(",", ".")
            )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        f"Menampilkan {len(data):,} transaksi berdasarkan filter yang dipilih."
    )
