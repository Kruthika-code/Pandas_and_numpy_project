Project Scenario:
You are assisting the HR Analytics team with their annual compensation review.
They have a dataset of employees across different departments and performance ratings, 
and they need you to filter out the top-performing Engineering and Data Science staff to calculate their annual performance bonus.
import pandas as pd

# Project Scenario:
# Filter top-performing Engineering & Data Science employees and calculate their 15% annual bonus.

hr_data = {
    'Emp_ID': ['E101', 'E102', 'E103', 'E104', 'E105', 'E106'],
    'Name': ['Aarav', 'Priya', 'Rohan', 'Sneha', 'Vikram', 'Ananya'],
    'Department': ['Engineering', 'Marketing', 'Data Science', 'Engineering', 'HR', 'Data Science'],
    'Salary': [92000, 68000, 105000, 78000, 61000, 112000],
    'Rating': [4.8, 4.2, 4.9, 3.9, 4.5, 4.7]
}

# Tasks:
# 1. Create a DataFrame named `df` from `hr_data`.
df = pd.DataFrame(hr_data)

# 2. Filter `df` into a new DataFrame named `eligible_df` containing employees who:
#    - Are in 'Engineering' OR 'Data Science' (use .isin()), AND
#    - Have a 'Rating' greater than or equal to 4.5.
eligible_df = df[
    (df['Department'].isin(['Engineering', 'Data Science'])) & 
    (df['Rating'] >= 4.5)
]
eligible_df

# 3. In `eligible_df`, add a new column 'Bonus' equal to 15% (0.15) of their 'Salary'.
eligible_df['Bonus'] = eligible_df['Salary'] * 0.15

# 4. Print `eligible_df` showing only the columns: 'Name', 'Department', 'Salary', and 'Bonus'.
print(eligible_df[['Name', 'Department', 'Salary', 'Bonus']])

|    | Name   | Department   |   Salary |   Bonus |
|---:|:-------|:-------------|---------:|--------:|
|  0 | Aarav  | Engineering  |    92000 |   13800 |
|  2 | Rohan  | Data Science |   105000 |   15750 |
|  5 | Ananya | Data Science |   112000 |   16800 |
