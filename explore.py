import pandas as pd
import requests

url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": 33.45,       # Phoenix
    "longitude": -112.07,
    "start_date": "2025-06-01",
    "end_date": "2025-08-31",
    "daily": "temperature_2m_max,temperature_2m_min",
    "temperature_unit": "fahrenheit",
    "timezone": "America/Phoenix",
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

df = pd.DataFrame(response.json()["daily"])
print(df.head())
print(df.describe())
print("Days at 110°F or hotter:", (df["temperature_2m_max"] >= 110).sum())