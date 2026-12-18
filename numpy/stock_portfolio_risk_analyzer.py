The Problem (Question)
You are managing a small investment portfolio with 3 stocks (Tech, Energy, Retail) and tracking their daily percentage returns over 5 trading days.
Using NumPy, write a Python program that:
1.Stores the daily returns (as decimals, e.g., 0.02 for +2%) in a 2D array (rows = days, columns = stocks).
2.Defines your portfolio weights as a 1D array: 50% Tech, 30% Energy, and 20% Retail ([0.5, 0.3, 0.2]).
3.Calculates the weighted daily portfolio return using matrix multiplication (@ or np.dot).
4.Computes each individual stock's average daily return and volatility (standard deviation).
5.Calculates the cumulative value of a $10,000 investment after the 5 days using compounding (np.cumprod).

import numpy as np

# 1. Daily returns for 5 days (rows) across 3 stocks (cols): [Tech, Energy, Retail]
returns = np.array([
    [ 0.020, -0.010,  0.005],  # Day 1
    [-0.015,  0.025,  0.010],  # Day 2
    [ 0.030,  0.005, -0.005],  # Day 3
    [ 0.010, -0.020,  0.015],  # Day 4
    [ 0.005,  0.015,  0.020]   # Day 5
])

stock_names = ["Tech", "Energy", "Retail"]

# 2. Portfolio weights (must sum to 1.0)
weights = np.array([0.50, 0.30, 0.20])

# 3. Weighted daily portfolio return using dot product / matrix multiplication
portfolio_daily_returns = returns @ weights

# 4. Individual stock average daily return & volatility (std deviation)
stock_avg_return = np.mean(returns, axis=0) * 100
stock_volatility = np.std(returns, axis=0) * 100

# 5. Cumulative portfolio value starting with $10,000
initial_investment = 10000.0
portfolio_growth = initial_investment * np.cumprod(1 + portfolio_daily_returns)

# Display Results
print("=== Stock Performance (Daily %) ===")
for i, name in enumerate(stock_names):
    print(f"{name:7s}: Avg Return = {stock_avg_return[i]:+.2f}% | Volatility = {stock_volatility[i]:.2f}%")

print("\n=== Weighted Daily Portfolio Returns (%) ===")
print(np.round(portfolio_daily_returns * 100, 3))

print("\n=== Portfolio Value Over 5 Days ($10,000 Start) ===")
for day, value in enumerate(portfolio_growth, start=1):
    print(f"Day {day}: ${value:,.2f}")

total_profit = portfolio_growth[-1] - initial_investment
print(f"\nTotal Net Profit: ${total_profit:,.2f} ({(total_profit / initial_investment) * 100:+.2f}%)")

Expected Output (How It Runs):

=== Stock Performance (Daily %) ===
Tech   : Avg Return = +1.00% | Volatility = 1.52%
Energy : Avg Return = +0.30% | Volatility = 1.63%
Retail : Avg Return = +0.90% | Volatility = 0.86%

=== Weighted Daily Portfolio Returns (%) ===
[ 0.8   0.2   1.55  0.2   1.1 ]

=== Portfolio Value Over 5 Days ($10,000 Start) ===
Day 1: $10,080.00
Day 2: $10,100.16
Day 3: $10,256.71
Day 4: $10,277.23
Day 5: $10,390.28

Total Net Profit: $390.28 (+3.90%)
