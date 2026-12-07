Project Scenario:
You are helping an e-commerce supply chain team forecast next month's net profit under uncertainty. 
Daily unit demand fluctuates normally around 500 units (with a standard deviation of 80), while shipping cost per order varies uniformly between ₹40 and ₹65.
Using NumPy's modern random generator (np.random.default_rng), simulate 10,000 business scenarios in one vectorized pass to estimate expected profit, 95% confidence bounds (np.percentile), 
and the probability of hitting a ₹1,50,000 profit target.

import numpy as np

# Project Scenario:
# Run a 10,000-trial Monte Carlo simulation of daily net profit under uncertain
# customer demand and shipping costs using vectorized NumPy random sampling.

# Business Constants
UNIT_PRICE = 650.0       # Selling price per unit (INR)
UNIT_COST = 310.0        # Manufacturing cost per unit (INR)
FIXED_OVERHEAD = 18000.0 # Daily warehouse & staff overhead (INR)
N_SIMULATIONS = 10000

# Tasks:
# 1. Initialize a reproducible random generator with `rng = np.random.default_rng(seed=42)`.
rng = np.random.default_rng(seed=42)

# 2. Simulate `N_SIMULATIONS` daily unit demands using `rng.normal(loc=500, scale=80, size=N_SIMULATIONS)`,
#    clip negative/unrealistic demand to `[200, 900]` using `np.clip()`, and round to integers (`simulated_demand`).
raw_demand = rng.normal(loc=500, scale=80, size=N_SIMULATIONS)
simulated_demand = np.round(np.clip(raw_demand, 200, 900)).astype(int)

# 3. Simulate `N_SIMULATIONS` daily shipping rates per unit using `rng.uniform(low=40.0, high=65.0, size=N_SIMULATIONS)`
#    into `shipping_per_unit`.
shipping_per_unit = rng.uniform(low=40.0, high=65.0, size=N_SIMULATIONS)

# 4. Compute the 1D array `daily_profit` across all 10,000 trials:
#    `daily_profit = simulated_demand * (UNIT_PRICE - UNIT_COST - shipping_per_unit) - FIXED_OVERHEAD`
#    Then print:
#    - Mean expected daily profit (`np.mean(daily_profit)`)
#    - 5th and 95th percentile profit bounds (`np.percentile(daily_profit, [5, 95])`)
#    - Probability (%) of achieving profit >= 150,000 (`np.mean(daily_profit >= 150000) * 100`)
daily_profit = simulated_demand * (UNIT_PRICE - UNIT_COST - shipping_per_unit) - FIXED_OVERHEAD

mean_profit = np.mean(daily_profit)
p5, p95 = np.percentile(daily_profit, [5, 95])
prob_target = np.mean(daily_profit >= 150000) * 100

print(f"Expected Daily Profit : ₹{mean_profit:,.2f}")
print(f"90% Confidence Range  : ₹{p5:,.2f} to ₹{p95:,.2f}")
print(f"Chance of >= ₹1.5L    : {prob_target:.2f}%")

Expected Daily Profit : ₹125,474.18
90% Confidence Range  : ₹86,998.38 to ₹164,303.38
Chance of >= ₹1.5L    : 14.68%
