Project Scenario:
You are evaluating an A/B experiment comparing a new one-click checkout UI (Variant_B) against the existing checkout flow (Control_A).
Product leadership wants a contingency table (pd.crosstab) showing conversion counts and row-wise conversion rates (normalize='index'),
plus average order value (AOV) and revenue per visitor across both experiment groups and device types.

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
