# 📚 Complete Project Documentation

## Project: Diabetes Risk Prediction Streamlit App

A machine learning application that predicts diabetes risk using a Random Forest classifier trained on health data.

---

## 📂 Project Files Overview

### Core Application Files
| File | Purpose |
|------|---------|
| `streamlit_app.py` | Main Streamlit web application |
| `train_model.py` | Script to train and save the Random Forest model |
| `model_utils.py` | Utility functions for model and feature calculations |

### Jupyter Notebooks (Model Development Pipeline)
| File | Purpose |
|------|---------|
| `Data Cleaning.ipynb` | Raw data loading, quality assessment, missing value handling, data cleaning |
| `FE and EDA.ipynb` | Exploratory Data Analysis, feature engineering, feature scaling, correlation analysis |
| `Baseline Model.ipynb` | Initial model development with baseline models for comparison |
| `Random Forest_hyperparameter_tuning.ipynb` | Random Forest optimization, grid search, hyperparameter tuning, model selection |
| `Random Forest_stream.ipynb` | Final Random Forest model training and evaluation |
| `Random Forest_stream.py` | Python script version of final model training |

### Configuration Files
| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies |
| `.gitignore` | Git ignore rules |
| `.streamlit/config.toml` | Streamlit app configuration |
| `LICENSE` | MIT License |

### Documentation Files
| File | Purpose |
|------|---------|
| `README.md` | Comprehensive project README |
| `QUICKSTART.md` | Windows quick start guide |
| `GITHUB_PAGES.md` | GitHub Pages deployment guide |
| `DOCUMENTATION.md` | This file |

### Web Documentation
| File | Purpose |
|------|---------|
| `docs/index.html` | GitHub Pages website (beautiful HTML documentation) |

### Data Files (in Data/ folder)
| File | Purpose |
|------|---------|
| `df.csv` | Main training dataset |
| `demographic.csv` | Demographic data |
| `diet.csv` | Dietary information |
| And others | Additional data sources |

---

## 🔧 Installation Steps

### Step 1: Prerequisites
- **Python**: Version 3.8 or higher
- **pip**: Comes with Python
- **Git**: Optional (for version control)

Check Python version:
```powershell
python --version
```

### Step 2: Navigate to Project
```powershell
cd "C:\Users\Nadun\Desktop\Diabetes_Project - Streamlit"
```

### Step 3: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 4: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

If you encounter an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 5: Install Dependencies
```powershell
pip install -r requirements.txt
```

This installs:
- `streamlit` - Web app framework
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - Machine learning
- `matplotlib` - Plotting
- `seaborn` - Data visualization
- `scipy` - Scientific computing

### Step 6: Train the Model
```powershell
python train_model.py
```

This will:
1. Load `Data/df.csv`
2. Train a Random Forest classifier
3. Create `models/diabetes_model.pkl`
4. Display performance metrics

Expected output:
```
Loading training data...
Training Random Forest model...
==================================================
MODEL PERFORMANCE METRICS
==================================================
accuracy       : 0.xxxx
precision      : 0.xxxx
recall         : 0.xxxx
f1             : 0.xxxx
roc_auc        : 0.xxxx
==================================================
✓ Model successfully trained and saved!
```

### Step 7: Run the Streamlit App
```powershell
streamlit run streamlit_app.py
```

The app will:
1. Start the Streamlit server
2. Open in your default browser
3. Be available at `http://localhost:8501`

---

## 💻 Using the Application

### Interface Overview

The app has 3 main tabs:

#### Tab 1: 📋 Health Information
- **Personal Information**: Age, Gender, Poverty Level
- **Anthropometric Measurements**: Height, Weight, Waist Circumference
  - Supports: cm, inches, feet for height
  - Supports: kg, lbs for weight
  - Supports: cm, inches for waist
- **Blood Pressure**: Systolic and Diastolic readings
- **Laboratory Results**: HbA1C, HDL, Triglycerides
  - Cholesterol supports: mg/dL and mmol/L
