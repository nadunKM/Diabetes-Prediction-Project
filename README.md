# Diabetes Risk Prediction App

A machine learning-powered Streamlit application for assessing diabetes risk based on health and lifestyle factors.

## 🎯 Overview

This application uses a trained Random Forest classifier to predict the likelihood of diabetes in individuals. It provides an intuitive interface for entering health information and receives immediate risk assessment with comprehensive explanations.

**Disclaimer**: This tool is for informational purposes only and should not replace professional medical diagnosis or treatment.

## ✨ Features

- **Interactive Health Assessment**: User-friendly interface for entering personal health data
- **Flexible Unit Support**: Input measurements in metric or imperial units
- **Automatic Calculations**: Computes BMI, waist-to-height ratio, and other derived features
- **Risk Prediction**: Provides diabetes risk probability with detailed interpretation
- **Feature Summary**: Shows all calculated health indicators
- **Reference Information**: Educational content about health metrics and risk factors

## 📋 Required Health Information

The app collects the following information:

### Personal Information
- **Age**: Years old
- **Gender**: Male or Female

### Anthropometric Measurements
- **Height**: cm, inches, or feet
- **Weight**: kg or lbs
- **Waist Circumference**: cm or inches

### Blood Pressure
- **Systolic**: mmHg
- **Diastolic**: mmHg

### Laboratory Results
- **HbA1C**: % (glycated hemoglobin)
- **HDL Cholesterol**: mg/dL or mmol/L
- **Triglycerides**: mg/dL or mmol/L

### Medical & Lifestyle
- **Hypertension**: Do you have high blood pressure?
- **Smoking**: Have you smoked 100+ cigarettes?
- **Poverty Level**: 1-5 scale indicator

## 📔 Jupyter Notebooks (Model Development)

The project includes comprehensive Jupyter notebooks documenting the machine learning workflow:

### 1. **Data Cleaning** (`Data Cleaning.ipynb`)
- Raw data loading from NHANES dataset
- Data quality assessment and validation
- Handling missing values
- Outlier detection and treatment
- Data type conversions
- Output: Clean dataset ready for analysis

### 2. **Feature Engineering & EDA** (`FE and EDA.ipynb`)
- Exploratory Data Analysis (EDA) visualizations
- Feature engineering from raw measurements
- Feature scaling and normalization
- Distribution analysis
- Correlation analysis
- Feature importance insights
- Output: Engineered features and insights for modeling

### 3. **Baseline Model** (`Baseline Model.ipynb`)
- Initial model development (Logistic Regression, Decision Tree, etc.)
- Cross-validation setup
- Performance metric calculations
- Baseline accuracy establishment
- Feature selection analysis
- Output: Baseline metrics to compare against

### 4. **Random Forest Hyperparameter Tuning** (`Random Forest_hyperparameter_tuning.ipynb`)
- Random Forest model implementation
- Grid search and random search for hyperparameter optimization
- Cross-validation evaluation
- Performance metrics (accuracy, precision, recall, F1, ROC-AUC)
- Feature importance analysis
- Model selection and finalization
- Output: Optimized hyperparameters for production model

### 5. **Random Forest Model** (`Random Forest_stream.ipynb` and `Random Forest_stream.py`)
- Final trained Random Forest model
- Predictions on test set
- Confusion matrix and performance evaluation
- Production-ready model saved as pickle file

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Jupyter Notebook (for exploring notebooks)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/diabetes-prediction-app.git
   cd diabetes-prediction-app
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model** (if not already trained)
   ```bash
   python train_model.py
   ```
   This will create the `models/diabetes_model.pkl` file.

5. **Run the Streamlit app**
   ```bash
   streamlit run streamlit_app.py
   ```

The app will open in your browser at `http://localhost:8501`

### Exploring the Notebooks

To view and run the Jupyter notebooks:
```bash
jupyter notebook
```

Then navigate to the `Notebooks/` folder and open:
1. `Data Cleaning.ipynb` - Understand data preprocessing
2. `FE and EDA.ipynb` - See feature engineering and analysis
3. `Baseline Model.ipynb` - Review baseline model performance
4. `Random Forest_hyperparameter_tuning.ipynb` - Study model optimization
5. `Random Forest_stream.ipynb` - Final model training

## 📊 Model Details

### Algorithm
- **Type**: Random Forest Classifier
- **Hyperparameters**:
  - n_estimators: 100
  - max_depth: 14
  - max_features: 0.5
  - min_samples_leaf: 4
  - min_samples_split: 4
  - class_weight: balanced

