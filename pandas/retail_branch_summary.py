Project Scenario:
You are analyzing quarterly sales transactions across multiple retail store branches and product categories.
Regional leadership wants a quick summary report showing total revenue, average order value,
and total units sold per store branch—ranked from the highest-earning store to the lowest.

import pandas as pd

# Project Scenario:
# Aggregate quarterly retail transactions by Store_Branch and rank stores by total revenue.

sales_data = {
    'Transaction_ID': ['T01', 'T02', 'T03', 'T04', 'T05', 'T06', 'T07', 'T08'],
    'Store_Branch': ['Bengaluru', 'Mumbai', 'Bengaluru', 'Delhi', 'Mumbai', 'Delhi', 'Bengaluru', 'Mumbai'],
    'Category': ['Electronics', 'Apparel', 'Home', 'Electronics', 'Electronics', 'Apparel', 'Apparel', 'Home'],
    'Units_Sold': [4, 10, 6, 3, 5, 12, 8, 7],
    'Revenue': [1200, 450, 300, 950, 1500, 600, 380, 420]
}

# Tasks:
# 1. Create a DataFrame named `df` from `sales_data`.

df = pd.DataFrame(sales_data)

# 2. Group `df` by 'Store_Branch' and calculate:
#    - 'Total_Revenue': sum of 'Revenue'
#    - 'Avg_Order_Value': mean of 'Revenue'
#    - 'Total_Units': sum of 'Units_Sold'
#    Store the result in a DataFrame named `branch_summary`.

branch_summary = df.groupby('Store_Branch').agg(
    Total_Revenue=('Revenue', 'sum'),
    Avg_Order_Value=('Revenue', 'mean'),
    Total_Units=('Units_Sold', 'sum')
)

# 3. Sort `branch_summary` by 'Total_Revenue' in descending order.

branch_summary = branch_summary.sort_values(by='Total_Revenue', ascending=False)

# 4. Print `branch_summary`.

print(branch_summary)

              Total_Revenue  Avg_Order_Value  Total_Units
Store_Branch                                             
Mumbai                 2370       790.000000           22
Bengaluru              1880       626.666667           18
Delhi                  1550       775.000000           15
