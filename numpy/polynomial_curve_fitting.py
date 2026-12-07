Project Scenario:You are analyzing altitude telemetry recorded from a test rocket during its first 6 seconds of vertical flight. 
Because barometric altitude sensors have slight measurement noise, 
you need to fit a smooth quadratic polynomial trajectory $h(t) = a t^2 + b t + c$ using np.polyfit(),
predict future altitude at $t = 7.5\text{ s}$ with np.polyval(),
and derive the analytical velocity equation $v(t) = \frac{dh}{dt}$ using np.polyder() to compute upward velocity at any instant.

import numpy as np

# Project Scenario:
# Fit a quadratic trajectory polynomial to noisy rocket altitude readings using np.polyfit(),
# predict future altitude with np.polyval(), and compute instantaneous velocity with np.polyder().

# Time in seconds (0 to 6s) and noisy altitude readings in meters
time_sec = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
altitude_m = np.array([2.1, 16.8, 41.5, 76.2, 120.9, 175.4, 240.3])

# Tasks:
# 1. Fit a 2nd-degree (quadratic) polynomial `coeffs = np.polyfit(time_sec, altitude_m, deg=2)`
#    and print the fitted coefficients `[a, b, c]` rounded to 3 decimal places.
coeffs = np.polyfit(time_sec, altitude_m, deg=2)
print("Quadratic Coefficients [a, b, c]:", np.round(coeffs, 3))

# 2. Evaluate the fitted polynomial across `time_sec` using `fitted_alt = np.polyval(coeffs, time_sec)`
#    and compute the Root Mean Squared Error (RMSE):
#    `rmse = np.sqrt(np.mean((altitude_m - fitted_alt) ** 2))` rounded to 4 decimal places.
fitted_alt = np.polyval(coeffs, time_sec)
rmse = round(float(np.sqrt(np.mean((altitude_m - fitted_alt) ** 2))), 4)
print("Fit RMSE (meters)               :", rmse)

# 3. Predict the rocket's altitude at `t = 7.5` seconds using `np.polyval(coeffs, 7.5)`
#    rounded to 2 decimal places.
pred_alt_7_5 = round(float(np.polyval(coeffs, 7.5)), 2)
print("Predicted Altitude at t=7.5s    :", pred_alt_7_5, "m")

# 4. Compute the analytical velocity polynomial `vel_coeffs = np.polyder(coeffs)` (1st derivative)
#    and evaluate the rocket's upward velocity (m/s) at `t = 5.0` and `t = 7.5` seconds.
vel_coeffs = np.polyder(coeffs)
vel_5_0 = round(float(np.polyval(vel_coeffs, 5.0)), 2)
vel_7_5 = round(float(np.polyval(vel_coeffs, 7.5)), 2)

print("\nVelocity Coefficients [2a, b]   :", np.round(vel_coeffs, 3))
print(f"Velocity at t=5.0s: {vel_5_0} m/s | Velocity at t=7.5s: {vel_7_5} m/s")

Quadratic Coefficients [a, b, c]: [5.    9.686 2.114]
Fit RMSE (meters)               : 0.0639
Predicted Altitude at t=7.5s    : 356.01 m

Velocity Coefficients [2a, b]   : [10.     9.686]
Velocity at t=5.0s: 59.69 m/s | Velocity at t=7.5s: 84.69 m/s
