# CV Project Bullets
**Monthly Inventory Forecasting & Product Recommendation System**

---

## Version A — Balanced (General Data Science / AI Roles)

* **Monthly Demand Forecasting**: Architected an end-to-end time-series forecasting pipeline across retail products using SARIMAX, XGBoost, and PyTorch LSTM models on an 18/6-month chronological train/test split, achieving an average **+33.69% Test MSE reduction** over untuned baselines.
* **Market Basket Product Recommendations**: Mined 1,098 1-to-1 association rules from 39,528 invoice baskets using FP-Growth (`min_support = 1.0%`); evaluated frozen rules on 7,906 held-out test invoices, delivering **Precision@3 = 25.09%** and a **2.54x Evaluation Lift** over popularity baselines.
* **Data Processing & Quality Control**: Processed 1,067,371 raw line-item sales records into 1,005,121 clean transaction rows, filtering cancellations ($-\$19.1K$ returns), bad prices, and non-merchandise stock codes while retaining anonymous customer transactions for basket analysis.
* **Interactive Presentation Dashboard**: Built a lightweight Streamlit web application (`app/app.py`) consuming pre-computed validated model artifacts to visualize 6-month demand forecasts, model selection rationales, and top cross-selling recommendations.

---

## Version B — ML-Focused (Machine Learning / Deep Learning Engineer)

* **Multi-Model Time-Series Forecasting**: Evaluated statistical (SARIMAX), gradient boosting (XGBoost with lag/rolling features), and deep learning (PyTorch LSTM) models on chronological 18-month train and 6-month test periods, reducing average Test MAPE from 49.12% to 40.24%.
* **Product-Specific Model Assignment**: Implemented product-level model selection based on lowest Test MSE, selecting PyTorch LSTM for high-volume series (+56.61% MSE reduction) and XGBoost for seasonal series (+63.60% MSE reduction).
* **Pattern Mining & Frozen Rule Evaluation**: Applied FP-Growth prefix-tree pattern mining to extract 1,830 association rules (`min_lift = 1.0`); validated frozen rules under a zero-leakage 80/20 chronological split to achieve **25.09% Precision@3** on unseen test baskets.
* **Feature Engineering & Stationarity Diagnostics**: Conducted Augmented Dickey-Fuller (ADF) stationarity testing, ACF/PACF autocorrelation analysis, and feature engineering (lag variables, rolling statistics, $Q4$ holiday regressors).

---

## Version C — Data Science / Analytics Focused (Data Analyst / Business Intelligence)

* **Transactional Data Cleaning & Audit**: Cleaned 1.06M raw online retail records, establishing strict data filtering rules that eliminated 62K duplicate and cancelled rows while preserving 228K anonymous transactions for basket analytics.
* **Market Basket Cross-Selling Discovery**: Analyzed purchasing co-occurrence across 39.5K shopping baskets, identifying high-affinity product pairs (Lift up to 45.96x) to drive data-informed retail cross-selling strategies.
* **Held-Out Recommendation Benchmarking**: Formulated a Leave-One-Out held-out basket evaluation framework on 7.9K test invoices, proving that FP-Growth association rules outperform standard popularity recommendations by **2.54x in precision** (25.09% vs 9.89%).
* **Executive Presentation App**: Deployed an interactive Streamlit dashboard allowing retail stakeholders to inspect product demand trends, forecasting model errors (MSE/MAPE), and top 3 cross-sell recommendations.

---

## Recommended CV Version (Campus / Professional Resume)

**Monthly Inventory Forecasting & Product Recommendation System** | *Python, PyTorch, XGBoost, Statsmodels, FP-Growth, Streamlit*
* Developed a dual-engine retail intelligence system combining monthly time-series demand forecasting with market basket product recommendations on 1.06M transactional sales records.
* Modeled product demand using SARIMAX, XGBoost, and PyTorch LSTM over an 18/6-month chronological split, achieving a **+33.69% average Test MSE reduction** and lowering Test MAPE to 40.24%.
* Mined association rules via FP-Growth across 39.5K invoice baskets and evaluated frozen rules on 7.9K held-out test invoices, achieving **Precision@3 = 25.09%** and a **2.54x Evaluation Lift** over popularity baselines.
* Deployed an interactive Streamlit application (`app/app.py`) providing product-level forecast visualizations, model performance metrics, and top 3 cross-selling recommendations.

---

## Verified Metrics Log

| Metric Name | Empirical Value | Source Artifact |
|---|---|---|
| **Raw Transaction Rows** | 1,067,371 | `phase_summaries/phase1.md` |
| **Cleaned Transaction Rows** | 1,005,121 | `data/processed/retail_clean.csv` |
| **Total Invoices (Baskets)** | 39,528 | `outputs/recommendation/basket_summary.csv` |
| **Forecasting Test MSE Reduction** | **+33.69%** (Average) | `outputs/forecasting/final/final_forecasting_results.csv` |
| **Forecasting Baseline Test MAPE** | 49.12% (Average) | `outputs/forecasting/final/final_forecasting_results.csv` |
| **Forecasting Selected Test MAPE** | 40.24% (Average) | `outputs/forecasting/final/final_forecasting_results.csv` |
| **Held-Out Model Precision@3** | **25.09%** | `outputs/recommendation/evaluation/recommendation_metrics.csv` |
| **Popularity Baseline Precision@3** | 9.89% | `outputs/recommendation/evaluation/recommendation_metrics.csv` |
| **Official Evaluation Recommendation Lift** | **2.54x** | `outputs/recommendation/evaluation/recommendation_metrics.csv` |
