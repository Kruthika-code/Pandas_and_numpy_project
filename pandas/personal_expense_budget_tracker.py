Project Name: personal_expense_budget_tracker.py
(Personal Expense & Monthly Budget Variance Tracker Using Pandas)

The Problem (Question):
You are building a personal finance tool to track monthly spending against
allocated category budgets. Using Pandas, write a Python program that:

1. Creates two DataFrames:
   - expenses_df: Transaction_ID, Category, Description, and Amount.
   - budget_df: Category and Monthly_Budget.
2. Groups expenses_df by Category to calculate Total_Spent and Transaction_Count.
3. Merges the spending summary with budget_df using pd.merge().
4. Calculates Variance (Monthly_Budget - Total_Spent) and flags each category
   as 'Over Budget' if Variance < 0, otherwise 'Within Budget'.
5. Calculates the total monthly budget, total spent, overall variance, and
   identifies the category with the highest spending.

import pandas as pd

# 1. Create transactions and budget DataFrames
expenses_data = {
    "Transaction_ID": ["T1", "T2", "T3", "T4", "T5", "T6", "T7"],
    "Category": ["Food", "Rent", "Transport", "Food", "Entertainment", "Transport", "Entertainment"],
    "Description": ["Groceries", "Monthly Rent", "Metro Pass", "Dining Out", "Concert", "Uber", "Streaming"],
    "Amount": [220.0, 1200.0, 80.0, 150.0, 120.0, 45.0, 30.0]
}

budget_data = {
    "Category": ["Food", "Rent", "Transport", "Entertainment"],
    "Monthly_Budget": [350.0, 1200.0, 150.0, 100.0]
}

expenses_df = pd.DataFrame(expenses_data)
budget_df = pd.DataFrame(budget_data)

# 2. Aggregate spending by Category
spending_summary = expenses_df.groupby("Category").agg(
    Transaction_Count=("Transaction_ID", "count"),
    Total_Spent=("Amount", "sum")
).reset_index()

# 3. Merge spending summary with budget targets
report = pd.merge(budget_df, spending_summary, on="Category", how="left")

# 4. Calculate Variance and Status
report["Variance"] = report["Monthly_Budget"] - report["Total_Spent"]
report["Status"] = report["Variance"].apply(lambda x: "Over Budget" if x < 0 else "Within Budget")

# 5. Overall totals and top spending category
total_budget = report["Monthly_Budget"].sum()
total_spent = report["Total_Spent"].sum()
overall_variance = total_budget - total_spent
top_category = report.loc[report["Total_Spent"].idxmax()]

# Display Results
print("=== Monthly Budget vs. Actual Spending ===")
print(report.to_string(index=False))

print("\n=== Overall Summary ===")
print(f"Total Monthly Budget: ${total_budget:,.2f}")
print(f"Total Spent:          ${total_spent:,.2f}")
print(f"Overall Variance:     ${overall_variance:,.2f}")
print(f"Highest Spend Category: {top_category['Category']} (${top_category['Total_Spent']:,.2f})")

Expected Output (How It Runs):
=== Monthly Budget vs. Actual Spending ===
     Category  Monthly_Budget  Transaction_Count  Total_Spent  Variance        Status
         Food           350.0                  2        370.0     -20.0   Over Budget
         Rent          1200.0                  1       1200.0       0.0 Within Budget
    Transport           150.0                  2        125.0      25.0 Within Budget
Entertainment           100.0                  2        150.0     -50.0   Over Budget

=== Overall Summary ===
Total Monthly Budget: $1,800.00
Total Spent:          $1,845.00
Overall Variance:     $-45.00
Highest Spend Category: Rent ($1,200.00)
