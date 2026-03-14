import streamlit as st
import pandas as pd
import os
import time

DATA_PATH = "data/serving/stream"

st.title("Real-Time Transaction Dashboard")

placeholder = st.empty()

while True:

    if not os.path.exists(DATA_PATH):
        st.warning("Waiting for streaming data...")
        time.sleep(5)
        continue

    try:
        df = pd.read_parquet(DATA_PATH)

        if len(df) == 0:
            st.warning("No data yet")
            time.sleep(5)
            continue

        with placeholder.container():

            st.subheader("KPI Metrics")

            total_transactions = len(df)
            total_revenue = df["revenue"].sum()

            col1,col2 = st.columns(2)

            col1.metric("Total Transactions", total_transactions)
            col2.metric("Total Revenue", total_revenue)

            st.subheader("Revenue per City")

            city_rev = df.groupby("city")["revenue"].sum()

            st.bar_chart(city_rev)

            st.subheader("Top Products")

            product_rev = df.groupby("product")["revenue"].sum()

            st.bar_chart(product_rev)

            st.subheader("Revenue Trend")

            df["timestamp"] = pd.to_datetime(df["timestamp"])

            trend = df.set_index("timestamp")["revenue"]

            st.line_chart(trend)

            st.subheader("Live Transactions")

            st.dataframe(df.tail(20))

    except Exception as e:
        st.error(e)

    time.sleep(5)