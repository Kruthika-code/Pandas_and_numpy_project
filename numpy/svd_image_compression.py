Project Scenario:
You are building a lightweight image-compression and dimensionality-reduction engine for edge cameras. 
Instead of transmitting a full $6 \times 6$ grayscale sensor matrix (36 numbers), 
you can decompose it using Singular Value Decomposition (np.linalg.svd) into $U \Sigma V^T$, keep only the top $k = 2$ singular values (rank-2 approximation),
and reconstruct the compressed image while measuring how much energy (variance) is preserved.
import numpy as np

# Project Scenario:
# Compress a 6x6 grayscale matrix using Singular Value Decomposition (SVD)
# by retaining only the top k=2 singular values and measuring energy retention.

image_matrix = np.array([
    [100, 102, 105, 198, 200, 202],
    [101, 104, 106, 201, 199, 203],
    [ 99, 101, 103, 197, 202, 200],
    [ 40,  42,  45, 240, 242, 245],
    [ 41,  43,  44, 238, 241, 244],
    [ 39,  41,  46, 239, 243, 242]
], dtype=float)

# Tasks:
# 1. Perform Singular Value Decomposition on `image_matrix`:
#    `U, S, Vt = np.linalg.svd(image_matrix, full_matrices=False)`
#    Print the singular values `S` rounded to 2 decimal places.
U, S, Vt = np.linalg.svd(image_matrix, full_matrices=False)
print("Singular Values (S):", np.round(S, 2))

# 2. Calculate the percentage of total energy (squared singular values) captured by
#    the top `k = 2` singular values:
#    `energy_retained = (np.sum(S[:2] ** 2) / np.sum(S ** 2)) * 100`
#    Print `energy_retained` rounded to 4 decimal places.
energy_retained = round(float((np.sum(S[:2] ** 2) / np.sum(S ** 2)) * 100), 4)
print("Energy Retained (Top 2):", f"{energy_retained}%")

# 3. Reconstruct the rank-2 compressed matrix using only the top `k = 2` components:
#    `compressed_matrix = U[:, :2] @ np.diag(S[:2]) @ Vt[:2, :]`
#    Print `np.round(compressed_matrix, 1)`.
compressed_matrix = U[:, :2] @ np.diag(S[:2]) @ Vt[:2, :]
print("\nRank-2 Reconstructed Matrix:\n", np.round(compressed_matrix, 1))

# 4. Compute the maximum absolute pixel reconstruction error
#    `max_error = np.max(np.abs(image_matrix - compressed_matrix))` rounded to 2 decimal places.
max_error = round(float(np.max(np.abs(image_matrix - compressed_matrix))), 2)
print("\nMax Pixel Error:", max_error)

[ ]
import pandas as pd

[ ]
s=pd.Series([10,20,30,40,50])
s


[ ]
# as I add 'abc' string, the item showing object because series is an a homogeneous and immutable in size
# because of your homogenrous when we add string as 'abc', it's showing a type object, even though the integer is major in part
s=pd.Series([10,20,30,40,50,'abc'])
s


[ ]
s=pd.Series([10,20,30,40,50])

[ ]
s


[ ]
# Basic operation of series
s.dtype
dtype('int64')

[ ]
s.values
array([10, 20, 30, 40, 50])

[ ]
s.index
RangeIndex(start=0, stop=5, step=1)

[ ]
# still, we had not given the name, so it show none
print(s.name)
None

[ ]
s.name="numbers:"

[ ]
s


[ ]
s.name


[ ]
# indexing
s[0]
np.int64(10)

[ ]
s[0:2]


[ ]
# default value is coming as a +1 because of that the step is unable to move
s[-1:-4]



[ ]
s[-4:-1]


[ ]
s[-1:-4:-1]


[ ]
s[-1:-4:-2]


[ ]
s.name = "calories"
index = ["apple", "banana", "grapes", "orange", "strawberry"]
s.index = index
s


[ ]
s.index
Index(['apple', 'banana', 'grapes', 'orange', 'strawberry'], dtype='object')

[ ]
# iloc -> location based indexing
s.iloc[3]
np.int64(40)

[ ]
s.iloc[[1,3,4]]# it should be in order if not, it occurs error, for example, s.iloc[[1,4,3]]


[ ]
s.iloc[[-1,-3,-5]]


[ ]
s.name="calories"

[ ]
s


[ ]
index=["apple","banana","grapes","orange","strawberry"]

[ ]
s.index=index

[ ]
s


[ ]
s['grapes']
np.int64(30)

[ ]
s.iloc[2]
# we can still use iloc only for a numerical index
#s.iloc['grapes'], it's showing an error = because it's no more and location because it's an a value.
np.int64(30)

[ ]
# loc-> label based index
s.iloc[2]
np.int64(30)

[ ]
#In label based indexing, your start as well as top value, both are included in the output
# why we said this line because in the index, the ending value will not be includes example, s[1:4] therefore, 4 index will not included
#but in the label indexing, its include the ending value. Also example.s['grapes':'strawberry'] therefore, strawberry will also included
s['grapes':'strawberry']


[ ]
fruit_protein = {
    "Avocado": 2.0,       # grams of protein
    "Guava": 2.6,
    "Blackberries": 2.0,
    "Oranges": 0.9,
    "Banana": 1.1,
    "Apples": 0.3,
    "Kiwi": 1.1,
    "Pomegranate": 1.7,
    "Mango": 0.8,
    "Cherries": 1.0
}

[ ]
s2=pd.Series(fruit_protein,name="protein")

[ ]
s2


[ ]
# conditional selection:
s2>1


[ ]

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
df


[ ]
print(df.to_markdown())
| Order_ID   | Product                    |   Unit_Price |   Quantity |   Total_Revenue | Priority_Shipping   |
|:-----------|:---------------------------|-------------:|-----------:|----------------:|:--------------------|
| ORD-101    | Wireless Mouse             |        29.99 |          3 |           89.97 | False               |
| ORD-102    | 4K Monitor                 |       349    |          2 |          698    | True                |
| ORD-103    | Mechanical Keyboard        |       115.5  |          1 |          115.5  | False               |
| ORD-104    | USB-C Hub                  |        45    |          4 |          180    | False               |
| ORD-105    | Noise-Canceling Headphones |       275    |          2 |          550    | True                |

[ ]
hr_data = {
    'Emp_ID': ['E101', 'E102', 'E103', 'E104', 'E105', 'E106'],
    'Name': ['Aarav', 'Priya', 'Rohan', 'Sneha', 'Vikram', 'Ananya'],
    'Department': ['Engineering', 'Marketing', 'Data Science', 'Engineering', 'HR', 'Data Science'],
    'Salary': [92000, 68000, 105000, 78000, 61000, 112000],
    'Rating': [4.8, 4.2, 4.9, 3.9, 4.5, 4.7]
}

# Tasks:
# 1. Create a DataFrame named `df` from `hr_data`.
df = pd.DataFrame(hr_data)

# 2. Filter `df` into a new DataFrame named `eligible_df` containing employees who:
#    - Are in 'Engineering' OR 'Data Science' (use .isin()), AND
#    - Have a 'Rating' greater than or equal to 4.5.
eligible_df = df[
    (df['Department'].isin(['Engineering', 'Data Science'])) &
    (df['Rating'] >= 4.5)
]
eligible_df

# 3. In `eligible_df`, add a new column 'Bonus' equal to 15% (0.15) of their 'Salary'.
eligible_df['Bonus'] = eligible_df['Salary'] * 0.15

# 4. Print `eligible_df` showing only the columns: 'Name', 'Department', 'Salary', and 'Bonus'.
a=(eligible_df[['Name', 'Department', 'Salary', 'Bonus']])
print(a.to_markdown())

|    | Name   | Department   |   Salary |   Bonus |
|---:|:-------|:-------------|---------:|--------:|
|  0 | Aarav  | Engineering  |    92000 |   13800 |
|  2 | Rohan  | Data Science |   105000 |   15750 |
|  5 | Ananya | Data Science |   112000 |   16800 |
/tmp/ipykernel_1901/3873702744.py:23: SettingWithCopyWarning: 
A value is trying to be set on a copy of a slice from a DataFrame.
Try using .loc[row_indexer,col_indexer] = value instead

See the caveats in the documentation: https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy
  eligible_df['Bonus'] = eligible_df['Salary'] * 0.15

[ ]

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

[ ]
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

[2]
0s
import pandas as pd

# Project Scenario:
# Analyze daily website visits using DatetimeIndex, rolling averages, and weekly resampling.

traffic_data = {
    'Date': [
        '2026-03-02', '2026-03-03', '2026-03-04', '2026-03-05', '2026-03-06',
        '2026-03-07', '2026-03-08', '2026-03-09', '2026-03-10', '2026-03-11'
    ],
    'Visits': [1200, 1350, 1280, 1500, 1620, 980, 910, 1410, 1550, 1490]
}

