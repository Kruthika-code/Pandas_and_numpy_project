Project Scenario:
You are building a data ingestion pipeline for an automated warehouse where a 1D stream of 12 conveyor-belt weight readings needs to be reshaped i
nto a 3D batch tensor (batches, sensors, readings), flattened back for logging, combined with calibration data using vertical 
and horizontal stacking (np.vstack / np.hstack), and split into equal shift chunks (np.vsplit).
import numpy as np

# Project Scenario:
# Reshape a 1D stream of conveyor weight readings into structured batches,
# combine shift matrices with vstack/hstack, and split into shift segments.

raw_stream = np.array([10.2, 11.5, 9.8, 12.1, 10.9, 11.8, 13.0, 12.4, 11.1, 10.5, 12.8, 13.2])

# Tasks:
# 1. Reshape `raw_stream` (12 elements) into a 2D matrix `shift_matrix` of shape `(4, 3)`
#    (4 shifts x 3 sensors) and print `shift_matrix` and its `.shape`.
shift_matrix = raw_stream.reshape(4, 3)
print("Shift Matrix (4x3):\n", shift_matrix)
print("Shift Matrix Shape:", shift_matrix.shape)

# 2. Also reshape `raw_stream` into a 3D tensor `batch_tensor` of shape `(2, 2, 3)`
#    (2 batches x 2 shifts x 3 sensors) using `-1` for automatic dimension inference
#    (`raw_stream.reshape(2, 2, -1)`), and print its `.shape`.
batch_tensor = raw_stream.reshape(2, 2, -1)
print("\n3D Batch Tensor Shape:", batch_tensor.shape)

# 3. Given a `calibration_row = np.array([[10.0, 10.0, 10.0]])` and a
#    `shift_ids = np.array([[101], [102], [103], [104], [105]])`:
#    - Vertically stack `calibration_row` on top of `shift_matrix` using `np.vstack()`
#      into `combined_rows` (shape `(5, 3)`).
#    - Horizontally stack `shift_ids` onto the left of `combined_rows` using `np.hstack()`
#      into `labeled_table` (shape `(5, 4)`) and print `labeled_table`.
calibration_row = np.array([[10.0, 10.0, 10.0]])
shift_ids = np.array([[101], [102], [103], [104], [105]])

combined_rows = np.vstack((calibration_row, shift_matrix))
labeled_table = np.hstack((shift_ids, combined_rows))
print("\nLabeled Table (ID + Calibration + Shifts):\n", labeled_table)

# 4. Split `shift_matrix` (shape `(4, 3)`) into 2 equal top/bottom halves using `np.vsplit(shift_matrix, 2)`
#    and print the first half (`morning_shifts`).
morning_shifts, evening_shifts = np.vsplit(shift_matrix, 2)
print("\nMorning Shifts (First Half):\n", morning_shifts)

Shift Matrix (4x3):
 [[10.2 11.5  9.8]
 [12.1 10.9 11.8]
 [13.  12.4 11.1]
 [10.5 12.8 13.2]]
Shift Matrix Shape: (4, 3)

3D Batch Tensor Shape: (2, 2, 3)

Labeled Table (ID + Calibration + Shifts):
 [[101.   10.   10.   10. ]
 [102.   10.2  11.5   9.8]
 [103.   12.1  10.9  11.8]
 [104.   13.   12.4  11.1]
 [105.   10.5  12.8  13.2]]

Morning Shifts (First Half):
 [[10.2 11.5  9.8]
 [12.1 10.9 11.8]]
