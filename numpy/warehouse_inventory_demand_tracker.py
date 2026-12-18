The Problem (Question)
You are managing a warehouse that tracks 4 products (Laptop, Phone, Tablet, Monitor) across 3 regional hubs (North, South, West).
Using NumPy, write a Python program that:
1.Stores the current stock quantity in a 2D array (rows = hubs, columns = products).
2.Stores the minimum required stock (reorder threshold) for each product in a 1D array: [50, 100, 40, 30].
3.Stores the unit cost ($) of each product in a 1D array: [800, 500, 300, 200].
4.Uses broadcasting and boolean masking to identify which hub-product combinations are below the threshold
and calculates the exact restock quantity needed to bring them up to the minimum level.
5.Calculates the total restock budget ($) required for each hub and the overall warehouse budget needed.

import numpy as np

# 1. Current stock: 3 hubs (rows) x 4 products (cols)
# Products: [Laptop, Phone, Tablet, Monitor]
stock = np.array([
    [60,  80, 35, 45],  # North Hub
    [30, 120, 50, 20],  # South Hub
    [55,  90, 25, 30]   # West Hub
])

hubs = ["North", "South", "West"]
products = ["Laptop", "Phone", "Tablet", "Monitor"]

# 2. Minimum required stock per product
min_threshold = np.array([50, 100, 40, 30])

# 3. Unit cost ($) per product
unit_cost = np.array([800, 500, 300, 200])

# 4. Identify shortage & calculate restock quantity needed (clipped at 0)
restock_needed = np.maximum(min_threshold - stock, 0)

# 5. Calculate restock cost per hub and total warehouse budget
hub_restock_cost = restock_needed @ unit_cost
total_budget = np.sum(hub_restock_cost)

# Display Results
print("=== Current Stock ===")
print(stock)

print("\n=== Restock Quantity Needed (Units) ===")
print(restock_needed)

print("\n=== Restock Budget Per Hub ===")
for i, hub in enumerate(hubs):
    print(f"{hub:5s} Hub: ${hub_restock_cost[i]:,}")

print(f"\nTotal Warehouse Restock Budget: ${total_budget:,}")

Expected Output (How It Runs):

=== Current Stock ===
[[ 60  80  35  45]
 [ 30 120  50  20]
 [ 55  90  25  30]]

=== Restock Quantity Needed (Units) ===
[[ 0 20  5  0]
 [20  0  0 10]
 [ 0 10 15  0]]

=== Restock Budget Per Hub ===
North Hub: $11,500
South Hub: $18,000
West  Hub: $9,500

Total Warehouse Restock Budget: $39,000