# Tasks:
# 1. Create a DataFrame named `df` from `traffic_data`, convert 'Date' to datetime
#    using `pd.to_datetime()`, and set 'Date' as the DataFrame's index.
df = pd.DataFrame(traffic_data)
df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date')

# 2. Add a column `'Day_Name'` showing the day of the week (e.g., Monday, Tuesday)
#    using `df.index.day_name()`.
df['Day_Name'] = df.index.day_name()

# 3. Add a column `'Rolling_3D_Avg'` calculating the 3-day rolling average of `'Visits'`,
#    rounded to 1 decimal place.
df['Rolling_3D_Avg'] = df['Visits'].rolling(window=3).mean().round(1)

# 4. Resample `'Visits'` by week (`'W'`) to compute total weekly visits (`weekly_visits`)
#    and print both `df` and `weekly_visits`.
weekly_visits = df['Visits'].resample('W').sum()

print("Daily Traffic with Rolling Average:\n", df)
print("\nWeekly Total Visits:\n", weekly_visits)
Daily Traffic with Rolling Average:
             Visits   Day_Name  Rolling_3D_Avg
Date                                         
2026-03-02    1200     Monday             NaN
2026-03-03    1350    Tuesday             NaN
2026-03-04    1280  Wednesday          1276.7
2026-03-05    1500   Thursday          1376.7
2026-03-06    1620     Friday          1466.7
2026-03-07     980   Saturday          1366.7
2026-03-08     910     Sunday          1170.0
2026-03-09    1410     Monday          1100.0
2026-03-10    1550    Tuesday          1290.0
2026-03-11    1490  Wednesday          1483.3

Weekly Total Visits:
 Date
2026-03-08    8840
2026-03-15    4450
Freq: W-SUN, Name: Visits, dtype: int64

[4]
0s
tickets_data = {
    'Ticket_ID': ['TK-101', 'TK-102', 'TK-103', 'TK-104', 'TK-105'],
    'Raw_Name': ['  ananya sharma ', 'ROHAN VERMA', '  priya_nair', 'Vikram   Rao ', '  neha gupta  '],
    'Subject': [
        '[HIGH] Payment failed on checkout',
        '[low] Question about return policy',
        '[MEDIUM] Order delayed in transit',
        '[HIGH] Account locked after reset',
        '[LOW] Update shipping address'
    ],
    'Notes': [
        'Reach customer at ananya.s@example.com ASAP',
        'Callback requested; email: rohan99@mail.org',
        'Contact via priya_nair@shop.in for updates',
        'Escalated to tech; user vikram.rao@corp.co',
        'No urgent follow-up needed: neha.g@domain.com'
    ]
}

# Tasks:
# 1. Create a DataFrame named `df` from `tickets_data`.
df = pd.DataFrame(tickets_data)

# 2. Clean `'Raw_Name'` into a new `'Clean_Name'` column by stripping outer spaces,
#    replacing underscores with spaces, collapsing multiple spaces into one, and converting to Title Case.
df['Clean_Name'] = (
    df['Raw_Name']
    .str.strip()
    .str.replace('_', ' ', regex=False)
    .str.replace(r'\s+', ' ', regex=True)
    .str.title())
  
# 3. Extract the priority label inside brackets from `'Subject'` (e.g., 'HIGH', 'LOW', 'MEDIUM')
#    into an uppercase `'Priority'` column using `.str.extract()`.
df['Priority'] = df['Subject'].str.extract(r'\[(.*?)\]')[0].str.upper()
  
# 4. Extract the email address from `'Notes'` into an `'Email'` column using `.str.extract()`,
#    then print `df[['Ticket_ID', 'Clean_Name', 'Priority', 'Email']]`.
df['Email'] = df['Notes'].str.extract(r'([\w\.-]+@[\w\.-]+\.\w+)')[0]

print(df[['Ticket_ID', 'Clean_Name', 'Priority', 'Email']])
  Ticket_ID     Clean_Name Priority                 Email
0    TK-101  Ananya Sharma     HIGH  ananya.s@example.com
1    TK-102    Rohan Verma      LOW      rohan99@mail.org
2    TK-103     Priya Nair   MEDIUM    priya_nair@shop.in
3    TK-104     Vikram Rao     HIGH    vikram.rao@corp.co
4    TK-105     Neha Gupta      LOW     neha.g@domain.com

[5]
0s
# Project Scenario:
# Build a regional revenue matrix using pivot_table() with grand totals,
# then unpivot it back into long format using melt().

sales_records = {
    'Region': ['South', 'North', 'South', 'West', 'North', 'West', 'South', 'North'],
    'Category': ['Laptops', 'Laptops', 'Phones', 'Laptops', 'Phones', 'Tablets', 'Tablets', 'Tablets'],
    'Revenue': [4500, 3800, 2900, 4100, 3200, 1800, 2100, 1600]
}

# Tasks:
# 1. Create a DataFrame named `df` from `sales_records`.
df = pd.DataFrame(sales_records)

# 2. Create a pivot table named `revenue_matrix` with 'Region' as index, 'Category' as columns,
#    sum of 'Revenue' as values, filling missing combinations with 0, and including row/column
#    totals (`margins=True`, `margins_name='Total'`).
#    totals (`margins=True`, `margins_name='Total'`).
revenue_matrix = df.pivot_table(
    index='Region',
    columns='Category',
    values='Revenue',
    aggfunc='sum',
    fill_value=0,
    margins=True,
    margins_name='Total'
)

# 3. Print `revenue_matrix`.
print("Executive Revenue Matrix:\n", revenue_matrix)

# 4. Reset the index of `revenue_matrix` (excluding the 'Total' row and 'Total' column)
#    and use `pd.melt()` to unpivot it back into a long DataFrame named `long_df`
#    with columns ['Region', 'Category', 'Revenue'], then print `long_df`.
clean_matrix = revenue_matrix.drop(index='Total', columns='Total').reset_index()
long_df = pd.melt(
    clean_matrix,
    id_vars='Region',
    var_name='Category',
    value_name='Revenue'
)
print("\nUnpivoted Long Format:\n", long_df)

Executive Revenue Matrix:
 Category  Laptops  Phones  Tablets  Total
Region                                   
North        3800    3200     1600   8600
South        4500    2900     2100   9500
West         4100       0     1800   5900
Total       12400    6100     5500  24000

Unpivoted Long Format:
   Region Category  Revenue
0  North  Laptops     3800
1  South  Laptops     4500
2   West  Laptops     4100
3  North   Phones     3200
4  South   Phones     2900
5   West   Phones        0
6  North  Tablets     1600
7  South  Tablets     2100
8   West  Tablets     1800

[6]
0s
import pandas as pd

# Project Scenario:
# Rank sales reps within each territory using groupby().transform() and .rank(),
# compute territory revenue share, and assign commission tiers.

sales_team = {
    'Rep_Name': ['Aarav', 'Diya', 'Kabir', 'Sneha', 'Rohan', 'Anika', 'Vikram', 'Meera'],
    'Territory': ['South', 'South', 'South', 'North', 'North', 'North', 'West', 'West'],
    'Monthly_Sales': [85000, 92000, 73000, 64000, 88000, 88000, 55000, 79000]
}

# Tasks:
# 1. Create a DataFrame named `df` from `sales_team`.
df = pd.DataFrame(sales_team)

# 2. Add `'Territory_Total'` using `groupby('Territory')['Monthly_Sales'].transform('sum')`,
#    then calculate `'Territory_Share_Pct'` = `(Monthly_Sales / Territory_Total) * 100`
#    rounded to 1 decimal place.
df['Territory_Total'] = df.groupby('Territory')['Monthly_Sales'].transform('sum')
df['Territory_Share_Pct'] = ((df['Monthly_Sales'] / df['Territory_Total']) * 100).round(1)

# 3. Rank reps within each territory from highest sales to lowest (`method='dense'`, `ascending=False`)
#    and store the integer rank in a column named `'Territory_Rank'`.
df['Territory_Rank'] = (
    df.groupby('Territory')['Monthly_Sales']
    .rank(method='dense', ascending=False)
    .astype(int)
)

# 4. Create a `'Commission_Tier'` column using a custom function with `.apply()`:
#    - 'Platinum' if Monthly_Sales >= 85000
#    - 'Gold' if Monthly_Sales >= 70000
#    - 'Silver' otherwise
#    Sort `df` by ['Territory', 'Territory_Rank'] and print the final table.
def assign_tier(sales):
    if sales >= 85000:
        return 'Platinum'
    elif sales >= 70000:
        return 'Gold'
    else:
        return 'Silver'

df['Commission_Tier'] = df['Monthly_Sales'].apply(assign_tier)
df = df.sort_values(by=['Territory', 'Territory_Rank'])

print(df)
  Rep_Name Territory  Monthly_Sales  Territory_Total  Territory_Share_Pct  \
