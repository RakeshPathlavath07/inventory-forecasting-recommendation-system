# Monthly Inventory Forecasting + Product Recommendation System

## Overview
This repository contains an end-to-end data science application designed to optimize retail inventory management and drive cross-selling through integrated **Monthly Demand Forecasting** and **Market Basket Product Recommendations** built on the real-world UCI Online Retail II dataset.

The system features:
- **Notebook-First Architecture**: 12 complete Jupyter Lab execution notebooks (`notebooks/00_...ipynb` through `11_...ipynb`).
- **Forecasting Engine**: Statistical (SARIMAX), Machine Learning (XGBoost), and Deep Learning (PyTorch LSTM) models evaluated over an 18/6-month chronological train/test split.
- **Product Recommendation Engine**: FP-Growth pattern mining across 39,528 invoice baskets evaluated on 7,906 held-out test invoices (80/20 chronological split).
- **Interactive Presentation Dashboard**: Lightweight Streamlit application (`app/app.py`).

---

## Business Problem & Objectives
Retailers face two operational challenges when managing large product catalogs:
1. **Inventory Stockouts & Overstocking**: Inaccurate monthly demand forecasts lead to costly stockouts or excess holding costs.
2. **Suboptimal Cross-Selling**: Promoting items based on raw popularity fails to capture true co-purchase affinity.

This project addresses both challenges by forecasting monthly product demand and extracting high-lift product association rules for checkout recommendations.

---

## Key Results & Evaluation Benchmarks

### 1. Monthly Demand Forecasting Results
Evaluated on a strict 6-month out-of-sample test set (`2011-06` to `2011-11`) following an 18-month training split (`2009-12` to `2011-05`):

| StockCode | Description | Baseline SARIMAX MSE | Selected Model | Selected Model Test MSE | Selected Model Test MAPE (%) | Test MSE Reduction (%) |
|---|---|---|---|---|---|---|
| **85099B** | JUMBO BAG RED WHITE SPOTTY | 3,350,194.83 | **PyTorch LSTM** | 1,453,534.15 | 21.74% | **+56.61%** |
| **21212.0** | PACK OF 72 RETRO SPOT CAKE CASES | 790,982.10 | **XGBoost** | 771,492.07 | 30.35% | **+2.46%** |
| **85123A** | WHITE HANGING HEART T-LIGHT HOLDER | 2,132,756.99 | **Baseline SARIMAX** | 2,132,756.99 | 43.36% | **0.00%** |
| **22197.0** | POPCORN HOLDER , SMALL | 12,513,471.70 | **Tuned SARIMAX + Exog** | 6,782,851.11 | 65.38% | **+45.80%** |
| **84879.0** | ASSORTED COLOUR BIRD ORNAMENT | 8,357,584.82 | **XGBoost** | 3,041,873.77 | 40.37% | **+63.60%** |

- **Average Test MSE Reduction**: **+33.69%** over untuned baselines.
- **Average Test MAPE**: Reduced from **49.12%** to **40.24%**.

### 2. Product Recommendation System Results
Evaluated on **7,906 held-out test invoices** using Leave-One-Out basket testing under a zero-leakage 80/20 chronological split:

| Metric | FP-Growth Model | Popularity Baseline | Official Evaluation Recommendation Lift | Primary Metric Status |
|---|---|---|---|---|
| **Precision@3** | **25.09%** | **9.89%** | **2.54x** | **YES (Primary Locked CV Metric)** |
| **Precision@5** | **22.47%** | **9.06%** | **2.48x** | NO |

- **Evaluation Recommendation Lift**: **2.54x** higher precision than the Popularity Baseline (9.89%).

---

## Approved Technology Stack
* **Language & Environment**: Python 3.11, Jupyter Lab
* **Data Processing & Analytics**: Pandas, NumPy
* **Visualization**: Matplotlib, Seaborn
* **Forecasting & Statistics**: Statsmodels (SARIMAX), Pmdarima, Scikit-Learn (MinMaxScaler), XGBoost, PyTorch (LSTM)
* **Market Basket Analysis**: Mlxtend (FP-Growth)
* **Web Dashboard**: Streamlit

---

## Project Directory Structure

```text
inventory_recommendation/
│
├── .claude/                # Core governance files (Mission, Techstacks, Roadmap, README)
├── data/
│   ├── raw/                # Preserved raw dataset (online_retail_II.xlsx)
│   └── processed/          # Cleaned datasets (retail_clean.csv, monthly_product_demand.csv)
│
├── notebooks/              # Sequential Jupyter Lab execution notebooks (00 to 11)
│   ├── 00_environment_setup.ipynb
│   ├── 01_data_audit.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_monthly_demand_eda.ipynb
│   ├── 04_statistical_diagnostics.ipynb
│   ├── 05_baseline_forecasting.ipynb
│   ├── 06_improved_forecasting_models.ipynb
│   ├── 07_forecasting_final_evaluation.ipynb
│   ├── 08_market_basket_preparation.ipynb
│   ├── 09_market_basket_analysis.ipynb
│   ├── 10_recommendation_evaluation.ipynb
│   └── 11_streamlit_validation.ipynb
│
├── outputs/                # Pre-computed validated artifacts
│   ├── forecasting/        # Baseline, improved, and final evaluation CSVs
│   └── recommendation/     # Frequent itemsets, association rules, evaluation CSVs, CSR matrix
│
├── visualizations/         # Exported figures and charts
│   ├── eda/
│   ├── forecasting/
│   └── recommendation/
│
├── app/
│   └── app.py              # Interactive Streamlit application
│
├── reports/
│   └── final_report.md     # Primary technical report
│
├── phase_summaries/        # Formal phase completion logs (phase0.md to phase12.md)
├── requirements.txt        # Verified Python package dependencies
└── README.md               # Project documentation root
```

---

## How to Run

### 1. Environment Setup
Install dependencies:
```bash
pip install -r requirements.txt
```

### 2. Running Jupyter Notebooks
Launch Jupyter Lab to inspect or execute analytical notebooks sequentially:
```bash
jupyter lab
```

### 3. Running the Streamlit Application
To launch the interactive dashboard:
```bash
python3 -m streamlit run app/app.py
```
Or with explicit Python executable:
```bash
/opt/anaconda3/bin/python3 -m streamlit run app/app.py
```
Open your browser to: `http://localhost:8501`.

---

## Key Technical Decisions & Limitations
- **Chronological Train/Test Splits**: 18/6-month split for forecasting and 80/20 split for recommendation evaluation to prevent future test leakage.
- **FP-Growth Pattern Mining**: Utilized FP-Growth for fast $O(N)$ prefix-tree pattern mining without candidate itemset explosion.
- **Lift-Based Ranking**: Ranked recommendations by Lift to isolate true product affinity over background item popularity.
- **Limitations**: Time-series timeline (24 total months) limits deep learning sequence lengths to $k=3$; 22.8% of clean rows lack Customer IDs (precluding customer-level demographic personalization).

---

## Final Report
For full technical details, methodology, statistical diagnostics, and architecture diagrams, see [reports/final_report.md](file:///Users/rakeshpathlavath/Documents/inventory_recommendation/reports/final_report.md).
