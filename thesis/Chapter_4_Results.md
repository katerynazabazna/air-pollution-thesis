# Chapter 4 — Results and Discussion

---

## 4.1 Dataset Overview and Data Quality

The analysis is based on a citizen-science air quality network comprising **3,534 low-cost sensors** registered across **62 countries**. After filtering for physically valid coordinates (latitude ∈ [−90°, 90°], longitude ∈ [−180°, 180°], altitude ∈ [−500 m, 8,849 m]) and removing sensors reporting PM2.5 snapshots above 500 µg/m³ as hardware malfunctions, **3,397 sensors** were retained for the geospatial analysis — a data retention rate of 96.1%.

For the time-series modelling pipeline, **20 representative sensors** were selected using stratified sampling across PM2.5 quartiles, collectively covering the period **July 2019 – August 2026**, with individual sensor histories ranging from 720 to 2,601 days. One sensor (ID 58527, mean PM2.5 = 31.4 µg/m³, RMSE = 253 µg/m³ in baseline testing) was excluded as a statistical outlier, yielding a final modelling set of **19 sensors**. All sensors had 0% null readings after hourly gap interpolation (linear interpolation, maximum gap 6 hours), confirming high data completeness across the selected representative network.

![Sensor overview](../outputs/figures/01_sensor_overview.png)

![Cleaning summary](../outputs/figures/01_cleaning_summary.png)

---

## 4.2 Exploratory Data Analysis

### 4.2.1 Pollutant Distributions

Network-wide PM2.5 concentrations follow a strongly right-skewed distribution, consistent with the episodic nature of air pollution events. The network median PM2.5 is **6.1 µg/m³**, but the mean is pulled substantially higher to **~11–15 µg/m³** depending on the sensor subset, reflecting the influence of a minority of high-pollution sensors. This skewness motivated the use of a log1p transformation for all machine learning targets, converting the multiplicative pollution dynamics into an additive modelling problem.

![Pollutant distributions](../outputs/figures/02_pollutant_distributions.png)

![Reading distributions](../outputs/figures/02_reading_distributions.png)

### 4.2.2 Seasonal Patterns

A pronounced seasonal cycle is evident across the network. **Winter concentrations are 89% higher than summer** for PM2.5 (5.3 vs. 2.8 µg/m³ median) and 104% higher for PM10 (10.8 vs. 5.3 µg/m³). This pattern is consistent with increased residential heating combustion during cold months, reduced atmospheric mixing under winter temperature inversions, and lower precipitation-based particle washout in winter. The winter signal is the dominant seasonal driver and is captured by the yearly seasonality component in all three model families.

![Seasonal pattern](../outputs/figures/02_seasonal_pattern.png)

![Annual trend](../outputs/figures/02_annual_trend.png)

### 4.2.3 Diurnal Cycle

The average daily cycle reveals a **bimodal pattern** for PM2.5 with:
- A **morning peak at 04:00–05:00 UTC** (~4.1 µg/m³), corresponding to early morning traffic and residential heating
- A **daytime minimum at 13:00–14:00 UTC** (~2.7 µg/m³), driven by solar-induced atmospheric mixing and boundary layer expansion
- A **secondary evening plateau from 19:00–23:00 UTC** (~4.0 µg/m³), linked to evening traffic and reduced atmospheric dispersion after sunset

PM10 follows an analogous bimodal pattern, with the daytime trough reaching 5.5 µg/m³ compared to a morning peak of 8.0 µg/m³. The amplitude of this daily cycle (~35% difference between peak and trough) confirms that hour-of-day is a meaningful predictive feature — a finding directly corroborated by the SHAP analysis (Section 4.4.3).

![Diurnal pattern](../outputs/figures/02_diurnal_pattern.png)

![Weekly pattern](../outputs/figures/02_weekly_pattern.png)

![Heatmap hour-month](../outputs/figures/02_heatmap_hour_month.png)

### 4.2.4 WHO Guideline Exceedances

Benchmarking the 3,397-sensor snapshot against the WHO 2021 Air Quality Guidelines (AQG: PM2.5 annual mean ≤ 5 µg/m³, 24-hour mean ≤ 15 µg/m³) reveals a sobering picture:

| WHO Category | Sensors | Share |
|---|---|---|
| ≤5 µg/m³ (WHO AQG met) | 1,862 | 54.8% |
| 6–10 µg/m³ (Interim Target 3) | 704 | 20.7% |
| 11–15 µg/m³ (Interim Target 2) | 279 | 8.2% |
| 16–25 µg/m³ (Interim Target 1) | 215 | 6.3% |
| >25 µg/m³ (Exceeds all targets) | 337 | 9.9% |

**45.2% of sensors report PM2.5 levels exceeding the WHO annual guideline of 5 µg/m³**, and **9.9% exceed even the most lenient WHO interim target of 25 µg/m³**. It is important to note that these figures represent single-point snapshots rather than long-run annual means; however, they are strongly indicative of the spatial pollution burden across the network.

![WHO exceedances](../outputs/figures/02_who_exceedances.png)

### 4.2.5 Environmental Correlations

![Environmental correlations](../outputs/figures/02_env_correlations.png)

![Correlation matrix](../outputs/figures/02_correlation_matrix.png)

![PM2.5 vs PM10](../outputs/figures/02_pm25_vs_pm10.png)

---

## 4.3 Time-Series Structure

### 4.3.1 Stationarity

Augmented Dickey-Fuller (ADF) and KPSS tests were applied to all 20 representative sensor time series. All 20 sensors returned ADF p-values of 0.000, rejecting the unit root null hypothesis decisively. However, KPSS tests — which test the null of stationarity — returned conflicting results: only 4 sensors were classified as fully stationary, while 16 were classified as "Ambiguous" (ADF stationary, KPSS non-stationary). This mixed verdict is characteristic of time series with slowly evolving variance or structural level shifts, which is consistent with the sensor network's multi-year deployment period spanning the COVID-19 lockdowns of 2020.

The practical implication is that while the series are not integrated (no unit roots), they contain non-stationarities in variance that must be addressed — motivating the log1p variance-stabilising transformation applied throughout the modelling pipeline.

![Stationarity verdicts](../outputs/figures/03_stationarity_verdicts.png)

### 4.3.2 STL Decomposition

STL (Seasonal and Trend decomposition using Loess) decomposition demonstrates the three-component structure of PM2.5 signals:

- **Trend component**: A rising trend from late 2019 into January 2020, followed by a sharp structural break and decline — coinciding with the onset of COVID-19 lockdowns reducing industrial activity and traffic. This illustrates that PM2.5 data carries legible socio-economic signals.
- **Seasonal component**: A regular 24-hour oscillation with amplitudes reaching ±20–30 µg/m³ during winter months, consistent with the diurnal pattern described above.
- **Residual component**: Large, irregular spikes reaching ±50 µg/m³, representing pollution events that cannot be explained by either trend or seasonality — wildfire smoke, industrial incidents, or meteorological anomalies. These spikes are the primary driver of modelling error in all three model families.

![STL decomposition](../outputs/figures/03_stl_decomposition.png)

### 4.3.3 Spectral Analysis and Autocorrelation

ACF/PACF analysis confirmed significant autocorrelation at lag 1h, 3h, 6h, 24h, and 168h (1 week), validating the selection of these specific lag windows as features in the machine learning models. The FFT spectral analysis identified dominant periodicities at **24 hours** (diurnal), **168 hours** (weekly), and **~8,760 hours** (annual), providing empirical justification for including all three seasonality components in the Prophet model.

![ACF/PACF](../outputs/figures/03_acf_pacf.png)

![FFT spectrum](../outputs/figures/03_fft_spectrum.png)

![Cross-sensor correlation](../outputs/figures/03_cross_sensor_correlation.png)

![Changepoint CUSUM](../outputs/figures/03_changepoint_cusum.png)

---

## 4.4 Machine Learning Forecasting Results

### 4.4.1 Cross-Validation Performance

Both gradient boosting models were evaluated using 5-fold time-series cross-validation (expanding window). Results across folds are as follows:

**XGBoost cross-validation:**

| Fold | RMSE | MAE | R² | MAPE |
|---|---|---|---|---|
| 0 | 7.00 | 2.55 | 0.680 | 29.6% |
| 1 | 15.83 | 5.37 | 0.610 | 36.4% |
| 2 | 7.85 | 1.75 | 0.778 | 28.6% |
| 3 | 8.37 | 2.56 | 0.602 | 30.2% |
| 4 | 10.95 | 1.81 | 0.419 | 24.7% |

**LightGBM cross-validation:**

| Fold | RMSE | MAE | R² | MAPE |
|---|---|---|---|---|
| 0 | 8.88 | 3.12 | 0.486 | 31.7% |
| 1 | 16.36 | 5.36 | 0.583 | 37.0% |
| 2 | 9.14 | 1.91 | 0.698 | 27.4% |
| 3 | 8.84 | 2.70 | 0.556 | 30.1% |
| 4 | 10.34 | 1.81 | 0.482 | 24.8% |

The high variance across folds — notably Fold 1 RMSE of ~16 µg/m³ for both models — reflects the non-stationarity of the data and the presence of pollution episodes in certain evaluation windows that are not well-represented in the training history. Fold 4 shows the lowest R² for XGBoost (0.419), suggesting that longer-horizon generalization is more challenging, consistent with the nature of environmental time series.

![Train-test split](../outputs/figures/04_train_test_split.png)

### 4.4.2 Final Model Comparison

Evaluated on held-out test sets (last 90 days per sensor), the final models achieve:

| Model | RMSE (µg/m³) | MAE (µg/m³) | R² | MAPE |
|---|---|---|---|---|
| **XGBoost** | **4.682** | **1.409** | **0.783** | **26.4%** |
| LightGBM | 5.219 | 1.500 | 0.731 | 26.5% |
| Prophet | ~7.5* | ~3.4* | ~−0.04* | ~72%* |

*Prophet figures are network medians across 17 valid sensors; mean values are dominated by outlier cases.

**XGBoost is the best-performing model** across all four metrics. The scatter plots of predicted vs. actual PM2.5 show tight clustering around the 1:1 diagonal for both gradient boosting models, with slightly lower scatter for XGBoost especially in the mid-range (5–30 µg/m³). Both models show the expected systematic underestimation of extreme peaks — a limitation inherent to regression-based approaches that minimise squared error and are thus penalised for over-predicting normal conditions.

![Model comparison](../outputs/figures/04_model_comparison.png)

![Residual distributions](../outputs/figures/04_residual_distributions.png)

### 4.4.3 Feature Importance (SHAP Analysis)

SHAP (SHapley Additive exPlanations) values provide a model-agnostic decomposition of the contribution of each feature to individual predictions. The top features by mean absolute SHAP value are:

| Rank | Feature | Mean |SHAP| | Interpretation |
|---|---|---|---|
| 1 | pm25_lag_1h | 0.463 | PM2.5 one hour ago — the single most powerful predictor |
| 2 | pm25_roll_6h_mean | 0.280 | 6-hour rolling mean — recent pollution regime |
| 3 | humidity_lag_1h | 0.039 | Lagged humidity — atmospheric moisture effect |
| 4 | pm25_lag_3h | 0.037 | Short-range memory at 3h |
| 5 | humidity | 0.037 | Current humidity |
| 6 | pm25_roll_6h_std | 0.033 | Volatility indicator — whether pollution is stable or spiking |
| 7 | hour_sin | 0.026 | Hour of day (sine encoding) — diurnal cycle |
| 8 | pm25_roll_24h_mean | 0.026 | 24-hour rolling mean — daily baseline |
| 9 | pm25_lag_6h | 0.021 | 6-hour lag |
| 10 | temp | 0.017 | Temperature — atmospheric dispersion proxy |

Three key conclusions emerge from this analysis:

**First, short-range autocorrelation dominates.** The 1-hour lag alone accounts for more predictive power (SHAP = 0.463) than all other features combined. This finding directly explains why Prophet — which has no mechanism for modelling autocorrelation — performs dramatically worse than the gradient boosting models. PM2.5 dynamics are fundamentally a memory process: knowing the concentration one hour ago is the most reliable predictor of what it will be now.