4    Rohan     North          88000           240000                 36.7   
5    Anika     North          88000           240000                 36.7   
3    Sneha     North          64000           240000                 26.7   
1     Diya     South          92000           250000                 36.8   
0    Aarav     South          85000           250000                 34.0   
2    Kabir     South          73000           250000                 29.2   
7    Meera      West          79000           134000                 59.0   
6   Vikram      West          55000           134000                 41.0   

   Territory_Rank Commission_Tier  
4               1        Platinum  
5               1        Platinum  
3               2          Silver  
1               1        Platinum  
0               2        Platinum  
2               3            Gold  
7               1            Gold  
6               2          Silver  

[7]
0s
import pandas as pd

# Project Scenario:
# Build a modular .pipe() inventory pipeline with a (Warehouse, Category) MultiIndex
# and cross-sectional slicing (.xs) to audit stock health across hubs.

inventory_data = {
    'Warehouse': ['BLR_Hub', 'BLR_Hub', 'BLR_Hub', 'MUM_Hub', 'MUM_Hub', 'DEL_Hub', 'DEL_Hub'],
    'Category': ['Electronics', 'Apparel', 'Home', 'Electronics', 'Apparel', 'Electronics', 'Home'],
    'Stock_Units': [140, 35, 90, 25, 110, 80, 18],
    'Reorder_Level': [50, 40, 60, 45, 50, 50, 30]
}

# Tasks:
# 1. Create a DataFrame named `df` from `inventory_data`.
df = pd.DataFrame(inventory_data)

# 2. Write two pipeline functions to use with `.pipe()`:
#    - `flag_reorder(data)`: adds a boolean column `'Needs_Reorder'` where `Stock_Units < Reorder_Level`
#      and a `'Shortfall'` column equal to `(Reorder_Level - Stock_Units).clip(lower=0)`.
#    - `set_hub_index(data)`: sets `['Warehouse', 'Category']` as a sorted MultiIndex.
def flag_reorder(data):
    data = data.copy()
    data['Needs_Reorder'] = data['Stock_Units'] < data['Reorder_Level']
    data['Shortfall'] = (data['Reorder_Level'] - data['Stock_Units']).clip(lower=0)
    return data

def set_hub_index(data):
    return data.set_index(['Warehouse', 'Category']).sort_index()

# 3. Chain both functions onto `df` using `.pipe()` and store the result in `audit_df`,
#    then print `audit_df`.
audit_df = (
    df.pipe(flag_reorder)
      .pipe(set_hub_index)
)
print("MultiIndex Inventory Audit:\n", audit_df)

# 4. Use `.xs('Electronics', level='Category')` on `audit_df` to inspect Electronics stock
#    across all warehouses and print the slice.
electronics_slice = audit_df.xs('Electronics', level='Category')
print("\nElectronics Cross-Section Across Hubs:\n", electronics_slice)
MultiIndex Inventory Audit:
                        Stock_Units  Reorder_Level  Needs_Reorder  Shortfall
Warehouse Category                                                         
BLR_Hub   Apparel               35             40           True          5
          Electronics          140             50          False          0
          Home                  90             60          False          0
DEL_Hub   Electronics           80             50          False          0
          Home                  18             30           True         12
MUM_Hub   Apparel              110             50          False          0
          Electronics           25             45           True         20

Electronics Cross-Section Across Hubs:
            Stock_Units  Reorder_Level  Needs_Reorder  Shortfall
Warehouse                                                      
BLR_Hub            140             50          False          0
DEL_Hub             80             50          False          0
MUM_Hub             25             45           True         20

[8]
0s
import pandas as pd

# Project Scenario:
# Build a SaaS user cohort retention table showing active user counts and
# retention percentages by signup cohort and months since signup.

activity_logs = {
    'User_ID': [
        'U1', 'U2', 'U3', 'U4',
        'U1', 'U2', 'U3',
        'U1', 'U3',
        'U5', 'U6', 'U7',
        'U5', 'U6',
        'U8', 'U9'
    ],
    'Signup_Month': [
        '2026-01', '2026-01', '2026-01', '2026-01',
        '2026-01', '2026-01', '2026-01',
        '2026-01', '2026-01',
        '2026-02', '2026-02', '2026-02',
        '2026-02', '2026-02',
        '2026-03', '2026-03'
    ],
    'Activity_Month': [
        '2026-01', '2026-01', '2026-01', '2026-01',
        '2026-02', '2026-02', '2026-02',
        '2026-03', '2026-03',
        '2026-02', '2026-02', '2026-02',
        '2026-03', '2026-03',
        '2026-03', '2026-03'
    ]
}

# Tasks:
# 1. Create a DataFrame named `df` from `activity_logs` and convert both `'Signup_Month'`
#    and `'Activity_Month'` to monthly periods using `pd.to_datetime(...).dt.to_period('M')`.
df = pd.DataFrame(activity_logs)
df['Signup_Month'] = pd.to_datetime(df['Signup_Month']).dt.to_period('M')
df['Activity_Month'] = pd.to_datetime(df['Activity_Month']).dt.to_period('M')

# 2. Calculate `'Cohort_Index'` (number of months elapsed since signup) as an integer:
#    `(df['Activity_Month'] - df['Signup_Month']).apply(lambda x: x.n)`.
df['Cohort_Index'] = (df['Activity_Month'] - df['Signup_Month']).apply(lambda x: x.n)

# 3. Group by `['Signup_Month', 'Cohort_Index']`, count unique `'User_ID'`s (`nunique()`),
#    and `.unstack(fill_value=0)` into a cohort count matrix named `cohort_counts`.
cohort_counts = (
    df.groupby(['Signup_Month', 'Cohort_Index'])['User_ID']
    .nunique()
    .unstack(fill_value=0)
)

# 4. Divide every column of `cohort_counts` by column `0` (initial cohort size) using
#    `.div(cohort_counts[0], axis=0) * 100`, round to 1 decimal place into `retention_pct`,
#    and print both `cohort_counts` and `retention_pct`.
retention_pct = cohort_counts.div(cohort_counts[0], axis=0).mul(100).round(1)

print("Active Users by Cohort:\n", cohort_counts)
print("\nRetention Percentage (%):\n", retention_pct)
Active Users by Cohort:
 Cohort_Index  0  1  2
Signup_Month         
2026-01       4  3  2
2026-02       3  2  0
2026-03       2  0  0

Retention Percentage (%):
 Cohort_Index      0     1     2
Signup_Month                   
2026-01       100.0  75.0  50.0
2026-02       100.0  66.7   0.0
2026-03       100.0   0.0   0.0

[9]
0s
import pandas as pd
import numpy as np

# Project Scenario:
# Score e-commerce customers on Recency, Frequency, and Monetary value using pd.qcut(),
# then assign customer segments using vectorized conditions.

rfm_data = {
    'Customer_ID': ['C01', 'C02', 'C03', 'C04', 'C05', 'C06', 'C07', 'C08', 'C09'],
    'Recency_Days': [4, 45, 12, 90, 7, 30, 65, 18, 3],
    'Frequency': [14, 3, 9, 1, 11, 5, 2, 7, 16],
    'Monetary': [18500, 3200, 11200, 950, 15400, 6100, 2100, 8900, 22000]
}

# Tasks:
# 1. Create a DataFrame named `df` from `rfm_data`.
df = pd.DataFrame(rfm_data)

# 2. Create 3-tier quantile scores (1 to 3) using `pd.qcut(..., q=3, labels=...)`:
#    - `'R_Score'`: based on `'Recency_Days'` with labels `[3, 2, 1]` (fewer days since last order = higher score!).
#    - `'F_Score'`: based on `'Frequency'` with labels `[1, 2, 3]`.
#    - `'M_Score'`: based on `'Monetary'` with labels `[1, 2, 3]`.
#    Convert all three score columns to integers (`.astype(int)`).
df['R_Score'] = pd.qcut(df['Recency_Days'], q=3, labels=[3, 2, 1]).astype(int)
df['F_Score'] = pd.qcut(df['Frequency'], q=3, labels=[1, 2, 3]).astype(int)
df['M_Score'] = pd.qcut(df['Monetary'], q=3, labels=[1, 2, 3]).astype(int)

# 3. Create `'RFM_Total'` as the sum of `'R_Score'`, `'F_Score'`, and `'M_Score'`.
df['RFM_Total'] = df['R_Score'] + df['F_Score'] + df['M_Score']

# 4. Assign a `'Segment'` column using `np.select()`:
#    - `'VIP Champions'` if `RFM_Total >= 8`
#    - `'Loyal Regulars'` if `RFM_Total >= 5`
#    - `'At-Risk / New'` otherwise (default)
#    Sort `df` by `'RFM_Total'` descending and print the result.
conditions = [
    df['RFM_Total'] >= 8,
    df['RFM_Total'] >= 5
]
choices = ['VIP Champions', 'Loyal Regulars']
df['Segment'] = np.select(conditions, choices, default='At-Risk / New')

