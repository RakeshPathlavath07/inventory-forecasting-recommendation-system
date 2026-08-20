# Comprehensive Interview Preparation Guide
**Monthly Inventory Forecasting & Product Recommendation System**

---

## 1. Project in 30 Seconds
"I built an end-to-end retail intelligence application that solves two core e-commerce challenges: predicting monthly product demand and discovering cross-selling product recommendations. Using 1.06M transactional sales records from the UCI Online Retail II dataset, I cleaned the data into 1.005M valid transactions across 39,528 invoice baskets. For forecasting, I evaluated SARIMAX, XGBoost, and PyTorch LSTM models on an 18/6-month chronological split, achieving a **+33.69% average Test MSE reduction** over baseline models. For recommendations, I used FP-Growth to mine association rules and evaluated frozen rules on 7,906 held-out test invoices, achieving **Precision@3 = 25.09%** and a **2.54x Evaluation Lift** over popularity baselines. Finally, I exposed all validated outputs through an interactive Streamlit dashboard."

---

## 2. Project in 1 Minute
"My project integrates time-series demand forecasting with market basket product recommendations using real-world e-commerce transactions from 2009 to 2011.

I started by auditing 1.06 million raw sales lines, establishing clean filtering rules to remove cancelled orders ($-\$19.1K$ returns) and administrative codes while retaining 228K clean anonymous transactions essential for basket analysis.

For inventory forecasting, I aggregated monthly demand across 24 complete calendar months. Using an 18-month training and 6-month out-of-sample test split, I evaluated statistical SARIMAX, gradient-boosted XGBoost with lag/rolling features, and PyTorch LSTM neural networks. Assigning winning models independently per product achieved an average **+33.69% Test MSE reduction** and lowered average MAPE from 49.12% to 40.24%.

For recommendations, I structured 39.5K unique invoices into binary product vectors, applied FP-Growth (`min_support = 1.0%`) to extract 1,098 1-to-1 association rules, and conducted a zero-leakage held-out evaluation on 7.9K unseen test baskets. The model achieved **Precision@3 = 25.09%**, outperforming the popularity baseline by **2.54x in precision**.

To present the results, I built a zero-retraining Streamlit dashboard (`app/app.py`) for product selection, forecast visualization, and cross-sell recommendations."

---

## 3. Project in 5 Minutes
### Section 1: Problem & Motivation (1 min)
"Retailers frequently suffer from inventory misallocation—either stockouts of high-volume SKUs or capital tied up in excess inventory. Simultaneously, generic product promotion fails to capitalize on true co-purchase affinity. I wanted to build a unified system using raw transactional logs that addresses both problems: monthly demand forecasting for reorder planning, and market basket association rules for checkout cross-selling."

### Section 2: Data Audit & Cleaning (1 min)
"I used the UCI Online Retail II dataset containing 1,067,371 raw records across 2 years. Through data auditing, I discovered negative quantity cancellations, zero unit prices, missing Customer IDs (22.8%), and administrative stock codes like `POST` or `BANK CHARGES`. I built strict cleaning pipelines: removing cancellations, non-positive quantities/prices, non-merchandise codes, and exact duplicates. Crucially, I decided to retain anonymous transactions because invoice-level basket co-occurrence and aggregate monthly demand remain 100% valid without customer identity, yielding 1,005,121 clean transaction rows."

### Section 3: Demand Forecasting Pipeline (1 min)
"I aggregated sales into 24 complete monthly totals (`2009-12` to `2011-11`) for the top candidate products. After stationarity diagnostics (ADF tests) and ACF/PACF analysis, I split the timeline chronologically into an 18-month training period and a 6-month held-out test period (`2011-06` to `2011-11`). I tested baseline SARIMAX, Tuned SARIMAX with $Q4$ exogenous holiday regressors, XGBoost with recursive lag/rolling features, and a PyTorch LSTM.

Instead of forcing one model family, I selected the winning model per product based on lowest Test MSE:
- PyTorch LSTM won for `85099B` (+56.61% MSE reduction).
- XGBoost won for `84879.0` (+63.60% MSE reduction) and `21212.0` (+2.46%).
- Tuned SARIMAX+Exog won for `22197.0` (+45.80%).
- Baseline SARIMAX won for `85123A` (where complex ML overfitted).
Across all SKUs, average Test MSE dropped by **+33.69%**."

### Section 4: Market Basket Recommendation Pipeline (1 min)
"For recommendations, I grouped clean line items into 39,528 invoice baskets across 4,908 products. Using FP-Growth prefix-tree mining (`min_support = 1.0%`), I mined 1,370 frequent itemsets and extracted 1,098 1-to-1 association rules (`min_lift = 1.0`).

To evaluate recommendation quality without data leakage, I implemented an 80/20 chronological split (31.6K train invoices, 7.9K test invoices). I trained FP-Growth strictly on training baskets, froze the rules, and performed Leave-One-Out testing on held-out test baskets. The model achieved **Precision@3 = 25.09%** on unseen test baskets, delivering a **2.54x Evaluation Recommendation Lift** over the Popularity Baseline (9.89%)."