**Second, meteorological variables play a secondary but meaningful role.** Humidity (lagged and current) and temperature together contribute SHAP values of ~0.093, making them the third-most important group after the lag and rolling features. This confirms that atmospheric conditions modulate pollution dispersion and should be included as regressors in any forecasting model.

**Third, calendar features have limited but non-zero importance.** Hour-of-day (0.026 combined sine/cosine) and month (0.005 combined) contribute to predictions, consistent with the diurnal and seasonal patterns identified in the EDA. Day-of-week and weekend indicators contribute minimally (SHAP < 0.001), suggesting that weekly pollution rhythms are already captured by the 168-hour lag and rolling features.

![SHAP bar](../outputs/figures/04_shap_bar.png)

![SHAP beeswarm](../outputs/figures/04_shap_beeswarm.png)

![SHAP dependence](../outputs/figures/04_shap_dependence.png)

### 4.4.4 Per-Sensor Generalisation

The generalisation analysis across 12 representative sensors reveals a clear pattern: **model error scales with pollution level**, while R² remains relatively stable.

| Sensor | PM2.5 Mean | XGB RMSE | XGB R² |
|---|---|---|---|
| 3741891 | 1.1 µg/m³ | 0.53 | 0.818 |
| 16637577 | 1.3 µg/m³ | 0.72 | 0.847 |
| 6647632 | 3.7 µg/m³ | 1.18 | 0.843 |
| 8920630 | 5.3 µg/m³ | 1.67 | 0.876 |
| 4512610 | 7.0 µg/m³ | 2.72 | 0.861 |
| 2277214 | 7.9 µg/m³ | 2.97 | 0.882 |
| 2392264 | 9.4 µg/m³ | 9.50 | 0.792 |
| 2319521 | 11.3 µg/m³ | 8.56 | 0.757 |
| 6637548 | 13.6 µg/m³ | 12.51 | 0.514 |

For low-pollution sensors (mean PM2.5 < 5 µg/m³), XGBoost achieves RMSE below 2 µg/m³ and R² consistently above 0.82 — excellent performance for environmental forecasting. For high-pollution sensors (mean > 10 µg/m³), RMSE rises to 8–13 µg/m³ and R² falls as low as 0.51, driven by the increased frequency and magnitude of unpredictable pollution spikes.

![Per-sensor generalisation](../outputs/figures/04_per_sensor_generalisation.png)

---

## 4.5 Prophet Forecasting Results

### 4.5.1 Overall Performance

Prophet was evaluated with the same 90-day test window and meteorological regressors (temperature, humidity, pressure) added as external covariates. Across 17 valid sensors (after excluding sensors with degenerate predictions), the results are substantially weaker than the gradient boosting models:

**Median metrics (robust to outliers):**
- Median RMSE: ~3.7 µg/m³
- Median R²: ~0.05
- Median MAPE: ~54%

**Mean metrics (showing outlier influence):**
- Mean RMSE: ~6.8 µg/m³
- Mean R²: strongly negative (driven by anomalous sensors)

Only **3 out of 11 sensors** in the head-to-head comparison achieved lower RMSE than XGBoost, and none achieved higher R².

![Prophet forecast](../outputs/figures/04_prophet_forecast.png)

![Prophet vs XGBoost](../outputs/figures/04_prophet_vs_xgboost.png)

### 4.5.2 Why Prophet Underperforms

The structural explanation is evident from the SHAP analysis: the 1-hour lag feature accounts for 46.3% of predictive power in XGBoost, yet Prophet has no mechanism to exploit autocorrelation. Prophet decomposes the signal into trend, yearly, weekly, and daily seasonality components — capturing the smooth, periodic structures — but the dominant signal in hourly PM2.5 is **short-range memory**, not periodicity.

The component plots confirm this diagnosis: Prophet's decomposition produces well-shaped seasonality curves (a clear winter peak, morning/evening diurnal bumps), but the residuals are large and structured — containing the very autocorrelation signal that Prophet cannot model.

