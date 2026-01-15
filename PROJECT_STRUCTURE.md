# Project Structure Guide

Welcome to the Diabetes Risk Prediction Streamlit Application! This document explains the organization of files and folders in this project.

## 📁 Folder Organization

```
Diabetes_Project - Streamlit/
├── Application/                 # Production application code
├── Notebooks/                   # Jupyter notebooks for ML development
├── Configuration/               # Configuration and setup files
├── Documentation/               # Documentation and guides
├── Data/                        # Training and test datasets
├── models/                      # Trained model files (generated after running train_model.py)
├── docs/                        # GitHub Pages website
└── [other files]
```

## 📂 Folder Contents

### 🚀 Application/
The production code for the Streamlit web application.

**Files:**
- `streamlit_app.py` - Main Streamlit web application (480 lines)
  - 3-tab interface for user inputs, prediction, and information
  - Unit conversion support (metric/imperial)
  - Real-time risk prediction with probability display
  - **To run:** `streamlit run Application/streamlit_app.py`

- `train_model.py` - Script to train and save the Random Forest model
  - Loads training data from Data/df.csv
  - Trains model with optimized hyperparameters
  - Saves model to models/diabetes_model.pkl
  - Evaluates model performance
  - **To run:** `python Application/train_model.py`

- `model_utils.py` - Utility functions (250 lines)
  - Model training and loading
  - Feature calculations (BMI, waist-to-height ratio, etc.)
  - Unit conversion functions
  - Prediction and evaluation helpers

### 📓 Notebooks/
Jupyter notebooks documenting the complete ML development pipeline.

**Files:**
1. `Data Cleaning.ipynb` - Raw data preparation
   - Loading NHANES data
   - Handling missing values
   - Outlier detection and removal
   - Data validation and cleaning

2. `FE and EDA.ipynb` - Feature Engineering & Exploratory Data Analysis
   - Feature engineering (BMI, obesity status, ratios)
   - Correlation analysis
   - Distribution visualizations
   - Risk factor exploration

3. `Baseline Model.ipynb` - Baseline models comparison
   - Multiple baseline models (Logistic Regression, Decision Tree, initial RF)
   - Cross-validation setup
   - Performance comparison
   - Model selection rationale

4. `Random Forest_hyperparameter_tuning.ipynb` - Hyperparameter optimization
   - Grid search and random search
   - Stratified 5-fold cross-validation
   - Optimal hyperparameter selection
   - Performance metrics tracking

5. `Random Forest_stream.ipynb` - Final model and serialization
   - Final model training on full dataset
   - Test set evaluation
   - Confusion matrix and metrics
   - Feature importance ranking
   - Model serialization to pickle

6. `Random Forest_stream.py` - Python version of final model training script

### ⚙️ Configuration/
Configuration files and setup scripts.

**Files:**
- `requirements.txt` - Python package dependencies
  - streamlit, pandas, numpy
  - scikit-learn, matplotlib, seaborn
  - scipy, joblib

- `setup.py` - Package metadata and distribution configuration

- `.gitignore` - Git ignore rules
  - Python cache files (__pycache__, *.pyc)
  - Virtual environment (venv/)
  - IDE files (.vscode, .idea)
  - Jupyter checkpoints

- `.streamlit/` - Streamlit configuration folder
  - `config.toml` - Theme colors and server settings
  - Custom styling configuration

### 📖 Documentation/
Comprehensive guides and documentation.

**Getting Started:**
- `00_START_HERE.md` - **Start here!** Quick project overview and setup
- `QUICKSTART.md` - Windows PowerShell quick start guide

**Complete Documentation:**
- `README.md` - Main project documentation with feature descriptions
- `DOCUMENTATION.md` - Comprehensive reference guide
- `JUPYTER_NOTEBOOKS_GUIDE.md` - ML pipeline workflow and notebook descriptions

