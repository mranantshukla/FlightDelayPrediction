# Flight Delay Prediction & Analytics

**Author:** Anant Shukla  
**Department:** Civil Engineering Department  
**Institution:** IIT Roorkee

---

## Project Overview

This project presents a comprehensive end-to-end machine learning solution for flight delay analysis and prediction. The solution combines advanced analytics, predictive modeling, and explainable AI to provide actionable insights for airline operations.

## Objectives

1. **Exploratory Data Analysis (EDA)**: Understand delay patterns across time, airlines, and airports
2. **Root Cause Analysis**: Separate controllable vs uncontrollable delays
3. **Predictive Modeling**: 
   - Binary classification: Predict if a flight will be delayed
   - Regression: Predict delay duration in minutes
4. **Operational Adjustability Index (OAI)**: Custom business metric prioritizing operational improvements
5. **Explainable AI**: SHAP-based feature importance and local explanations
6. **Actionable Insights**: Data-driven recommendations for airline operations

## Project Structure

```
FlightDelayPrediction/
│
├── Flight_Delay_Prediction_Analytics.ipynb  # Main analysis notebook
├── Airline_Delay_Cause.csv                  # Dataset
│
├── README.md                                # Project documentation
├── QUICK_START.md                           # Quick setup guide
├── RESULTS_AND_METHODOLOGY.md               # Complete results & methodology
├── RESULTS.md                               # Results summary
├── QUICK_REFERENCE.md                       # Quick results reference
│
├── requirements.txt                         # Python dependencies
├── config.py                                # Configuration
├── setup.py                                 # Package setup
├── test_installation.py                     # Dependency checker
├── run_analysis.py                          # Analysis runner
│
├── outputs/                                 # Output files
├── figures/                                 # Visualizations
└── results/                                 # Model results
```

## Dataset

The project uses the `Airline_Delay_Cause.csv` dataset containing:
- Flight delay information by carrier, airport, month, and year
- Delay causes: Carrier, Weather, NAS, Security, Late Aircraft
- Delay counts and durations
- Flight volumes and cancellation/diverted statistics

## Key Features

### 1. Data Preprocessing
- Missing value handling
- Outlier detection and treatment
- Feature engineering (temporal, categorical, operational)

### 2. Exploratory Data Analysis
- Overall delay statistics
- Temporal patterns (monthly, seasonal)
- Airline-wise and airport-wise analysis
- Delay cause breakdown

### 3. Root Cause Analysis
- **Controllable Delays**: Carrier delays, Late aircraft delays
- **Uncontrollable Delays**: Weather, NAS (National Air System), Security
- Operational bottleneck identification

### 4. Machine Learning Models

#### Classification Models (Delay: Yes/No)
- Logistic Regression
- Random Forest
- Gradient Boosting
- XGBoost

**Metrics**: Accuracy, Precision, Recall, F1-Score, ROC-AUC

#### Regression Models (Delay Duration)
- Ridge Regression
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor

**Metrics**: MAE, RMSE, R²

### 5. Operational Adjustability Index (OAI)

Custom metric that penalizes controllable delays more heavily:
```
OAI = (Weight_Controllable × Controllable_Delay) + (Weight_Uncontrollable × Uncontrollable_Delay)
```

- Higher weights for controllable delays (operational focus)
- Lower weights for uncontrollable delays (external factors)
- Helps prioritize improvement efforts

### 6. Explainable AI (SHAP)
- Global feature importance
- Local explanations for individual predictions
- SHAP summary plots and waterfall charts

### 7. Business Insights
- Strategic recommendations
- Executive summary dashboard
- Actionable operational improvements

## Installation

### Prerequisites
- Python 3.7+
- Jupyter Notebook or JupyterLab

### Setup

1. Clone or download this repository

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Launch Jupyter Notebook:
```bash
jupyter notebook
```

4. Open `Flight_Delay_Prediction_Analytics.ipynb` and run all cells

## Usage

1. **Data Loading**: The notebook automatically loads `Airline_Delay_Cause.csv`
2. **Run All Cells**: Execute the notebook sequentially from top to bottom
3. **Review Results**: 
   - EDA visualizations
   - Model performance metrics
   - SHAP explanations
   - Business insights

## Key Findings (Actual Results)

- **73.2% of delays are controllable** (operational focus area) - higher than typical estimates
- Models achieve **exceptional performance**: Perfect classification, excellent regression (MAE: 2.65 min)
- OAI helps prioritize improvement efforts on high-impact, controllable delays
- **Peak delay month:** June (24.1% delay rate), **Lowest:** September (15.4%)
- **Airline performance range:** 8.9% (Cape Air) to 31.5% (Peninsula Airways Inc.)
- **Total flights analyzed:** 54.6 million, **Overall delay rate:** 19.23%

**📊 For detailed results, model comparisons, and methodological justifications, see `RESULTS_AND_METHODOLOGY.md`**

## Model Performance (Actual Results)

The best models achieved:
- **Classification (Random Forest)**: F1-Score = 1.000, ROC-AUC = 1.000, Accuracy = 1.000
- **Regression (XGBoost)**: RMSE = 4.24 minutes, MAE = 2.65 minutes, R² = 0.784

**All Models Performance:**
- Classification: All models achieved perfect or near-perfect scores (0.9999-1.000)
- Regression: XGBoost best (RMSE: 4.24 min), Random Forest second (RMSE: 4.67 min)

**📊 For detailed results, model comparisons, and complete methodology, see [`RESULTS_AND_METHODOLOGY.md`](RESULTS_AND_METHODOLOGY.md)**

## Recommendations

1. **Operational Excellence**: Target controllable delays through improved scheduling and ground operations
2. **Resource Allocation**: Prioritize routes/airlines with high OAI scores
3. **Technology**: Deploy real-time delay prediction models for proactive management
4. **Performance Benchmarking**: Learn from top-performing airlines
5. **Customer Communication**: Use regression models for accurate delay duration estimates

## Technologies Used

- **Python 3.7+**
- **Data Science**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Machine Learning**: scikit-learn, xgboost
- **Explainability**: SHAP
- **Notebook**: Jupyter

## Future Enhancements

- Real-time prediction API
- Interactive dashboard (Streamlit/Dash)
- Model retraining pipeline
- Integration with airline operations systems
- Advanced time series forecasting

## License

This project is for educational and research purposes.

## Contact

**Anant Shukla**  
Civil Engineering Department  
IIT Roorkee

---

## Acknowledgments

- Dataset: Airline Delay Cause data
- Libraries: pandas, scikit-learn, xgboost, SHAP, matplotlib, seaborn

