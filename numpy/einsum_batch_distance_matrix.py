Project Scenario:You are building the spatial routing core for a ride-hailing dispatch engine. 
Given the $(x, y)$ GPS coordinates of 4 active delivery drivers and 3 incoming customer pickup requests,
you need to compute the full $4 \times 3$ pairwise Euclidean distance matrix in one vectorized NumPy expression (zero loops), 
find the nearest driver for every customer (np.argmin), 
and use np.einsum() to compute batch weighted travel scores cleanly.

import numpy as np

# Project Scenario:
# Compute a 4x3 pairwise Euclidean distance matrix between drivers and customers
# using 3D broadcasting, assign the nearest driver with np.argmin(), and compute
# batch dot products with np.einsum().

# 4 Drivers: [x_km, y_km]
drivers = np.array([
    [1.0, 2.0],   # Driver D0
    [5.0, 8.0],   # Driver D1
    [8.0, 1.0],   # Driver D2
    [3.0, 6.0]    # Driver D3
], dtype=float)

# 3 Customer Pickups: [x_km, y_km]
customers = np.array([
    [2.0, 3.0],   # Customer C0
    [6.0, 7.0],   # Customer C1
    [7.0, 2.0]    # Customer C2
], dtype=float)

# Tasks:
# 1. Use 3D broadcasting (`drivers[:, np.newaxis, :] - customers[np.newaxis, :, :]`)
#    to compute the (4, 3, 2) coordinate difference tensor, then compute the (4, 3)
#    Euclidean distance matrix `dist_matrix` rounded to 2 decimal places.
diff = drivers[:, np.newaxis, :] - customers[np.newaxis, :, :]
dist_matrix = np.round(np.sqrt(np.sum(diff ** 2, axis=-1)), 2)
print("Pairwise Distance Matrix (Drivers x Customers in km):\n", dist_matrix)

# 2. Using `np.argmin(dist_matrix, axis=0)`, find the index of the closest driver
#    for each of the 3 customers (`nearest_driver_idx`) and their minimum distances
#    (`min_distances = np.min(dist_matrix, axis=0)`).
nearest_driver_idx = np.argmin(dist_matrix, axis=0)
min_distances = np.min(dist_matrix, axis=0)

print("\nNearest Driver Index per Customer:", nearest_driver_idx)
print("Minimum Distance per Customer (km):", min_distances)

# 3. Given a (4, 3) surge-multiplier matrix `surge_grid`, use `np.einsum('ij,ij->j', dist_matrix, surge_grid)`
#    to compute the total surge-weighted distance per customer across all drivers,
#    rounded to 2 decimal places.
surge_grid = np.array([
    [1.2, 1.0, 1.1],
    [1.0, 1.5, 1.2],
    [1.1, 1.2, 1.4],
    [1.3, 1.1, 1.0]
])
surge_weighted_totals = np.round(np.einsum('ij,ij->j', dist_matrix, surge_grid), 2)
print("\nSurge-Weighted Total Distance per Customer:", surge_weighted_totals)

Pairwise Distance Matrix (Drivers x Customers in km):
 [[1.41 7.07 6.  ]
 [5.83 1.41 6.32]
 [6.32 6.32 1.41]
 [3.16 3.16 5.66]]

Nearest Driver Index per Customer: [0 1 2]
Minimum Distance per Customer (km): [1.41 1.41 1.41]

Surge-Weighted Total Distance per Customer: [18.58 20.24 21.82]
