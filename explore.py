import pandas as pd
import requests

url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": 33.45,
    "longitude": -112.07,
    "start_date": "1980-06-01",
    "end_date": "2025-08-31",
    "daily": "temperature_2m_max,temperature_2m_min",
    "temperature_unit": "fahrenheit",
    "timezone": "America/Phoenix",
}
response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

df = pd.DataFrame(response.json()["daily"])
df["time"] = pd.to_datetime(df["time"])
df = df[df["time"].dt.month.isin([6, 7, 8])].copy()

df["year"] = df["time"].dt.year
df["hot_day"] = df["temperature_2m_max"] >= 110
df["warm_night"] = df["temperature_2m_min"] >= 90

per_year = df.groupby("year")[["hot_day", "warm_night"]].sum()
print(per_year.to_string())
per_year.to_csv("per_year.csv")
