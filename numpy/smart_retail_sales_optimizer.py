The Problem (Question):
You are a data analyst for a small retail chain with 4 stores tracking sales across 5 weekdays (Monday–Friday). Using NumPy, write a Python program that:
1.Stores the daily revenue (in $) in a 2D array (rows = stores, columns = days).
2.Replaces any missing data (np.nan) with the average revenue of that specific store.
3.Calculates the total weekly revenue for each store and the average daily revenue across all stores for each day.
4.Identifies which store earned the highest total revenue.
5.Applies a 10% weekend bonus to any single day where a store earned $500 or more (without using for loops).

import numpy as np

# 1. Daily revenue ($) for 4 stores (rows) across 5 weekdays (cols)
# Store 0: Mon-Fri, Store 1: Mon-Fri, etc.
sales = np.array([
    [450, 520, np.nan, 480, 600],
    [300, 310, 350, 400, 420],
    [600, 580, 620, np.nan, 700],
    [490, 500, 510, 470, 530]
], dtype=float)

# 2. Replace NaN values with each store's (row's) mean revenue
row_means = np.nanmean(sales, axis=1, keepdims=True)
cleaned_sales = np.where(np.isnan(sales), row_means, sales)

# 3. Calculate total weekly revenue per store & daily average across all stores
store_totals = np.sum(cleaned_sales, axis=1)
daily_averages = np.mean(cleaned_sales, axis=0)

# 4. Find the top-performing store (0-indexed)
best_store_idx = np.argmax(store_totals)

# 5. Apply a 10% bonus to any daily entry >= $500 using boolean masking
bonus_sales = np.where(cleaned_sales >= 500, cleaned_sales * 1.10, cleaned_sales)

# Display Results
print("=== Cleaned Daily Sales ($) ===")
print(np.round(cleaned_sales, 2))

print("\n=== Store Weekly Totals ($) ===")
for i, total in enumerate(store_totals):
    print(f"Store {i}: ${total:,.2f}")

print("\n=== Average Daily Revenue (Mon-Fri) ===")
print(np.round(daily_averages, 2))

print(f"\nTop Performing Store: Store {best_store_idx} (${store_totals[best_store_idx]:,.2f})")

print("\n=== Sales After 10% Bonus (>= $500) ===")
print(np.round(bonus_sales, 2))

Expected Output:

=== Cleaned Daily Sales ($) ===
[[450.  520.  512.5 480.  600. ]
 [300.  310.  350.  400.  420. ]
 [600.  580.  620.  625.  700. ]
 [490.  500.  510.  470.  530. ]]

=== Store Weekly Totals ($) ===
Store 0: $2,562.50
Store 1: $1,780.00
Store 2: $3,125.00
Store 3: $2,500.00

=== Average Daily Revenue (Mon-Fri) ===
[460.   477.5  498.12 493.75 562.5 ]

Top Performing Store: Store 2 ($3,125.00)

=== Sales After 10% Bonus (>= $500) ===
[[450.   572.   563.75 480.   660.  ]
 [300.   310.   350.   400.   420.  ]
 [660.   638.   682.   687.5  770.  ]
 [490.   550.   561.   470.   583.  ]]

