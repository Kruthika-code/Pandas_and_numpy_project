Project Scenario:
You are preprocessing a $4 \times 5$ grayscale sensor image patch where pixel intensities range from 0 (pure black) to 255 (pure white).
Before running edge detection, you need to crop the inner region of the image, filter out overexposed pixels (greater than 200),
and replace dark background noise (less than 50) with 0 using vectorized NumPy indexing.
import numpy as np

# Project Scenario:
# Slice a 4x5 grayscale image matrix, extract bright pixels using boolean masking,
# and clean dark background noise in-place.

image_patch = np.array([
    [12,  45, 180, 210,  30],
    [25, 130, 240, 255,  40],
    [18, 160, 195, 220,  35],
    [10,  48, 110, 145,  20]
])

# Tasks:
# 1. Extract the inner 2x3 center crop (rows 1 to 2, columns 1 to 3 inclusive)
#    into a variable named `center_crop` and print it.
center_crop = image_patch[1:3, 1:4]
print("Center 2x3 Crop:\n", center_crop)

# 2. Using boolean indexing on `image_patch`, extract all pixel values greater than 200
#    into a 1D array named `overexposed_pixels` and print both the array and its count.
overexposed_pixels = image_patch[image_patch > 200]
print("\nOverexposed Pixels (> 200):", overexposed_pixels)
print("Overexposed Count:", overexposed_pixels.size)

# 3. Create a copy of `image_patch` named `cleaned_patch` and set all pixels with intensity
#    less than 50 to 0 using boolean masking, then print `cleaned_patch`.
cleaned_patch = image_patch.copy()
cleaned_patch[cleaned_patch < 50] = 0
print("\nCleaned Image Patch:\n", cleaned_patch)

# 4. Calculate and print the column-wise mean (`axis=0`) and row-wise max (`axis=1`) of `cleaned_patch`.
print("\nColumn-wise Mean (axis=0):", np.mean(cleaned_patch, axis=0))
print("Row-wise Max (axis=1):", np.max(cleaned_patch, axis=1))



# 4. Calculate and print the column-wise mean (`axis=0`) and row-wise max (`axis=1`) of `cleaned_patch`.
print("\nColumn-wise Mean (axis=0):", np.mean(cleaned_patch, axis=0))
print("Row-wise Max (axis=1):", np.max(cleaned_patch, axis=1))
Center 2x3 Crop:
 [[130 240 255]
 [160 195 220]]

Overexposed Pixels (> 200): [210 240 255 220]
Overexposed Count: 4

Cleaned Image Patch:
 [[  0   0 180 210   0]
 [  0 130 240 255   0]
 [  0 160 195 220   0]
 [  0   0 110 145   0]]

Column-wise Mean (axis=0): [  0.    72.5  181.25 207.5    0.  ]
Row-wise Max (axis=1): [210 255 220 145]