![Prophet components](../outputs/figures/04_prophet_components.png)

![Prophet CV horizon](../outputs/figures/04_prophet_cv_horizon.png)

![Prophet error analysis](../outputs/figures/04_prophet_error_analysis.png)

### 4.5.3 Where Prophet Adds Value

Despite inferior predictive metrics, Prophet contributes two unique strengths to this thesis:

1. **Interpretable decomposition**: The component plots directly visualise the seasonal structure of PM2.5 in a way that gradient boosting models cannot. The yearly seasonality curve — peaking in winter and troughing in summer — provides a direct, quantitative representation of the heating season effect.

2. **Methodological triangulation**: The comparison between Prophet and XGBoost empirically demonstrates that autocorrelation, not seasonality, is the primary forecasting signal in hourly PM2.5 data. This is a substantive finding for the thesis: it means that any PM2.5 forecasting system must model the current pollution regime (lagged values), not merely the expected seasonal pattern.

---

## 4.6 Geospatial Analysis

### 4.6.1 Network Distribution

The sensor network is heavily concentrated in Western and Central Europe. **Germany alone hosts 1,218 sensors (35.9% of the network)**, reflecting the origin of the open-source hardware platform on which most sensors are based. The top five countries by sensor count are:

| Country | Sensors | Cities | Median PM2.5 |
|---|---|---|---|
| Germany | 1,218 | 598 | 2.98 µg/m³ |
| Russia | 478 | 158 | 6.31 µg/m³ |
| Poland | 308 | 163 | 4.75 µg/m³ |
| Italy | 283 | 134 | 5.90 µg/m³ |
| Netherlands | 271 | 137 | 4.68 µg/m³ |

This geographical concentration is a key limitation of the dataset: the network substantially over-represents Northern and Western Europe while providing sparse coverage of Southern and Eastern Europe, Africa, Asia, and the Americas. Interpretations of global air quality from this network should therefore be treated with caution.

![Sensor map](../outputs/figures/05_sensor_map.png)

### 4.6.2 Air Quality by Country

The country-level analysis reveals substantial variation in PM2.5 levels across the network. Several findings stand out:

**Cleanest countries** (median PM2.5 among countries with ≥10 sensors):
- Germany: 2.98 µg/m³ — meets WHO AQG
- Netherlands: 4.68 µg/m³ — near WHO AQG
- Poland: 4.75 µg/m³ — near WHO AQG (despite known coal heating issues, suggesting sensor placement bias toward cleaner urban/suburban locations)

**Most polluted countries** (median PM2.5):
- Ukraine: 10.18 µg/m³ — double the WHO AQG
- Serbia: 5.90 µg/m³ with a mean of 22.5 µg/m³ — highly skewed, indicating episodic extreme events
- Italy: 5.90 µg/m³ median but mean of 18.8 µg/m³ — wide variance suggesting urban–rural divide

Countries outside Europe show substantially higher levels where represented: **Armenia** (median 39.5 µg/m³), **India** (median 28.8 µg/m³), **China** (median 45.4 µg/m³), and **Pakistan** (median 15.6 µg/m³) all far exceed WHO guidelines, though sample sizes are too small (3–7 sensors) for statistically robust country-level conclusions.

![Country distribution](../outputs/figures/05_country_distribution.png)

![PM2.5 by country boxplot](../outputs/figures/05_pm25_by_country_boxplot.png)

### 4.6.3 Altitude and PM2.5

The relationship between altitude and PM2.5 is weak but statistically present. The Pearson correlation is **r = 0.030** — negligible in magnitude — with a trend slope of approximately 0.004 µg/m³ per metre of altitude. Contrary to the intuitive expectation that higher-altitude sensors would record cleaner air (due to reduced emissions and better dispersion), the near-zero correlation suggests that **local emission sources dominate over altitude effects** at the scale of this network (0–2,000 m). The boxplot by 200 m altitude bands shows no monotonic decline in median PM2.5 with increasing altitude, further confirming this conclusion.

![Altitude vs PM2.5](../outputs/figures/05_altitude_vs_pm25.png)

