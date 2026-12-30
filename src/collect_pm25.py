
import os
import requests
import pandas as pd
from dotenv import load_dotenv
from io import StringIO

load_dotenv()

API_KEY = os.getenv("AQI_API_KEY")

cities = [
    "Delhi", "Kanpur", "Mumbai", "Bengaluru", "Chennai",
    "Kolkata", "Hyderabad", "Pune", "Lucknow", "Jaipur"
]

url = "https://airquality.xkdr.org/v1/measurements"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

all_data = []

for city in cities:
    params = {
        "city": city,
        "parameter": "PM2.5",
        "start": "2023-01-01",
        "end": "2025-09-30",
        "agg": "daily",
        "format": "csv"
    }

    response = requests.get(
        url, headers=headers, params=params, timeout=120
    )
    response.raise_for_status()

    city_df = pd.read_csv(StringIO(response.text))
    city_df["city_requested"] = city

    all_data.append(city_df)

    print(city, ":", len(city_df), "rows")

combined_df = pd.concat(all_data, ignore_index=True)

combined_df.to_csv(
    "data/raw/pm25_station_daily.csv",
    index=False
)

print("\nTotal rows:", len(combined_df))
print("Saved successfully!")


print("Columns:")
print(combined_df.columns.tolist())

print("\nDate range:")
print(combined_df["period_start"].min())
print(combined_df["period_start"].max())

print("\nStations per city:")
print(combined_df.groupby("city_requested")["station_id"].nunique())

print("\nMissing values:")
print(combined_df.isna().sum())