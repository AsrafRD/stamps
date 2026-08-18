import os
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

DAYS = {
    0: "Senin",
    1: "Selasa",
    2: "Rabu",
    3: "Kamis",
    4: "Jumat",
    5: "Sabtu",
    6: "Minggu",
}

MONTHS = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember",
}

API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    raise ValueError("OPENWEATHER_API_KEY is not configured.")

URL = "https://api.openweathermap.org/data/2.5/forecast"

params = {
    "lat": -6.2088,
    "lon": 106.8456,
    "appid": API_KEY,
    "units": "metric",
    "lang": "id",
}

response = requests.get(URL, params=params, timeout=10)
response.raise_for_status()

data = response.json()

forecasts = {}

for item in data["list"]:
    forecast_time = datetime.fromtimestamp(item["dt"])
    date = forecast_time.date()

    # Prefer the forecast closest to 12:00
    hour_difference = abs(forecast_time.hour - 12)

    if (
        date not in forecasts
        or hour_difference
        < abs(forecasts[date]["time"].hour - 12)
    ):
        forecasts[date] = {
            "time": forecast_time,
            "temperature": item["main"]["temp"],
            "description": item["weather"][0]["description"],
        }

    if len(forecasts) >= 5:
        # Don't stop immediately because a later timestamp
        # on the same day may be closer to noon.
        pass


print("\nWeather Forecast - Jakarta")
print("=" * 50)

for date in sorted(forecasts)[:5]:
    forecast = forecasts[date]

    formatted_date = (
        f"{DAYS[date.weekday()]}, "
        f"{date.day} {MONTHS[date.month]} {date.year}"
    )

    print(
        f"{formatted_date} | "
        f"{forecast['temperature']:.1f}°C | "
        f"{forecast['description'].capitalize()}"
    )