### Training Data
- **Source**: NHANES (National Health and Nutrition Examination Survey) 2013-2014
- **Data Origin**: CDC/NCHS - Centers for Disease Control and Prevention, National Center for Health Statistics
- **Dataset**: Available on Kaggle at https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/
- **Preprocessing**: Cleaned and engineered features

**Citation**: National Center for Health Statistics. (2016). National Health and Nutrition Examination Survey Data (2013-2014). Centers for Disease Control and Prevention. Retrieved from https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/

### Features Used (13 total)
1. Age (years)
2. Poverty Level (1-5 scale)
3. Gender (encoded: 0=Female, 1=Male)
4. BMI (Body Mass Index)
5. Systolic Blood Pressure (mmHg)
6. Diastolic Blood Pressure (mmHg)
7. HbA1C (%)
8. Hypertension Status (0/1)
9. Smoking History (0/1)
10. Waist Circumference (cm)
11. Obesity Status (0/1)
12. Waist-to-Height Ratio High (0/1)
13. Insulin Sensitivity Log (TG:HDL ratio)

## 📈 Understanding Your Results

### Risk Categories

| Category | Probability | Recommendation |
|----------|------------|-----------------|
| Low Risk | < 50% | Continue healthy lifestyle |
| High Risk | ≥ 50% | Consult healthcare provider |

### Health Metrics Reference

| Metric | Normal | Borderline | High |
|--------|--------|-----------|------|
| BMI | < 25 | 25-29.9 | ≥ 30 |
| Blood Pressure | < 120/80 | 120-129/< 80 | ≥ 130/80 |
| HbA1C | < 5.7% | 5.7-6.4% | ≥ 6.5% |
| Triglycerides | < 150 mg/dL | 150-199 | ≥ 200 |
| HDL Cholesterol | > 50 (♀) / > 40 (♂) | — | Low |
| Waist-to-Height Ratio | < 0.6 | — | ≥ 0.6 |

## 🔄 Unit Conversions

The app automatically converts between metric and imperial units:

### Height
- 1 cm = 0.3937 inches
- 1 foot = 30.48 cm

### Weight
- 1 kg = 2.20462 lbs
- 1 lb = 0.453592 kg

### Cholesterol (mg/dL ↔ mmol/L)
- 1 mmol/L = 38.67 mg/dL
- 1 mg/dL = 0.02586 mmol/L

## 📁 Project Structure

```
diabetes-prediction-app/
├── streamlit_app.py          # Main Streamlit application
├── train_model.py            # Model training script
├── model_utils.py            # Utility functions
├── requirements.txt          # Project dependencies
├── .gitignore               # Git ignore rules
├── README.md                # This file
├── docs/
│   └── index.html           # GitHub Pages documentation
├── models/
│   └── diabetes_model.pkl   # Trained model (generated)
└── Data/
    ├── df.csv               # Training data
    └── [other data files]
```

## 🛠 Development

### Running Tests
```bash
python -m pytest
```

### Code Style
This project follows PEP 8 guidelines.

### Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Citation

### Dataset Citation
If you use this tool in your research or work, please cite the NHANES dataset:

```
National Center for Health Statistics. (2016). National Health and Nutrition Examination Survey Data (2013-2014). 
Centers for Disease Control and Prevention, National Center for Health Statistics. 
Retrieved from https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/
```

### BibTeX Format
```bibtex
@dataset{nhanes_2013_2014,
  author = {{Centers for Disease Control and Prevention, National Center for Health Statistics}},
  title = {National Health and Nutrition Examination Survey Data (2013-2014)},
  year = {2016},
  url = {https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/}
}
```

### Project Citation
Diabetes Risk Prediction App - A Machine Learning Tool
Built with Python, Streamlit, and scikit-learn

## ⚠️ Medical Disclaimer

This application is provided for **educational and informational purposes only**. It is not intended to:
- Diagnose, treat, or cure any disease
- Replace professional medical advice
- Be used as a primary diagnostic tool

Always consult with a qualified healthcare professional for medical decisions. Results from this tool should not be used as the sole basis for medical treatment or lifestyle changes.

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: [Your Email]

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **NHANES (2013-2014)**: National Center for Health Statistics, Centers for Disease Control and Prevention for the comprehensive health survey data
- **Data Source**: Kaggle for hosting the NHANES dataset
- **Streamlit**: For the amazing interactive web app framework
- **scikit-learn**: For robust machine learning tools and algorithms
- Contributors and users

## 🔗 Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [scikit-learn Random Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
- [NHANES Dataset](https://www.cdc.gov/nchs/nhanes/index.htm)
- [Diabetes Information](https://www.cdc.gov/diabetes/)

---

**Last Updated**: January 2026

For the latest updates, visit the [GitHub repository](https://github.com/yourusername/diabetes-prediction-app).
