Project Scenario:
You are preparing a tabular dataset of 5 housing listings across 3 numeric features (Area_SqFt, Bedrooms, Distance_KM) before training a machine learning model. 
Because Area_SqFt is in the thousands while Bedrooms is between 1 and 4, gradient descent will struggle unless you standardize each column (Z-score scaling) 
and normalize each column to a [0, 1] range (Min-Max scaling) using NumPy broadcasting—zero loops allowed.
                                                                                                                                            import numpy as np

# Project Scenario:
# Standardize (Z-score) and normalize (Min-Max) a 5x3 housing feature matrix
# across columns using vectorized NumPy broadcasting.

# Columns: [Area_SqFt, Bedrooms, Distance_KM]
housing_features = np.array([
    [1200, 2,  5.0],
    [1800, 3, 12.0],
    [2400, 4,  8.5],
    [1500, 2, 15.0],
    [2100, 3,  4.5]
], dtype=float)

# Tasks:
# 1. Compute the column-wise mean (`col_mean`, shape `(3,)`) and column-wise standard
#    deviation (`col_std`, shape `(3,)`) of `housing_features` (`axis=0`) and print both.
col_mean = housing_features.mean(axis=0)
col_std = housing_features.std(axis=0)

print("Column Means:", np.round(col_mean, 2))
print("Column Stds :", np.round(col_std, 2))

# 2. Apply Z-score standardization using broadcasting:
#    `z_scaled = (housing_features - col_mean) / col_std`
#    Round to 3 decimal places and print `z_scaled`.
z_scaled = np.round((housing_features - col_mean) / col_std, 3)
print("\nZ-Score Standardized Features:\n", z_scaled)

# 3. Verify that the column means of `z_scaled` are ~0 (`np.round(z_scaled.mean(axis=0), 2)`)
#    and column standard deviations are ~1 (`np.round(z_scaled.std(axis=0), 2)`).
print("\nVerified Z-Scaled Means:", np.round(z_scaled.mean(axis=0), 2))
print("Verified Z-Scaled Stds :", np.round(z_scaled.std(axis=0), 2))

# 4. Compute Min-Max normalization to scale every column into `[0, 1]`:
#    `minmax_scaled = (housing_features - col_min) / (col_max - col_min)`
#    Round to 3 decimal places and print `minmax_scaled`.
col_min = housing_features.min(axis=0)
col_max = housing_features.max(axis=0)
minmax_scaled = np.round((housing_features - col_min) / (col_max - col_min), 3)
print("\nMin-Max Normalized Features [0, 1]:\n", minmax_scaled)

Column Means: [1800.     2.8    9. ]
Column Stds : [424.26   0.75   4.04]

Z-Score Standardized Features:
 [[-1.414 -1.069 -0.991]
 [ 0.     0.267  0.743]
 [ 1.414  1.604 -0.124]
 [-0.707 -1.069  1.486]
 [ 0.707  0.267 -1.115]]

Verified Z-Scaled Means: [ 0.  0. -0.]
Verified Z-Scaled Stds : [1. 1. 1.]

Min-Max Normalized Features [0, 1]:
 [[0.    0.    0.048]
 [0.5   0.5   0.714]
 [1.    1.    0.381]
 [0.25  0.    1.   ]
 [0.75  0.5   0.   ]]
