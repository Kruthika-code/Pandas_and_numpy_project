Project Scenario:
You are working with an e-commerce CRM team that stores customer profiles andpurchase orders in two separate tables. 
They need you to join both tables together so they can see which city each order came from, identify customers 
who haven't placed an order yet, and calculate total spending per customer.
import pandas as pd

# Project Scenario:
# Merge customer profiles with order transactions to analyze customer spending by city.

customers_data = {
    'Customer_ID': ['C101', 'C102', 'C103', 'C104'],
    'Name': ['Kavya', 'Arjun', 'Meera', 'Dev'],
    'City': ['Bengaluru', 'Hyderabad', 'Chennai', 'Pune']
}

orders_data = {
    'Order_ID': ['ORD1', 'ORD2', 'ORD3', 'ORD4', 'ORD5'],
    'Customer_ID': ['C101', 'C103', 'C101', 'C102', 'C103'],
    'Amount': [1500, 2200, 800, 1200, 950]
}

# Tasks:
# 1. Create two DataFrames named `customers_df` and `orders_df` from the dictionaries above.
customers_df = pd.DataFrame(customers_data)
orders_df = pd.DataFrame(orders_data)

# 2. Perform a LEFT merge (`pd.merge`) keeping all customers from `customers_df`, joined on 'Customer_ID'.
#    Store the result in a DataFrame named `merged_df`.
merged_df = pd.merge(customers_df, orders_df, on='Customer_ID', how='left')

# 3. Fill any missing values in the 'Amount' column (for customers with no orders) with 0.
merged_df['Amount'] = merged_df['Amount'].fillna(0)

# 4. Group `merged_df` by ['Customer_ID', 'Name', 'City'] and calculate the sum of 'Amount'
#    (use `as_index=False` so they stay regular columns), then print the final result.
final_summary = merged_df.groupby(['Customer_ID', 'Name', 'City'], as_index=False)['Amount'].sum()
print(final_summary)

  Customer_ID   Name       City  Amount
0        C101  Kavya  Bengaluru  2300.0
1        C102  Arjun  Hyderabad  1200.0
2        C103  Meera    Chennai  3150.0
3        C104    Dev       Pune     0.0

