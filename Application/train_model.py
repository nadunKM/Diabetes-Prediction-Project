"""
Script to train the Random Forest model from the training data
Run this script to generate the model pickle file needed by the Streamlit app

Usage:
    python Application/train_model.py (from root)
    or
    python train_model.py (from Application folder)
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from model_utils import train_and_save_model, evaluate_model
import warnings

warnings.filterwarnings('ignore')

# Get the project root directory (2 levels up from this script)
SCRIPT_DIR = Path(__file__).parent  # Application folder
PROJECT_ROOT = SCRIPT_DIR.parent    # Root folder

def main():
    # Load data
    print("Loading training data...")
    data_path = PROJECT_ROOT / "Data" / "df.csv"
    df = pd.read_csv(data_path)
    df.drop(["Unnamed: 0"], axis=1, inplace=True)
    
    # Separate features and target
    X = df.drop(columns=["diabetes", "SEQN"])
    y = df["diabetes"]
    
    print(f"Features: {list(X.columns)}")
    print(f"Target distribution:\n{y.value_counts()}")
    
    # Split data
    print("\nSplitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X.copy(), y.copy(),
        shuffle=True,
        random_state=153,
        stratify=y,
        test_size=0.3
    )
    
    print(f"Training set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}")
    
    # Model parameters (same as your Random Forest_stream.py)
    model_params = {
        'n_estimators': 100,
        'max_depth': 14,
        'max_features': 0.5,
        'min_samples_leaf': 4,
        'min_samples_split': 4,
        'random_state': 40,
        'class_weight': 'balanced'
    }
    
    # Train and save model
    print("\nTraining Random Forest model...")
    model_path = PROJECT_ROOT / "models" / "diabetes_model.pkl"
    model = train_and_save_model(X_train, y_train, model_params, str(model_path))
    
    # Evaluate model
    print("\nEvaluating model...")
    metrics = evaluate_model(model, X_test, y_test)
    
    print("\n" + "="*50)
    print("MODEL PERFORMANCE METRICS")
    print("="*50)
    for metric_name, metric_value in metrics.items():
        print(f"{metric_name.upper():15s}: {metric_value:.4f}")
    print("="*50)
    
    print("\n✓ Model successfully trained and saved!")
    print("You can now run: streamlit run streamlit_app.py")

if __name__ == "__main__":
    main()
