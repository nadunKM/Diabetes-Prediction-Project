"""
Diabetes Risk Prediction Streamlit App
Uses a trained Random Forest model to predict diabetes risk based on user inputs
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from pathlib import Path
import warnings
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

warnings.filterwarnings('ignore')

# Get the project root directory
SCRIPT_DIR = Path(__file__).parent  # Application folder
PROJECT_ROOT = SCRIPT_DIR.parent    # Root folder

# Page configuration
st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .header-text {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .subheader-text {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 2rem;
        border-radius: 10px;
        margin-top: 2rem;
        text-align: center;
    }
    .result-high-risk {
        background-color: #ffcccc;
        border: 3px solid #cc0000;
    }
    .result-low-risk {
        background-color: #ccffcc;
        border: 3px solid #00cc00;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        color: #333333;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# Load the trained model
@st.cache_resource
def load_model():
    """Load the pre-trained Random Forest model"""
    model_path = PROJECT_ROOT / "models" / "diabetes_model.pkl"
    
    if model_path.exists():
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        return model
    else:
        st.error(f"Model file not found. Please ensure it exists at: {model_path}")
        return None
        return None

# Feature calculation functions
def calculate_bmi(weight_kg, height_cm):
    """Calculate BMI from weight (kg) and height (cm)"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return bmi

def calculate_waist_to_height_ratio(waist_cm, height_cm):
    """Calculate waist-to-height ratio"""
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