### Section 5: Application & Architecture (1 min)
"Finally, I built a lightweight Streamlit presentation layer (`app/app.py`) that loads pre-computed CSV artifacts via `@st.cache_data`. It provides an interactive product selector, line chart overlay (18M train, 6M test, 6M forecast), model error metrics, top 3 cross-sell recommendations with Lift multipliers, and global project performance benchmarks."

---

## 4. Architecture Explanation

```text
                               Raw Sales Logs (1.06M rows)
                                           │
                                           ▼
                               Phase 1 Audit & Phase 2 Cleaning
                               (data/processed/retail_clean.csv)
                                           │
                    ┌──────────────────────┴──────────────────────┐
                    ▼                                             ▼
       Monthly Demand Aggregation                       Invoice Basket Preparation
           (24 Months, 5 SKUs)                             (39.5K Invoices, 4.9K SKUs)
                    │                                             │
                    ▼                                             ▼
       Chronological 18/6 Split                       Chronological 80/20 Basket Split
        (Train: 18M, Test: 6M)                         (Train: 31.6K, Test: 7.9K)
                    │                                             │
                    ▼                                             ▼
     SARIMAX / XGBoost / PyTorch LSTM                  FP-Growth Mine & Freeze Rules
                    │                                             │
                    ▼                                             ▼
       Winning Model Selection per SKU                Held-Out Precision@3 & Lift
       (Avg MSE Reduction: +33.69%)                   (Precision@3 = 25.09%, Lift = 2.54x)
                    │                                             │
                    └──────────────────────┬──────────────────────┘
                                           │
                                           ▼
                                 Streamlit Dashboard
                                    (app/app.py)
```

---

## 5. Forecasting Q&A

### Q1: Why did you choose monthly forecasting instead of daily or weekly?
- **WHAT**: Aggregated demand into monthly calendar totals.
- **WHY**: Daily and weekly retail demand exhibits high sparsity, zero-inflation, and day-of-week noise. Monthly aggregation aligns directly with real-world inventory purchasing cycles, safety stock planning, and supplier reorder lead times.
- **WHY NOT ALTERNATIVES**: Daily forecasting on 4,908 products creates intermittent demand series requiring complex Croston methods without offering actionable lead-time benefits for monthly procurement.

### Q2: Why did you use a chronological train/test split instead of random k-fold cross-validation?
- **WHAT**: Split 24 monthly observations chronologically: 18 months training (`2009-12` to `2011-05`) and 6 months test (`2011-06` to `2011-11`).
- **WHY**: Time-series data violates the Independent and Identically Distributed (I.I.D.) assumption. Random splitting causes severe forward-looking data leakage where future observations inform past predictions.
- **HOW**: Validated models strictly on unseen future months to simulate true out-of-sample forecasting.

### Q3: Why did PyTorch LSTM win for `85099B` while XGBoost won for `84879.0` and Baseline SARIMAX won for `85123A`?
- **WHAT**: Assigned winning forecasting models independently per SKU.
- **WHY**: Product demand series possess distinct statistical properties. SKU `85099B` exhibited strong non-linear sequential momentum where LSTM's memory cells excelled (+56.61% MSE reduction). SKU `84879.0` had sharp seasonal spikes captured effectively by XGBoost lag decision trees (+63.60% MSE reduction). SKU `85123A` followed a stable linear trend where complex ML overfitted on 18 training points, making Baseline SARIMAX the cleanest performer.

---

## 6. Recommendation Q&A

### Q1: Why use FP-Growth instead of Apriori for market basket mining?
- **WHAT**: Applied FP-Growth prefix-tree pattern mining (`mlxtend.frequent_patterns.fpgrowth`).
- **WHY**: Apriori uses expensive candidate generation ($O(2^d)$ combinatorial candidate scanning) requiring multiple passes over the dataset. FP-Growth builds a compact FP-Tree in two passes, eliminating candidate generation and executing in $O(N)$ time.

### Q2: What is the difference between Rule Lift (Phase 9) and Evaluation Recommendation Lift (Phase 10)?
- **WHAT**: Rule Lift vs Evaluation Recommendation Lift.
- **WHY**: 
  - **Rule Lift** ($\frac{P(A \cap B)}{P(A) \cdot P(B)}$) is an in-sample itemset affinity metric calculated during FP-Growth rule mining on training baskets.
  - **Evaluation Recommendation Lift** ($\frac{\text{Model Precision@3}}{\text{Popularity Baseline Precision@3}}$) is an out-of-sample performance metric measuring how many times more accurate the frozen rules are at predicting items in unseen held-out test baskets compared to a popularity baseline (**2.54x**).

---

## 7. Data Engineering Q&A

