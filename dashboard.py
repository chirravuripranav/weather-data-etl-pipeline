# dashboard.py
# Displays stored weather data using Streamlit.

import streamlit as st
import sqlite3
import pandas as pd

st.title("🌦 Weather Data Dashboard")

# Connect to database
conn = sqlite3.connect("weather.db")

# Read full table ordered by latest first
df = pd.read_sql_query(
    "SELECT * FROM weather_data ORDER BY timestamp DESC",
    conn
)

conn.close()

if df.empty:
    st.warning("No weather data available. Run main.py first.")
else:
    st.subheader("Latest 10 Records")
    st.dataframe(df.head(10))

    # Convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp")

    st.subheader("Temperature Trend Over Time")
    st.line_chart(df.set_index("timestamp")["temperature"])