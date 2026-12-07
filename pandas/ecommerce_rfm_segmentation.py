Project Scenario:
You are working with a growth marketing team to segment e-commerce customers using RFM (Recency, Frequency, Monetary) analysis. 
They want you to score customers from 1 to 3 across each metric using quantile binning (pd.qcut), combine those scores, 
and assign actionable customer tiers (VIP Champions, Loyal Regulars, At-Risk / New) using vectorized conditional logic.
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