df = df.sort_values(by='RFM_Total', ascending=False)
print(df)
  Customer_ID  Recency_Days  Frequency  Monetary  R_Score  F_Score  M_Score  \
0         C01             4         14     18500        3        3        3   
4         C05             7         11     15400        3        3        3   
8         C09             3         16     22000        3        3        3   
5         C06            30          5      6100        2        2        2   
2         C03            12          9     11200        2        2        2   
7         C08            18          7      8900        2        2        2   
1         C02            45          3      3200        1        1        1   
3         C04            90          1       950        1        1        1   
6         C07            65          2      2100        1        1        1   

   RFM_Total         Segment  
0          9   VIP Champions  
4          9   VIP Champions  
8          9   VIP Champions  
5          6  Loyal Regulars  
2          6  Loyal Regulars  
7          6  Loyal Regulars  
1          3   At-Risk / New  
3          3   At-Risk / New  
6          3   At-Risk / New  

[10]
0s
import pandas as pd

# Project Scenario:
# Analyze an A/B checkout experiment using pd.crosstab() for conversion rates
# and groupby().agg() for revenue per visitor across variants and devices.

ab_sessions = {
    'Session_ID': ['S01', 'S02', 'S03', 'S04', 'S05', 'S06', 'S07', 'S08', 'S09', 'S10', 'S11', 'S12'],
    'Variant': [
        'Control_A', 'Control_A', 'Control_A', 'Control_A', 'Control_A', 'Control_A',
        'Variant_B', 'Variant_B', 'Variant_B', 'Variant_B', 'Variant_B', 'Variant_B'
    ],
    'Device': [
        'Mobile', 'Mobile', 'Mobile', 'Desktop', 'Desktop', 'Desktop',
        'Mobile', 'Mobile', 'Mobile', 'Desktop', 'Desktop', 'Desktop'
    ],
    'Converted': [0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1],
    'Order_Value': [0, 1400, 0, 2200, 0, 0, 1650, 1500, 0, 2400, 2100, 1950]
}

# Tasks:
# 1. Create a DataFrame named `df` from `ab_sessions`.
df = pd.DataFrame(ab_sessions)

# 2. Use `pd.crosstab(df['Variant'], df['Converted'], normalize='index') * 100`
#    rounded to 1 decimal place to compute conversion rate percentages (`conv_rates`),
#    and print `conv_rates`.
conv_rates = (pd.crosstab(df['Variant'], df['Converted'], normalize='index') * 100).round(1)
print("Conversion Rate Breakdown (%):\n", conv_rates)

# 3. Group `df` by `['Variant', 'Device']` and use `.agg()` to calculate:
#    - `Sessions`: count of `'Session_ID'`
#    - `Conversions`: sum of `'Converted'`
#    - `Total_Revenue`: sum of `'Order_Value'`
#    - `Rev_Per_Session`: mean of `'Order_Value'` (rounded to 1 decimal place)
summary = df.groupby(['Variant', 'Device']).agg(
    Sessions=('Session_ID', 'count'),
    Conversions=('Converted', 'sum'),
    Total_Revenue=('Order_Value', 'sum'),
    Rev_Per_Session=('Order_Value', 'mean')
)
summary['Rev_Per_Session'] = summary['Rev_Per_Session'].round(1)

# 4. Add a `'Conv_Rate_Pct'` column to the grouped summary equal to
#    `(Conversions / Sessions * 100).round(1)` and print the summary table.
summary['Conv_Rate_Pct'] = (summary['Conversions'] / summary['Sessions'] * 100).round(1)
print("\nVariant & Device Performance Summary:\n", summary)
Conversion Rate Breakdown (%):
 Converted     0     1
Variant              
Control_A  66.7  33.3
Variant_B  16.7  83.3

Variant & Device Performance Summary:
                    Sessions  Conversions  Total_Revenue  Rev_Per_Session  \
Variant   Device                                                           
Control_A Desktop         3            1           2200            733.3   
          Mobile          3            1           1400            466.7   
Variant_B Desktop         3            3           6450           2150.0   
          Mobile          3            2           3150           1050.0   

                   Conv_Rate_Pct  
Variant   Device                  
Control_A Desktop           33.3  
          Mobile            33.3  
Variant_B Desktop          100.0  
          Mobile            66.7  

[11]
0s
import pandas as pd
import numpy as np

# Project Scenario:
# Interpolate missing IoT temperature readings and join irregular door-open events
# to the nearest prior sensor reading using pd.merge_asof().

sensor_logs = {
    'Timestamp': [
        '2026-04-01 08:00:00', '2026-04-01 08:05:00', '2026-04-01 08:10:00',
        '2026-04-01 08:15:00', '2026-04-01 08:20:00', '2026-04-01 08:25:00'
    ],
    'Temp_C': [2.0, np.nan, 2.8, 3.2, np.nan, 4.4]
}

door_events = {
    'Event_Time': [
        '2026-04-01 08:03:30',
        '2026-04-01 08:12:45',
        '2026-04-01 08:22:10'
    ],
    'Door_ID': ['Bay_1', 'Bay_2', 'Bay_1']
}

# Tasks:
# 1. Create `sensors_df` and `events_df`, convert `'Timestamp'` and `'Event_Time'`
#    using `pd.to_datetime()`, and sort both DataFrames ascending by their timestamp column.
sensors_df = pd.DataFrame(sensor_logs)
events_df = pd.DataFrame(door_events)

sensors_df['Timestamp'] = pd.to_datetime(sensors_df['Timestamp'])
events_df['Event_Time'] = pd.to_datetime(events_df['Event_Time'])

sensors_df = sensors_df.sort_values('Timestamp')
events_df = events_df.sort_values('Event_Time')

# 2. Fill the missing `NaN` values in `sensors_df['Temp_C']` using linear interpolation
#    (`.interpolate(method='linear')`) and round to 2 decimal places.
sensors_df['Temp_C'] = sensors_df['Temp_C'].interpolate(method='linear').round(2)

# 3. Use `pd.merge_asof()` with `direction='backward'` and `tolerance=pd.Timedelta('5min')`
#    to match each row in `events_df` (`left_on='Event_Time'`) with the most recent reading
#    in `sensors_df` (`right_on='Timestamp'`). Store the result in `merged_events`.
merged_events = pd.merge_asof(
    events_df,
    sensors_df,
    left_on='Event_Time',
    right_on='Timestamp',
    direction='backward',
    tolerance=pd.Timedelta('5min')
)

# 4. Add a `'Minutes_Since_Reading'` column showing how many minutes elapsed between
#    `'Timestamp'` and `'Event_Time'` (rounded to 2 decimal places), then print `merged_events`.
merged_events['Minutes_Since_Reading'] = (
    (merged_events['Event_Time'] - merged_events['Timestamp']).dt.total_seconds() / 60
).round(2)

print(merged_events)
           Event_Time Door_ID           Timestamp  Temp_C  \
0 2026-04-01 08:03:30   Bay_1 2026-04-01 08:00:00     2.0   
1 2026-04-01 08:12:45   Bay_2 2026-04-01 08:10:00     2.8   
2 2026-04-01 08:22:10   Bay_1 2026-04-01 08:20:00     3.8   

   Minutes_Since_Reading  
0                   3.50  
1                   2.75  
2                   2.17  

[12]
0s
print(df)
           Ticker  Close_Price  Daily_Return_Pct  SMA_3  Rolling_Vol_3  \
Date                                                                     
2026-05-01   TECH        150.0               NaN    NaN            NaN   
2026-05-04   TECH        153.0              2.00    NaN            NaN   
2026-05-05   TECH        151.5             -0.98  151.5           1.50   
2026-05-06   TECH        157.5              3.96  154.0           3.12   
2026-05-07   TECH        162.0              2.86  157.0           5.27   
2026-05-08   TECH        159.0             -1.85  159.5           2.29   
2026-05-11   TECH        165.0              3.77  162.0           3.00   

             EMA_3  Cum_Return_Pct  
Date                                
2026-05-01  150.00             0.0  
2026-05-04  151.50             2.0  
2026-05-05  151.50             1.0  
2026-05-06  154.50             5.0  
2026-05-07  158.25             8.0  
2026-05-08  158.62             6.0  
2026-05-11  161.81            10.0  

[ ]
s2[s2>1]


[ ]
# logical operation: and, or, not
# and operation and=&
s2[(s2>0.5)&(s2<2)]


[ ]
# or operation or=|
# for or operation, we need to use |, or=|
s2[(s2>0.5)|(s2<2)]



[ ]
# not operation,not=~
s2[~(s2>1)]


[ ]
# modifying the series
s2["mango"]=2.8

[ ]
s2["mango"]
np.float64(2.8)

[ ]
s2


