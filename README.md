# weather-data-etl-pipeline
📌 Overview

This project implements an end-to-end ETL (Extract–Transform–Load) pipeline that ingests live weather data from the OpenWeatherMap API, transforms it into structured format using Pandas, stores historical records in SQLite, and visualizes temperature trends through a Streamlit dashboard.

The system is designed using modular architecture to simulate real-world data engineering workflows.
OpenWeather API
        ↓
Extract (requests)
        ↓
Transform (Pandas)
        ↓
Load (SQLite)
        ↓
Streamlit Dashboard
⚙ Tech Stack

Python

Requests (API ingestion)

Pandas (Data transformation)

SQLite (Relational database storage)

Streamlit (Dashboard visualization)

🔄 ETL Workflow
1️⃣ Extract

Fetches live weather data using OpenWeatherMap API.

Handles API response validation.

2️⃣ Transform

Parses nested JSON response.

Structures required fields into tabular format.

Adds ingestion timestamp for time-series tracking.

3️⃣ Load

Stores data in SQLite database.

Uses append mode to preserve historical records.

Enables time-series analysis and trend tracking.

4️⃣ Visualize

Displays latest weather records.

Shows temperature trend using Streamlit line charts.

📊 Features

Modular ETL architecture

Persistent historical data storage

Timestamp-based tracking

Interactive dashboard visualization

SQL-based querying support

🚀 How to Run
1️⃣ Install dependencies
pip install -r requirements.txt
2️⃣ Add your API key

Edit config.py:

API_KEY = "your_api_key_here"
CITY = "Hyderabad"
3️⃣ Run ETL pipeline
python main.py

Run multiple times to build historical dataset.

4️⃣ Launch dashboard
streamlit run dashboard.py
📈 Future Improvements

Upgrade SQLite to PostgreSQL

Add scheduling using cron / Task Scheduler

Implement logging & error handling

Deploy dashboard to cloud

🎯 Learning Outcomes

This project strengthened understanding of:

Pipeline architecture design

API integration

JSON parsing and transformation

Persistent database storage

Time-series data handling

Data visualization layer integration
