
import requests
import pandas as pd
import time

# City coordinates
cities = {
    "Delhi": (28.6139, 77.2090),
    "Kanpur": (26.4499, 80.3319),
    "Mumbai": (19.0760, 72.8777),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639),
    "Hyderabad": (17.3850, 78.4867),
    "Pune": (18.5204, 73.8567),
    "Lucknow": (26.8467, 80.9462),
    "Jaipur": (26.9124, 75.7873)
}

url = "https://archive-api.open-meteo.com/v1/archive"

daily_variables = [
    "temperature_2m_mean",
    "relative_humidity_2m_mean",
    "precipitation_sum",
    "wind_speed_10m_max"
]

all_weather = []

for city, (latitude, longitude) in cities.items():

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": "2023-01-19",
        "end_date": "2025-09-30",
        "daily": ",".join(daily_variables),
        "timezone": "Asia/Kolkata"
    }

    print(f"Collecting weather data for {city}...")

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    data = response.json()

    city_df = pd.DataFrame(data["daily"])
    city_df["city"] = city

    all_weather.append(city_df)

    time.sleep(1)

# Combine all cities
weather_df = pd.concat(all_weather, ignore_index=True)

# Save raw data
weather_df.to_csv(
    "data/raw/weather_daily.csv",
    index=False
)

print("\nWeather collection complete!")
print("Shape:", weather_df.shape)
print(weather_df.head())

weather_df=pd.read_csv('data/raw/weather_daily.csv')
print(weather_df.shape)
print(weather_df.isna().sum())
print(weather_df.duplicated(['city','time']).sum())
print(weather_df['time'].min())
print(weather_df['time'].max())
print(weather_df.groupby('city').size())