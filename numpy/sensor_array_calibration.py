Project Scenario:
You are working with a meteorology team processing raw infrared temperature readings (in Celsius) captured across a (3*4) regional satellite grid. 
Before publishing the weather map, you need to inspect the grid's dimensions, 
convert all readings from Celsius to Fahrenheit using vectorized math (no for loops!), 
and compute overall regional stats.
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
# 2. Print the shape (rows, columns) and total number of elements (`size`) of `temp_c`.
# 3. Convert `temp_c` to Fahrenheit using the formula: F = (C * 1.8) + 32.
#    Store the result in `temp_f` and round it to 1 decimal place.
# 4. Print `temp_f`, the overall mean Fahrenheit temperature, and the maximum Fahrenheit temperature.
