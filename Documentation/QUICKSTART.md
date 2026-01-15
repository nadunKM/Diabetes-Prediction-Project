# 🚀 Quick Start Guide

## Installation & Setup (Windows)

### 1. Prerequisites
- Python 3.8 or higher
- pip (comes with Python)

Check your Python version:
```powershell
python --version
```

### 2. Clone/Download the Project
```powershell
cd C:\Users\Nadun\Desktop
cd "Diabetes_Project - Streamlit"
```

### 3. Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```powershell
pip install -r Configuration/requirements.txt
```

### 5. Train the Model
This step generates the `models/diabetes_model.pkl` file:
```powershell
python Application/train_model.py
```

You should see output like:
```
Loading training data...
Features: ['age', 'pov_lev', 'gender', ...]
Splitting data...
Training Random Forest model...
==================================================
MODEL PERFORMANCE METRICS
==================================================
accuracy       : 0.7851
precision      : 0.6234
recall         : 0.5891
f1             : 0.6058
roc_auc        : 0.8234
==================================================
✓ Model successfully trained and saved!
You can now run: streamlit run Application/streamlit_app.py
```

### 6. Run the Streamlit App
```powershell
streamlit run Application/streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

## Troubleshooting

### Issue: "No module named 'streamlit'"
**Solution:** Make sure your virtual environment is activated and dependencies are installed:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r Configuration/requirements.txt
```

### Issue: "Model file not found"
**Solution:** Train the model first:
```powershell
python Application/train_model.py
```

### Issue: "Port 8501 is already in use"
**Solution:** Run Streamlit on a different port:
```powershell
streamlit run Application/streamlit_app.py --server.port 8502
```

### Issue: Data file not found
**Solution:** Make sure you're running from the project directory and the `Data/` folder exists with the CSV files.

## Project Structure

```
Diabetes_Project - Streamlit/
├── streamlit_app.py              # Main app (RUN THIS)
├── train_model.py                # Model training script
├── model_utils.py                # Utility functions
├── Random Forest_stream.py        # Original training notebook (Python)
├── Random Forest_stream.ipynb     # Original training notebook (Jupyter)
├── requirements.txt              # Dependencies
├── .gitignore                    # Git ignore rules
├── README.md                     # Full documentation
├── QUICKSTART.md                 # This file
│
├── .streamlit/
│   └── config.toml              # Streamlit configuration
│
├── docs/
│   └── index.html               # GitHub Pages documentation
│
├── models/
│   └── diabetes_model.pkl       # Trained model (generated after train_model.py)
│
└── Data/
    ├── df.csv                   # Training data
    ├── demographic.csv
    ├── diet.csv
    └── [other data files]
```

## Using the App

### Tab 1: Health Information
- Enter your personal details (age, gender, poverty level)
- Provide measurements in your preferred units
- Input blood pressure and lab results
- Specify medical history

### Tab 2: Review & Predict
- See all calculated health metrics
- Review risk indicators
- Click "Predict Diabetes Risk" for assessment

### Tab 3: Information
- Learn about the model
- View reference health metrics
- Read important disclaimers

## Unit Conversion Reference

### Height Conversion
- 1 cm = 0.3937 inches
- 1 foot = 12 inches = 30.48 cm
- Example: 5'10" = 178 cm

### Weight Conversion
- 1 kg = 2.20462 lbs
- Example: 70 kg = 154 lbs

### Cholesterol Conversion
- 1 mmol/L = 38.67 mg/dL
- Example: 5 mmol/L = 193 mg/dL

## Health Reference Values

### BMI Categories
- Underweight: < 18.5
- Normal: 18.5 - 24.9
- Overweight: 25 - 29.9
- Obese: ≥ 30

### Blood Pressure
- Normal: < 120/80 mmHg
- Elevated: 120-129/< 80
- High: ≥ 130/80

### HbA1C
- Normal: < 5.7%
- Prediabetes: 5.7 - 6.4%
- Diabetes: ≥ 6.5%

## Important Notes

⚠️ **Medical Disclaimer**: This application is for informational purposes only and should not replace professional medical diagnosis or treatment.

## Deactivate Virtual Environment

When you're done working:
```powershell
deactivate
```

## Need Help?

- Check the README.md for detailed documentation
- Review the GitHub Pages site in `docs/index.html`
- Check model performance by running `python train_model.py`

---

**Last Updated:** January 2026
