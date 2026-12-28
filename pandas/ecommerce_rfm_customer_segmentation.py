import pandas as pd

data = {
    "order_id": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
    "customer_id": ["U1", "U2", "U1", "U3", "U4", "U2", "U1", "U5", "U6", "U3", "U1", "U2", "U7", "U8", "U5"],
    "order_date": [
        "2026-11-28", "2026-11-20", "2026-11-10", "2026-09-15", "2026-06-12",
        "2026-10-25", "2026-10-18", "2026-08-30", "2026-05-05", "2026-08-10",
        "2026-09-22", "2026-09-01", "2026-11-25", "2026-04-18", "2026-07-14"
    ],
    "amount": [3200, 1800, 4100, 1500, 900, 2200, 5000, 1200, 600, 1900, 2800, 2500, 4500, 750, 1100]
}

df = pd.DataFrame(data)
df["order_date"] = pd.to_datetime(df["order_date"])

snapshot_date = pd.Timestamp("2026-12-01")

rfm = df.groupby("customer_id").agg(
    last_order=("order_date", "max"),
    frequency=("order_id", "count"),
    monetary=("amount", "sum")
).reset_index()

rfm["recency_days"] = (snapshot_date - rfm["last_order"]).dt.days

rfm["r_score"] = pd.qcut(rfm["recency_days"], q=3, labels=[3, 2, 1]).astype(int)
rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), q=3, labels=[1, 2, 3]).astype(int)
rfm["m_score"] = pd.qcut(rfm["monetary"], q=3, labels=[1, 2, 3]).astype(int)

rfm["rfm_code"] = rfm["r_score"].astype(str) + rfm["f_score"].astype(str) + rfm["m_score"].astype(str)
rfm["rfm_total"] = rfm["r_score"] + rfm["f_score"] + rfm["m_score"]

def assign_segment(total):
    if total >= 8:
        return "Champions"
    elif total >= 6:
        return "Loyal"
    elif total >= 4:
        return "At Risk"
    return "Hibernating"

rfm["segment"] = rfm["rfm_total"].apply(assign_segment)

segment_summary = rfm.groupby("segment").agg(
    customers=("customer_id", "count"),
    avg_recency=("recency_days", "mean"),
    avg_monetary=("monetary", "mean"),
    total_revenue=("monetary", "sum")
).reset_index()

segment_summary["avg_recency"] = segment_summary["avg_recency"].round(1)
segment_summary["avg_monetary"] = segment_summary["avg_monetary"].round(2)
segment_summary = segment_summary.sort_values(by="total_revenue", ascending=False).reset_index(drop=True)

print("Customer RFM Scores & Segments:")
print(rfm[["customer_id", "recency_days", "frequency", "monetary", "rfm_code", "segment"]])

print("\nSegment Revenue Summary:")
print(segment_summary)
