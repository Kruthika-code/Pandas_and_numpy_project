Project Scenario:
You are working with a climate-monitoring team analyzing hourly readings from a remote weather sensor. 
Because of intermittent network drops, several temperature and humidity values came through as missing (None / NaN), 
and one row is completely empty. Clean the dataset so it is ready for reporting.
import pandas as pd

# Project Scenario:
# Clean corrupted and missing hourly readings from an IoT weather sensor.

sensor_data = {
    'Hour': ['08:00', '09:00', '10:00', '11:00', '12:00', '13:00'],
    'Temp_C': [22.5, None, 25.0, None, 28.4, None],
    'Humidity_Pct': [65.0, 62.0, None, None, 55.0, 53.0]
}

# Tasks:
# 1. Create a DataFrame named `df` from `sensor_data`.
df = pd.DataFrame(sensor_data)

# 2. Drop any row where BOTH 'Temp_C' and 'Humidity_Pct' are missing (NaN).
df = df.dropna(subset=['Temp_C', 'Humidity_Pct'], how='all') # how='all'to display all the row, which not include which includes NAN


# 3. Fill remaining missing values in 'Temp_C' with the average (mean) temperate
df['Temp_C'] = df['Temp_C'].fillna(df['Temp_C'].mean())

# 4. Fill remaining missing values in 'Humidity_Pct' using forward-fill (carry the previous valid hour's value forward).
df['Humidity_Pct'] = df['Humidity_Pct'].ffill()

# 5. Round 'Temp_C' to 1 decimal place and print the cleaned DataFrame.
df['Temp_C'] = df['Temp_C'].round(1)
print(df)
|    | Hour   |   Temp_C |   Humidity_Pct |
|---:|:-------|---------:|---------------:|
|  0 | 08:00  |     22.5 |             65 |
|  1 | 09:00  |     25.3 |             62 |
|  2 | 10:00  |     25   |             62 |
|  4 | 12:00  |     28.4 |             55 |
|  5 | 13:00  |     25.3 |             53 |
