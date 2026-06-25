"""
weather.py — Weather Forecast Module for ANNA
==============================================
Fetches current temperature and weather description
for a given city using the OpenWeatherMap API.

Requirements:
    - An API key from https://openweathermap.org/api
    - Set WEATHER_API_KEY in your .env file

Usage:
    from weather import temp, des

    print(f"Temp: {temp()}°C, Condition: {des()}")
"""

import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# ── Configuration ──────────────────────────────────────────
CITY = "Hyderabad"
API_KEY = "5ea98a436358ceac6cf628be2102c9ed"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def _fetch_weather() -> dict:
    """Fetch raw weather JSON from OpenWeatherMap for CITY.

    Returns:
        Parsed JSON response as a dict, or empty dict on failure.
    """
    try:
        params = {"q": CITY, "appid": API_KEY, "units": "metric"}
        response = requests.get(BASE_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"[Weather] API error: {e}")
        return {}


def temp() -> str:
    """Return the current temperature in Celsius for CITY.

    Returns:
        Temperature as a string (e.g. '31.4'), or 'N/A' on failure.
    """
    data = _fetch_weather()
    try:
        return str(data["main"]["temp"])
    except KeyError:
        return "N/A"


def des() -> str:
    """Return the current weather description for CITY.

    Returns:
        Description string (e.g. 'scattered clouds'), or 'N/A' on failure.
    """
    data = _fetch_weather()
    try:
        return data["weather"][0]["description"]
    except (KeyError, IndexError):
        return "N/A"


if __name__ == "__main__":
    print(f"Temperature: {temp()}°C")
    print(f"Condition:   {des()}")
