# Quick Start Guide

**Author:** Anant Shukla  
**Department:** Civil Engineering Department  
**Institution:** IIT Roorkee

---

## Quick Setup (5 minutes)

### Step 1: Verify Installation
```bash
python test_installation.py
```

### Step 2: Install Dependencies (if needed)
```bash
pip install -r requirements.txt
```

### Step 3: Launch Jupyter Notebook
```bash
jupyter notebook
```

### Step 4: Open and Run
1. Open `Flight_Delay_Prediction_Analytics.ipynb`
2. Click "Run All" or run cells sequentially (Shift+Enter)

## Alternative: Run Programmatically

```bash
python run_notebook.py
```

This will execute the entire notebook and save results.

## Expected Runtime

- **Data Loading & Preprocessing**: ~30 seconds
- **EDA**: ~2-3 minutes
- **Model Training**: ~5-10 minutes (depending on hardware)
- **SHAP Analysis**: ~2-5 minutes
- **Total**: ~10-20 minutes

## Output

After execution, you'll have:
- ✅ Visualizations and charts
- ✅ Model performance metrics
- ✅ SHAP explanations
- ✅ Business insights and recommendations

## Troubleshooting

### Issue: Missing packages
**Solution**: `pip install -r requirements.txt`

### Issue: Memory errors
**Solution**: Reduce SHAP sample size in config.py or notebook

### Issue: Data file not found
**Solution**: Ensure `Airline_Delay_Cause.csv` is in project root

## Need Help?

Check:
- `README.md` for detailed documentation
- `RESULTS.md` for results summary
- `RESULTS_AND_METHODOLOGY.md` for comprehensive methodology
- `PROJECT_STRUCTURE.md` for file organization

---

**Happy Analyzing!** 🚀

