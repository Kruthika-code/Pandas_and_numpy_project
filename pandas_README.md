# 🐼 Pandas Project Track 

A progressive collection of real-world data wrangling, time-series, and analytics projects built with **Pandas**. Click any project title below to open the code directly.

| Level | Project Title | Key Pandas Concepts | File Link |
| :---: | :--- | :--- | :--- |
| **1** | E-Commerce Sales Revenue & Profit Filtering | `DataFrame`, column math, boolean filtering | [ecommerce_sales.py](./pandas/ecommerce_sales.py) |
| **2** | IoT Sensor Data Cleaning & Imputation | `isna()`, `fillna()`, median imputation, duplicates | [sensor_data_cleaning.py](./pandas/sensor_data_cleaning.py) |
| **3** | Multi-Branch Retail GroupBy Summary | `groupby()`, `.agg()`, multi-metric aggregation | [retail_branch_summary.py](./pandas/retail_branch_summary.py) |
| **4** | Customer & Order Relational Joins | `pd.merge()` (`inner` & `left`), null handling | [customer_order_merge.py](./pandas/customer_order_merge.py) |
| **5** | HR Payroll & Attendance Audit | `np.where()`, conditional logic, sorting | [hr_payroll_audit.py](./pandas/hr_payroll_audit.py) |
| **6** | Website Traffic Time-Series Resampling | `pd.to_datetime()`, `.resample('D')`, time indexing | [website_traffic_timeseries.py](./pandas/website_traffic_timeseries.py) |
| **7** | Support Ticket Regex & `.str` Text Cleanup | `.str.strip()`, `.str.replace()`, `.str.extract()` | [support_ticket_cleanup.py](./pandas/support_ticket_cleanup.py) |
| **8** | Regional Category Revenue Matrix | `pivot_table()`, `margins=True`, `pd.melt()` | [regional_category_pivot.py](./pandas/regional_category_pivot.py) |
| **9** | Sales Rep Leaderboard & Window Ranking | `groupby().transform()`, `.rank()`, `.apply()` | [sales_leaderboard_windows.py](./pandas/sales_leaderboard_windows.py) |
| **10** | Multi-Warehouse Inventory Pipeline | `MultiIndex`, `.xs()`, chainable `.pipe()` | [logistics_multiindex_pipeline.py](./pandas/logistics_multiindex_pipeline.py) |
| **11** | SaaS Subscription Cohort Retention Matrix | `Period('M')`, `.nunique()`, `.unstack()`, `.div()` | [subscription_cohort_retention.py](./pandas/subscription_cohort_retention.py) |
| **12** | E-Commerce Customer RFM Segmentation | `pd.qcut()`, quantile scoring, `np.select()` | [ecommerce_rfm_segmentation.py](./pandas/ecommerce_rfm_segmentation.py) |
| **13** | Checkout A/B Test & Conversion Funnel | `pd.crosstab()`, `normalize='index'`, named `.agg()` | [ab_test_conversion_funnel.py](./pandas/ab_test_conversion_funnel.py) |
| **14** | Cold-Storage Telemetry As-Of Time Joins | `.interpolate()`, `pd.merge_asof()`, `Timedelta` | [sensor_telemetry_asof_merge.py](./pandas/sensor_telemetry_asof_merge.py) |
| **15** | Stock Portfolio Rolling Volatility & EWM | `.pct_change()`, `.rolling()`, `.ewm()` | [financial_portfolio_rolling_ewm.py](./pandas/financial_portfolio_rolling_ewm.py) |
| **16** | High-Frequency Retail Anomaly & Margin Optimization | `df.eval()`, `.query()`, `.clip()`, `pd.cut()` | [retail_margin_anomaly_eval.py](pandas/retail_margin_anomaly_eval.py) |
| **17** | Employee Attendance & Overtime Payroll Tracker | `groupby().transform()`, `fillna()`, `clip()`, `groupby().agg()`, `reset_index()` | [employee_attendance_overtime_tracker.py](./pandas/employee_attendance_overtime_tracker.py) |
| **18** | E-Commerce Customer Order & Churn Risk Analyzer | boolean filtering, `apply()` with `lambda`, `groupby().agg()`, `idxmax()`, `sort_values()` | [ecommerce_customer_order_analyzer.py](./pandas/ecommerce_customer_order_analyzer.py) |
| **19** | Hospital Patient Wait Time & Discharge Analyzer | `pd.to_datetime()`, `.dt.total_seconds()`, `apply()`, `groupby().agg()`, `idxmax()` | [hospital_patient_wait_time_analyzer.py](./pandas/hospital_patient_wait_time_analyzer.py) |
| **20** | Movie Ratings & Streaming Platform Analyzer | column arithmetic, boolean filtering, `sort_values()`, `groupby().agg()`, `idxmax()` | [movie_ratings_streaming_analyzer.py](./pandas/movie_ratings_streaming_analyzer.py) |
| **21** | Personal Expense & Monthly Budget Variance Tracker | `groupby().agg()`, `pd.merge()`, `apply()` with `lambda`, `sum()`, `idxmax()` | [personal_expense_budget_tracker.py](./pandas/personal_expense_budget_tracker.py) |
| *22* | Food Delivery Performance & Delay Analyzer | `pd.to_datetime()` , `clip()` , `groupby().transform()` , `groupby().agg()` | [food_delivery_performance_analyzer.py](food_delivery_performance_analyzer.py) |
| *23* | Air Quality Index & Rolling PM2.5 Analyzer | `ffill()` , `rolling().mean()` , `pd.cut()` , `isin()` | [air_quality_index_analyzer.py](air_quality_index_analyzer.py) |
| *24* | IPL Match & Batter Performance Analytics | `pd.merge()` , boolean flags , multi-column `sort_values()` , `groupby().agg()` | [ipl_match_analytics.py](ipl_match_analytics.py) |
| *25* | Banking Transaction Fraud & Risk Detector | `diff()` , `shift()` , z-score normalization , `pd.cut()` | [banking_fraud_detector.py](banking_fraud_detector.py) |
| *26* | SaaS Customer Churn & Retention Analyzer | date arithmetic , `fillna()` , `pd.merge()` , `groupby(..., observed=False)` | [saas_churn_retention_analyzer.py](saas_churn_retention_analyzer.py) |
| *27* | E-Commerce RFM Customer Segmentation | `pd.qcut()` , `rank(method="first")` , custom `apply()` | [ecommerce_rfm_customer_segmentation.py](ecommerce_rfm_customer_segmentation.py) |
| *28* | Hospital ER Wait Time & SLA Breach Analyzer | `dt.hour` , `map()` , multi-timestamp deltas , `groupby().agg()` | [hospital_er_wait_time_analyzer.py](hospital_er_wait_time_analyzer.py) |
| *29* | Supply Chain Inventory Turnover & Stockout Analyzer | `np.select()` , `np.where()` , `np.ceil()` , `clip()` | [supply_chain_inventory_analyzer.py](supply_chain_inventory_analyzer.py) |