[ ]
'''
​1. Creating and Naming a Series

​Basic Series: Created using pd.Series([list_of_values]) which defaults to integer indices starting from 0.
​Mixed Data Types: If you mix data types (like numbers and a string 'abc'), Pandas converts the entire series dtype to object.
​Naming a Series: Use .name = "name_here" to name the series, which replaces the default header in the output display.

​2. Basic Indexing and Slicing (Integer-based)

​Single Element: s[0] fetches the value at index position 0.
​Range Slicing: s[0:2] gets values from index 0 up to (but not including) index 2.
​Negative Slicing & Steps:
​Default step is +1.
​To slice backwards, you must specify a negative step, like s[-1:-4:-1] (starts at -1, moves backward, stops before -4).

​3. Location-Based Indexing (iloc)

​Position-Only: s.iloc[3] uses integer position (location) rather than label names.
​Multiple Positions: s.iloc[[1, 3, 4]] fetches specific positions (must be provided in ascending order to avoid errors).
​Negative Positions: s.iloc[[-1, -3, -5]] works with negative positions to fetch items from the end.

​4. Customizing Indices & Label-Based Indexing (loc)

​Custom Index Labels: Assign custom strings to your index using s.index = ["label1", "label2", ...].
​Accessing by Label: s['grapes'] fetches the value associated with that specific text label.
​Label Slicing Rule: Unlike standard integer slicing where the end value is excluded, label-based slicing includes the end label (e.g., s['grapes':'strawberry'] includes strawberry).

​5. Conditional Selection & Logical Operators

​Filtering Conditions: s2[s2 > 1] filters and returns only items matching the condition.
​Logical AND (&): s2[(s2 > 0.5) & (s2 < 2)] — both conditions must be true.
​Logical OR (|): s2[(s2 > 0.5) | (s2 < 2)] — either condition can be true.
​Logical NOT (~): s2[~(s2 > 1)] — inverts the condition (returns items where the condition is false).
​Modifying Data: You can update a specific value directly using its label, like s2["mango"] = 2.8.
'''
print("s|s2")
s|s2

[ ]
s2[s|s2]


[ ]
# difference between in loc and loc
# .loc uses label names and includes the end label ('strawberry')
s.loc["grapes":"strawberry"]   # returns 'grapes' (30), 'orange' (40), 'strawberry' (50)

# .iloc uses integer positions and stops before position 4 (0, 1, 2, 3)
s.iloc[2:4]                    # returns position 2 ('grapes': 30) and position 3 ('orange': 40)


[ ]
# .loc includes row label 2 and selects named columns
df.loc[1:2, ["Age", "Dept"]]   # rows 1 and 2; columns 'Age' and 'Dept'

# .iloc excludes row position 3 (stops at 2) and slices columns by position :3 (0, 1, 2)
df.iloc[1:3, :3]               # rows 1 and 2; first 3 columns ('Name', 'Age', 'Dept')


[ ]
!pip install numpy
Requirement already satisfied: numpy in /usr/local/lib/python3.13/dist-packages (2.4.6)

[ ]
import numpy as np

[ ]
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]
}

[ ]
data
{'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Alice'],
 'Age': [25, 30, 35, nan, 29, 25],
 'Department': ['HR', 'IT', 'Finance', 'IT', 'HR', 'HR'],
 'Salary': [50000, 60000, 70000, 62000, nan, 50000]}

[ ]
import pandas as pd
import numpy as np

[ ]
df = pd.DataFrame(data)

[ ]
df


[ ]
df.head(2)# default value of head would be as the length of the item


[ ]
df.tail(3)# default value of tile would be as the length of the item


[ ]
#loc and iloc
df.iloc[1:3]


[ ]
df.loc[1:2,["Age","Department"]]
# if you want only two or three or one specific columns, then we can use loc in this way
# difference between iloc and loc where I loc, the ending value will not be included in loc ending value will be included


[ ]
df.iloc[1:3,:3]
# if you need to do as like loc using, iloc in this way, we can do


[ ]
df["Age"]


[ ]
df[["Age","Department"]]


[ ]
df.drop("Age",axis=1)
# just for the axis for Row to be removed 1 and for column to be removed 0


[ ]
df


[ ]
df#df.drop("Age",axis=1,inplace=True),# I used inplace=True for that reason. The original value of age also disappeared.


[ ]
df.shape
(6, 4)

[ ]
df.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 6 entries, 0 to 5
Data columns (total 4 columns):
 #   Column      Non-Null Count  Dtype  
---  ------      --------------  -----  
 0   Name        6 non-null      object 
 1   Age         5 non-null      float64
 2   Department  6 non-null      object 
 3   Salary      5 non-null      float64
dtypes: float64(2), object(2)
memory usage: 324.0+ bytes

[ ]
df["Age"] = [25, 30, 35, np.nan, 29, 25]

[ ]
df# as I deleted age column by using inplace=True by using above thing, we can add it again in the original table also


[ ]
df.describe()# describe function only used for float or integer


[ ]
df["Salary"]


[ ]
# Broadcasting, numpy function
# to increase the salary by 500 for each
df["Salary"]=df["Salary"]+500

[ ]
df


[ ]
# renaming the columns
df.rename(columns={"Department":"Dept"},inplace= True)

[ ]
df


[ ]
df["Salary"]. unique()
array([50500., 60500., 70500., 62500.,    nan])

[ ]
df["Dept"]. unique()
array(['HR', 'IT', 'Finance'], dtype=object)

[ ]
df["Dept"]. value_counts()


[ ]
df["Promoted salaries"] = df["Salary"]*10
# to create a new column with an additional information to be add conditions

[ ]
df


[ ]
# Data cleaning
df.isnull()


[ ]
df.isnull().sum()


[ ]
# na means null values, dropping all the null values
df.dropna()


[ ]
df
# while dropping Null, we didn't used inplace=True for that reason, original data is not touch


[ ]
df.dropna(how="any")# any row that have any null value


[ ]
df.dropna(how="all")# if all the values in the row is null value, then the row will be dropped or deleted


[ ]
# fill the missing value
df.fillna(0)


[ ]
df["Age"].fillna(df["Age"].mean())


[ ]
df["Salary"].fillna(df["Salary"].median())


[ ]
# forward, fill method, if first value is Null, then its remains same
df["Age"].fillna(method="ffill")


[ ]
# backward fill method, if last value is null, then it remains same
df["Age"].fillna(method="bfill")


[ ]
df


[ ]
df["Name"]= df["Name"].replace("Charlie","Champu")
df


[ ]
df


[ ]
# duplicate
df_dup=df[df.duplicated(keep="first")]
df_dup



[ ]
df_dup=df[df.duplicated(keep="last")]
df_dup


[ ]
df=df.drop_duplicates()

[ ]
df


[ ]
# invalid values
# Lambda->python
df.loc[:, "Promoted salaries"] = df["Promoted salaries"].apply(lambda x: x / 10 if x > 6500 else x)

[ ]
df


[ ]
# name = "alice_fernandes"# only used when we have underscore or other thing in the name, like special characters
# df[["first_name", "last_name"]] = df["name"].str.split("_", expand=True)

[ ]
# apply and lambda
def multiplying_age(x):
    return x * 2

df["Age"] = df["Age"].apply(multiplying_age)
df


[ ]
df["Age"] = df["Age"].apply(lambda x:x/2)
df


[ ]
# Joins and Merges

department_info = {
    "Dept": ["HR", "IT", "Finance"],
    "Location": ["New York", "San Francisco", "Chicago"],
    "Manager": ["Laura", "Steve", "Nina"]
}

[ ]
df2=pd.DataFrame(department_info)

[ ]
df2


[ ]
# concat
pd.concat([df,df2])


[ ]
pd.concat([df,df2],axis=1)


[ ]
pd.merge(df, df2 ,on= "Dept")


[ ]
# importing file, like we need to copy the path after uploading in the file in Google collab
import pandas as pd

df = pd.read_csv("data.csv")
print(df.head())

New section

[ ]
df.shape

[ ]
df.info()

[ ]
df['Date']=pd.to_datetime(df['Date'])

[ ]
df.info()

[ ]
# '''
# Here is a complete, well-organized operational summary of all the Pandas techniques and syntax shown across your notebook screenshots, categorized by function.

# ​1. DataFrame Creation & Basic Inspection

# ​pd.DataFrame(data) — Converts a Python dictionary into a Pandas DataFrame.
# ​df.head(n) — Views the top n rows of the DataFrame (default is 5).
# ​df.tail(n) — Views the bottom n rows of the DataFrame (default is 5).
# ​df.shape — Returns the tuple (rows, columns) representing the size of the DataFrame.
# ​df.info() — Prints a concise summary including column names, non-null counts, and data types.

# ​2. Selection & Slicing (loc vs iloc)

# ​df["Column_Name"] — Selects a single column as a Pandas Series.
# ​df.iloc[1:3] — Integer-based row slicing (selects rows at positions 1 and 2; upper bound excluded).
# ​df.iloc[1:3, :3] — Integer-based row and column slicing (selects rows 1 to 2 and columns 0 to 2).
# ​df.loc[1:2, ["Age", "Dept"]] — Label-based slicing (selects rows with index labels 1 through 2 and specific named columns; upper bound included).

