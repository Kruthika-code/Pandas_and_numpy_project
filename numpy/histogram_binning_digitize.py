Project Scenario:
You are analyzing checkout transaction values (in ₹) across 15 retail orders to build automated loyalty-tier buckets and
frequency histograms. Instead of writing nested if/elif/else tier rules in Python,
use np.digitize() to map every order into discrete loyalty tiers (0 = Bronze, 1 = Silver, 2 = Gold, 3 = Platinum), count orders per tier in $O(N)$ time with np.bincount(),
and compute exact revenue-range distributions with np.histogram().

import numpy as np

# Project Scenario:
# Bucket checkout order amounts into loyalty tiers using np.digitize(),
# count orders per tier using np.bincount(), and build a frequency histogram.

order_amounts = np.array([
    450, 1200, 3400, 890, 5600, 2100, 750, 4800,
    9200, 1500, 3100, 6200, 950, 2750, 8100
])

# Tier thresholds (INR):
# < 1000 -> Tier 0 (Bronze)
# 1000 to < 3000 -> Tier 1 (Silver)
# 3000 to < 6000 -> Tier 2 (Gold)
# >= 6000 -> Tier 3 (Platinum)
bins = np.array([1000, 3000, 6000])
tier_names = ['Bronze', 'Silver', 'Gold', 'Platinum']

# Tasks:
# 1. Assign each order in `order_amounts` to a tier index (0, 1, 2, or 3) using
#    `tier_indices = np.digitize(order_amounts, bins=bins, right=False)`
#    and print `tier_indices`.
tier_indices = np.digitize(order_amounts, bins=bins, right=False)
print("Assigned Tier Indices:", tier_indices)

# 2. Count how many orders fall into each tier using `tier_counts = np.bincount(tier_indices, minlength=4)`
#    and print the tier breakdown alongside `tier_names = ['Bronze', 'Silver', 'Gold', 'Platinum']`.
tier_counts = np.bincount(tier_indices, minlength=4)
print("\nOrder Count per Tier:")
for name, count in zip(tier_names, tier_counts):
    print(f"  {name:<8}: {count} orders")

# 3. Compute the total revenue contributed by each tier using weighted bincount:
#    `tier_revenue = np.bincount(tier_indices, weights=order_amounts, minlength=4)`
#    and print each tier's total revenue.
tier_revenue = np.bincount(tier_indices, weights=order_amounts, minlength=4)
print("\nTotal Revenue per Tier (INR):")
for name, rev in zip(tier_names, tier_revenue):
    print(f"  {name:<8}: ₹{rev:,.2f}")

# 4. Build a 4-bin equal-width histogram across `[0, 10000]` using
#    `counts, bin_edges = np.histogram(order_amounts, bins=[0, 2500, 5000, 7500, 10000])`
#    and print `counts` and `bin_edges`.
counts, bin_edges = np.histogram(order_amounts, bins=[0, 2500, 5000, 7500, 10000])
print("\nHistogram Counts   :", counts)
print("Histogram Bin Edges:", bin_edges)

Assigned Tier Indices: [0 1 2 0 2 1 0 2 3 1 2 3 0 1 3]

Order Count per Tier:
  Bronze  : 4 orders
  Silver  : 4 orders
  Gold    : 4 orders
  Platinum: 3 orders

Total Revenue per Tier (INR):
  Bronze  : ₹3,040.00
  Silver  : ₹7,550.00
  Gold    : ₹16,900.00
  Platinum: ₹23,500.00

Histogram Counts   : [7 4 2 2]
Histogram Bin Edges: [    0  2500  5000  7500 10000]
