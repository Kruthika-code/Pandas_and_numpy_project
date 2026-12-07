Project Scenario:
You are building a quantitative portfolio optimizer for a wealth-management firm. 
You have a matrix of expected quarterly returns across 3 asset classes (Tech_Stocks, Gov_Bonds, Gold_ETF) under 3 economic scenarios, plus a system of linear capital-allocation constraints.
Instead of manual algebraic substitution, use NumPy's linear algebra module (np.linalg.solve, @ matrix multiplication, and transpose .T) 
to compute expected portfolio returns and solve for exact asset weights.

import numpy as np

# Project Scenario:
# Use matrix multiplication (@) and linear system solving (np.linalg.solve)
# to compute expected asset returns and solve portfolio allocation equations.

# Quarterly return (%) matrix: Rows = 3 Scenarios (Bull, Base, Bear), Columns = 3 Assets (Stocks, Bonds, Gold)
returns_matrix = np.array([
    [12.0,  3.0,  2.0],   # Bull market
    [ 6.0,  4.0,  5.0],   # Base case
    [-4.0,  5.0,  9.0]    # Bear market
], dtype=float)

# Portfolio allocation weights: [50% Stocks, 30% Bonds, 20% Gold]
weights = np.array([0.50, 0.30, 0.20])

# Tasks:
# 1. Compute the expected portfolio return (%) for each of the 3 market scenarios
#    using matrix-vector multiplication (`returns_matrix @ weights`) into `scenario_returns`,
#    and print `scenario_returns`.
scenario_returns = returns_matrix @ weights
print("Scenario Portfolio Returns (%):", scenario_returns)

# 2. Given scenario probabilities `probs = np.array([0.25, 0.50, 0.25])`, compute the
#    single probability-weighted expected return (`np.dot(probs, scenario_returns)`)
#    rounded to 2 decimal places.
probs = np.array([0.25, 0.50, 0.25])
weighted_expected_return = round(float(np.dot(probs, scenario_returns)), 2)
print("Probability-Weighted Return (%):", weighted_expected_return)

# 3. Solve a 3-variable linear allocation system `A @ x = b` using `np.linalg.solve(A, b)`
#    to find the exact capital allocation `x` (in Lakhs INR) across [Stocks, Bonds, Gold]:
#      x1 + x2 + x3 = 100        (Total capital = ₹100 Lakhs)
#      2*x1 + x2 - x3 = 110      (Risk-weighted exposure constraint)
#      x1 - 2*x2 + 3*x3 = 70     (Liquidity & hedge balance constraint)
#    Print `x` and verify `np.allclose(A @ x, b)`.
A = np.array([
    [1.0,  1.0,  1.0],
    [2.0,  1.0, -1.0],
    [1.0, -2.0,  3.0]
])
b = np.array([100.0, 110.0, 70.0])

x = np.linalg.solve(A, b)
print("\nSolved Capital Allocation [Stocks, Bonds, Gold] (₹ Lakhs):", np.round(x, 2))
print("Solution Verified (A @ x == b):", np.allclose(A @ x, b))

Scenario Portfolio Returns (%): [7.3 5.2 1.3]
Probability-Weighted Return (%): 4.75

Solved Capital Allocation [Stocks, Bonds, Gold] (₹ Lakhs): [53.64 24.55 21.82]
Solution Verified (A @ x == b): True