- **Medical & Lifestyle**: Hypertension, Smoking, Poverty Level

#### Tab 2: 📊 Review & Predict
- Summary of all entered data
- Calculated health metrics (BMI, Waist-to-Height Ratio)
- Risk indicators
- "Predict Diabetes Risk" button
- Results showing probability and interpretation

#### Tab 3: ℹ️ Information
- Project overview
- How the model works
- Feature descriptions
- Health metrics reference
- Medical disclaimer

### Feature Calculations

The app automatically calculates:

**BMI (Body Mass Index)**
```
BMI = weight(kg) / (height(m))²
```

**Waist-to-Height Ratio**
```
WHtR = waist_circumference(cm) / height(cm)
```

**Obesity Status**
```
Obese if:
  (BMI >= 35) AND
  (
    (Male and waist > 102cm) OR
    (Female and waist > 89cm)
  )
```

**Waist-to-Height Ratio High**
```
WHtR_High = 1 if WHtR > 0.6 else 0
```

**Insulin Sensitivity Log**
```
log(Triglycerides / HDL)
```

---

## 🤖 Machine Learning Model

### Algorithm
**Random Forest Classifier**

### Hyperparameters
```python
{
    'n_estimators': 100,      # Number of trees
    'max_depth': 14,          # Maximum tree depth
    'max_features': 0.5,      # Fraction of features per split
    'min_samples_leaf': 4,    # Minimum samples required at leaf node
    'min_samples_split': 4,   # Minimum samples required to split
    'random_state': 40,       # For reproducibility
    'class_weight': 'balanced' # Handle class imbalance
}
```

### Input Features (13 total)
1. **age** - Years old
2. **pov_lev** - Poverty level (1-5)
3. **gender** - 0=Female, 1=Male
4. **BMI** - Body Mass Index
5. **sys_bp** - Systolic blood pressure (mmHg)
6. **dia_bp** - Diastolic blood pressure (mmHg)
7. **HbA1C** - Glycated hemoglobin (%)
8. **has_hyp** - Hypertension (0/1)
9. **smoking** - Smoking history (0/1)
10. **waist** - Waist circumference (cm)
11. **obese** - Obesity status (0/1)
12. **wthr_high** - High waist-to-height ratio (0/1)
13. **insulin_sen_log** - Log of TG:HDL ratio

### Output
- **Prediction**: 0 (No Diabetes) or 1 (Diabetes)
- **Probability**: Confidence scores for each class

### Training Data
- **Source**: NHANES (National Health and Nutrition Examination Survey)
- **Size**: Split 70% training, 30% testing
- **Features**: Processed and engineered from raw health data

---

## 📊 Health Reference Guide

### BMI Categories
| Category | Range | Status |
|----------|-------|--------|
| Underweight | < 18.5 | Below normal |
| Normal Weight | 18.5-24.9 | Healthy |
| Overweight | 25-29.9 | Above normal |
| Obese I | 30-34.9 | Increased risk |
| Obese II | 35-39.9 | High risk |
| Obese III | ≥ 40 | Very high risk |

### Blood Pressure
| Category | Systolic | Diastolic |
|----------|----------|-----------|
| Normal | < 120 | < 80 |
| Elevated | 120-129 | < 80 |
| High BP Stage 1 | 130-139 | 80-89 |
| High BP Stage 2 | ≥ 140 | ≥ 90 |

### HbA1C
| Category | Range | Indication |
|----------|-------|-----------|
| Normal | < 5.7% | Good glucose control |
| Prediabetes | 5.7-6.4% | Increased risk |
| Diabetes | ≥ 6.5% | Likely diagnosis |

### Cholesterol & Triglycerides
| Marker | Optimal | Borderline | High |
|--------|---------|-----------|------|
| Triglycerides | < 150 mg/dL | 150-199 | ≥ 200 |
| HDL (Male) | > 40 mg/dL | — | < 40 |
| HDL (Female) | > 50 mg/dL | — | < 50 |

