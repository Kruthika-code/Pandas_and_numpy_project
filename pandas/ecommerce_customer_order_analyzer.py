Project Name: ecommerce_customer_order_analyzer.py
(E-Commerce Customer Order & Churn Risk Analyzer Using Pandas)

The Problem (Question):
You are a data analyst for an online store tracking 8 customer orders across
different product categories. Using Pandas, write a Python program that:

1. Creates a DataFrame with columns: Order_ID, Customer, Category, Amount,
   and Status ('Completed', 'Returned', or 'Cancelled').
2. Filters out 'Cancelled' orders so they do not affect revenue calculations.
3. For 'Returned' orders, marks the Net_Amount as negative (-Amount) to reflect
   refunds; keep 'Completed' orders as positive (+Amount).
4. Groups by Customer to calculate their Total_Orders, Net_Spend, and
   Average_Order_Value (AOV).
5. Identifies the Top Customer by Net_Spend and prints a Category Revenue
   Summary sorted from highest to lowest net revenue.

import pandas as pd

# 1. E-commerce order log dataset
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Customer": ["Alice", "Bob", "Alice", "Carol", "Bob", "Dave", "Alice", "Carol"],
    "Category": ["Electronics", "Clothing", "Books", "Electronics", "Clothing", "Books", "Electronics", "Clothing"],
    "Amount": [450.0, 80.0, 40.0, 300.0, 80.0, 60.0, 200.0, 120.0],
    "Status": ["Completed", "Completed", "Completed", "Cancelled", "Returned", "Completed", "Completed", "Completed"]
}

df = pd.DataFrame(data)

# 2. Filter out 'Cancelled' orders
valid_orders = df[df["Status"] != "Cancelled"].copy()

# 3. Calculate Net_Amount (negative for 'Returned' refunds)
valid_orders["Net_Amount"] = valid_orders.apply(
    lambda row: -row["Amount"] if row["Status"] == "Returned" else row["Amount"],
    axis=1
)

# 4. Customer-level summary
customer_summary = valid_orders.groupby("Customer").agg(
    Total_Orders=("Order_ID", "count"),
    Net_Spend=("Net_Amount", "sum"),
    Avg_Order_Value=("Net_Amount", "mean")
).reset_index()

top_customer = customer_summary.loc[customer_summary["Net_Spend"].idxmax()]

# 5. Category revenue summary (sorted highest to lowest)
category_summary = valid_orders.groupby("Category").agg(
    Net_Revenue=("Net_Amount", "sum")
).sort_values(by="Net_Revenue", ascending=False).reset_index()

# Display Results
print("=== Valid Orders (Cancelled Removed) ===")
print(valid_orders[["Order_ID", "Customer", "Category", "Status", "Net_Amount"]].to_string(index=False))

print("\n=== Customer Summary ===")
print(customer_summary.to_string(index=False))

print(f"\nTop Customer: {top_customer['Customer']} (Net Spend: ${top_customer['Net_Spend']:,.2f})")

print("\n=== Category Net Revenue Summary ===")
print(category_summary.to_string(index=False))

Expected Output (How It Runs):
=== Valid Orders (Cancelled Removed) ===
 Order_ID Customer    Category    Status  Net_Amount
      101    Alice Electronics Completed       450.0
      102      Bob    Clothing Completed        80.0
      103    Alice       Books Completed        40.0
      105      Bob    Clothing  Returned       -80.0
      106     Dave       Books Completed        60.0
      107    Alice Electronics Completed       200.0
      108    Carol    Clothing Completed       120.0

=== Customer Summary ===
Customer  Total_Orders  Net_Spend  Avg_Order_Value
   Alice             3      690.0            230.0
     Bob             2        0.0              0.0
   Carol             1      120.0            120.0
    Dave             1       60.0             60.0

Top Customer: Alice (Net Spend: $690.00)

=== Category Net Revenue Summary ===
   Category  Net_Revenue
Electronics        650.0
   Clothing        120.0
      Books        100.0
