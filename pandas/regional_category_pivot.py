Project Scenario:
Leadership wants an executive matrix comparing quarterly revenue across regions (rows) and product categories (columns),
complete with row/column grand totals (All). They also want to reshape that matrix back into a clean long-format table using .
melt() so it can be loaded into a BI visualization tool.
import pandas as pd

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
