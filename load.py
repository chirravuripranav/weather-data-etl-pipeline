# load.py
# Responsible for storing transformed data into SQLite database.

import sqlite3

def load_data(df):
    """
    Connects to SQLite database.
    Appends new weather record.
    """

    conn = sqlite3.connect("weather.db")

    # Append new record to table
    df.to_sql("weather_data", conn, if_exists="append", index=False)

    conn.close()