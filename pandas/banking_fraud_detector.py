import pandas as pd
import numpy as np

data = {
    "txn_id": ["T01", "T02", "T03", "T04", "T05", "T06", "T07", "T08", "T09", "T10", "T11", "T12"],
    "account_id": ["ACC101", "ACC101", "ACC101", "ACC101", "ACC102", "ACC102", "ACC102", "ACC102", "ACC103", "ACC103", "ACC103", "ACC103"],
    "timestamp": [
        "2026-12-10 10:00", "2026-12-10 14:30", "2026-12-11 02:15", "2026-12-11 02:20",
        "2026-12-10 09:00", "2026-12-10 11:00", "2026-12-10 11:30", "2026-12-12 18:00",
        "2026-12-10 08:15", "2026-12-10 13:00", "2026-12-11 01:45", "2026-12-11 19:20"
    ],
    "amount": [1200, 1500, 48000, 52000, 800, 1200, 950, 1100, 2500, 3000, 22000, 2800],
    "city": [
        "Bengaluru", "Bengaluru", "Delhi", "Mumbai",
        "Chennai", "Chennai", "Hyderabad", "Chennai",
        "Pune", "Pune", "Pune", "Pune"
    ],
    "channel": ["UPI", "Card", "Card", "Online", "UPI", "UPI", "Card", "UPI", "Card", "UPI", "Online", "Card"]
}

df = pd.DataFrame(data)
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values(by=["account_id", "timestamp"]).reset_index(drop=True)

df["time_since_prev_mins"] = (
    df.groupby("account_id")["timestamp"]
    .diff()
    .dt.total_seconds()
    .div(60)
)

df["prev_city"] = df.groupby("account_id")["city"].shift(1)
df["city_changed_fast"] = (
    (df["city"] != df["prev_city"]) &
    (df["prev_city"].notna()) &
    (df["time_since_prev_mins"] <= 60)
)

df["rapid_txn"] = df["time_since_prev_mins"] < 10
df["late_night"] = df["timestamp"].dt.hour.between(0, 4)

acct_mean = df.groupby("account_id")["amount"].transform("mean")
acct_std = df.groupby("account_id")["amount"].transform("std").replace(0, np.nan)
df["amount_zscore"] = ((df["amount"] - acct_mean) / acct_std).fillna(0).round(2)
df["high_amount_spike"] = df["amount_zscore"] > 1.5

flag_cols = ["city_changed_fast", "rapid_txn", "late_night", "high_amount_spike"]
df["risk_score"] = df[flag_cols].sum(axis=1)

df["risk_level"] = pd.cut(
    df["risk_score"],
    bins=[-1, 0, 1, 4],
    labels=["Low", "Medium", "High"]
)

high_risk_txns = df[df["risk_level"].isin(["Medium", "High"])].copy()

account_summary = df.groupby("account_id").agg(
    total_txns=("txn_id", "count"),
    total_amount=("amount", "sum"),
    flagged_txns=("risk_score", lambda x: (x > 0).sum()),
    high_risk_txns=("risk_level", lambda x: (x == "High").sum()),
    max_risk_score=("risk_score", "max")
).reset_index()

print("Transaction Fraud Signals:")
print(df[["txn_id", "account_id", "amount", "city", "amount_zscore", "risk_score", "risk_level"]])

print("\nFlagged Transactions (Medium & High Risk):")
print(high_risk_txns[["txn_id", "account_id", "timestamp", "amount", "city", "risk_score", "risk_level"]])

print("\nAccount Risk Summary:")
print(account_summary)