# ​3. Modifying Columns & Vectorized Math

# ​df.drop("Age", axis=1) — Temporarily drops a column (axis=1 indicates columns).
# ​df.drop("Age", axis=1, inplace=True) — Permanently drops a column by modifying the original DataFrame in place.
# ​df["Age"] = [...] — Creates a new column or overwrites an existing column.
# ​df["Salary"] = df["Salary"] + 500 — Broadcasting: Adds a scalar value (+500) to every row in a column.
# ​df["Promoted salaries"] = df["Salary"] * 10 — Creates a computed column by performing element-wise math.
# ​df.rename(columns={"Department": "Dept"}, inplace=True) — Renames specific columns using a dictionary mapping.

# ​4. Summary Statistics & Value Counting

# ​df.describe() — Generates descriptive statistics (count, mean, std, min, 25%, 50%, 75%, max) for all numerical columns.
# ​df["Dept"].unique() — Returns an array of all unique values present in a column.
# ​df["Dept"].value_counts() — Counts the frequency/occurrences of each unique value in a column.

# ​5. Handling Missing Data (NaN)

# ​df.isnull().sum() — Counts total missing (NaN) values for each column.
# ​df.dropna() / df.dropna(how="any") — Drops any row that contains at least one missing value.
# ​df.dropna(how="all") — Drops rows only if all values in that row are missing.
# ​df.fillna(0) — Fills all missing (NaN) values across the DataFrame with 0.
# ​df["Salary"].fillna(df["Salary"].median()) — Imputes missing values in a column using that column's median.
# ​df["Age"].fillna(method="ffill") — Forward Fill: Propagates the last valid non-null value forward to fill the missing slot.
# ​df["Age"].fillna(method="bfill") — Backward Fill: Uses the next valid non-null value to fill the missing slot.

# ​6. Data Cleaning & Duplicates

# ​df["Name"].replace("Charlie", "Champu") — Replaces specific cell values with a new value.
# ​df.duplicated(keep="first") — Returns a Boolean mask identifying duplicate rows.
# ​df[df.duplicated()] — Filters and displays only the duplicate rows in the DataFrame.
# '''

[ ]
import numpy as np

# Project Scenario:
# Process a 3x4 satellite temperature grid (in Celsius), convert it to Fahrenheit,
# and compute key summary statistics using vectorized NumPy operations.

raw_grid = [
    [24.5, 25.0, 26.2, 23.8],
    [27.1, 28.4, 29.0, 26.5],
    [22.0, 23.1, 24.8, 25.6]
]
# Tasks:
# 1. Convert `raw_grid` into a 2D NumPy array named `temp_c`.
temp_c = np.array(raw_grid)

# 2. Print the shape (rows, columns) and total number of elements (`size`) of `temp_c`.
print("Grid Shape:", temp_c.shape)
print("Total Readings:", temp_c.size)

# 3. Convert `temp_c` to Fahrenheit using the formula: F = (C * 1.8) + 32.
#    Store the result in `temp_f` and round it to 1 decimal place.
temp_f = np.round((temp_c * 1.8) + 32, 1)

# 4. Print `temp_f`, the overall mean Fahrenheit temperature, and the maximum Fahrenheit temperature.
print("\nTemperature Grid (F):\n", temp_f)
print("Mean Temp (F):", round(np.mean(temp_f), 2))
print("Max Temp (F):", np.max(temp_f))
Grid Shape: (3, 4)
Total Readings: 12

Temperature Grid (F):
 [[76.1 77.  79.2 74.8]
 [80.8 83.1 84.2 79.7]
 [71.6 73.6 76.6 78.1]]
Mean Temp (F): 77.9
Max Temp (F): 84.2

[13]
0s
import numpy as np

# Project Scenario:
# Convert hourly solar panel power readings (kW) into a 2D NumPy array,
# inspect array properties, and compute vectorized energy & revenue metrics.

# Rows = 5 Solar Panels (P1 to P5), Columns = 4 Peak Hours (10 AM to 1 PM)
raw_kw_readings = [
    [4.2, 4.8, 5.1, 4.5],
    [3.9, 4.5, 4.9, 4.3],
    [4.5, 5.0, 5.3, 4.7],
    [3.6, 4.1, 4.4, 3.9],
    [4.1, 4.7, 5.0, 4.4]
]

# Tasks:
# 1. Convert `raw_kw_readings` into a 2D NumPy array named `power_grid` (dtype=float)
#    and print its `.shape`, `.ndim`, `.size`, and `.dtype`.
power_grid = np.array(raw_kw_readings, dtype=float)
print(f"Shape: {power_grid.shape}, Dimensions: {power_grid.ndim}, Size: {power_grid.size}, Dtype: {power_grid.dtype}")

# 2. Since each column represents 1 hour, energy in kWh equals kW * 1.
#    Compute a `revenue_grid` array by multiplying `power_grid` by 6.5 (₹6.5 per kWh)
#    and print `revenue_grid`.
revenue_grid = np.round(power_grid * 6.5, 2)
print("\nHourly Revenue per Panel (INR):\n", revenue_grid)

# 3. Calculate and print:
#    - `panel_totals`: total kWh generated by each panel across all 4 hours (`axis=1`)
#    - `hourly_avg`: average kW generated across all 5 panels for each hour (`axis=0`)
panel_totals = np.sum(power_grid, axis=1)
hourly_avg = np.round(np.mean(power_grid, axis=0), 2)

print("\nTotal kWh per Panel (axis=1):", panel_totals)
print("Average kW per Hour (axis=0):", hourly_avg)

# 4. Compute the overall total energy generated (`np.sum(power_grid)`) and overall revenue
#    (`np.sum(revenue_grid)`), rounded to 2 decimal places.
total_energy = round(float(np.sum(power_grid)), 2)
total_revenue = round(float(np.sum(revenue_grid)), 2)
print(f"\nOverall Generation: {total_energy} kWh | Total Revenue: ₹{total_revenue}")
Shape: (5, 4), Dimensions: 2, Size: 20, Dtype: float64

Hourly Revenue per Panel (INR):
 [[27.3  31.2  33.15 29.25]
 [25.35 29.25 31.85 27.95]
 [29.25 32.5  34.45 30.55]
 [23.4  26.65 28.6  25.35]
 [26.65 30.55 32.5  28.6 ]]

Total kWh per Panel (axis=1): [18.6 17.6 19.5 16.  18.2]
Average kW per Hour (axis=0): [4.06 4.62 4.94 4.36]

Overall Generation: 89.9 kWh | Total Revenue: ₹584.35

[14]
0s
import numpy as np

# Project Scenario:
# Slice a 4x5 grayscale image matrix, extract bright pixels using boolean masking,
# and clean dark background noise in-place.

image_patch = np.array([
    [12,  45, 180, 210,  30],
    [25, 130, 240, 255,  40],
    [18, 160, 195, 220,  35],
    [10,  48, 110, 145,  20]
])

# Tasks:
# 1. Extract the inner 2x3 center crop (rows 1 to 2, columns 1 to 3 inclusive)
#    into a variable named `center_crop` and print it.
center_crop = image_patch[1:3, 1:4]
print("Center 2x3 Crop:\n", center_crop)

# 2. Using boolean indexing on `image_patch`, extract all pixel values greater than 200
#    into a 1D array named `overexposed_pixels` and print both the array and its count.
overexposed_pixels = image_patch[image_patch > 200]
print("\nOverexposed Pixels (> 200):", overexposed_pixels)
print("Overexposed Count:", overexposed_pixels.size)

# 3. Create a copy of `image_patch` named `cleaned_patch` and set all pixels with intensity
#    less than 50 to 0 using boolean masking, then print `cleaned_patch`.
cleaned_patch = image_patch.copy()
cleaned_patch[cleaned_patch < 50] = 0
print("\nCleaned Image Patch:\n", cleaned_patch)

# 4. Calculate and print the column-wise mean (`axis=0`) and row-wise max (`axis=1`) of `cleaned_patch`.
print("\nColumn-wise Mean (axis=0):", np.mean(cleaned_patch, axis=0))
print("Row-wise Max (axis=1):", np.max(cleaned_patch, axis=1))
Center 2x3 Crop:
 [[130 240 255]
 [160 195 220]]

Overexposed Pixels (> 200): [210 240 255 220]
Overexposed Count: 4

Cleaned Image Patch:
 [[  0   0 180 210   0]
 [  0 130 240 255   0]
 [  0 160 195 220   0]
 [  0   0 110 145   0]]

Column-wise Mean (axis=0): [  0.    72.5  181.25 207.5    0.  ]
Row-wise Max (axis=1): [210 255 220 145]

[15]
0s
import numpy as np

# Project Scenario:
# Standardize (Z-score) and normalize (Min-Max) a 5x3 housing feature matrix
# across columns using vectorized NumPy broadcasting.