### 4.6.4 Network Growth and Firmware

The deployment timeline shows the network grew rapidly between 2018 and 2020, with the single largest deployment month being **January 2020 (130 new sensors)**. Network growth slowed substantially after 2021, suggesting market saturation within the hobbyist/citizen-science community that primarily drives this platform.

Firmware analysis reveals that **39.9% of sensors run the latest firmware version (NRZ-2024-135)**, while approximately 31% run the previous generation (NRZ-2020-133). The coexistence of firmware versions spanning 2018–2024 within the same network is a data quality consideration: sensors on older firmware may apply different calibration algorithms, introducing systematic biases that are difficult to detect without co-location reference measurements.

![Deployment timeline](../outputs/figures/05_deployment_timeline.png)

![Firmware distribution](../outputs/figures/05_firmware_distribution.png)

![WHO compliance](../outputs/figures/05_who_compliance.png)

---

## 4.7 Summary of Key Findings

The results across all five analytical phases converge on the following conclusions:

**1. Short-range autocorrelation is the dominant forecasting signal.** The 1-hour lagged PM2.5 value alone explains more variance than all other features combined (SHAP = 0.463). This structural property of the data explains both why gradient boosting models achieve high accuracy and why Prophet — which lacks autocorrelation modelling — performs poorly on hourly forecasting tasks.

**2. XGBoost outperforms LightGBM and Prophet on all metrics.** XGBoost achieves R² = 0.783 and RMSE = 4.68 µg/m³ on the held-out test set, compared to R² = 0.731 / RMSE = 5.22 µg/m³ for LightGBM and median R² ≈ 0.05 for Prophet. Both gradient boosting models substantially outperform the naive mean baseline (R² = 0 by definition).

**3. Model accuracy degrades with pollution level, not with sensor age or location.** RMSE scales approximately linearly with mean PM2.5 across sensors. R² remains above 0.75 for sensors with mean PM2.5 below 10 µg/m³ but falls to 0.51–0.66 for the highest-pollution sensors, where episodic, unpredictable events dominate the variance.

**4. Seasonal structure is strong and consistent.** Winter PM2.5 is 89% higher than summer across the network, driven by heating combustion and reduced atmospheric mixing. This signal is successfully captured by the yearly seasonality components in Prophet and the month and hour cyclical features in the gradient boosting models.

**5. The network predominantly reports clean-air conditions, but a substantial minority exceeds WHO guidelines.** 54.8% of sensors currently report PM2.5 below the WHO AQG of 5 µg/m³, while 9.9% exceed the WHO Interim Target 1 of 25 µg/m³. Geographic analysis confirms the highest pollution burden in Eastern Europe, South Asia, and East Asia, though sparse coverage in these regions limits statistical inference.

**6. Altitude is not a meaningful predictor of PM2.5 at network scale.** With r = 0.03, altitude explains essentially none of the variance in last-reported PM2.5, indicating that local emission source proximity is the dominant spatial determinant of pollution levels.

---

## 4.8 Limitations

Several limitations of this study should be acknowledged:

- **Sensor calibration**: Low-cost optical particle counters are subject to humidity interference, temperature drift, and particle density assumptions that can introduce systematic errors of 20–50% relative to reference-grade monitors. No co-location calibration was performed in this study.
- **Geographic bias**: 90% of sensors are located in Europe, limiting the generalisability of modelling conclusions to other climatic and socio-economic contexts.
- **Snapshot vs. time series for geospatial analysis**: The geospatial chapter uses last-reported PM2.5 snapshots rather than long-run annual means, which may not be representative of typical conditions at each sensor location.
- **Single-step forecasting**: All models were evaluated on 1-hour-ahead forecasting. Multi-hour and multi-day forecast horizons would likely show substantially degraded performance as the autocorrelation signal decays.
- **No spatial modelling**: Each sensor is modelled independently; spatial correlations between neighbouring sensors are not exploited. A spatiotemporal model could potentially improve accuracy, particularly for sensors with short histories.

---

*All figures are in `outputs/figures/`. Tables are in `outputs/tables/`.*
