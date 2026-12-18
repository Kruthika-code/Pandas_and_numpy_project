Project Name: employee_attendance_overtime_tracker.py
(Employee Attendance & Overtime Payroll Tracker Using Pandas)

The Problem (Question):
You are building an HR operations script to track 5 days of shift logs for
4 employees. Using Pandas, write a Python program that:

1. Creates a DataFrame with columns: Employee, Department, Hours_Worked, and Hourly_Rate.
2. Fills any missing Hours_Worked values (NaN) with the average hours worked
   for that employee's Department.
3. Calculates each employee's Overtime Hours (any hours worked above 40 hours
   in the week; otherwise 0).
4. Computes Total Pay using regular pay for the first 40 hours and 1.5x overtime
   pay for any hours above 40.
5. Generates a Department Summary showing total overtime hours and total payroll
   per department.


import pandas as pd
import numpy as np

# 1. Weekly shift log dataset
data = {
    "Employee": ["Alice", "Bob", "Carol", "Dave"],
    "Department": ["Engineering", "Engineering", "Sales", "Sales"],
    "Hours_Worked": [45.0, np.nan, 42.0, 38.0],
    "Hourly_Rate": [50.0, 40.0, 30.0, 35.0]
}

df = pd.DataFrame(data)

# 2. Fill missing Hours_Worked with the Department average
dept_avg_hours = df.groupby("Department")["Hours_Worked"].transform("mean")
df["Hours_Worked"] = df["Hours_Worked"].fillna(dept_avg_hours)

# 3. Calculate Regular Hours (capped at 40) and Overtime Hours (> 40)
df["Regular_Hours"] = df["Hours_Worked"].clip(upper=40)
df["Overtime_Hours"] = (df["Hours_Worked"] - 40).clip(lower=0)

# 4. Calculate Total Pay (1.5x rate for overtime)
df["Total_Pay"] = (
    df["Regular_Hours"] * df["Hourly_Rate"]
    + df["Overtime_Hours"] * df["Hourly_Rate"] * 1.5
)

# 5. Department summary
dept_summary = df.groupby("Department").agg(
    Total_Overtime_Hours=("Overtime_Hours", "sum"),
    Total_Payroll=("Total_Pay", "sum")
).reset_index()

# Display Results
print("=== Employee Payroll Table ===")
print(df[["Employee", "Department", "Hours_Worked", "Overtime_Hours", "Total_Pay"]].to_string(index=False))

print("\n=== Department Summary ===")
print(dept_summary.to_string(index=False))

Expected Output (How It Runs):
=== Employee Payroll Table ===
Employee  Department  Hours_Worked  Overtime_Hours  Total_Pay
   Alice Engineering          45.0             5.0     2375.0
     Bob Engineering          45.0             5.0     1900.0
   Carol       Sales          42.0             2.0     1290.0
    Dave       Sales          38.0             0.0     1330.0

=== Department Summary ===
 Department  Total_Overtime_Hours  Total_Payroll
Engineering                  10.0         4275.0
      Sales                   2.0         2620.0
