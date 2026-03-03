# extract.py
# Responsible for fetching data from OpenWeatherMap API.

import requests
from config import API_KEY, CITY

def fetch_weather():
    """
    Sends a GET request to weather API
    and returns raw JSON response.
    """

    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    response = requests.get(url)

    # Check if request was successful
    if response.status_code != 200:
        raise Exception(f"API Error: {response.json()}")

    return response.json()