### Q1: Why did you retain 228,260 clean transactions missing Customer ID?
- **WHAT**: Retained anonymous line items in `retail_clean.csv`.
- **WHY**: Invoice-level market basket co-occurrence ($A \rightarrow B$ within an `Invoice`) and aggregate monthly product demand totals do not require customer demographic identity. Dropping 22.8% of valid sales data would severely skew demand forecasts and eliminate 9,000+ valid shopping baskets.

---

## 8. Streamlit Q&A

### Q1: Why doesn't your Streamlit app retrain models or rerun FP-Growth at startup?
- **WHAT**: Streamlit dashboard (`app/app.py`) loads static pre-computed CSV artifacts.
- **WHY**: Model training and pattern mining are computationally expensive offline tasks. Production web interfaces should serve validated predictions instantly. Loading pre-computed CSVs via `@st.cache_data` guarantees sub-second page loads and zero server memory overload.

---

## 9. Difficult Interview Questions

### Q: "Your Test MAPE for product `22197.0` is 65.38%. Is that really a good model?"
- **Answer**: "Honest evaluation is critical. A MAPE of 65.38% indicates high relative percentage error, driven primarily by low-volume non-peak months where small unit deviations yield large percentage errors. However, Tuned SARIMAX+Exog reduced the Test MSE from **12,513,471.70 down to 6,782,851.11**—a **+45.80% MSE reduction** over the baseline. While it represents a massive improvement over baseline guessing, a 65% MAPE highlights the limitation of modeling volatile promotional SKUs with only 18 historical training points."

---

## 10. Failure & Limitation Questions

### Q: "Tell me about an experiment in your project that failed or produced unexpected results."
- **Answer**: "When training PyTorch LSTM models, I initially expected deep learning to outperform statistical baselines across all five products. However, on SKU `85123A` (*WHITE HANGING HEART T-LIGHT HOLDER*), the LSTM produced a Test MSE of 3,110,482.15—worse than the Baseline SARIMAX (2,132,756.99). Investigating the logs revealed that with only 18 monthly training observations, the LSTM overfitted on noise. I established a strict model selection rule: default to simpler baselines unless an advanced model proves lower Test MSE. As a result, Baseline SARIMAX was retained for `85123A`."

---

## 11. STAR Stories

### STAR Story: Preventing Data Leakage in Recommendation Evaluation
- **Situation**: Market basket evaluation often suffers from subtle data leakage when association rules are mined on the full dataset and tested on the same baskets.
- **Task**: Design a rigorous, un-biased out-of-sample evaluation framework for market basket recommendations.
- **Action**: I implemented a strict 80/20 chronological split on 39,528 invoice baskets. I trained FP-Growth using only the first 31,622 invoices, froze the rules, and constructed a Leave-One-Out evaluator that presented seed items to predict target items in 7,906 held-out test baskets.
- **Result**: Proved that frozen rules achieved **Precision@3 = 25.09%** and a **2.54x Evaluation Lift** over popularity baselines on unseen future transactions.

---

## 12. Why-Not Cheat Sheet

| Technical Choice | Why Used | Why Not Alternative |
|---|---|---|
| **SARIMAX** | Captures seasonality & exogenous $Q4$ features. | **ARIMA**: Cannot incorporate exogenous regressors or seasonal parameters. |
| **XGBoost** | Handles non-linear feature interactions & lag features. | **Linear Regression**: Fails to capture non-linear demand threshold effects. |
| **PyTorch LSTM** | Learns complex sequential time-series patterns. | **Prophet**: Requires multi-year daily data to fit holiday components effectively. |
| **FP-Growth** | Fast $O(N)$ prefix-tree pattern mining without candidate explosion. | **Apriori**: Combinatorial candidate generation scans database repeatedly ($O(2^d)$). |
| **Precision@3** | Matches e-commerce checkout UI displaying top 3 recommendations. | **Recall@3**: Penalizes long test baskets where customers bought items outside top 3. |

---

## 13. Metric Cheat Sheet

- **Test MSE (Mean Squared Error)**: Measures average squared forecast error; heavily penalizes large stockout errors.
- **Test MAPE (Mean Absolute Percentage Error)**: Measures relative percentage forecast error; interpretable by business planners.
- **Precision@3**: Percentage of top 3 recommended items actually purchased in held-out test baskets (**25.09%**).
- **Evaluation Recommendation Lift**: Ratio of model Precision@3 over Popularity Baseline Precision@3 (**2.54x**).

---

## 14. Final Project Facts Cheat Sheet
- **Raw Rows**: 1,067,371 records across 53,628 invoices and 5,305 StockCodes.
- **Clean Rows**: 1,005,121 transaction rows across 39,528 invoices and 4,908 products.
- **Forecasting Setup**: 5 candidate SKUs, 18/6 chronological split, average **+33.69% Test MSE reduction**.
- **Recommendation Setup**: FP-Growth (`min_support = 1.0%`), 1,098 1-to-1 rules, held-out 80/20 split, **Precision@3 = 25.09%**, **Evaluation Lift = 2.54x**.
- **Streamlit App**: `app/app.py` presentation dashboard consuming pre-computed CSV artifacts.
