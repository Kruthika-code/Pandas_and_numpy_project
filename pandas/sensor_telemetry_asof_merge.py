Project Scenario:
You are analyzing telemetry from an industrial cold-storage facility where temperature sensors log readings every 5 minutes, 
while delivery truck door-open events occur at irregular timestamps.
Standard exact merges fail because timestamps don't match to the second—you need to interpolate missing sensor readings and
use pd.merge_asof() to attach the most recent temperature reading right before each door-open event.

import pandas as pd
import numpy as np

# Project Scenario:
# Interpolate missing IoT temperature readings and join irregular door-open events
# to the nearest prior sensor reading using pd.merge_asof().

sensor_logs = {
    'Timestamp': [
        '2026-04-01 08:00:00', '2026-04-01 08:05:00', '2026-04-01 08:10:00',
        '2026-04-01 08:15:00', '2026-04-01 08:20:00', '2026-04-01 08:25:00'
    ],
    'Temp_C': [2.0, np.nan, 2.8, 3.2, np.nan, 4.4]
}

door_events = {
    'Event_Time': [
        '2026-04-01 08:03:30',
        '2026-04-01 08:12:45',
        '2026-04-01 08:22:10'
    ],
    'Door_ID': ['Bay_1', 'Bay_2', 'Bay_1']
}

# Tasks:
# 1. Create `sensors_df` and `events_df`, convert `'Timestamp'` and `'Event_Time'`
#    using `pd.to_datetime()`, and sort both DataFrames ascending by their timestamp column.
sensors_df = pd.DataFrame(sensor_logs)
events_df = pd.DataFrame(door_events)

sensors_df['Timestamp'] = pd.to_datetime(sensors_df['Timestamp'])
events_df['Event_Time'] = pd.to_datetime(events_df['Event_Time'])

sensors_df = sensors_df.sort_values('Timestamp')
events_df = events_df.sort_values('Event_Time')

# 2. Fill the missing `NaN` values in `sensors_df['Temp_C']` using linear interpolation
#    (`.interpolate(method='linear')`) and round to 2 decimal places.
sensors_df['Temp_C'] = sensors_df['Temp_C'].interpolate(method='linear').round(2)

# 3. Use `pd.merge_asof()` with `direction='backward'` and `tolerance=pd.Timedelta('5min')`
#    to match each row in `events_df` (`left_on='Event_Time'`) with the most recent reading
#    in `sensors_df` (`right_on='Timestamp'`). Store the result in `merged_events`.
merged_events = pd.merge_asof(
    events_df,
    sensors_df,
    left_on='Event_Time',
    right_on='Timestamp',
    direction='backward',
    tolerance=pd.Timedelta('5min')
)

# 4. Add a `'Minutes_Since_Reading'` column showing how many minutes elapsed between
#    `'Timestamp'` and `'Event_Time'` (rounded to 2 decimal places), then print `merged_events`.
merged_events['Minutes_Since_Reading'] = (
    (merged_events['Event_Time'] - merged_events['Timestamp']).dt.total_seconds() / 60
).round(2)
print(merged_events)

           Event_Time Door_ID           Timestamp  Temp_C  \
0 2026-04-01 08:03:30   Bay_1 2026-04-01 08:00:00     2.0   
1 2026-04-01 08:12:45   Bay_2 2026-04-01 08:10:00     2.8   
2 2026-04-01 08:22:10   Bay_1 2026-04-01 08:20:00     3.8   

   Minutes_Since_Reading  
0                   3.50  
1                   2.75  
