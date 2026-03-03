# transform.py
# Converts raw API JSON into structured pandas DataFrame.

import pandas as pd
from datetime import datetime

def transform_data(data):
    """
    Extracts required fields from JSON
    and converts into DataFrame.
    """

    weather_record = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "weather_condition": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "timestamp": datetime.now()
    }

    # Convert dictionary to DataFrame
    df = pd.DataFrame([weather_record])

    return df