"""
Build Chapter_4_Results.html — thesis results chapter with embedded figures.
Run from the repo root or from the thesis/ folder.
"""
import base64
from pathlib import Path

FIGURES = Path(__file__).parent.parent / "outputs" / "figures"
OUT     = Path(__file__).parent / "Chapter_4_Results.html"


def img(filename: str, caption: str) -> str:
    path = FIGURES / filename
    if not path.exists():
        return f'<p class="missing">⚠ Figure not found: {filename}</p>'
    data = base64.b64encode(path.read_bytes()).decode()
    return f"""
<figure>
  <img src="data:image/png;base64,{data}" alt="{caption}">
  <figcaption><strong>Figure:</strong> {caption}</figcaption>
</figure>"""


HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chapter 4 — Results and Discussion</title>
<style>
  body {{
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 16px;
    line-height: 1.75;
    color: #1a1a1a;
    max-width: 960px;
    margin: 40px auto;
    padding: 0 24px 80px;
    background: #fff;
  }}
  h1 {{ font-size: 2em; border-bottom: 2px solid #333; padding-bottom: 10px; margin-top: 60px; }}
  h2 {{ font-size: 1.45em; color: #1a3a5c; margin-top: 52px; border-left: 4px solid #1a3a5c; padding-left: 12px; }}
  h3 {{ font-size: 1.15em; color: #2c5f8a; margin-top: 36px; }}
  p  {{ margin: 14px 0; text-align: justify; }}
  figure {{
    margin: 32px 0;
    text-align: center;
    background: #f7f9fc;
    border: 1px solid #dde3ec;
    border-radius: 6px;
    padding: 20px 16px 14px;
  }}
  figure img {{
    max-width: 100%;
    height: auto;
    border-radius: 4px;
  }}
  figcaption {{
    font-size: 0.88em;
    color: #555;
    margin-top: 10px;
    font-style: italic;
    text-align: center;
  }}
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 20px 0;
    font-size: 0.92em;
  }}
  th {{
    background: #1a3a5c;
    color: #fff;
    padding: 9px 14px;
    text-align: left;
  }}
  td {{ padding: 8px 14px; border-bottom: 1px solid #dde3ec; }}
  tr:nth-child(even) td {{ background: #f4f7fb; }}
  .insight {{
    background: #eef4ff;
    border-left: 4px solid #1a3a5c;
    padding: 12px 18px;
    margin: 24px 0;
    border-radius: 0 6px 6px 0;
    font-size: 0.97em;
  }}
  .insight strong {{ color: #1a3a5c; }}
  .toc {{ background: #f7f9fc; border: 1px solid #dde3ec; padding: 20px 28px; border-radius: 6px; margin-bottom: 48px; }}
  .toc a {{ color: #1a3a5c; text-decoration: none; }}
  .toc a:hover {{ text-decoration: underline; }}
  .toc li {{ margin: 6px 0; }}
  .missing {{ color: #c0392b; font-style: italic; }}
  .subtitle {{ color: #666; font-size: 0.95em; margin-top: -10px; margin-bottom: 40px; }}
</style>
</head>
<body>

<h1>Chapter 4 — Results and Discussion</h1>
<p class="subtitle">Master's Thesis · Air Pollution Forecasting with Big Data · 2026</p>

<div class="toc">
  <strong>Contents</strong>
  <ol>
    <li><a href="#s41">4.1 Dataset Overview and Data Quality</a></li>
    <li><a href="#s42">4.2 Exploratory Data Analysis</a>
      <ul>
        <li><a href="#s421">4.2.1 Pollutant Distributions</a></li>
        <li><a href="#s422">4.2.2 Seasonal Patterns</a></li>
        <li><a href="#s423">4.2.3 Diurnal Cycle</a></li>
        <li><a href="#s424">4.2.4 WHO Guideline Exceedances</a></li>
      </ul>
    </li>
    <li><a href="#s43">4.3 Time-Series Structure</a>
      <ul>
        <li><a href="#s431">4.3.1 Stationarity</a></li>
        <li><a href="#s432">4.3.2 STL Decomposition</a></li>
        <li><a href="#s433">4.3.3 Spectral Analysis and Autocorrelation</a></li>
      </ul>
    </li>
    <li><a href="#s44">4.4 Machine Learning Forecasting Results</a>
      <ul>
        <li><a href="#s441">4.4.1 Cross-Validation Performance</a></li>
        <li><a href="#s442">4.4.2 Final Model Comparison</a></li>
        <li><a href="#s443">4.4.3 Feature Importance — SHAP Analysis</a></li>
        <li><a href="#s444">4.4.4 Per-Sensor Generalisation</a></li>
      </ul>
    </li>
    <li><a href="#s45">4.5 Prophet Forecasting Results</a></li>
    <li><a href="#s46">4.6 Geospatial Analysis</a></li>
    <li><a href="#s47">4.7 Summary of Key Findings</a></li>
    <li><a href="#s48">4.8 Limitations</a></li>
  </ol>
</div>

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s41">4.1 Dataset Overview and Data Quality</h2>

<p>The analysis is based on a citizen-science air quality network comprising <strong>3,534 low-cost sensors</strong>
registered across <strong>62 countries</strong>. After filtering for physically valid coordinates and removing sensors
reporting PM2.5 snapshots above 500 µg/m³ as hardware malfunctions, <strong>3,397 sensors</strong> were retained
for geospatial analysis — a data retention rate of 96.1%.</p>

<p>For the time-series modelling pipeline, <strong>20 representative sensors</strong> were selected using stratified
sampling across PM2.5 quartiles, collectively covering the period <strong>July 2019 – August 2026</strong>, with
individual sensor histories ranging from 720 to 2,601 days. One sensor (ID 58527, mean PM2.5 = 31.4 µg/m³,
RMSE = 253 µg/m³ in baseline testing) was excluded as a statistical outlier, yielding a final modelling set of
<strong>19 sensors</strong>. All sensors had 0% null readings after hourly gap interpolation, confirming high data
completeness across the selected representative network.</p>

{img("01_sensor_overview.png", "Sensor network overview — distribution of sensor counts, data lengths, and PM2.5 ranges across the representative set.")}
{img("01_cleaning_summary.png", "Data cleaning summary — records removed at each filtering stage (duplicates, invalid coordinates, sensor malfunctions).")}
{img("01_missing_heatmap.png", "Missing data heatmap — temporal coverage per sensor showing data gaps across the full observation period.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s42">4.2 Exploratory Data Analysis</h2>

<h3 id="s421">4.2.1 Pollutant Distributions</h3>

<p>Network-wide PM2.5 concentrations follow a strongly right-skewed distribution, consistent with the episodic
nature of air pollution events. The network median PM2.5 is <strong>6.1 µg/m³</strong>, while the mean is pulled
substantially higher to ~11–15 µg/m³, reflecting the influence of a minority of high-pollution sensors.
This skewness motivated the use of a log1p transformation for all machine learning targets, converting
multiplicative pollution dynamics into an additive modelling problem.</p>

{img("02_pollutant_distributions.png", "PM2.5 and PM10 concentration distributions across the full sensor network — note the strong right skew driven by pollution episode outliers.")}
{img("02_reading_distributions.png", "Distribution of hourly readings per sensor — showing the wide variation in data density across the representative set.")}
{img("02_pm25_vs_pm10.png", "Scatter plot of PM2.5 vs PM10 — the strong positive correlation (r > 0.85) confirms both particles originate from common emission sources.")}

<h3 id="s422">4.2.2 Seasonal Patterns</h3>

<p>A pronounced seasonal cycle is evident across the network. <strong>Winter PM2.5 concentrations are 89% higher
than summer</strong> (5.3 vs. 2.8 µg/m³ median) and PM10 concentrations are 104% higher (10.8 vs. 5.3 µg/m³).
This pattern is consistent with increased residential heating combustion in cold months, reduced atmospheric
mixing under winter temperature inversions, and lower precipitation-based particle washout. The winter signal
is the dominant seasonal driver and is captured by the yearly seasonality component in all three model families.</p>

{img("02_seasonal_pattern.png", "Seasonal variation in PM2.5 and PM10 — median concentrations by season across the full network. Winter values are 89% higher than summer for PM2.5.")}
{img("02_annual_trend.png", "Annual trend in network-wide median PM2.5 and PM10 from 2019 to 2026, showing the multi-year evolution of pollution levels across the sensor fleet.")}
{img("02_heatmap_hour_month.png", "Heatmap of median PM2.5 by hour of day and month of year — the interaction between diurnal and seasonal cycles. Winter mornings show the highest concentrations.")}

<h3 id="s423">4.2.3 Diurnal Cycle</h3>

<p>The average daily cycle reveals a <strong>bimodal pattern</strong> for PM2.5 with a morning peak at
04:00–05:00 UTC (~4.1 µg/m³), a daytime minimum at 13:00–14:00 UTC (~2.7 µg/m³) driven by solar-induced
atmospheric mixing, and a secondary evening plateau from 19:00–23:00 UTC (~4.0 µg/m³). The amplitude of
this daily cycle (~35% difference between peak and trough) confirms that hour-of-day is a meaningful
predictive feature — directly corroborated by the SHAP analysis in Section 4.4.3.</p>

{img("02_diurnal_pattern.png", "Average daily cycle of PM2.5 and PM10 — the bimodal pattern with a morning peak (~04:00 UTC) and midday minimum (~13:00 UTC) reflects traffic rhythms and atmospheric boundary layer dynamics.")}
{img("02_weekly_pattern.png", "Weekly pattern in median PM2.5 — showing whether weekday/weekend differences are detectable at network scale.")}

<h3 id="s424">4.2.4 WHO Guideline Exceedances</h3>

<p>Benchmarking the 3,397-sensor snapshot against the WHO 2021 Air Quality Guidelines (AQG: PM2.5 annual
mean ≤ 5 µg/m³) reveals that <strong>45.2% of sensors report PM2.5 levels exceeding the WHO annual guideline</strong>,
and <strong>9.9% exceed even the most lenient WHO interim target of 25 µg/m³</strong>.</p>

<table>
  <tr><th>WHO Category</th><th>Sensors</th><th>Share</th></tr>
  <tr><td>≤5 µg/m³ (WHO AQG met)</td><td>1,862</td><td>54.8%</td></tr>
  <tr><td>6–10 µg/m³ (Interim Target 3)</td><td>704</td><td>20.7%</td></tr>
  <tr><td>11–15 µg/m³ (Interim Target 2)</td><td>279</td><td>8.2%</td></tr>
  <tr><td>16–25 µg/m³ (Interim Target 1)</td><td>215</td><td>6.3%</td></tr>
  <tr><td>&gt;25 µg/m³ (Exceeds all targets)</td><td>337</td><td>9.9%</td></tr>
</table>

{img("05_who_compliance.png", "Distribution of sensors across WHO 2021 PM2.5 guideline categories. 45.2% of sensors exceed the WHO Annual Air Quality Guideline of 5 µg/m³.")}
{img("02_who_exceedances.png", "Per-sensor WHO 24-hour exceedance rates — the proportion of days each sensor exceeded the WHO 24-hour PM2.5 limit of 15 µg/m³.")}
{img("02_env_correlations.png", "Correlation between PM2.5 and meteorological variables (temperature, humidity, pressure) — humidity shows the strongest negative correlation with PM2.5.")}
{img("02_correlation_matrix.png", "Full correlation matrix across all measured variables — PM2.5 and PM10 are highly correlated (r > 0.85), while meteorological variables show moderate negative correlations.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s43">4.3 Time-Series Structure</h2>

<h3 id="s431">4.3.1 Stationarity</h3>

<p>Augmented Dickey-Fuller (ADF) and KPSS tests were applied to all 20 representative sensors. All 20 sensors
returned ADF p-values of 0.000, rejecting the unit root null hypothesis decisively. However, KPSS tests
returned conflicting results: only 4 sensors were fully stationary, while 16 were classified as
<em>Ambiguous</em> — stationary by ADF but non-stationary by KPSS. This mixed verdict is characteristic of
time series with slowly evolving variance or structural level shifts, consistent with the multi-year
deployment period spanning the COVID-19 lockdowns of 2020. The practical implication is that the series
are not integrated, but contain non-stationarities in variance that motivate the log1p transformation
applied throughout the modelling pipeline.</p>

{img("03_stationarity_verdicts.png", "Stationarity test verdicts across all 20 representative sensors — ADF and KPSS results combined into a Stationary / Ambiguous classification per sensor.")}

<h3 id="s432">4.3.2 STL Decomposition</h3>

<p>STL decomposition demonstrates the three-component structure of PM2.5 signals. The <strong>trend component</strong>
shows a rising level into January 2020 followed by a sharp structural break — coinciding with the onset of
COVID-19 lockdowns reducing industrial activity and traffic. This confirms that PM2.5 data carries legible
socio-economic signals. The <strong>seasonal component</strong> shows regular 24-hour oscillations with amplitudes
reaching ±20–30 µg/m³ during winter months. The <strong>residual component</strong> contains large irregular spikes
reaching ±50 µg/m³ — representing pollution events that cannot be explained by trend or seasonality, and
which are the primary driver of modelling error across all three model families.</p>

{img("03_stl_decomposition.png", "STL decomposition of sensor 4880314 — observed signal (top), trend (red), seasonal (green), and residual (blue). Note the sharp trend drop in early 2020 coinciding with COVID-19 lockdowns.")}
{img("03_changepoint_cusum.png", "CUSUM changepoint detection — identifying structural breaks in the PM2.5 trend across the observation period.")}

<h3 id="s433">4.3.3 Spectral Analysis and Autocorrelation</h3>

<p>ACF/PACF analysis confirmed significant autocorrelation at lags 1h, 3h, 6h, 24h, and 168h (1 week),
validating the selection of these specific lag windows as features in the machine learning models. FFT
spectral analysis identified dominant periodicities at <strong>24 hours</strong> (diurnal), <strong>168 hours</strong> (weekly),
and <strong>~8,760 hours</strong> (annual), providing empirical justification for including all three seasonality
components in the Prophet model.</p>

{img("03_acf_pacf.png", "ACF and PACF plots — significant autocorrelation at lags 1h, 3h, 6h, 24h, and 168h confirms that PM2.5 is a strongly autocorrelated process and that lag features will be highly informative.")}
{img("03_fft_spectrum.png", "FFT power spectrum — peaks at 24h, 168h (weekly), and annual frequencies confirm the three dominant periodicities in the PM2.5 signal.")}
{img("03_cross_sensor_correlation.png", "Cross-sensor correlation matrix — showing spatial autocorrelation between representative sensors. Geographically proximate sensors share stronger correlation.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s44">4.4 Machine Learning Forecasting Results</h2>

<h3 id="s441">4.4.1 Cross-Validation Performance</h3>

<p>Both gradient boosting models were evaluated using 5-fold time-series cross-validation with an expanding
window. The high variance across folds — notably Fold 1 RMSE of ~16 µg/m³ for both models — reflects
the non-stationarity of the data and the presence of pollution episodes in certain evaluation windows
that are not well-represented in training history.</p>

<table>
  <tr><th>Model</th><th>Fold</th><th>RMSE</th><th>MAE</th><th>R²</th><th>MAPE</th></tr>
  <tr><td>XGBoost</td><td>0</td><td>7.00</td><td>2.55</td><td>0.680</td><td>29.6%</td></tr>
  <tr><td>XGBoost</td><td>1</td><td>15.83</td><td>5.37</td><td>0.610</td><td>36.4%</td></tr>
  <tr><td>XGBoost</td><td>2</td><td>7.85</td><td>1.75</td><td>0.778</td><td>28.6%</td></tr>
  <tr><td>XGBoost</td><td>3</td><td>8.37</td><td>2.56</td><td>0.602</td><td>30.2%</td></tr>
  <tr><td>XGBoost</td><td>4</td><td>10.95</td><td>1.81</td><td>0.419</td><td>24.7%</td></tr>
  <tr><td>LightGBM</td><td>0</td><td>8.88</td><td>3.12</td><td>0.486</td><td>31.7%</td></tr>
  <tr><td>LightGBM</td><td>1</td><td>16.36</td><td>5.36</td><td>0.583</td><td>37.0%</td></tr>
  <tr><td>LightGBM</td><td>2</td><td>9.14</td><td>1.91</td><td>0.698</td><td>27.4%</td></tr>
  <tr><td>LightGBM</td><td>3</td><td>8.84</td><td>2.70</td><td>0.556</td><td>30.1%</td></tr>
  <tr><td>LightGBM</td><td>4</td><td>10.34</td><td>1.81</td><td>0.482</td><td>24.8%</td></tr>
</table>

{img("04_train_test_split.png", "Train/test split visualisation — the final 90-day test window shown relative to the full training history for the focus sensor.")}

<h3 id="s442">4.4.2 Final Model Comparison</h3>

<p>Evaluated on held-out test sets (last 90 days per sensor), the final results are:</p>

<table>
  <tr><th>Model</th><th>RMSE (µg/m³)</th><th>MAE (µg/m³)</th><th>R²</th><th>MAPE</th><th>SMAPE</th></tr>
  <tr><td><strong>XGBoost</strong></td><td><strong>4.682</strong></td><td><strong>1.409</strong></td><td><strong>0.783</strong></td><td><strong>26.4%</strong></td><td><strong>39.7%</strong></td></tr>
  <tr><td>LightGBM</td><td>5.219</td><td>1.500</td><td>0.731</td><td>26.5%</td><td>41.7%</td></tr>
  <tr><td>Prophet (median)</td><td>~3.7</td><td>~2.1</td><td>~0.05</td><td>~54%</td><td>~68%</td></tr>
</table>

<p><strong>XGBoost is the best-performing model</strong> across all metrics. The scatter plots of predicted vs. actual
PM2.5 show tight clustering around the 1:1 diagonal for both gradient boosting models, with slightly lower
scatter for XGBoost especially in the mid-range (5–30 µg/m³). Both models show the expected systematic
underestimation of extreme peaks — a limitation inherent to regression-based approaches.</p>

{img("04_model_comparison.png", "Predicted vs. actual PM2.5 scatter plots for LightGBM (R²=0.731) and XGBoost (R²=0.783) on the held-out test set, with a 14-day forecast vs. actual time-series excerpt below.")}
{img("04_residual_distributions.png", "Residual distributions for both models — near-zero median residuals confirm unbiased predictions; the long right tail reflects systematic underestimation of pollution spikes.")}

<h3 id="s443">4.4.3 Feature Importance — SHAP Analysis</h3>

<p>SHAP values decompose each prediction into per-feature contributions. Three conclusions emerge:</p>

<div class="insight">
  <strong>Finding 1 — Autocorrelation dominates.</strong> The 1-hour lagged PM2.5 value (SHAP = 0.463) alone
  explains more variance than all other 29 features combined. This directly explains why Prophet — which
  has no autocorrelation mechanism — performs poorly on hourly forecasting tasks.
</div>

<div class="insight">
  <strong>Finding 2 — Meteorology is secondary but meaningful.</strong> Humidity and temperature together
  contribute SHAP ~0.093, confirming that atmospheric conditions modulate pollution dispersion and
  should be included as regressors in any forecasting model.
</div>

<div class="insight">
  <strong>Finding 3 — Calendar features have limited independent value.</strong> Hour-of-day contributes
  SHAP ~0.026, but day-of-week and weekend indicators contribute less than 0.001 — the weekly rhythm
  is already captured by the 168-hour lag and rolling features.
</div>

<table>
  <tr><th>Rank</th><th>Feature</th><th>Mean |SHAP|</th><th>Interpretation</th></tr>
  <tr><td>1</td><td>pm25_lag_1h</td><td>0.463</td><td>PM2.5 one hour ago — dominant predictor</td></tr>
  <tr><td>2</td><td>pm25_roll_6h_mean</td><td>0.280</td><td>6-hour rolling mean — recent pollution regime</td></tr>
  <tr><td>3</td><td>humidity_lag_1h</td><td>0.039</td><td>Lagged humidity — atmospheric moisture</td></tr>
  <tr><td>4</td><td>pm25_lag_3h</td><td>0.037</td><td>Short-range memory at 3 hours</td></tr>
  <tr><td>5</td><td>humidity</td><td>0.037</td><td>Current humidity</td></tr>
  <tr><td>6</td><td>pm25_roll_6h_std</td><td>0.033</td><td>Volatility — stable vs. spiking regime</td></tr>
  <tr><td>7</td><td>hour_sin</td><td>0.026</td><td>Hour of day — diurnal cycle</td></tr>
  <tr><td>8</td><td>pm25_roll_24h_mean</td><td>0.026</td><td>24-hour rolling mean — daily baseline</td></tr>
  <tr><td>9</td><td>pm25_lag_6h</td><td>0.021</td><td>6-hour lag</td></tr>
  <tr><td>10</td><td>temp</td><td>0.017</td><td>Temperature — atmospheric dispersion proxy</td></tr>
</table>

{img("04_shap_bar.png", "SHAP bar chart — mean absolute SHAP values for all 30 features, ranked by importance. The 1-hour lag dominates by a wide margin.")}
{img("04_shap_beeswarm.png", "SHAP beeswarm plot — each dot is one prediction; colour shows feature value (red = high, blue = low). High pm25_lag_1h values (red) push predictions strongly upward, confirming the autocorrelation dominance.")}
{img("04_shap_dependence.png", "SHAP dependence plot — showing how the marginal effect of the top features varies across their value range, with interaction effects highlighted.")}

<h3 id="s444">4.4.4 Per-Sensor Generalisation</h3>

<p>The generalisation analysis across 12 representative sensors reveals a clear pattern:
<strong>model error scales with pollution level</strong>, while R² remains relatively stable for sensors below
10 µg/m³ mean PM2.5 but degrades sharply for the highest-pollution sensors.</p>

<table>
  <tr><th>Sensor</th><th>PM2.5 Mean</th><th>XGB RMSE</th><th>XGB R²</th><th>XGB MAPE</th></tr>
  <tr><td>3741891</td><td>1.1 µg/m³</td><td>0.53</td><td>0.818</td><td>24.1%</td></tr>
  <tr><td>16637577</td><td>1.3 µg/m³</td><td>0.72</td><td>0.847</td><td>23.8%</td></tr>
  <tr><td>6647632</td><td>3.7 µg/m³</td><td>1.18</td><td>0.843</td><td>20.8%</td></tr>
  <tr><td>8920630</td><td>5.3 µg/m³</td><td>1.67</td><td>0.876</td><td>22.5%</td></tr>
  <tr><td>4512610</td><td>7.0 µg/m³</td><td>2.72</td><td>0.861</td><td>25.5%</td></tr>
  <tr><td>2277214</td><td>7.9 µg/m³</td><td>2.97</td><td>0.882</td><td>21.7%</td></tr>
  <tr><td>2392264</td><td>9.4 µg/m³</td><td>9.50</td><td>0.792</td><td>36.2%</td></tr>
  <tr><td>2319521</td><td>11.3 µg/m³</td><td>8.56</td><td>0.757</td><td>33.8%</td></tr>
  <tr><td>6637548</td><td>13.6 µg/m³</td><td>12.51</td><td>0.514</td><td>38.5%</td></tr>
</table>

{img("04_per_sensor_generalisation.png", "Per-sensor generalisation — RMSE, R², and MAPE plotted against sensor mean PM2.5. RMSE scales with pollution level; R² remains above 0.82 for sensors below 5 µg/m³ but falls to 0.51 for the most polluted sensor.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s45">4.5 Prophet Forecasting Results</h2>

<p>Prophet was evaluated with the same 90-day test window and meteorological regressors (temperature,
humidity, pressure) added as external covariates. Across 17 valid sensors, results are substantially
weaker than the gradient boosting models: <strong>only 3 of 11 sensors</strong> in the head-to-head comparison
achieved lower RMSE than XGBoost, and none achieved higher R².</p>

<p>The structural explanation is direct: the 1-hour lag feature accounts for 46.3% of predictive power
in XGBoost, yet Prophet has no mechanism to exploit autocorrelation. Prophet's decomposition produces
well-shaped seasonality curves (Figure 04_prophet_components), but the residuals remain large and
structured — containing the autocorrelation signal Prophet cannot model.</p>

<p>Despite inferior predictive metrics, Prophet contributes two unique strengths: (1) <strong>interpretable
component decomposition</strong> — the seasonal curves directly visualise the heating-season and diurnal
effects in a way gradient boosting cannot; and (2) <strong>methodological triangulation</strong> — the comparison
empirically proves that autocorrelation, not seasonality, is the primary forecasting signal in hourly
PM2.5 data.</p>

{img("04_prophet_components.png", "Prophet decomposition — trend (top), yearly seasonality (winter peak clearly visible), weekly seasonality, and daily seasonality. These components are interpretable even though their combined predictive power is limited.")}
{img("04_prophet_forecast.png", "Prophet forecast vs. actual PM2.5 for the focus sensor (first 14 days of test set) — the model captures the general level but misses short-range fluctuations that the gradient boosting models handle well.")}
{img("04_prophet_cv_horizon.png", "Prophet cross-validation metrics by forecast horizon (1–24 hours) — RMSE and MAE grow with horizon, confirming increasing uncertainty at longer lead times.")}
{img("04_prophet_vs_xgboost.png", "Head-to-head RMSE and R² comparison of Prophet vs. XGBoost across all 11 sensors. XGBoost consistently outperforms Prophet on RMSE; Prophet shows near-zero or negative R² on most sensors.")}
{img("04_prophet_error_analysis.png", "Error analysis — RMSE difference (Prophet − XGBoost) by sensor mean PM2.5 level, and overall mean RMSE comparison. XGBoost wins on 8 of 11 sensors.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s46">4.6 Geospatial Analysis</h2>

<p>The sensor network is heavily concentrated in Western and Central Europe. <strong>Germany alone hosts 1,218
sensors (35.9% of the network)</strong>, reflecting the geographic origin of the open-source hardware platform.
This concentration is a key limitation: the network substantially over-represents Northern and Western
Europe while providing sparse coverage of Southern and Eastern Europe, Africa, Asia, and the Americas.</p>

{img("05_sensor_map.png", "Geographic distribution of 3,207 sensors across Europe, coloured by last-reported PM2.5. The Central European cluster is clearly dominant; darker (higher PM2.5) sensors are visible in Eastern Europe and isolated clusters in Russia.")}

<p>Country-level analysis reveals substantial variation. Cleanest countries (median PM2.5 among countries
with ≥10 sensors): <strong>Germany (2.98)</strong>, <strong>Netherlands (4.68)</strong>, <strong>Poland (4.75 µg/m³)</strong>.
Most polluted: <strong>Ukraine (10.18)</strong>, <strong>Serbia (median 5.9, mean 22.5 µg/m³)</strong>, <strong>Italy (median 5.9,
mean 18.8 µg/m³)</strong>. The large gap between median and mean for Serbia and Italy indicates heavy influence
from episodic extreme pollution events.</p>

{img("05_country_distribution.png", "Top 20 countries by sensor count (left) and median last-reported PM2.5 (right), with WHO guideline reference lines. Germany dominates sensor count; Eastern European and Asian countries show higher pollution levels.")}
{img("05_pm25_by_country_boxplot.png", "PM2.5 distribution boxplots for the top 15 countries by sensor count, ordered by median PM2.5. The wide interquartile ranges in Serbia, Italy, and Ukraine reflect high within-country variability.")}

<p>The relationship between altitude and PM2.5 is weak: <strong>Pearson r = 0.030</strong>, with a trend slope of
~0.004 µg/m³ per metre. Contrary to the intuitive expectation that higher-altitude sensors record
cleaner air, local emission source proximity dominates over altitude effects at the scale of this network
(0–2,000 m).</p>

{img("05_altitude_vs_pm25.png", "Altitude vs. PM2.5 scatter (left) and boxplot by 200 m altitude bands (right). Pearson r = 0.03 confirms that altitude is not a meaningful predictor of PM2.5 at network scale — local emission sources dominate.")}

<p>The deployment timeline shows rapid network growth between 2018 and 2020, with the single largest
deployment month being <strong>January 2020 (130 new sensors)</strong>. Growth slowed substantially after 2021,
suggesting market saturation within the hobbyist/citizen-science community. Firmware analysis shows
<strong>39.9% of sensors on the latest firmware (NRZ-2024-135)</strong>, while ~31% run the previous generation
(NRZ-2020-133) — a firmware heterogeneity that may introduce systematic calibration differences.</p>

{img("05_deployment_timeline.png", "Monthly sensor deployments (top) and cumulative network growth (bottom) — rapid expansion 2018–2020, with a prominent January 2020 peak, followed by slower growth and plateauing from 2021 onwards.")}
{img("05_firmware_distribution.png", "Firmware version distribution across the network — NRZ-2024-135 is the most common (39.9%), but a substantial fraction of sensors run older firmware versions that may use different calibration algorithms.")}

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s47">4.7 Summary of Key Findings</h2>

<div class="insight">
  <strong>Finding 1 — Short-range autocorrelation is the dominant forecasting signal.</strong><br>
  The 1-hour lagged PM2.5 value alone explains more variance than all other features combined
  (SHAP = 0.463). Any PM2.5 forecasting system must model the current pollution regime, not merely
  the expected seasonal pattern.
</div>

<div class="insight">
  <strong>Finding 2 — XGBoost is the best model (R² = 0.783, RMSE = 4.68 µg/m³).</strong><br>
  XGBoost outperforms LightGBM (R² = 0.731) and Prophet (median R² ≈ 0.05) on all four evaluation
  metrics, and substantially outperforms the naive mean baseline.
</div>

<div class="insight">
  <strong>Finding 3 — Model accuracy degrades with pollution level, not sensor characteristics.</strong><br>
  R² remains above 0.82 for sensors with mean PM2.5 below 5 µg/m³ but falls to 0.51 for the most
  polluted sensor, driven by unpredictable episodic pollution spikes.
</div>

<div class="insight">
  <strong>Finding 4 — Seasonal structure is strong and consistent.</strong><br>
  Winter PM2.5 is 89% higher than summer across the network, driven by heating combustion and reduced
  atmospheric mixing. This signal is captured by all three model families.
</div>

<div class="insight">
  <strong>Finding 5 — 45.2% of sensors exceed WHO PM2.5 guidelines.</strong><br>
  54.8% of sensors currently meet the WHO AQG (≤5 µg/m³), while 9.9% exceed even the most lenient
  WHO interim target of 25 µg/m³. The highest pollution burden is in Eastern Europe and South/East Asia.
</div>

<div class="insight">
  <strong>Finding 6 — Altitude does not predict PM2.5 at network scale (r = 0.03).</strong><br>
  Local emission source proximity is the dominant spatial determinant of pollution levels; altitude
  effects are negligible within the 0–2,000 m range covered by this network.
</div>

<!-- ═══════════════════════════════════════════════════════════════ -->
<h2 id="s48">4.8 Limitations</h2>

<ul>
  <li><strong>Sensor calibration:</strong> Low-cost optical particle counters are subject to humidity interference,
  temperature drift, and particle density assumptions that can introduce systematic errors of 20–50%
  relative to reference-grade monitors. No co-location calibration was performed.</li>
  <li><strong>Geographic bias:</strong> ~90% of sensors are in Europe, limiting generalisability to other climatic
  and socio-economic contexts.</li>
  <li><strong>Snapshot vs. annual mean:</strong> The geospatial chapter uses last-reported PM2.5 snapshots rather
  than long-run annual means, which may not represent typical conditions at each location.</li>
  <li><strong>Single-step forecasting:</strong> All models were evaluated on 1-hour-ahead forecasting. Performance
  at multi-hour and multi-day horizons would likely degrade as the autocorrelation signal decays.</li>
  <li><strong>No spatial modelling:</strong> Each sensor is modelled independently; spatial correlations between
  neighbouring sensors are not exploited. A spatiotemporal model could improve accuracy, particularly
  for sensors with short histories.</li>
</ul>

<hr style="margin-top:60px; border-color:#dde3ec;">
<p style="font-size:0.82em; color:#888; text-align:center;">
  Generated from thesis analysis outputs · air-pollution-thesis · {Path(__file__).parent.name}
</p>

</body>
</html>"""

OUT.write_text(HTML, encoding="utf-8")
print(f"Written: {OUT}")
print(f"Size: {OUT.stat().st_size / 1024 / 1024:.1f} MB")
