import pandas as pd

df = pd.read_csv("data/raw/pm25_station_daily.csv")

daily_city = (
    df.groupby(["city_requested", "period_start"])
      ["mean"]
      .mean()
      .reset_index()
)

daily_city.columns = ["city", "date", "daily_pm25"]

daily_city.to_csv(
    "data/processed/city_daily_pm25.csv",
    index=False
)

print(daily_city.head())
print("\nShape:", daily_city.shape)


# 1. Dataset size
print("Dataset shape:", daily_city.shape)

# 2. Duplicate city-date combinations
duplicates = daily_city.duplicated(
    subset=["city", "date"]
).sum()

print("Duplicate city-date combinations:", duplicates)

# 3. Date coverage for each city
date_coverage = daily_city.groupby("city")["date"].agg(
    ["min", "max", "nunique"]
)

print("\nDate coverage:")
print(date_coverage)

# 4. Negative PM2.5 readings
negative_values = daily_city[
    daily_city["daily_pm25"] < 0
]

print("\nNegative PM2.5 readings:", len(negative_values))

# 5. Missing values
print("\nMissing values:")
print(daily_city.isna().sum())


print(df.groupby('city')['station_id'].nunique())