# Main app
def main():
    st.markdown('<div class="header-text">🏥 Diabetes Risk Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="subheader-text">Enter your health information to assess your diabetes risk</div>', unsafe_allow_html=True)
    
    # Load the model
    model = load_model()
    if model is None:
        st.stop()
    
    # Create tabs for better organization
    tab1, tab2, tab3 = st.tabs(["📋 Health Information", "📊 Review & Predict", "ℹ️ Information"])
    
    with tab1:
        st.subheader("Personal Information")
        
        col1, col2 = st.columns(2)
        with col1:
            age = st.number_input(
                "Age (years)",
                min_value=18,
                max_value=120,
                value=45,
                step=1
            )
        
        with col2:
            gender = st.radio(
                "Gender",
                options=["Female", "Male"],
                index=1
            )
            gender_encoded = 1 if gender == "Male" else 0
        
        st.divider()
        st.subheader("Anthropometric Measurements")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            height_unit = st.selectbox("Height Unit", ["cm", "inches", "feet"], key="height_unit")
            height_raw = st.number_input(
                f"Height ({height_unit})",
                min_value=50.0,
                max_value=250.0,
                value=170.0 if height_unit == "cm" else (170/2.54 if height_unit == "inches" else 170/30.48),
                step=0.1
            )
            height_cm = convert_height_to_cm(height_raw, height_unit)
        
        with col2:
            weight_unit = st.selectbox("Weight Unit", ["kg", "lbs"], key="weight_unit")
            weight_raw = st.number_input(
                f"Weight ({weight_unit})",
                min_value=30.0,
                max_value=300.0,
                value=70.0 if weight_unit == "kg" else (70*2.20462),
                step=0.1
            )
            weight_kg = convert_weight_to_kg(weight_raw, weight_unit)
        
        with col3:
            waist_unit = st.selectbox("Waist Circumference Unit", ["cm", "inches"], key="waist_unit")
            waist_raw = st.number_input(
                f"Waist Circumference ({waist_unit})",
                min_value=50.0,
                max_value=180.0,
                value=85.0 if waist_unit == "cm" else (85/2.54),
                step=0.1
            )
            waist_cm = convert_waist_to_cm(waist_raw, waist_unit)
        
        # Calculate BMI
        bmi = calculate_bmi(weight_kg, height_cm)
        
        st.divider()
        st.subheader("Blood Pressure")
        
        col1, col2 = st.columns(2)
        with col1:
            sys_bp = st.number_input(
                "Systolic Blood Pressure (mmHg)",
                min_value=60,
                max_value=250,
                value=120,
                step=1
            )
        
        with col2:
            dia_bp = st.number_input(
                "Diastolic Blood Pressure (mmHg)",
                min_value=30,
                max_value=150,
                value=80,
                step=1
            )
        
        st.divider()
        st.subheader("Laboratory Results")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            hba1c = st.number_input(
                "HbA1C (%)",
                min_value=4.0,
                max_value=15.0,
                value=5.5,
                step=0.1,
                help="Glycated hemoglobin - reflects average blood sugar over 3 months"
            )
        
        with col2:
            hdl_unit = st.selectbox("HDL Cholesterol Unit", ["mg/dL", "mmol/L"], key="hdl_unit")
            hdl_raw = st.number_input(
                f"HDL Cholesterol ({hdl_unit})",
                min_value=10.0,
                max_value=100.0 if hdl_unit == "mg/dL" else 3.0,
                value=50.0 if hdl_unit == "mg/dL" else 1.3,
                step=0.1,
                help="'Good' cholesterol - typically > 40 mg/dL for men, > 50 mg/dL for women"
            )
            hdl_mg_dl = convert_cholesterol_to_mg_dl(hdl_raw, hdl_unit)
        
        with col3:
            trig_unit = st.selectbox("Triglycerides Unit", ["mg/dL", "mmol/L"], key="trig_unit")
            triglycerides_raw = st.number_input(
                f"Triglycerides ({trig_unit})",
                min_value=20.0,
                max_value=600.0 if trig_unit == "mg/dL" else 10.0,
                value=150.0 if trig_unit == "mg/dL" else 1.7,
                step=0.1,
                help="Normal: < 150 mg/dL"
            )
            triglycerides_mg_dl = convert_cholesterol_to_mg_dl(triglycerides_raw, trig_unit)
        
        st.divider()
        st.subheader("Medical & Lifestyle Information")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            has_hypertension = st.selectbox(
                "Do you have hypertension (high blood pressure)?",
                [0, 1],
                format_func=lambda x: "No" if x == 0 else "Yes",
                key="hypertension"
            )
        
        with col2:
            smoking = st.selectbox(
                "Have you smoked 100 or more cigarettes in your lifetime?",
                [0, 1],
                format_func=lambda x: "No" if x == 0 else "Yes",
                key="smoking"
            )
        
        with col3:
            pov_level = st.slider(
                "Poverty Level",
                min_value=1.0,
                max_value=5.0,
                value=2.5,
                step=0.1,
                help="1-5 scale: 1=Low Income (<1.3), 2.5=Middle Income (1.3-3.5), 5=High Income (≥3.5)"
            )
    
    with tab2:
        st.subheader("Your Health Summary")
        
        # Calculate derived features
        waist_to_height_ratio = calculate_waist_to_height_ratio(waist_cm, height_cm)
        obese = is_obese(bmi, gender_encoded, waist_cm)
        wthr_high = is_waist_to_height_high(waist_to_height_ratio)
        insulin_sen_log = calculate_insulin_sensitivity_log(triglycerides_mg_dl, hdl_mg_dl)
        
        # Display summary metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("BMI", f"{bmi:.1f}")
        with col2:
            st.metric("Waist-to-Height Ratio", f"{waist_to_height_ratio:.3f}")
        with col3:
            st.metric("Systolic/Diastolic BP", f"{sys_bp}/{dia_bp}")
        with col4:
            st.metric("HbA1C", f"{hba1c:.1f}%")
        
        # Risk indicators
        st.divider()
        st.subheader("Risk Indicators")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            obese_status = "Obese" if obese == 1 else "Not Obese"
            color = "#CC0000" if obese == 1 else "#006600"
            st.markdown(f"<div class='metric-card'>Obesity Status: <strong style='color: {color}'>{obese_status}</strong></div>", unsafe_allow_html=True)
        
        with col2:
            hyp_status = "Yes" if has_hypertension == 1 else "No"
            color = "#CC0000" if has_hypertension == 1 else "#006600"
            st.markdown(f"<div class='metric-card'>Hypertension: <strong style='color: {color}'>{hyp_status}</strong></div>", unsafe_allow_html=True)
        
        with col3:
            smoke_status = "Yes" if smoking == 1 else "No"
            color = "#CC0000" if smoking == 1 else "#006600"
            st.markdown(f"<div class='metric-card'>Smoking History: <strong style='color: {color}'>{smoke_status}</strong></div>", unsafe_allow_html=True)
        
        if wthr_high == 1:
            st.warning("⚠️ Your waist-to-height ratio is elevated (>0.6), which is a risk factor for metabolic disorders.")
        
        st.divider()
        
        # Prepare features for prediction
        features_dict = {
            'age': age,
            'pov_lev': pov_level,
            'gender': gender_encoded,
            'BMI': bmi,
            'sys_bp': sys_bp,
            'dia_bp': dia_bp,
            'HbA1C': hba1c,
            'has_hyp': has_hypertension,
            'smoking': smoking,
            'waist': waist_cm,
            'obese': obese,
            'wthr_high': wthr_high,
            'insulin_sen_log': insulin_sen_log
        }
        
        # Prediction button
        if st.button("🔍 Predict Diabetes Risk", use_container_width=True, type="primary"):
            try:
                # Create feature array in the correct order
                feature_names = ['age', 'pov_lev', 'gender', 'BMI', 'sys_bp', 'dia_bp', 
                               'HbA1C', 'has_hyp', 'smoking', 'waist', 'obese', 'wthr_high', 'insulin_sen_log']
                features_array = np.array([[features_dict[f] for f in feature_names]])
                
                # Make prediction
                prediction = model.predict(features_array)[0]
                probability = model.predict_proba(features_array)[0]
                
                # Display results
                st.divider()
                st.subheader("Prediction Result")
                
                if prediction == 1:
                    risk_level = "HIGH RISK"
                    risk_color = "#CC0000"
                    bg_color = "#FFE6E6"
                    text_color = "#000000"
                    recommendation = "elevated risk of diabetes. Please consult with a healthcare professional."
                else:
                    risk_level = "LOW RISK"
                    risk_color = "#006600"
                    bg_color = "#E6F5E6"
                    text_color = "#000000"
                    recommendation = "relatively low risk of diabetes based on the provided information."
                
                st.markdown(
                    f"""
                    <div style="background-color: {bg_color}; border: 3px solid {risk_color}; padding: 2rem; border-radius: 10px; text-align: center;">
                        <h1 style="color: {risk_color}; margin: 0;">{risk_level}</h1>
                        <p style="font-size: 1.1rem; margin-top: 1rem; color: {text_color};">You have an {recommendation}</p>
                        <p style="font-size: 0.95rem; color: {text_color}; margin-top: 1rem;">
                            Diabetes Probability: <strong>{probability[1]*100:.1f}%</strong><br>
                            Non-Diabetes Probability: <strong>{probability[0]*100:.1f}%</strong>
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Display feature values
                st.subheader("Input Features")
                features_df = pd.DataFrame(list(features_dict.items()), columns=['Feature', 'Value'])
                st.dataframe(features_df, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error during prediction: {str(e)}")
                st.info("Please ensure all inputs are valid and the model file is properly loaded.")
    
    with tab3:
        st.subheader("About This App")
        st.write("""
        ### Purpose
        This application uses a trained Random Forest machine learning model to predict the risk of diabetes 
        based on various health and lifestyle factors.
        
        ### How It Works
        1. Enter your personal health information in the "Health Information" tab
        2. The app automatically calculates derived features (BMI, waist-to-height ratio, etc.)
        3. Click "Predict Diabetes Risk" to get your risk assessment
        4. Results show your probability of having diabetes
        
        ### Important Notes
        - **Not a Diagnosis**: This tool is for assessment purposes only and does not replace professional medical advice
        - **Unit Flexibility**: You can input measurements in your preferred units (metric or imperial)
        - **Accuracy**: The model's predictions are based on the training data and may have limitations
        - **Consult a Doctor**: Always consult with a healthcare professional for medical decisions
        
        ### Features Used
        - **Age**: Age in years
        - **Poverty Level**: Income level (1-5 scale)
        - **Gender**: Biological sex
        - **BMI**: Body Mass Index calculated from height and weight
        - **Blood Pressure**: Systolic and diastolic readings
        - **HbA1C**: Glycated hemoglobin (average blood sugar)
        - **Hypertension**: History of high blood pressure
        - **Smoking**: History of smoking 100+ cigarettes
        - **Waist Circumference**: Used to calculate waist-to-height ratio
        - **Obesity Status**: Based on BMI and waist circumference thresholds
        - **Insulin Sensitivity**: Log of triglycerides-to-HDL ratio
        - **Poverty Level**: Socioeconomic status indicator
        
        ### Reference Values
        - **BMI Categories**: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (≥30)
        - **Blood Pressure**: Normal (<120/80), Elevated (120-129/<80), High (≥130/80)
        - **HbA1C**: Normal (<5.7%), Prediabetes (5.7-6.4%), Diabetes (≥6.5%)
        - **Triglycerides**: Normal (<150 mg/dL), Borderline high (150-199), High (200-499), Very high (≥500)
        - **HDL Cholesterol**: Higher is better; >40 mg/dL for men, >50 mg/dL for women is desirable
        """)
        
        st.divider()
        st.subheader("Data Source & Citation")
        st.write("""
        ### Dataset Information
        - **Dataset**: NHANES (National Health and Nutrition Examination Survey) 2013-2014
        - **Source**: Centers for Disease Control and Prevention (CDC), National Center for Health Statistics
        - **Location**: Available on Kaggle at https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/
        
        ### How to Cite This Dataset
        If you use this application or its underlying data in your research, please cite:
        
        > National Center for Health Statistics. (2016). National Health and Nutrition Examination Survey Data (2013-2014). 
        > Centers for Disease Control and Prevention, National Center for Health Statistics. 
        > Retrieved from https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/
        
        ### BibTeX Citation
        ```
        @dataset{nhanes_2013_2014,
          author = {{Centers for Disease Control and Prevention, National Center for Health Statistics}},
          title = {National Health and Nutrition Examination Survey Data (2013-2014)},
          year = {2016},
          url = {https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/}
        }
        ```
        """)
        
        st.divider()
        st.subheader("Model Information")
        st.write("""
        - **Algorithm**: Random Forest Classifier
        - **Training Data**: NHANES (2013-2014) preprocessed and engineered features
        - **Model Performance**: Evaluated using cross-validation and test metrics
        """)
        
        st.divider()
        st.subheader("Contact & Support")
        st.write("For questions or issues with this app, please contact the development team.")

if __name__ == "__main__":
    main()
