Project Name: hospital_patient_wait_time_analyzer.py
(Hospital Patient Wait Time & Discharge Analyzer Using Pandas)

The Problem (Question):
You are analyzing emergency room logs for a clinic tracking 6 patients across
different departments. Using Pandas, write a Python program that:

1. Creates a DataFrame with columns: Patient_ID, Department, Arrival_Time,
   Seen_Time (as datetime strings), and Severity ('High', 'Medium', 'Low').
2. Converts Arrival_Time and Seen_Time to proper datetime objects and
   calculates each patient's Wait_Minutes.
3. Flags any patient who waited longer than 30 minutes as 'Delayed'
   (otherwise 'On Time') in a new column called Wait_Status.
4. Groups by Department to calculate the Average_Wait_Minutes and
   Total_Patients.
5. Identifies the longest waiting patient and prints a summary of wait times
   grouped by Severity level.

import pandas as pd

# 1. Patient arrival & consultation log dataset
data = {
    "Patient_ID": ["P001", "P002", "P003", "P004", "P005", "P006"],
    "Department": ["ER", "Cardiology", "ER", "Pediatrics", "Cardiology", "Pediatrics"],
    "Arrival_Time": [
        "2026-12-18 08:00", "2026-12-18 08:15", "2026-12-18 08:30",
        "2026-12-18 09:00", "2026-12-18 09:10", "2026-12-18 09:20"
    ],
    "Seen_Time": [
        "2026-12-18 08:20", "2026-12-18 09:00", "2026-12-18 09:15",
        "2026-12-18 09:25", "2026-12-18 09:30", "2026-12-18 10:00"
    ],
    "Severity": ["High", "Medium", "Low", "Medium", "High", "Low"]
}

df = pd.DataFrame(data)

# 2. Convert strings to datetime and calculate Wait_Minutes
df["Arrival_Time"] = pd.to_datetime(df["Arrival_Time"])
df["Seen_Time"] = pd.to_datetime(df["Seen_Time"])
df["Wait_Minutes"] = (df["Seen_Time"] - df["Arrival_Time"]).dt.total_seconds() / 60

# 3. Flag patients waiting > 30 minutes as 'Delayed'
df["Wait_Status"] = df["Wait_Minutes"].apply(lambda x: "Delayed" if x > 30 else "On Time")

# 4. Department summary
dept_summary = df.groupby("Department").agg(
    Total_Patients=("Patient_ID", "count"),
    Avg_Wait_Minutes=("Wait_Minutes", "mean")
).reset_index()

# 5. Longest waiting patient & severity summary
longest_wait = df.loc[df["Wait_Minutes"].idxmax()]
severity_summary = df.groupby("Severity")["Wait_Minutes"].mean().reset_index(name="Avg_Wait_Minutes")

# Display Results
print("=== Patient Wait Time Log ===")
print(df[["Patient_ID", "Department", "Severity", "Wait_Minutes", "Wait_Status"]].to_string(index=False))

print("\n=== Department Summary ===")
print(dept_summary.to_string(index=False))

print(f"\nLongest Wait: {longest_wait['Patient_ID']} in {longest_wait['Department']} "
      f"({longest_wait['Wait_Minutes']:.0f} minutes)")

print("\n=== Average Wait by Severity ===")
print(severity_summary.to_string(index=False))

Expected Output (How It Runs):
=== Patient Wait Time Log ===
Patient_ID Department Severity  Wait_Minutes Wait_Status
      P001         ER     High          20.0     On Time
      P002 Cardiology   Medium          45.0     Delayed
      P003         ER      Low          45.0     Delayed
      P004 Pediatrics   Medium          25.0     On Time
      P005 Cardiology     High          20.0     On Time
      P006 Pediatrics      Low          40.0     Delayed

=== Department Summary ===
Department  Total_Patients  Avg_Wait_Minutes
Cardiology               2              32.5
        ER               2              32.5
Pediatrics               2              32.5

Longest Wait: P002 in Cardiology (45 minutes)

=== Average Wait by Severity ===
Severity  Avg_Wait_Minutes
    High              20.0
     Low              42.5
  Medium              35.0
