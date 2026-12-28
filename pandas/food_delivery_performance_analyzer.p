import pandas as pd
import numpy as np

data = {
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "city": ["Bengaluru", "Bengaluru", "Mumbai", "Mumbai", "Delhi", "Delhi", "Bengaluru", "Mumbai", "Delhi", "Bengaluru"],
    "restaurant": ["Spice Hub", "Curry Craft", "Spice Hub", "Tandoor Express", "Curry Craft", "Tandoor Express", "Spice Hub", "Curry Craft", "Spice Hub", "Tandoor Express"],
    "order_time": [
        "2026-12-01 12:00", "2026-12-01 12:15", "2026-12-01 13:00",
        "2026-12-01 13:20", "2026-12-01 18:00", "2026-12-01 18:30",
        "2026-12-01 19:00", "2026-12-01 19:15", "2026-12-01 20:00",
        "2026-12-01 20:10"
    ],
    "delivered_time": [
        "2026-12-01 12:35", "2026-12-01 13:05", "2026-12-01 13:28",
        "2026-12-01 14:10", "2026-12-01 18:42", "2026-12-01 19:00",
        "2026-12-01 19:50", "2026-12-01 19:45", "2026-12-01 20:30",
        "2026-12-01 20:55"
    ],
    "promised_mins": [30, 35, 30, 40, 35, 30, 35, 30, 30, 40],
    "order_value": [450, 620, 380, 750, 520, 410, 890, 540, 610, 700],
    "driver_rating": [4.5, np.nan, 4.8, 3.2, 4.0, np.nan, 3.5, 4.7, 4.2, 3.9]
}

df = pd.DataFrame(data)

df["order_time"] = pd.to_datetime(df["order_time"])
df["delivered_time"] = pd.to_datetime(df["delivered_time"])

df["actual_mins"] = (df["delivered_time"] - df["order_time"]).dt.total_seconds() / 60
df["delay_mins"] = (df["actual_mins"] - df["promised_mins"]).clip(lower=0)
df["is_late"] = df["actual_mins"] > df["promised_mins"]

df["driver_rating"] = df.groupby("city")["driver_rating"].transform(
    lambda x: x.fillna(x.mean())
).round(2)

city_summary = df.groupby("city").agg(
    total_orders=("order_id", "count"),
    total_revenue=("order_value", "sum"),
    avg_delay_mins=("delay_mins", "mean"),
    late_rate_pct=("is_late", lambda x: (x.mean() * 100).round(2))
).reset_index()

restaurant_summary = df.groupby("restaurant").agg(
    total_orders=("order_id", "count"),
    on_time_rate_pct=("is_late", lambda x: ((~x).mean() * 100).round(2)),
    avg_rating=("driver_rating", "mean")
).reset_index()

restaurant_summary["avg_rating"] = restaurant_summary["avg_rating"].round(2)
restaurant_summary = restaurant_summary.sort_values(
    by=["on_time_rate_pct", "avg_rating"],
    ascending=[False, False]
).reset_index(drop=True)

print("Cleaned Order Data:")
print(df[["order_id", "city", "restaurant", "actual_mins", "delay_mins", "is_late", "driver_rating"]])

print("\nCity Performance Summary:")
print(city_summary)

print("\nRestaurant Ranking:")
print(restaurant_summary)
