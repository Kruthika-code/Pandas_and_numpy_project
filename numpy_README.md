# 🔢 NumPy Project Track 

A progressive collection of real-world scientific computing, signal processing, linear algebra, and machine learning projects built with **NumPy**. Click any file link below to open the code directly.

| Level | Project Title | Key NumPy Concepts | File Link |
| :---: | :--- | :--- | :--- |
| **1** | Solar Farm Power Generation & Vectorized Array Math | `np.array()`, `.shape`, `.dtype`, `axis` aggregation | [solar_array_metrics.py](./numpy/solar_array_metrics.py) |
| **2** | Grayscale Image Patch Slicing & Boolean Masking | 2D slicing, boolean indexing, `.copy()`, in-place masking | [pixel_masking_slicing.py](./numpy/pixel_masking_slicing.py) |
| **3** | ML Feature Standardization & Broadcasting | Broadcasting, Z-score (`mean`, `std`), Min-Max scaling | [broadcasting_feature_scaling.py](./numpy/broadcasting_feature_scaling.py) |
| **4** | Multi-Batch Sensor Reshaping, Stacking & Splitting | `.reshape()`, `np.vstack()`, `np.hstack()`, `np.vsplit()` | [matrix_reshaping_stacking.py](./numpy/matrix_reshaping_stacking.py) |
| **5** | Monte Carlo Demand & Revenue Simulation | `np.random.default_rng()`, `normal()`, `uniform()`, `np.clip()`, `np.percentile()` | [monte_carlo_sales_simulation.py](./numpy/monte_carlo_sales_simulation.py) |
| **6** | Linear Algebra & Portfolio Allocation Solver | `@` matrix multiplication, `np.dot()`, `np.linalg.solve()`, `np.allclose()` | [linear_algebra_portfolio_weights.py](./numpy/linear_algebra_portfolio_weights.py) |
| **7** | Predictive Maintenance Vibration FFT & Filtering | `np.fft.rfft()`, `np.fft.rfftfreq()`, `np.fft.irfft()` | [signal_fft_frequency_filter.py](./numpy/signal_fft_frequency_filter.py) |
| **8** | Rocket Trajectory Curve Fitting & Kinematics | `np.polyfit()`, `np.polyval()`, `np.polyder()`, RMSE | [polynomial_curve_fitting.py](./numpy/polynomial_curve_fitting.py) |
| **9** | Eigenvalues, SVD & Low-Rank Matrix Compression | `np.linalg.svd()`, `np.diag()`, rank-$k$ reconstruction | [svd_image_compression.py](./numpy/svd_image_compression.py) |
| **10** | Pairwise Euclidean Distance & Einstein Summation | 3D broadcasting (`np.newaxis`), `np.argmin()`, `np.einsum()` | [einsum_batch_distance_matrix.py](./numpy/einsum_batch_distance_matrix.py) |
| **11** | High-Speed Flight Telemetry Structured Arrays | Custom `np.dtype`, field indexing, `np.argsort()` | [structured_arrays_sorting.py](./numpy/structured_arrays_sorting.py) |
| **12** | Zero-Copy Sliding Windows & Moving Statistics | `sliding_window_view()`, rolling mean/max/min/spread | [sliding_windows_stride_tricks.py](./numpy/sliding_windows_stride_tricks.py) |
| **13** | Customer Spend Distribution & Quantile Binning | `np.digitize()`, `np.bincount(weights=...)`, `np.histogram()` | [histogram_binning_digitize.py](./numpy/histogram_binning_digitize.py) |
| **14** | Missing Sensor Recovery & IQR Outlier Winsorization | `np.isnan()`, `np.nanmedian()`, `np.where()`, IQR `np.clip()` | [nan_outlier_imputation.py](./numpy/nan_outlier_imputation.py) |
| **15** | Pure-NumPy 2-Layer Neural Network Forward Pass | `@`, ReLU (`np.maximum`), stable Softmax, Cross-Entropy loss | [numpy_neural_network_forward.py](./numpy/numpy_neural_network_forward.py) |
| **16** | Sensor Array Calibration & Offset Normalization | Array calibration, offset correction, vectorized scaling | [sensor_array_calibration.py](./numpy/sensor_array_calibration.py) |
| **17** | Pure-NumPy Logistic Regression & Gradient Descent Engine | Vectorized Sigmoid, Binary Cross-Entropy, `.T` gradients, `np.clip()` | [logistic_regression_gradient_descent.py](numpy/logistic_regression_gradient_descent.py) |
| **18** | Retail Sales & Profit Optimizer | `np.nanmean()`, `np.where()`, `np.isnan()`, `np.sum()`, `np.mean()`, `np.argmax()` | [smart_retail_sales_optimizer.py](./numpy/smart_retail_sales_optimizer.py) |
| **19** | Student Exam Score & Grade Curve Analyzer | `np.mean()`, `np.where()`, `np.clip()`, `np.argmax()` | [student_exam_grade_analyzer.py](./numpy/student_exam_grade_analyzer.py) |
| **20** | Stock Portfolio Return & Volatility Analyzer | `@` (dot product), `np.mean()`, `np.std()`, `np.cumprod()` | [stock_portfolio_risk_analyzer.py](./numpy/stock_portfolio_risk_analyzer.py) |
| **21** | Warehouse Inventory & Reorder Alert System | `np.maximum()`, `@` (dot product), `np.sum()` | [warehouse_inventory_demand_tracker.py](./numpy/warehouse_inventory_demand_tracker.py) |
| **22** | Weekly Fitness Step & Calorie Burn Tracker | `np.sum()`, `np.mean()`, `np.argmax()`, boolean masking (`>=`) | [fitness_step_goal_tracker.py](./numpy/fitness_step_goal_tracker.py) |
| *23* | Cosine Similarity Movie Recommender | `np.linalg.norm()` , matrix multiplication (`@`) , `np.where()` , `np.argsort()` | [cosine_similarity_recommender.py](cosine_similarity_recommender.py) |
| *24* | Monte Carlo Pi Estimator | `np.random.default_rng()` , vectorized distance , `np.mean()` , `np.argmin()` | [monte_carlo_pi_estimator.py](monte_carlo_pi_estimator.py) |
| *25* | Sobel 2D Edge Detector & Image Filter | `np.pad()` , `sliding_window_view()` , `np.einsum()` , gradient magnitude | [sobel_edge_detector.py](sobel_edge_detector.py) |
| *26* | K-Means Clustering from Scratch | broadcasting , `np.linalg.norm()` , `np.argmin()` , `np.allclose()` , `np.bincount()` | [kmeans_clustering_scratch.py](kmeans_clustering_scratch.py) |
| *27* | PCA Dimensionality Reduction from Scratch | `np.cov()` , `np.linalg.eigh()` , `np.argsort()` , `np.cumsum()` , `@` | [pca_dimensionality_reduction.py](pca_dimensionality_reduction.py) |
| *28* | Multiple Linear Regression (Gradient Descent) | z-score scaling , `np.c_[]` , vectorized gradients , `np.linalg.inv()` , $R^2$ score | [linear_regression_gradient_descent.py](linear_regression_gradient_descent.py) |
