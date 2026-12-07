Project Scenario:
You are building a real-time algorithmic trading signal processor that computes moving averages, rolling highs/lows, 
and local momentum across a stream of hourly crypto prices. Instead of writing a slow Python for loop or copying slices repeatedly,
use NumPy's zero-copy np.lib.stride_tricks.sliding_window_view() to turn a 1D price array of length 10 into a 2D sliding window matrix of shape (8, 3) in $O(1)$ memory,
then compute rolling metrics in one vectorized step.

 import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

# Project Scenario:
# Create zero-copy 3-period sliding windows over a 1D price stream using
# sliding_window_view() and compute vectorized rolling mean, max, and range.

prices = np.array([102.0, 105.0, 103.5, 108.0, 112.0, 110.5, 115.0, 118.5, 116.0, 121.0])

# Tasks:
# 1. Generate a 2D sliding window view `windows` of window size `3` using
#    `sliding_window_view(prices, window_shape=3)` and print `windows` and `windows.shape`.
windows = sliding_window_view(prices, window_shape=3)
print("Sliding Windows (8x3):\n", windows)
print("Windows Shape:", windows.shape)

# 2. Compute vectorized 3-period rolling statistics across `axis=1`:
#    - `rolling_mean = np.round(windows.mean(axis=1), 2)`
#    - `rolling_max  = windows.max(axis=1)`
#    - `rolling_min  = windows.min(axis=1)`
#    - `rolling_spread = rolling_max - rolling_min`
#    Print all four arrays.
rolling_mean = np.round(windows.mean(axis=1), 2)
rolling_max = windows.max(axis=1)
rolling_min = windows.min(axis=1)
rolling_spread = rolling_max - rolling_min

print("\n3-Period Rolling Mean  :", rolling_mean)
print("3-Period Rolling Max   :", rolling_max)
print("3-Period Rolling Min   :", rolling_min)
print("3-Period Rolling Spread:", rolling_spread)

# 3. Identify window indices where the latest price in the window (`windows[:, -1]`)
#    exceeds the window's 3-period rolling average (`rolling_mean`) by more than `1.5`
#    (bullish breakout signal) and print those breakout prices.
latest_in_window = windows[:, -1]
breakout_mask = (latest_in_window - rolling_mean) > 1.5
print("\nBullish Breakout Prices:", latest_in_window[breakout_mask])

Sliding Windows (8x3):
 [[102.  105.  103.5]
 [105.  103.5 108. ]
 [103.5 108.  112. ]
 [108.  112.  110.5]
 [112.  110.5 115. ]
 [110.5 115.  118.5]
 [115.  118.5 116. ]
 [118.5 116.  121. ]]
Windows Shape: (8, 3)

3-Period Rolling Mean  : [103.5  105.5  107.83 110.17 112.5  114.67 116.5  118.5 ]
3-Period Rolling Max   : [105.  108.  112.  112.  115.  118.5 118.5 121. ]
3-Period Rolling Min   : [102.  103.5 103.5 108.  110.5 110.5 115.  116. ]
3-Period Rolling Spread: [3.  4.5 8.5 4.  4.5 8.  3.5 5. ]

Bullish Breakout Prices: [108.  112.  115.  118.5 121. ]
