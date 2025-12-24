"""
Configuration file for Flight Delay Prediction & Analytics Project

Author: Anant Shukla
Department: Civil Engineering Department
Institution: IIT Roorkee
"""

# Project Information
PROJECT_NAME = "Flight Delay Prediction & Analytics"
AUTHOR = "Anant Shukla"
DEPARTMENT = "Civil Engineering Department"
INSTITUTION = "IIT Roorkee"

# Data Configuration
DATA_FILE = "Airline_Delay_Cause.csv"
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Model Configuration
CLASSIFICATION_MODELS = {
    'Logistic Regression': {
        'max_iter': 1000,
        'random_state': RANDOM_STATE
    },
    'Random Forest': {
        'n_estimators': 100,
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    },
    'Gradient Boosting': {
        'n_estimators': 100,
        'random_state': RANDOM_STATE
    },
    'XGBoost': {
        'random_state': RANDOM_STATE,
        'eval_metric': 'logloss',
        'n_jobs': -1
    }
}

REGRESSION_MODELS = {
    'Ridge Regression': {
        'alpha': 1.0,
        'random_state': RANDOM_STATE
    },
    'Random Forest': {
        'n_estimators': 100,
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    },
    'Gradient Boosting': {
        'n_estimators': 100,
        'random_state': RANDOM_STATE
    },
    'XGBoost': {
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    }
}

# OAI Configuration
OAI_WEIGHTS = {
    'controllable': 2.0,      # Higher weight for controllable delays
    'uncontrollable': 0.5     # Lower weight for uncontrollable delays
}

# Delay Categories
CONTROLLABLE_DELAYS = ['carrier_delay', 'late_aircraft_delay']
UNCONTROLLABLE_DELAYS = ['weather_delay', 'nas_delay', 'security_delay']

# Visualization Configuration
FIGURE_SIZE = (12, 6)
DPI = 100
STYLE = 'seaborn-v0_8-darkgrid'
COLOR_PALETTE = 'husl'

# SHAP Configuration
SHAP_SAMPLE_SIZE = 1000  # Number of samples for SHAP analysis

# Output Configuration
OUTPUT_DIR = "outputs"
FIGURES_DIR = "figures"
RESULTS_DIR = "results"

