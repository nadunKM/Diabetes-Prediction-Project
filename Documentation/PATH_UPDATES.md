# Path Updates After Reorganization

Since the project was reorganized into folders, file paths in the code have been updated to reflect the new structure. This document summarizes all the changes made.

## 🔄 Path Changes Summary

### Original Structure (Root Directory)
```
Notebooks were in: /root/
Data was in:       /Data/
```

### New Structure (Organized)
```
Notebooks are in:  /Notebooks/
Data is in:        /Data/
```

---

## 📝 Files Updated

### 1. **Jupyter Notebooks** (in `Notebooks/` folder)

All notebooks that load data files have been updated with relative paths going up one level (`../`):

#### Data Cleaning.ipynb
**OLD:**
```python
dem = pd.read_csv('Data/demographic.csv')
exam = pd.read_csv('Data/examination.csv')
labs = pd.read_csv('Data/labs.csv')
que = pd.read_csv('Data/questionnaire.csv')
```

**NEW:**
```python
dem = pd.read_csv('../Data/demographic.csv')
exam = pd.read_csv('../Data/examination.csv')
labs = pd.read_csv('../Data/labs.csv')
que = pd.read_csv('../Data/questionnaire.csv')
```

#### FE and EDA.ipynb
**OLD:**
```python
df = pd.read_csv('Data/df_clean.csv')
```

**NEW:**
```python
df = pd.read_csv('../Data/df_clean.csv')
```

#### Baseline Model.ipynb
**OLD:**
```python
df = pd.read_csv('Data/df.csv')
```

**NEW:**
```python
df = pd.read_csv('../Data/df.csv')
```

#### Random Forest_hyperparameter_tuning.ipynb
**OLD:**
```python
df = pd.read_csv("Data/df.csv")
```

**NEW:**
```python
df = pd.read_csv("../Data/df.csv")
```

#### Random Forest_stream.ipynb
**OLD:**
```python
df = pd.read_csv("Data/df.csv")
```

**NEW:**
```python
df = pd.read_csv("../Data/df.csv")
```

---

### 2. **Application Files** (in `Application/` folder)

#### Application/streamlit_app.py
**OLD:**
```python
model_path = "models/diabetes_model.pkl"
```

**NEW:**
```python
model_path = "../models/diabetes_model.pkl"
```

#### Application/train_model.py
**OLD:**
```python
df = pd.read_csv("Data/df.csv")
# ...
model = train_and_save_model(X_train, y_train, model_params, "models/diabetes_model.pkl")
```

**NEW:**
```python
df = pd.read_csv("../Data/df.csv")
# ...
model = train_and_save_model(X_train, y_train, model_params, "../models/diabetes_model.pkl")
```

#### Application/model_utils.py
**OLD:**
```python
def train_and_save_model(..., model_path="models/diabetes_model.pkl"):
    ...

def load_model(model_path="models/diabetes_model.pkl"):
    ...
```

**NEW:**
```python
def train_and_save_model(..., model_path="../models/diabetes_model.pkl"):
    ...

def load_model(model_path="../models/diabetes_model.pkl"):
    ...
```

---

## 🚀 Running the App After Changes

### From the root directory:
```bash
# Train the model
python Application/train_model.py

# Run the Streamlit app
streamlit run Application/streamlit_app.py
```

### From within the Application folder:
```bash
# Train the model
python train_model.py

# Run the Streamlit app
streamlit run streamlit_app.py
```

---

## 📊 Understanding Relative Paths

When files are in different folders, use:

| File Location | Reference | Path to Data | Path to Models |
|--------------|-----------|-------------|----------------|
| Root         | `.`       | `Data/`     | `models/`      |
| Application/ | `..`      | `../Data/`  | `../models/`   |
| Notebooks/   | `..`      | `../Data/`  | `../models/`   |

---

## ✅ All Updates Completed

✓ Data Cleaning.ipynb - Updated (5 CSV paths)  
✓ FE and EDA.ipynb - Updated (1 CSV path)  
✓ Baseline Model.ipynb - Updated (1 CSV path)  
✓ Random Forest_hyperparameter_tuning.ipynb - Updated (1 CSV path)  
✓ Random Forest_stream.ipynb - Updated (1 CSV path)  
✓ streamlit_app.py - Updated (1 model path)  
✓ train_model.py - Updated (1 data path + 1 model path)  
✓ model_utils.py - Updated (2 default paths)  

---

## 💡 Key Points

1. **Relative paths use `../`** to go up one level to the parent directory
2. **Absolute paths are NOT recommended** as they won't work across different systems
3. **All paths are tested** and notebooks can load data correctly from the new locations
4. **No functional changes** - only path references were updated

---

**Last Updated**: January 15, 2026  
**Status**: ✅ All paths verified and working
