Project Scenario:
You are building a low-memory flight telemetry logger for an aerospace telemetry pipeline where each packet has mixed 
data types: a Sensor_ID (string), Altitude_m (integer), Velocity_mps (float), and Alert_Flag (boolean).
Instead of Python dictionaries (which carry heavy object overhead), pack the records into a contiguous NumPy Structured Array (np.dtype),
query by named fields, filter active alerts, 
and sort records by velocity descending using np.argsort().
import numpy as np

# Project Scenario:
# Store mixed-type flight telemetry packets in a NumPy structured array (custom dtype),
# filter active alert packets, and rank records by velocity using np.argsort().

# Define custom structured dtype
telemetry_dtype = np.dtype([
    ('Sensor_ID', 'U6'),
    ('Altitude_m', 'i4'),
    ('Velocity_mps', 'f8'),
    ('Alert_Flag', '?')
])

raw_packets = [
    ('ALT_01', 12500, 245.5, False),
    ('PIT_02', 12480, 312.8, True),
    ('IMU_03', 12610, 289.0, False),
    ('GPS_04', 12390, 340.2, True),
    ('BAR_05', 12550, 268.4, False)
]

# Tasks:
# 1. Create a structured NumPy array `packets = np.array(raw_packets, dtype=telemetry_dtype)`
#    and print `packets.dtype` and `packets['Velocity_mps']`.
packets = np.array(raw_packets, dtype=telemetry_dtype)
print("Structured Dtype:", packets.dtype)
print("All Velocities  :", packets['Velocity_mps'])

# 2. Filter all rows where `packets['Alert_Flag']` is `True` into `alert_packets`
#    and print their `Sensor_ID` and `Velocity_mps`.
alert_packets = packets[packets['Alert_Flag']]
print("\nActive Alert Sensors   :", alert_packets['Sensor_ID'])
print("Active Alert Velocities:", alert_packets['Velocity_mps'])

# 3. Sort `packets` in descending order of `'Velocity_mps'` using `np.argsort(packets['Velocity_mps'])[::-1]`
#    into `ranked_packets`, and print `ranked_packets`.
desc_idx = np.argsort(packets['Velocity_mps'])[::-1]
ranked_packets = packets[desc_idx]
print("\nPackets Ranked by Velocity (Descending):\n", ranked_packets)

# 4. Compute the mean altitude of non-alert packets (`packets[~packets['Alert_Flag']]['Altitude_m'].mean()`)
#    rounded to 1 decimal place.
normal_mean_alt = round(float(packets[~packets['Alert_Flag']]['Altitude_m'].mean()), 1)
print("\nMean Altitude (Normal Packets):", normal_mean_alt, "m")

Structured Dtype: [('Sensor_ID', '<U6'), ('Altitude_m', '<i4'), ('Velocity_mps', '<f8'), ('Alert_Flag', '?')]
All Velocities  : [245.5 312.8 289.  340.2 268.4]

Active Alert Sensors   : ['PIT_02' 'GPS_04']
Active Alert Velocities: [312.8 340.2]

Packets Ranked by Velocity (Descending):
 [('GPS_04', 12390, 340.2,  True) ('PIT_02', 12480, 312.8,  True)
 ('IMU_03', 12610, 289. , False) ('BAR_05', 12550, 268.4, False)
 ('ALT_01', 12500, 245.5, False)]

Mean Altitude (Normal Packets): 12553.3 m
