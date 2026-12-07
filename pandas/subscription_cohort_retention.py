# Project Scenario:
# You are a product analyst at a subscription SaaS company tracking monthly user retention. 
# Leadership wants a cohort retention matrix showing what percentage of users 
# who signed up in a given month (Cohort_Month) stayed active in subsequent months (Months_Since_Signup), plus month-over-month active user growth.

import pandas as pd

# Project Scenario:
# Build a SaaS user cohort retention table showing active user counts and
# retention percentages by signup cohort and months since signup.

activity_logs = {
    'User_ID': [
        'U1', 'U2', 'U3', 'U4',
        'U1', 'U2', 'U3',
        'U1', 'U3',
        'U5', 'U6', 'U7',
        'U5', 'U6',
        'U8', 'U9'
    ],
    'Signup_Month': [
        '2026-01', '2026-01', '2026-01', '2026-01',
        '2026-01', '2026-01', '2026-01',
        '2026-01', '2026-01',
        '2026-02', '2026-02', '2026-02',
        '2026-02', '2026-02',
        '2026-03', '2026-03'
    ],
    'Activity_Month': [
        '2026-01', '2026-01', '2026-01', '2026-01',
        '2026-02', '2026-02', '2026-02',
        '2026-03', '2026-03',
        '2026-02', '2026-02', '2026-02',
        '2026-03', '2026-03',
        '2026-03', '2026-03'
    ]
}
# Tasks:
# 1. Create a DataFrame named `df` from `activity_logs` and convert both `'Signup_Month'`
#    and `'Activity_Month'` to monthly periods using `pd.to_datetime(...).dt.to_period('M')`.
df = pd.DataFrame(activity_logs)
df['Signup_Month'] = pd.to_datetime(df['Signup_Month']).dt.to_period('M')
df['Activity_Month'] = pd.to_datetime(df['Activity_Month']).dt.to_period('M')

# 2. Calculate `'Cohort_Index'` (number of months elapsed since signup) as an integer:
#    `(df['Activity_Month'] - df['Signup_Month']).apply(lambda x: x.n)`.
df['Cohort_Index'] = (df['Activity_Month'] - df['Signup_Month']).apply(lambda x: x.n)

# 3. Group by `['Signup_Month', 'Cohort_Index']`, count unique `'User_ID'`s (`nunique()`),
#    and `.unstack(fill_value=0)` into a cohort count matrix named `cohort_counts`.
cohort_counts = (
    df.groupby(['Signup_Month', 'Cohort_Index'])['User_ID']
    .nunique()
    .unstack(fill_value=0)
)

# 4. Divide every column of `cohort_counts` by column `0` (initial cohort size) using
#    `.div(cohort_counts[0], axis=0) * 100`, round to 1 decimal place into `retention_pct`,
#    and print both `cohort_counts` and `retention_pct`.
retention_pct = cohort_counts.div(cohort_counts[0], axis=0).mul(100).round(1)

print("Active Users by Cohort:\n", cohort_counts)
print("\nRetention Percentage (%):\n", retention_pct)

Active Users by Cohort:
 Cohort_Index  0  1  2
Signup_Month         
2026-01       4  3  2
2026-02       3  2  0
2026-03       2  0  0

Retention Percentage (%):
 Cohort_Index      0     1     2
Signup_Month                   
2026-01       100.0  75.0  50.0
2026-02       100.0  66.7   0.0
2026-03       100.0   0.0   0.0