**Development & Deployment:**
- `DEVELOPMENT.md` - Architecture, development guidelines, code organization
- `GITHUB_PAGES.md` - Deployment instructions for multiple platforms
- `INDEX.md` - Complete file index and navigation

**Reference:**
- `LICENSE` - MIT License

### 📊 Data/
Training dataset and related files.

**Files:**
- `df.csv` - Clean training dataset for model training
- `df_clean.csv` - Cleaned intermediate dataset
- `demographic.csv`, `diet.csv`, `examination.csv` - Raw NHANES data components
- `labs.csv`, `medications.csv`, `questionnaire.csv` - Additional raw data

### 🤖 models/
Trained machine learning models (generated after running train_model.py).

**Generated Files:**
- `diabetes_model.pkl` - Trained Random Forest classifier (created after training)

### 🌐 docs/
GitHub Pages website files.

**Files:**
- `index.html` - Beautiful responsive GitHub Pages website with reference tables

## 🚀 Quick Start

### 1. First Time Setup
```powershell
# Navigate to project directory
cd "c:\Users\Nadun\Desktop\Diabetes_Project - Streamlit"

# Install dependencies
pip install -r Configuration/requirements.txt

# Train the model
python Application/train_model.py

# Run the Streamlit app
streamlit run Application/streamlit_app.py
```

### 2. After Initial Setup
```powershell
# Just run the app (model is already trained)
streamlit run Application/streamlit_app.py
```

### 3. Retraining the Model
```powershell
# If you update training data or want to retrain
python Application/train_model.py
```

## 📝 File Reference

| File | Purpose | Location | Type |
|------|---------|----------|------|
| streamlit_app.py | Main web app | Application/ | Python |
| train_model.py | Model training | Application/ | Python |
| model_utils.py | Helper functions | Application/ | Python |
| requirements.txt | Dependencies | Configuration/ | Text |
| config.toml | Streamlit settings | Configuration/.streamlit/ | Config |
| *.ipynb | ML pipeline notebooks | Notebooks/ | Jupyter |
| *.md | Documentation | Documentation/ | Markdown |

## 🔄 File Dependencies

```
streamlit_app.py
  ├── Imports: model_utils.py (for functions)
  ├── Requires: models/diabetes_model.pkl (trained model)
  └── Data: Data/ (for feature information)

train_model.py
  ├── Imports: model_utils.py
  ├── Reads: Data/df.csv
  └── Writes: models/diabetes_model.pkl

model_utils.py
  ├── Standalone utility module
  └── Used by: streamlit_app.py, train_model.py, Notebooks/
```

## 💡 Tips

- **First time?** Read `Documentation/00_START_HERE.md`
- **Quick setup?** Follow `Documentation/QUICKSTART.md`
- **Want to learn?** Check out the Jupyter notebooks in `Notebooks/`
- **Need help?** See `Documentation/DEVELOPMENT.md`
- **Deploying?** Check `Documentation/GITHUB_PAGES.md`

## 🎯 Key Features

The application includes:
- ✅ 3-tab Streamlit interface
- ✅ Flexible unit conversions (metric/imperial)
- ✅ 13-feature health data collection
- ✅ Automatic feature calculation
- ✅ Real-time risk prediction
- ✅ Probability-based assessment
- ✅ Comprehensive documentation
- ✅ Complete ML pipeline notebooks

## 📊 Model Information

- **Algorithm**: Random Forest Classifier
- **Training Data**: NHANES dataset
- **Input Features**: 13 health indicators
- **Prediction Output**: Diabetes risk (0 = Low Risk, 1 = High Risk)
- **Probability Range**: 0-100%

## 🔗 Navigation

- Start here: `Documentation/00_START_HERE.md`
- Get set up: `Documentation/QUICKSTART.md`
- Learn more: `Documentation/README.md`
- Dive deep: `Documentation/DEVELOPMENT.md`
- See full index: `Documentation/INDEX.md`

---

**Last Updated**: 2024
**Project Status**: Production Ready