# Columns: [Area_SqFt, Bedrooms, Distance_KM]
housing_features = np.array([
    [1200, 2,  5.0],
    [1800, 3, 12.0],
    [2400, 4,  8.5],
    [1500, 2, 15.0],
    [2100, 3,  4.5]
], dtype=float)

# Tasks:
# 1. Compute the column-wise mean (`col_mean`, shape `(3,)`) and column-wise standard
#    deviation (`col_std`, shape `(3,)`) of `housing_features` (`axis=0`) and print both.
col_mean = housing_features.mean(axis=0)
col_std = housing_features.std(axis=0)

print("Column Means:", np.round(col_mean, 2))
print("Column Stds :", np.round(col_std, 2))

# 2. Apply Z-score standardization using broadcasting:
#    `z_scaled = (housing_features - col_mean) / col_std`
#    Round to 3 decimal places and print `z_scaled`.
z_scaled = np.round((housing_features - col_mean) / col_std, 3)
print("\nZ-Score Standardized Features:\n", z_scaled)

# 3. Verify that the column means of `z_scaled` are ~0 (`np.round(z_scaled.mean(axis=0), 2)`)
#    and column standard deviations are ~1 (`np.round(z_scaled.std(axis=0), 2)`).
print("\nVerified Z-Scaled Means:", np.round(z_scaled.mean(axis=0), 2))
print("Verified Z-Scaled Stds :", np.round(z_scaled.std(axis=0), 2))

# 4. Compute Min-Max normalization to scale every column into `[0, 1]`:
#    `minmax_scaled = (housing_features - col_min) / (col_max - col_min)`
#    Round to 3 decimal places and print `minmax_scaled`.
col_min = housing_features.min(axis=0)
col_max = housing_features.max(axis=0)
minmax_scaled = np.round((housing_features - col_min) / (col_max - col_min), 3)
print("\nMin-Max Normalized Features [0, 1]:\n", minmax_scaled)
Column Means: [1800.     2.8    9. ]
Column Stds : [424.26   0.75   4.04]

Z-Score Standardized Features:
 [[-1.414 -1.069 -0.991]
 [ 0.     0.267  0.743]
 [ 1.414  1.604 -0.124]
 [-0.707 -1.069  1.486]
 [ 0.707  0.267 -1.115]]

Verified Z-Scaled Means: [ 0.  0. -0.]
Verified Z-Scaled Stds : [1. 1. 1.]

Min-Max Normalized Features [0, 1]:
 [[0.    0.    0.048]
 [0.5   0.5   0.714]
 [1.    1.    0.381]
 [0.25  0.    1.   ]
 [0.75  0.5   0.   ]]

[16]
0s
import numpy as np

# Project Scenario:
# Reshape a 1D stream of conveyor weight readings into structured batches,
# combine shift matrices with vstack/hstack, and split into shift segments.

raw_stream = np.array([10.2, 11.5, 9.8, 12.1, 10.9, 11.8, 13.0, 12.4, 11.1, 10.5, 12.8, 13.2])

# Tasks:
# 1. Reshape `raw_stream` (12 elements) into a 2D matrix `shift_matrix` of shape `(4, 3)`
#    (4 shifts x 3 sensors) and print `shift_matrix` and its `.shape`.
shift_matrix = raw_stream.reshape(4, 3)
print("Shift Matrix (4x3):\n", shift_matrix)
print("Shift Matrix Shape:", shift_matrix.shape)

# 2. Also reshape `raw_stream` into a 3D tensor `batch_tensor` of shape `(2, 2, 3)`
#    (2 batches x 2 shifts x 3 sensors) using `-1` for automatic dimension inference
#    (`raw_stream.reshape(2, 2, -1)`), and print its `.shape`.
batch_tensor = raw_stream.reshape(2, 2, -1)
print("\n3D Batch Tensor Shape:", batch_tensor.shape)

# 3. Given a `calibration_row = np.array([[10.0, 10.0, 10.0]])` and a
#    `shift_ids = np.array([[101], [102], [103], [104], [105]])`:
#    - Vertically stack `calibration_row` on top of `shift_matrix` using `np.vstack()`
#      into `combined_rows` (shape `(5, 3)`).
#    - Horizontally stack `shift_ids` onto the left of `combined_rows` using `np.hstack()`
#      into `labeled_table` (shape `(5, 4)`) and print `labeled_table`.
calibration_row = np.array([[10.0, 10.0, 10.0]])
shift_ids = np.array([[101], [102], [103], [104], [105]])

combined_rows = np.vstack((calibration_row, shift_matrix))
labeled_table = np.hstack((shift_ids, combined_rows))
print("\nLabeled Table (ID + Calibration + Shifts):\n", labeled_table)

# 4. Split `shift_matrix` (shape `(4, 3)`) into 2 equal top/bottom halves using `np.vsplit(shift_matrix, 2)`
#    and print the first half (`morning_shifts`).
morning_shifts, evening_shifts = np.vsplit(shift_matrix, 2)
print("\nMorning Shifts (First Half):\n", morning_shifts)
Shift Matrix (4x3):
 [[10.2 11.5  9.8]
 [12.1 10.9 11.8]
 [13.  12.4 11.1]
 [10.5 12.8 13.2]]
Shift Matrix Shape: (4, 3)

3D Batch Tensor Shape: (2, 2, 3)

Labeled Table (ID + Calibration + Shifts):
 [[101.   10.   10.   10. ]
 [102.   10.2  11.5   9.8]
 [103.   12.1  10.9  11.8]
 [104.   13.   12.4  11.1]
 [105.   10.5  12.8  13.2]]

Morning Shifts (First Half):
 [[10.2 11.5  9.8]
 [12.1 10.9 11.8]]

[17]
0s
import numpy as np

# Project Scenario:
# Run a 10,000-trial Monte Carlo simulation of daily net profit under uncertain
# customer demand and shipping costs using vectorized NumPy random sampling.

# Business Constants
UNIT_PRICE = 650.0       # Selling price per unit (INR)
UNIT_COST = 310.0        # Manufacturing cost per unit (INR)
FIXED_OVERHEAD = 18000.0 # Daily warehouse & staff overhead (INR)
N_SIMULATIONS = 10000

# Tasks:
# 1. Initialize a reproducible random generator with `rng = np.random.default_rng(seed=42)`.
rng = np.random.default_rng(seed=42)

# 2. Simulate `N_SIMULATIONS` daily unit demands using `rng.normal(loc=500, scale=80, size=N_SIMULATIONS)`,
#    clip negative/unrealistic demand to `[200, 900]` using `np.clip()`, and round to integers (`simulated_demand`).
raw_demand = rng.normal(loc=500, scale=80, size=N_SIMULATIONS)
simulated_demand = np.round(np.clip(raw_demand, 200, 900)).astype(int)

# 3. Simulate `N_SIMULATIONS` daily shipping rates per unit using `rng.uniform(low=40.0, high=65.0, size=N_SIMULATIONS)`
#    into `shipping_per_unit`.
shipping_per_unit = rng.uniform(low=40.0, high=65.0, size=N_SIMULATIONS)

# 4. Compute the 1D array `daily_profit` across all 10,000 trials:
#    `daily_profit = simulated_demand * (UNIT_PRICE - UNIT_COST - shipping_per_unit) - FIXED_OVERHEAD`
#    Then print:
#    - Mean expected daily profit (`np.mean(daily_profit)`)
#    - 5th and 95th percentile profit bounds (`np.percentile(daily_profit, [5, 95])`)
#    - Probability (%) of achieving profit >= 150,000 (`np.mean(daily_profit >= 150000) * 100`)
daily_profit = simulated_demand * (UNIT_PRICE - UNIT_COST - shipping_per_unit) - FIXED_OVERHEAD

mean_profit = np.mean(daily_profit)
p5, p95 = np.percentile(daily_profit, [5, 95])
prob_target = np.mean(daily_profit >= 150000) * 100

print(f"Expected Daily Profit : ₹{mean_profit:,.2f}")
print(f"90% Confidence Range  : ₹{p5:,.2f} to ₹{p95:,.2f}")
print(f"Chance of >= ₹1.5L    : {prob_target:.2f}%")
Expected Daily Profit : ₹125,474.18
90% Confidence Range  : ₹86,998.38 to ₹164,303.38
Chance of >= ₹1.5L    : 14.68%

[18]
0s
import numpy as np

# Project Scenario:
# Use matrix multiplication (@) and linear system solving (np.linalg.solve)
# to compute expected asset returns and solve portfolio allocation equations.

# Quarterly return (%) matrix: Rows = 3 Scenarios (Bull, Base, Bear), Columns = 3 Assets (Stocks, Bonds, Gold)
returns_matrix = np.array([
    [12.0,  3.0,  2.0],   # Bull market
    [ 6.0,  4.0,  5.0],   # Base case
    [-4.0,  5.0,  9.0]    # Bear market
], dtype=float)

