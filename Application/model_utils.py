"""
Utility functions for model training, evaluation, and prediction
"""

import pickle
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import warnings

warnings.filterwarnings('ignore')


def train_and_save_model(X_train, y_train, model_params=None, model_path="../models/diabetes_model.pkl"):
    """
    Train a Random Forest model and save it
    
    Parameters:
    -----------
    X_train : pd.DataFrame
        Training features
    y_train : pd.Series
        Training target
    model_params : dict, optional
        Model hyperparameters. If None, uses default parameters.
    model_path : str
        Path to save the model
    
    Returns:
    --------
    model : RandomForestClassifier
        Trained model
    """
    
    if model_params is None:
        model_params = {
            'n_estimators': 100,
            'max_depth': 14,
            'max_features': 0.5,
            'min_samples_leaf': 4,
            'min_samples_split': 4,
            'random_state': 40,
            'class_weight': 'balanced'
        }
    
    # Create and train model
    model = RandomForestClassifier(**model_params)
    model.fit(X_train, y_train)
    
    # Create models directory if it doesn't exist
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    
    # Save model
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"Model saved to {model_path}")
    return model


def load_model(model_path="../models/diabetes_model.pkl"):
    """
    Load a saved model
    
    Parameters:
    -----------
    model_path : str
        Path to the saved model
    
    Returns:
    --------
    model : RandomForestClassifier
        Loaded model
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at {model_path}")
    
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    
    return model


def evaluate_model(model, X_test, y_test):
    """
    Evaluate model performance
    
    Parameters:
    -----------
    model : RandomForestClassifier
        Trained model
    X_test : pd.DataFrame
        Test features
    y_test : pd.Series
        Test target
    
    Returns:
    --------
    metrics : dict
        Dictionary of evaluation metrics
    """
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred),
        'recall': recall_score(y_test, y_pred),
        'f1': f1_score(y_test, y_pred),
        'roc_auc': roc_auc_score(y_test, y_pred_proba)
    }
    
    return metrics


def make_prediction(model, features_dict, feature_names):
    """
    Make a prediction with the model
    
    Parameters:
    -----------
    model : RandomForestClassifier
        Trained model
    features_dict : dict
        Dictionary containing all features
    feature_names : list
        List of feature names in correct order
    
    Returns:
    --------
    prediction : int
        0 for no diabetes, 1 for diabetes
    probability : np.array
        [prob_no_diabetes, prob_diabetes]
    """
    features_array = np.array([[features_dict[f] for f in feature_names]])
    prediction = model.predict(features_array)[0]
    probability = model.predict_proba(features_array)[0]
    
    return prediction, probability


def get_feature_importance(model, feature_names):
    """
    Get feature importance from the model
    
    Parameters:
    -----------
    model : RandomForestClassifier
        Trained model
    feature_names : list
        List of feature names
    
    Returns:
    --------
    importance_df : pd.DataFrame
        DataFrame with features and their importance scores
    """
    importances = model.feature_importances_
    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': importances
    }).sort_values('importance', ascending=False)
    
    return importance_df


# Conversion functions
def convert_height_to_cm(height, unit):
    """Convert height to cm"""
    if unit == "cm":
        return height
    elif unit == "inches":
        return height * 2.54
    elif unit == "feet":
        return height * 30.48
    return height


def convert_weight_to_kg(weight, unit):
    """Convert weight to kg"""
    if unit == "kg":
        return weight
    elif unit == "lbs":
        return weight * 0.453592
    return weight


def convert_waist_to_cm(waist, unit):
    """Convert waist circumference to cm"""
    if unit == "cm":
        return waist
    elif unit == "inches":
        return waist * 2.54
    return waist


def convert_cholesterol_to_mg_dl(value, unit):
    """Convert cholesterol values to mg/dL"""
    if unit == "mg/dL":
        return value
    elif unit == "mmol/L":
        return value * 38.67
    return value


# Feature calculation functions
def calculate_bmi(weight_kg, height_cm):
    """Calculate BMI from weight (kg) and height (cm)"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return bmi


def calculate_waist_to_height_ratio(waist_cm, height_cm):
    """Calculate waist-to-height ratio"""
    if height_cm == 0:
        return 0
    return waist_cm / height_cm


def calculate_insulin_sensitivity_log(triglycerides_mg_dl, hdl_mg_dl):
    """
    Calculate log of triglycerides to HDL ratio
    Uses US metrics (mg/dL)
    """
    if hdl_mg_dl <= 0 or triglycerides_mg_dl <= 0:
        return 0
    ratio = triglycerides_mg_dl / hdl_mg_dl
    return np.log(ratio)


def is_obese(bmi, gender, waist_cm):
    """
    Determine if obese based on BMI and waist circumference
    gender: 1 for Male, 0 for Female
    """
    if bmi >= 35:
        if gender == 1:  # Male
            return 1 if waist_cm > 102 else 0
        else:  # Female
            return 1 if waist_cm > 89 else 0
    return 0


def is_waist_to_height_high(waist_to_height_ratio):
    """Determine if waist-to-height ratio is high (> 0.6)"""
    return 1 if waist_to_height_ratio > 0.6 else 0
