The Problem (Question):
You are building a fitness dashboard that tracks daily step counts for 4 users across 7 days (Monday–Sunday).
Using NumPy, write a Python program that:

1.Stores the daily step counts in a 2D array (rows = users, columns = days).
2.Calculates the total weekly steps and average daily steps for each user.
3.Determines how many days each user hit the daily goal of 10,000 steps using boolean masking.
4.Estimates the total calories burned for each user across the week (assuming 0.04 calories burned per step).
5.Identifies the most active day of the week (highest total steps combined across all users) and the overall top user.

The Solution:

import numpy as np

# 1. Daily step counts for 4 users (rows) across 7 days (Mon-Sun)
steps = np.array([
    [8500, 10200, 9400, 11000, 12500, 15000,  7800],  # User 0 (Alice)
    [6000,  7200, 8100,  6500,  9000, 10500,  8800],  # User 1 (Bob)
    [12000, 11500, 10800, 13000, 14200, 16000, 11200], # User 2 (Carol)
    [10100,  9500, 10400,  8900, 10000, 11800,  9200]  # User 3 (Dave)
])

users = ["Alice", "Bob", "Carol", "Dave"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# 2. Total weekly steps & daily average per user
weekly_totals = np.sum(steps, axis=1)
daily_averages = np.mean(steps, axis=1)

# 3. Days hitting the 10,000-step goal per user
goal_met_days = np.sum(steps >= 10000, axis=1)

# 4. Total calories burned per user (0.04 kcal per step)
calories_burned = weekly_totals * 0.04

# 5. Most active day overall & top user
day_totals = np.sum(steps, axis=0)
most_active_day_idx = np.argmax(day_totals)
top_user_idx = np.argmax(weekly_totals)

# Display Results
print("=== Weekly User Summary ===")
for i, name in enumerate(users):
    print(f"{name:5s} | Total: {weekly_totals[i]:,} | Avg/Day: {daily_averages[i]:,.0f} | "
          f"Goal Days: {goal_met_days[i]}/7 | Calories: {calories_burned[i]:,.1f} kcal")

print(f"\nMost Active Day Overall: {days[most_active_day_idx]} ({day_totals[most_active_day_idx]:,} total steps)")
print(f"Top User of the Week:    {users[top_user_idx]} ({weekly_totals[top_user_idx]:,} steps)")

Expected Output (How It Runs):

=== Weekly User Summary ===
Alice | Total: 74,400 | Avg/Day: 10,629 | Goal Days: 4/7 | Calories: 2,976.0 kcal
Bob   | Total: 56,100 | Avg/Day: 8,014 | Goal Days: 1/7 | Calories: 2,244.0 kcal
Carol | Total: 88,700 | Avg/Day: 12,671 | Goal Days: 7/7 | Calories: 3,548.0 kcal
Dave  | Total: 69,900 | Avg/Day: 9,986 | Goal Days: 4/7 | Calories: 2,796.0 kcal

Most Active Day Overall: Sat (53,300 total steps)
Top User of the Week:    Carol (88,700 steps)
