Project Scenario:
You are working as a Junior Data Analyst for an online electronics store. 
Your manager exported a raw snapshot of yesterday's orders and needs a clean summary table,
showing each order's total revenue and identifying high-value orders ($500 or more) for priority shipping.

import pandas as pd

# Raw order data
orders_data = {
    'Order_ID': ['ORD-101', 'ORD-102', 'ORD-103', 'ORD-104', 'ORD-105'],
    'Product': ['Wireless Mouse', '4K Monitor', 'Mechanical Keyboard', 'USB-C Hub', 'Noise-Canceling Headphones'],
    'Unit_Price': [29.99, 349.00, 115.50, 45.00, 275.00],
    'Quantity': [3, 2, 1, 4, 2]
}

# Tasks:
# 1. Create a DataFrame named `df` from `orders_data` and set 'Order_ID' as the index.
df = pd.DataFrame(orders_data).set_index('Order_ID')

# 2. Create a new column named 'Total_Revenue' calculated as Unit_Price * Quantity.
df['Total_Revenue'] = df['Unit_Price'] * df['Quantity']

# 3. Create a boolean column named 'Priority_Shipping' that is True if Total_Revenue >= 500, else False.
df['Priority_Shipping'] = df['Total_Revenue'] >= 500


# 4. Print the final DataFrame.
print(df.to_markdown())
| Order_ID   | Product                    |   Unit_Price |   Quantity |   Total_Revenue | Priority_Shipping   |
|:-----------|:---------------------------|-------------:|-----------:|----------------:|:--------------------|
| ORD-101    | Wireless Mouse             |        29.99 |          3 |           89.97 | False               |
| ORD-102    | 4K Monitor                 |       349    |          2 |          698    | True                |
| ORD-103    | Mechanical Keyboard        |       115.5  |          1 |          115.5  | False               |
| ORD-104    | USB-C Hub                  |        45    |          4 |          180    | False               |
| ORD-105    | Noise-Canceling Headphones |       275    |          2 |          550    | True                |


