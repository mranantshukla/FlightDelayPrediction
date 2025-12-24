# Quick Reference Guide - Results & Methodology

**Author:** Anant Shukla  
**Department:** Civil Engineering Department  
**Institution:** IIT Roorkee

---

## 📊 Results Summary

### Data Processing
- **Input:** 179,338 flight delay records
- **Preprocessing Loss:** 0.19% (341 rows dropped)
- **Final Dataset:** 178,997 records
- **Features Created:** 18 predictive features
- **Training Set:** 143,197 samples
- **Test Set:** 35,800 samples

### Model Performance (Actual Results)

#### Classification (Delay: Yes/No)
| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|-------|----------|-----------|--------|----------|---------|
| Random Forest ⭐ | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Gradient Boosting | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| XGBoost | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Logistic Regression | 0.9999 | 1.000 | 0.9999 | 0.9999 | 0.9999 |

**Best Model:** Random Forest (selected based on F1-Score)

#### Regression (Delay Duration)
| Model | MAE (min) | RMSE (min) | R² |
|-------|-----------|------------|-----|
| XGBoost ⭐ | 2.65 | 4.24 | 0.784 |
| Random Forest | 2.87 | 4.67 | 0.739 |
| Gradient Boosting | 3.55 | 5.41 | 0.649 |
| Ridge Regression | 5.89 | 8.28 | 0.179 |

**Best Model:** XGBoost (selected based on RMSE)

### Key Findings

#### Overall Statistics
- **Total Flights:** 54,569,482
- **Total Delayed Flights:** 10,494,073
- **Overall Delay Rate:** 19.23%
- **Total Delay Minutes:** 691,521,021
- **Average Delay per Delayed Flight:** 65.90 minutes

#### Delay Distribution
- **Controllable Delays:** 73.2% of total delay minutes (506.1 million minutes)
  - Carrier delays: 237.3 million minutes (34.3%)
  - Late aircraft delays: 268.8 million minutes (38.9%)
- **Uncontrollable Delays:** 26.8% of total delay minutes (185.4 million minutes)
  - Weather delays: 37.4 million minutes (5.4%)
  - NAS (Air Traffic) delays: 146.8 million minutes (21.2%)
  - Security delays: 1.2 million minutes (0.2%)

#### Temporal Patterns
- **Peak Delay Month:** June (Month 6) with 24.1% delay rate
- **Low Delay Month:** September (Month 9) with 15.4% delay rate
- **Delay Rate Range:** 15.4% - 24.1% across months

#### Airline Performance
- **Delay Rate Range:** 8.9% - 31.5% across airlines
- **Worst Performing:** Peninsula Airways Inc. (31.5% delay rate)
- **Best Performing:** Cape Air (8.9% delay rate)
- **No clear volume-delay correlation**
- **Operational efficiency varies significantly**

---

## 🔍 Methodology Quick Reference

### Why These Choices?

#### 1. Data Preprocessing
- **Missing Values:** Two-tier (drop critical, fill delay counts with 0)
- **Outliers:** 99th percentile capping (preserves 99% of data)
- **Rationale:** Balance between data preservation and quality

#### 2. Feature Engineering
- **Temporal:** Cyclic encoding (sin/cos) for months
- **Categorical:** Label encoding (efficient for tree models)
- **Delay Features:** Both counts and percentages
- **Rationale:** Capture temporal patterns, operational stress, delay composition

#### 3. Model Selection
- **Classification:** Random Forest (perfect F1-Score: 1.000)
- **Regression:** XGBoost (best RMSE: 4.24 minutes, R²: 0.784)
- **Rationale:** Best performance on structured tabular data

#### 4. OAI Metric
- **Weights:** Controllable=2.0, Uncontrollable=0.5
- **Rationale:** Reflects business priority (operational improvements)

#### 5. SHAP Explainability
- **Method:** TreeExplainer (optimized for tree models)
- **Sample Size:** 1,000 (balance between accuracy and computation)
- **Rationale:** Model-agnostic, theoretically grounded, interpretable

---

## 📈 Model Comparison

### Classification Models

**Logistic Regression:**
- ✅ Interpretable, fast baseline
- ❌ Assumes linear relationships
- **Use:** Baseline comparison

**Random Forest:**
- ✅ Handles non-linearity, feature importance
- ❌ Less interpretable
- **Use:** Good performance, feature insights

**Gradient Boosting:**
- ✅ High performance
- ❌ Slower training
- **Use:** High accuracy needs

**XGBoost:**
- ✅ Best performance, efficient
- ❌ More complex
- **Use:** Production deployment ⭐

### Regression Models

**Ridge Regression:**
- ✅ Interpretable, prevents overfitting
- ❌ Assumes linear relationships
- **Use:** Baseline, interpretability

**Random Forest Regressor:**
- ✅ Non-linear, robust
- ❌ Less interpretable
- **Use:** Good performance

**Gradient Boosting Regressor:**
- ✅ High accuracy
- ❌ Slower, more parameters
- **Use:** High accuracy needs

**XGBoost Regressor:**
- ✅ Best performance, efficient
- ❌ More complex
- **Use:** Production deployment ⭐

---

## 🎯 Business Insights

### Top 5 Recommendations

1. **Focus on Controllable Delays**
   - 73.2% of delays are operational (higher than typical estimates)
   - Target: Carrier + Late Aircraft delays (506.1 million minutes)
   - Impact: Very high ROI potential

2. **Seasonal Resource Planning**
   - Increase buffer times in June (24.1% delay rate)
   - September shows lowest delays (15.4%)
   - Dynamic staffing based on predictions
   - Impact: Proactive management

3. **Benchmark Top Performers**
   - Learn from airlines with low delay rates
   - Share best practices
   - Impact: Industry-wide improvement

4. **Prioritize High-OAI Routes**
   - Focus on routes with high controllable delays
   - Targeted resource allocation
   - Impact: Efficient resource use

5. **Deploy Predictive Models**
   - Real-time delay prediction
   - Early warning systems
   - Impact: Proactive customer communication

---

## 📚 Detailed Documentation

For comprehensive details, see:
- **RESULTS_AND_METHODOLOGY.md** - Complete results and methodology
- **README.md** - Project overview and setup
- **Flight_Delay_Prediction_Analytics.ipynb** - Full analysis notebook

---

## 🔧 Quick Commands

```bash
# Test installation
python test_installation.py

# Run notebook programmatically
python run_notebook.py

# Run complete analysis
python run_analysis.py

# Launch Jupyter
jupyter notebook
```

---

**Last Updated:** 2024  
**For detailed methodology and justifications, see RESULTS_AND_METHODOLOGY.md**

