Problem Statement:
You are analyzing a high-volume retail transaction dataset (100,000+ rows) to detect pricing anomalies,
cap extreme discount outliers, and optimize net margin calculations.

import numpy as np
import pandas as pd

np.random.seed(42)
n = 10000

df = pd.DataFrame({
    "Transaction_ID": [f"TXN_{i:05d}" for i in range(1, n + 1)],
    "Region": np.random.choice(["North", "South", "East", "West"], size=n),
    "Category": np.random.choice(["Electronics", "Apparel", "Home"], size=n),
    "Unit_Price": np.random.lognormal(mean=4.5, sigma=0.8, size=n).round(2),
    "Quantity": np.random.randint(1, 15, size=n),
    "Discount_Pct": np.random.uniform(-0.15, 0.85, size=n).round(2),
    "Unit_Cost": np.random.lognormal(mean=3.9, sigma=0.7, size=n).round(2),
})

df["Discount_Pct"] = df["Discount_Pct"].clip(lower=0.0, upper=0.50)

price_cap = df["Unit_Price"].quantile(0.99)
df["Unit_Price"] = df["Unit_Price"].clip(upper=price_cap)

df.eval(
    """
    Gross_Revenue = Unit_Price * Quantity
    Net_Revenue = Gross_Revenue * (1 - Discount_Pct)
    Net_Profit = Net_Revenue - (Unit_Cost * Quantity)
    """,
    inplace=True,
)

filtered_df = df.query(
    "Region in ['North', 'South'] and Net_Profit > 500 and Discount_Pct <= 0.20"
).copy()

filtered_df["Profit_Tier"] = pd.cut(
    filtered_df["Net_Profit"],
    bins=[500, 1500, 3500, np.inf],
    labels=["Low", "Medium", "High"],
)

summary = (
    filtered_df.groupby("Profit_Tier", observed=False)["Net_Profit"]
    .agg(Transaction_Count="count", Avg_Net_Profit="mean")
    .round(2)
)

print(f"99th Percentile Price Cap: {price_cap:.2f}")
print("\nFiltered High-Value Transactions (Top 5):")
print(filtered_df[["Transaction_ID", "Region", "Net_Revenue", "Net_Profit", "Profit_Tier"]].head())
print("\nProfit Tier Summary:")
print(summary)

99th Percentile Price Cap: 591.90

Filtered High-Value Transactions (Top 5):
   Transaction_ID Region  Net_Revenue  Net_Profit Profit_Tier
9       TXN_00010  South    1070.5000    570.7000         Low
37      TXN_00038  North    2595.5580   1100.7780         Low
59      TXN_00060  North    1069.1300    521.8900         Low
71      TXN_00072  South    1973.4528   1643.4528      Medium
72      TXN_00073  North    1309.9500   1169.8200         Low

Profit Tier Summary:
             Transaction_Count  Avg_Net_Profit
Profit_Tier                                   
Low                        375          871.98
Medium                     141         2179.43
High                        39         4730.31
