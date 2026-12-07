Project Scenario:
You are building a monthly sales leaderboard for a regional sales team.
Management wants to rank reps within each territory without collapsing individual rows (using window functions),
calculate each rep's percentage share of their territory's total sales, and assign a commission tier based on deal performance.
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
df [ df.sort_values(by=['Territory', 'Territory_Rank'])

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