---

## 🔄 Unit Conversions

### Height
- 1 cm = 0.3937 inches
- 1 foot = 12 inches = 30.48 cm
- Example: 5'10" = 177.8 cm

### Weight
- 1 kg = 2.20462 lbs
- Example: 70 kg = 154.32 lbs

### Waist Circumference
- 1 cm = 0.3937 inches
- Example: 85 cm = 33.46 inches

### Cholesterol (mg/dL ↔ mmol/L)
- 1 mmol/L = 38.67 mg/dL
- 1 mg/dL = 0.02586 mmol/L
- Example: 5 mmol/L ≈ 193 mg/dL

---

## 🛠 Troubleshooting

### Problem: Virtual Environment Won't Activate
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

### Problem: "No module named 'streamlit'"
**Solution:**
```powershell
pip install -r requirements.txt
```

### Problem: "ModuleNotFoundError" after installing
**Cause:** Virtual environment not activated
**Solution:**
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Problem: Model file not found
**Cause:** train_model.py was not run
**Solution:**
```powershell
python train_model.py
```

### Problem: Port 8501 is already in use
**Solution:**
```powershell
streamlit run streamlit_app.py --server.port 8502
```

### Problem: "Data file not found"
**Cause:** Running from wrong directory
**Solution:**
- Make sure you're in the project root: `C:\Users\Nadun\Desktop\Diabetes_Project - Streamlit`
- Verify `Data/df.csv` exists

---

## 📤 Deployment Options

### Option 1: Streamlit Cloud (Easiest)
1. Push code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Click "New app" and select your repository
4. App deployed automatically!

### Option 2: GitHub Pages (Static Documentation)
1. Enable Pages in repository settings
2. Set source to `/docs` folder
3. Your documentation is live!
See `GITHUB_PAGES.md` for detailed instructions.

### Option 3: Heroku
See `GITHUB_PAGES.md` for setup instructions

### Option 4: Local Development
Keep running locally using `streamlit run streamlit_app.py`

---

## 📝 Project Management

### Git Workflow
```powershell
# Check status
git status

# Add changes
git add .

# Commit
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### Virtual Environment Management
```powershell
# Activate
.\venv\Scripts\Activate.ps1

# Deactivate when done
deactivate

# Update requirements
pip freeze > requirements.txt
```

---

## 🔐 Security & Privacy

- **No Data Storage**: App doesn't save user inputs
- **Local Processing**: All calculations happen on your computer
- **Open Source**: Code is transparent and auditable
- **MIT License**: Free to use and modify

---

## ⚠️ Important Disclaimers

1. **Not a Medical Device**: This tool is for educational purposes only
2. **Not a Diagnosis**: Cannot replace professional medical evaluation
3. **Use with Caution**: Always consult a healthcare provider
4. **Data Quality**: Results depend on accurate input data

---

## 📞 Support & Contributions

- **Issues**: Report bugs on GitHub
- **Contributions**: Submit pull requests for improvements
- **Questions**: Check README.md and docs/index.html

---

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [scikit-learn Guide](https://scikit-learn.org/)
- [NHANES Dataset](https://www.cdc.gov/nchs/nhanes/)
- [CDC Diabetes Info](https://www.cdc.gov/diabetes/)
- [Python Documentation](https://docs.python.org/3/)

---

## 📋 Checklist

Before using the app, make sure:
- [ ] Python 3.8+ is installed
- [ ] Virtual environment is created
- [ ] Dependencies are installed (`pip install -r requirements.txt`)
- [ ] Model is trained (`python train_model.py`)
- [ ] `models/diabetes_model.pkl` exists
- [ ] `Data/df.csv` exists
- [ ] You've read the medical disclaimer

---

**Last Updated**: January 2026

For the latest information, visit the [GitHub repository](#) or check `README.md`.
