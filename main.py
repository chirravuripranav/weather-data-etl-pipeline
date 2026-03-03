# main.py
# Orchestrates full ETL pipeline:
# Extract -> Transform -> Load

from extract import fetch_weather
from transform import transform_data
from load import load_data

def main():
    print("Starting Weather ETL Pipeline...")

    # Extract
    raw_data = fetch_weather()

    # Transform
    df = transform_data(raw_data)

    # Load
    load_data(df)

    print("Weather data stored successfully!")

if __name__ == "__main__":
    main()