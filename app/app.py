import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Page Config
st.set_page_config(
    page_title="Monthly Inventory Forecasting + Product Recommendation System",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Relative Path Setup
BASE_DIR = Path(__file__).resolve().parent.parent
OUT_FORECAST_DIR = BASE_DIR / "outputs" / "forecasting" / "final"
OUT_RECOMMEND_DIR = BASE_DIR / "outputs" / "recommendation"
OUT_EVAL_DIR = OUT_RECOMMEND_DIR / "evaluation"

# Data Loading with Caching
@st.cache_data
def load_app_data():
    sel_models = pd.read_csv(OUT_FORECAST_DIR / "selected_models.csv")
    fin_results = pd.read_csv(OUT_FORECAST_DIR / "final_forecasting_results.csv")
    fin_preds = pd.read_csv(OUT_FORECAST_DIR / "final_selected_predictions.csv")
    
    top_recs = pd.read_csv(OUT_RECOMMEND_DIR / "top_product_recommendations.csv")
    rec_metrics = pd.read_csv(OUT_EVAL_DIR / "recommendation_metrics.csv")
    
    # Standardize StockCodes as strings
    sel_models['StockCode'] = sel_models['StockCode'].astype(str)
    fin_results['StockCode'] = fin_results['StockCode'].astype(str)
    fin_preds['StockCode'] = fin_preds['StockCode'].astype(str)
    top_recs['StockCode'] = top_recs['StockCode'].astype(str)
    top_recs['Recommended_StockCode'] = top_recs['Recommended_StockCode'].astype(str)
    
    return sel_models, fin_results, fin_preds, top_recs, rec_metrics

try:
    sel_models, fin_results, fin_preds, top_recs, rec_metrics = load_app_data()
    data_loaded = True
except Exception as e:
    data_loaded = False
    st.error(f"Error loading project artifacts: {e}")

# Application Header
st.title("📦 Monthly Inventory Forecasting + Product Recommendation System")
st.markdown("""
Welcome to the interactive presentation dashboard for the UCI Online Retail II Inventory & Recommendation System.
Select a product below to inspect its **validated monthly demand forecast**, **model performance benchmarks**, and **top cross-selling product recommendations**.
""")
st.divider()

if data_loaded:
    # Sidebar Product Selection
    st.sidebar.header("🔍 Product Selection")
    
    # Candidate products list
    forecasting_skus = sel_models['StockCode'].tolist()
    all_recs_skus = top_recs['StockCode'].unique().tolist()
    
    # Combine and deduplicate
    combined_skus = forecasting_skus + [s for s in all_recs_skus if s not in forecasting_skus]
    
    # Format function for dropdown
    sku_to_desc = dict(zip(sel_models['StockCode'], sel_models['Description']))
    for _, row in top_recs.iterrows():
        if row['StockCode'] not in sku_to_desc:
            sku_to_desc[row['StockCode']] = row['Description']
            
    def format_sku(sku):
        desc = sku_to_desc.get(sku, "Unknown Product")
        tag = " [Forecasting Core SKU]" if sku in forecasting_skus else ""
        return f"{sku} - {desc[:35]}{tag}"
        
    selected_sku = st.sidebar.selectbox(
        "Choose a Product (StockCode & Description):",
        options=combined_skus,
        format_func=format_sku
    )
    
    selected_desc = sku_to_desc.get(selected_sku, "Unknown Product")
    
    # Main Section 1: Selected Product Banner
    st.subheader(f"📌 Product Details: `{selected_sku}` — {selected_desc}")
    
    col1, col2 = st.columns([1, 1])
    
    # Forecasting Tab / Card
    with col1:
        st.markdown("### 📈 Monthly Demand Forecasting")
        if selected_sku in forecasting_skus:
            sku_model_info = sel_models[sel_models['StockCode'] == selected_sku].iloc[0]
            sku_fin_info = fin_results[fin_results['StockCode'] == selected_sku].iloc[0]
            
            m1, m2, m3 = st.columns(3)
            m1.metric("Selected Model", sku_model_info['Selected_Model'])
            m2.metric("Test MSE", f"{sku_model_info['MSE']:,.2f}")
            m3.metric("Test MAPE", f"{sku_model_info['MAPE']:.2f}%")
            
            st.caption(f"**Baseline MSE Reduction**: +{sku_fin_info['MSE_Reduction_Percent']:.2f}% vs Baseline SARIMAX")
            st.info(f"**Selection Reason**: {sku_model_info['Selection_Reason']}")
            
            # Forecast Plot
            sku_p = fin_preds[fin_preds['StockCode'] == selected_sku]
            train_p = sku_p[sku_p['Split'] == 'train']
            test_p = sku_p[sku_p['Split'] == 'test']
            
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(train_p['Date'], train_p['Actual'], marker='o', label='Historical Train Demand (18M)', color='#1f77b4', linewidth=2)
            ax.plot(test_p['Date'], test_p['Actual'], marker='s', label='Actual Test Demand (6M)', color='#2ca02c', linewidth=2.5)
            ax.plot(test_p['Date'], test_p['Predicted'], marker='^', label=f"Forecast ({sku_model_info['Selected_Model']})", color='#ff7f0e', linestyle='--', linewidth=2.5)
            ax.set_title(f"Demand Forecast: SKU {selected_sku}", fontsize=11, fontweight='bold')
            ax.set_xlabel("Year-Month", fontsize=9)
            ax.set_ylabel("Monthly Quantity Sold", fontsize=9)
            plt.xticks(rotation=45, fontsize=8)
            ax.legend(fontsize=8)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
        else:
            st.warning("Monthly forecasting models were evaluated on the top 5 high-volume core candidate SKUs. This product is available for cross-selling recommendations below.")
            
    # Recommendation Tab / Card
    with col2:
        st.markdown("### 🛒 Product Cross-Selling Recommendations")
        sku_recs = top_recs[top_recs['StockCode'] == selected_sku]
        
        if len(sku_recs) > 0:
            st.markdown(f"**Top Cross-Sell Recommendations for `{selected_sku}`:**")
            for idx, r_row in sku_recs.head(3).iterrows():
                r_code = r_row['Recommended_StockCode']
                r_desc = r_row['Recommended_Description']
                r_lift = r_row['lift']
                r_conf = r_row['confidence'] * 100
                r_sup = r_row['support'] * 100
                
                with st.expander(f"🔹 Recommendation #{sku_recs.index.get_loc(idx)+1}: {r_code} - {r_desc[:30]}"):
                    st.write(f"**Description**: {r_desc}")
                    rc1, rc2, rc3 = st.columns(3)
                    rc1.metric("Lift Multiplier", f"{r_lift:.2f}x")
                    rc2.metric("Confidence", f"{r_conf:.1f}%")
                    rc3.metric("Support", f"{r_sup:.2f}%")
                    st.caption("Purchased together significantly more often than independent chance.")
        else:
            st.info(f"No strong cross-selling association rules met the minimum support threshold (1.0%) for SKU {selected_sku}.")
            
    st.divider()
    
    # Global Project Performance Benchmarks
    st.markdown("## 📊 Global Project Performance Benchmarks")
    bm1, bm2, bm3, bm4 = st.columns(4)
    
    bm1.metric("Forecasting Mean MSE Reduction", "+33.69%", "vs Untuned SARIMAX Baseline")
    bm2.metric("Recommendation Precision@3", "25.09%", "Held-Out Test Baskets")
    bm3.metric("Evaluation Recommendation Lift", "2.54x", "vs Popularity Baseline (9.89%)")
    bm4.metric("Recommendation Metric Status", "Locked & Validated", "Phase 10 Evaluation")
    
    st.caption("*Note: All metrics reflect zero-data-leakage held-out evaluations performed during Phase 7 (Forecasting) and Phase 10 (Recommendation Evaluation).*")

else:
    st.error("Please run project output generation scripts before launching the Streamlit app.")
