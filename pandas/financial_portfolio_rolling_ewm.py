Project Scenario:
You are building a quantitative risk tracker for a tech stock portfolio. Portfolio managers want to track daily percentage returns,
a 3-day simple moving average (SMA_3), a 3-day rolling standard deviation (Rolling_Vol) to spot volatility spikes,
an exponentially weighted moving average (EMA_3) that reacts faster to recent price swings, and cumulative return over the week.

import pandas as pd

# Project Scenario:
# Calculate daily returns, 3-day simple moving average, rolling volatility,
# exponentially weighted moving average (EWM), and cumulative return on stock prices.

stock_data = {
    'Date': pd.date_range(start='2026-05-01', periods=7, freq='B'),
    'Ticker': ['TECH'] * 7,
    'Close_Price': [150.0, 153.0, 151.5, 157.5, 162.0, 159.0, 165.0]
}

# Tasks:
# 1. Create a DataFrame named `df` from `stock_data` and set `'Date'` as the index.
df = pd.DataFrame(stock_data).set_index('Date')

# 2. Compute `'Daily_Return_Pct'` using `.pct_change() * 100` rounded to 2 decimal places.
df['Daily_Return_Pct'] = (df['Close_Price'].pct_change() * 100).round(2)

# 3. Compute `'SMA_3'` (3-day rolling mean of `'Close_Price'`) and `'Rolling_Vol_3'`
#    (3-day rolling standard deviation of `'Close_Price'`), both rounded to 2 decimal places.
df['SMA_3'] = df['Close_Price'].rolling(window=3).mean().round(2)
df['Rolling_Vol_3'] = df['Close_Price'].rolling(window=3).std().round(2)

# 4. Compute `'EMA_3'` (3-day exponentially weighted moving average using `.ewm(span=3, adjust=False).mean()`)
#    rounded to 2 decimal places, and `'Cum_Return_Pct'` as `((Close_Price / Close_Price.iloc[0]) - 1) * 100`
#    rounded to 2 decimal places. Print `df`.
df['EMA_3'] = df['Close_Price'].ewm(span=3, adjust=False).mean().round(2)
df['Cum_Return_Pct'] = (((df['Close_Price'] / df['Close_Price'].iloc[0]) - 1) * 100).round(2)

print(df)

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
