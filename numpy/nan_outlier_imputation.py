Project Scenario:
You are building a fault-tolerant preprocessing stage for a high-frequency factory pressure sensor stream (12 readings in PSI).
Due to momentary telemetry dropouts and voltage spikes, 
the raw array contains np.nan missing values as well as extreme sensor spikes (e.g., 999.0 PSI and -45.0 PSI). 
Instead of letting np.mean() propagate NaN across your entire downstream ML pipeline, use np.isnan(), np.nanmedian(), np.where(), 
and the Interquartile Range (IQR) rule to impute dropouts and cap extreme outliers cleanly.

import numpy as np

# Project Scenario:
# Impute missing sensor dropouts (np.nan) using the robust median (np.nanmedian),
# detect extreme outliers using the IQR rule, and cap them with np.clip().

raw_pressure = np.array([
    101.2, 102.5, np.nan, 100.8, 999.0, 103.1,
    101.9, np.nan, 102.2, -45.0, 101.5, 102.8
], dtype=float)

# Tasks:
# 1. Count how many `NaN` values exist in `raw_pressure` (`np.isnan(raw_pressure).sum()`)
#    and compute the robust median ignoring NaNs (`median_val = np.nanmedian(raw_pressure)`).
nan_count = int(np.isnan(raw_pressure).sum())
median_val = float(np.nanmedian(raw_pressure))
print(f"Missing NaN Count: {nan_count} | Robust Median: {median_val} PSI")

# 2. Replace all `NaN` entries in `raw_pressure` with `median_val` using `np.where()`
#    into a new array `imputed_pressure`, and print `imputed_pressure`.
imputed_pressure = np.where(np.isnan(raw_pressure), median_val, raw_pressure)
print("\nAfter NaN Imputation:\n", imputed_pressure)

# 3. Compute the 25th percentile (`q25`), 75th percentile (`q75`), and IQR (`q75 - q25`)
#    of `imputed_pressure`. Define valid sensor bounds:
#    `lower_bound = q25 - 1.5 * iqr` and `upper_bound = q75 + 1.5 * iqr`.
#    Print which values in `imputed_pressure` are flagged as outliers.
q25, q75 = np.percentile(imputed_pressure, [25, 75])
iqr = q75 - q25
lower_bound = round(float(q25 - 1.5 * iqr), 2)
upper_bound = round(float(q75 + 1.5 * iqr), 2)

outlier_mask = (imputed_pressure < lower_bound) | (imputed_pressure > upper_bound)
print(f"\nValid IQR Bounds: [{lower_bound}, {upper_bound}] PSI")
print("Detected Outliers:", imputed_pressure[outlier_mask])

# 4. Cap all outliers to `[lower_bound, upper_bound]` using `np.clip()` into `clean_pressure`,
#    rounded to 2 decimal places, and compare the mean before vs. after cleaning.
clean_pressure = np.round(np.clip(imputed_pressure, lower_bound, upper_bound), 2)
print("\nFinal Cleaned Pressure Array:\n", clean_pressure)
print(f"Raw Mean (ignoring NaN): {np.nanmean(raw_pressure):.2f} PSI -> Cleaned Mean: {np.mean(clean_pressure):.2f} PSI")

Missing NaN Count: 2 | Robust Median: 102.05000000000001 PSI

After NaN Imputation:
 [101.2  102.5  102.05 100.8  999.   103.1  101.9  102.05 102.2  -45.
 101.5  102.8 ]

Valid IQR Bounds: [99.7, 104.3] PSI
Detected Outliers: [999. -45.]

Final Cleaned Pressure Array:
 [101.2  102.5  102.05 100.8  104.3  103.1  101.9  102.05 102.2   99.7
 101.5  102.8 ]
Raw Mean (ignoring NaN): 177.00 PSI -> Cleaned Mean: 102.01 PSI
