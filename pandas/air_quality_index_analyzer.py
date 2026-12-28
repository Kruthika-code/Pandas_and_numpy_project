import pandas as pd
import numpy as np

data = {
    "date": [
        "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05",
        "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05",
        "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05"
    ],
    "city": [
        "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
        "Delhi", "Delhi", "Delhi", "Delhi", "Delhi",
        "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
    ],
    "pm25": [38, 42, np.nan, 65, 55, 180, 210, 260, np.nan, 240, 72, 68, 95, 110, 88],
    "pm10": [65, 70, 78, np.nan, 85, 290, 320, 380, 350, 340, 120, 115, 145, 160, 138],
    "no2": [22, 25, 28, 30, 24, 65, 72, 85, 78, 70, 40, 38, 45, 52, 42]
}

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(by=["city", "date"]).reset_index(drop=True)

df["pm25"] = df.groupby("city")["pm25"].ffill()
df["pm10"] = df.groupby("city")["pm10"].ffill()

df["pm25_3d_avg"] = (
    df.groupby("city")["pm25"]
    .transform(lambda x: x.rolling(window=3, min_periods=1).mean())
    .round(2)
)

bins = [0, 50, 100, 200, float("inf")]
labels = ["Good", "Moderate", "Poor", "Severe"]
df["aqi_category"] = pd.cut(df["pm25"], bins=bins, labels=labels)

df["is_unhealthy"] = df["aqi_category"].isin(["Poor", "Severe"])

city_summary = df.groupby("city").agg(
    avg_pm25=("pm25", "mean"),
    avg_pm10=("pm10", "mean"),
    max_pm25=("pm25", "max"),
    unhealthy_days=("is_unhealthy", "sum")
).reset_index()

city_summary["avg_pm25"] = city_summary["avg_pm25"].round(2)
city_summary["avg_pm10"] = city_summary["avg_pm10"].round(2)
city_summary = city_summary.sort_values(by="avg_pm25", ascending=True).reset_index(drop=True)

print("Processed Air Quality Data:")
print(df[["date", "city", "pm25", "pm25_3d_avg", "aqi_category"]])

print("\nCity Air Quality Summary (Cleanest to Most Polluted):")
print(city_summary)
