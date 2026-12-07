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