# Portfolio allocation weights: [50% Stocks, 30% Bonds, 20% Gold]
weights = np.array([0.50, 0.30, 0.20])

# Tasks:
# 1. Compute the expected portfolio return (%) for each of the 3 market scenarios
#    using matrix-vector multiplication (`returns_matrix @ weights`) into `scenario_returns`,
#    and print `scenario_returns`.
scenario_returns = returns_matrix @ weights
print("Scenario Portfolio Returns (%):", scenario_returns)

# 2. Given scenario probabilities `probs = np.array([0.25, 0.50, 0.25])`, compute the
#    single probability-weighted expected return (`np.dot(probs, scenario_returns)`)
#    rounded to 2 decimal places.
probs = np.array([0.25, 0.50, 0.25])
weighted_expected_return = round(float(np.dot(probs, scenario_returns)), 2)
print("Probability-Weighted Return (%):", weighted_expected_return)

# 3. Solve a 3-variable linear allocation system `A @ x = b` using `np.linalg.solve(A, b)`
#    to find the exact capital allocation `x` (in Lakhs INR) across [Stocks, Bonds, Gold]:
#      x1 + x2 + x3 = 100        (Total capital = ₹100 Lakhs)
#      2*x1 + x2 - x3 = 110      (Risk-weighted exposure constraint)
#      x1 - 2*x2 + 3*x3 = 70     (Liquidity & hedge balance constraint)
#    Print `x` and verify `np.allclose(A @ x, b)`.
A = np.array([
    [1.0,  1.0,  1.0],
    [2.0,  1.0, -1.0],
    [1.0, -2.0,  3.0]
])
b = np.array([100.0, 110.0, 70.0])

x = np.linalg.solve(A, b)
print("\nSolved Capital Allocation [Stocks, Bonds, Gold] (₹ Lakhs):", np.round(x, 2))
print("Solution Verified (A @ x == b):", np.allclose(A @ x, b))
Scenario Portfolio Returns (%): [7.3 5.2 1.3]
Probability-Weighted Return (%): 4.75

Solved Capital Allocation [Stocks, Bonds, Gold] (₹ Lakhs): [53.64 24.55 21.82]
Solution Verified (A @ x == b): True

[19]
0s
import numpy as np

# Project Scenario:
# Detect dominant vibration frequencies using Fast Fourier Transform (rfft),
# zero out high-frequency bearing noise (> 100 Hz), and reconstruct the clean signal.

# Sampling setup: 1000 Hz over 1.0 second
fs = 1000
t = np.linspace(0, 1.0, fs, endpoint=False)

# Composite signal: 50 Hz healthy shaft rotation (amp 3.0) + 280 Hz bearing noise (amp 1.2)
signal = 3.0 * np.sin(2 * np.pi * 50 * t) + 1.2 * np.sin(2 * np.pi * 280 * t)

# Tasks:
# 1. Compute the one-sided FFT spectrum `fft_vals = np.fft.rfft(signal)` and the
#    corresponding frequency bins `freqs = np.fft.rfftfreq(len(signal), d=1/fs)`.
fft_vals = np.fft.rfft(signal)
freqs = np.fft.rfftfreq(len(signal), d=1 / fs)

# 2. Compute the single-sided amplitude spectrum: `amplitudes = (2.0 / len(signal)) * np.abs(fft_vals)`.
#    Find and print all frequencies (in Hz) where `amplitudes > 0.5` along with their amplitudes.
amplitudes = (2.0 / len(signal)) * np.abs(fft_vals)
dominant_mask = amplitudes > 0.5

print("Detected Dominant Frequencies (Hz):", freqs[dominant_mask])
print("Detected Amplitudes             :", np.round(amplitudes[dominant_mask], 2))

# 3. Create a filtered copy `filtered_fft = fft_vals.copy()` and zero out all frequency
#    components above 100 Hz (`filtered_fft[freqs > 100] = 0`).
filtered_fft = fft_vals.copy()
filtered_fft[freqs > 100] = 0

# 4. Reconstruct the cleaned time-domain signal `clean_signal = np.fft.irfft(filtered_fft)`
#    and verify it matches the pure `50 Hz` reference wave (`3.0 * np.sin(2 * np.pi * 50 * t)`)
#    using `np.allclose(clean_signal, reference_wave)`.
clean_signal = np.fft.irfft(filtered_fft)
reference_wave = 3.0 * np.sin(2 * np.pi * 50 * t)

print("\nClean Signal First 5 Samples:", np.round(clean_signal[:5], 4))
print("Matches Pure 50 Hz Wave     :", np.allclose(clean_signal, reference_wave))
Detected Dominant Frequencies (Hz): [ 50. 280.]
Detected Amplitudes             : [3.  1.2]

Clean Signal First 5 Samples: [0.     0.9271 1.7634 2.4271 2.8532]
Matches Pure 50 Hz Wave     : True

[20]
0s
import numpy as np

# Project Scenario:
# Fit a quadratic trajectory polynomial to noisy rocket altitude readings using np.polyfit(),
# predict future altitude with np.polyval(), and compute instantaneous velocity with np.polyder().

# Time in seconds (0 to 6s) and noisy altitude readings in meters
time_sec = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
altitude_m = np.array([2.1, 16.8, 41.5, 76.2, 120.9, 175.4, 240.3])

# Tasks:
# 1. Fit a 2nd-degree (quadratic) polynomial `coeffs = np.polyfit(time_sec, altitude_m, deg=2)`
#    and print the fitted coefficients `[a, b, c]` rounded to 3 decimal places.
coeffs = np.polyfit(time_sec, altitude_m, deg=2)
print("Quadratic Coefficients [a, b, c]:", np.round(coeffs, 3))

# 2. Evaluate the fitted polynomial across `time_sec` using `fitted_alt = np.polyval(coeffs, time_sec)`
#    and compute the Root Mean Squared Error (RMSE):
#    `rmse = np.sqrt(np.mean((altitude_m - fitted_alt) ** 2))` rounded to 4 decimal places.
fitted_alt = np.polyval(coeffs, time_sec)
rmse = round(float(np.sqrt(np.mean((altitude_m - fitted_alt) ** 2))), 4)
print("Fit RMSE (meters)               :", rmse)

# 3. Predict the rocket's altitude at `t = 7.5` seconds using `np.polyval(coeffs, 7.5)`
#    rounded to 2 decimal places.
pred_alt_7_5 = round(float(np.polyval(coeffs, 7.5)), 2)
print("Predicted Altitude at t=7.5s    :", pred_alt_7_5, "m")

# 4. Compute the analytical velocity polynomial `vel_coeffs = np.polyder(coeffs)` (1st derivative)
#    and evaluate the rocket's upward velocity (m/s) at `t = 5.0` and `t = 7.5` seconds.
vel_coeffs = np.polyder(coeffs)
vel_5_0 = round(float(np.polyval(vel_coeffs, 5.0)), 2)
vel_7_5 = round(float(np.polyval(vel_coeffs, 7.5)), 2)

print("\nVelocity Coefficients [2a, b]   :", np.round(vel_coeffs, 3))
print(f"Velocity at t=5.0s: {vel_5_0} m/s | Velocity at t=7.5s: {vel_7_5} m/s")
Quadratic Coefficients [a, b, c]: [5.    9.686 2.114]
Fit RMSE (meters)               : 0.0639
Predicted Altitude at t=7.5s    : 356.01 m

Velocity Coefficients [2a, b]   : [10.     9.686]
Velocity at t=5.0s: 59.69 m/s | Velocity at t=7.5s: 84.69 m/s

[21]
0s
matrix = U[:, :2] @ np.diag(S[:2]) @ Vt[:2, :]`
#    Print `np.round(compressed_matrix, 1)`.
compressed_matrix = U[:, :2] @ np.diag(S[:2]) @ Vt[:2, :]
print("\nRank-2 Reconstructed Matrix:\n", np.round(compressed_matrix, 1))

# 4. Compute the maximum absolute pixel reconstruction error
#    `max_error = np.max(np.abs(image_matrix - compressed_matrix))` rounded to 2 decimal places.
max_error = round(float(np.max(np.abs(image_matrix - compressed_matrix))), 2)
print("\nMax Pixel Error:", max_error)
Singular Values (S): [9.8717e+02 1.4813e+02 4.2700e+00 2.7300e+00 1.0900e+00 4.0000e-02]
Energy Retained (Top 2): 99.9973%

Rank-2 Reconstructed Matrix:
 [[100.  102.3 104.7 198.5 200.1 201.5]
 [101.3 103.7 106.  199.5 201.1 202.5]
 [ 98.7 101.  103.3 198.1 199.8 201.1]
 [ 40.   42.   45.  239.8 242.8 244.4]
 [ 40.3  42.3  45.3 238.4 241.5 243.1]
 [ 39.7  41.7  44.7 238.8 241.8 243.4]]

Max Pixel Error: 2.25
