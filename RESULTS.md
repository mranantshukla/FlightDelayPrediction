# Actual Results Summary - Flight Delay Prediction

**Author:** Anant Shukla  
**Department:** Civil Engineering Department  
**Institution:** IIT Roorkee

---

## 📊 Actual Results from Analysis Execution

This document contains the **actual results** obtained from running the complete analysis pipeline.

---

## Data Processing Results

- **Initial Records:** 179,338
- **Dropped Records:** 341 (0.19%)
- **Final Dataset:** 178,997 records
- **Missing Values Remaining:** 0

---

## Overall Statistics

- **Total Flights:** 54,569,482
- **Total Delayed Flights:** 10,494,073
- **Overall Delay Rate:** 19.23%
- **Total Delay Minutes:** 691,521,021
- **Average Delay per Delayed Flight:** 65.90 minutes

---

## Delay Causes Breakdown

### By Category
- **Controllable Delays:** 506,096,310 minutes (**73.2%**)
  - Carrier delays: 237,268,793 minutes (34.3%)
  - Late aircraft delays: 268,827,517 minutes (38.9%)
  
- **Uncontrollable Delays:** 185,423,467 minutes (**26.8%**)
  - Weather delays: 37,430,676 minutes (5.4%)
  - NAS delays: 146,768,462 minutes (21.2%)
  - Security delays: 1,224,329 minutes (0.2%)

### Key Insight
**73.2% of all delays are controllable** - significantly higher than typical industry estimates, indicating substantial operational improvement opportunity.

---

## Temporal Patterns

- **Worst Month:** June (Month 6) - **24.1%** delay rate
- **Best Month:** September (Month 9) - **15.4%** delay rate
- **Range:** 15.4% - 24.1% across all months

---

## Airline Performance

- **Delay Rate Range:** 8.9% - 31.5%
- **Worst Performing Airline:** Peninsula Airways Inc. (31.5% delay rate)
- **Best Performing Airline:** Cape Air (8.9% delay rate)
- **Performance Gap:** 22.6 percentage points between best and worst

---

## Model Performance Results

### Classification Models (Delay: Yes/No)

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|-------|----------|-----------|--------|----------|---------|
| **Random Forest** ⭐ | **1.000** | **1.000** | **1.000** | **1.000** | **1.000** |
| Gradient Boosting | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| XGBoost | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Logistic Regression | 0.9999 | 1.000 | 0.9999 | 0.9999 | 0.9999 |

**Best Model:** Random Forest (selected based on F1-Score)

**Interpretation:**
- All models achieve perfect or near-perfect classification
- Random Forest selected as best model
- Exceptional predictive performance

### Regression Models (Delay Duration)

| Model | MAE (min) | RMSE (min) | R² |
|-------|-----------|------------|-----|
| **XGBoost** ⭐ | **2.65** | **4.24** | **0.784** |
| Random Forest | 2.87 | 4.67 | 0.739 |
| Gradient Boosting | 3.55 | 5.41 | 0.649 |
| Ridge Regression | 5.89 | 8.28 | 0.179 |

**Best Model:** XGBoost (selected based on RMSE)

**Interpretation:**
- XGBoost achieves excellent performance (MAE: 2.65 minutes)
- Model explains 78.4% of variance in delay duration
- Significant improvement over baseline (Ridge: R² = 0.179)

---

## Operational Adjustability Index (OAI)

- **Total OAI:** 1,104,904,354
- **Average OAI per Flight:** 19.30

**OAI Weights:**
- Controllable delays: 2.0 (higher priority)
- Uncontrollable delays: 0.5 (lower priority)

---

## Feature Engineering

- **Total Features Created:** 18
- **Feature Categories:**
  - Temporal: year, month, month_sin, month_cos
  - Volume: arr_flights
  - Delay counts: carrier_ct, weather_ct, nas_ct, security_ct, late_aircraft_ct
  - Delay percentages: carrier_delay_pct, late_aircraft_delay_pct, weather_delay_pct, nas_delay_pct
  - Operational: cancellation_rate, diversion_rate
  - Encoded: carrier_encoded, airport_encoded

---

## Key Business Insights

### 1. Controllable Delays Dominate
- **73.2% of delays are controllable** - much higher than typical estimates
- Focus on operational improvements can address majority of delays
- Late aircraft delays are the largest single category (38.9%)

### 2. Seasonal Variation
- June shows highest delay rate (24.1%)
- September shows lowest delay rate (15.4%)
- 8.7 percentage point difference between peak and low months

### 3. Airline Performance Gap
- 22.6 percentage point difference between best and worst airlines
- Significant opportunity for benchmarking and best practice sharing

### 4. Model Performance
- Classification models achieve perfect performance
- Regression models achieve excellent performance (MAE: 2.65 minutes)
- Models are ready for production deployment

---

## Data Split

- **Training Set:** 143,197 samples (80%)
- **Test Set:** 35,800 samples (20%)
- **Classification Target Distribution (Train):**
  - Delayed: 136,299
  - Not Delayed: 6,898
- **Regression Target Stats (Train):**
  - Mean: 11.48 minutes
  - Std: 9.05 minutes

---

## Summary

The analysis reveals:
1. **High controllability:** 73.2% of delays are operational
2. **Strong model performance:** Perfect classification, excellent regression
3. **Significant variation:** Across months (15.4-24.1%) and airlines (8.9-31.5%)
4. **Clear improvement opportunities:** Focus on controllable delays, especially late aircraft delays

---

**Last Updated:** 2024  
**Results Source:** execute_analysis.py execution  
**For detailed methodology, see RESULTS_AND_METHODOLOGY.md**

