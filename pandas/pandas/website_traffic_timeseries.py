Project Scenario:
You are analyzing daily user traffic logs for a tech blog over a 10-day period. 
Product managers want to smooth out noisy daily traffic spikes using a 3-day rolling average, 
extract the day of the week for each date, and summarize total weekly traffic using time-series resampling.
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
