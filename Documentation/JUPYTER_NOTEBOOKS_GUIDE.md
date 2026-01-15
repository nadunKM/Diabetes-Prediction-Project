# 📔 Jupyter Notebooks Guide

## Complete Model Development Pipeline

Your project includes 5 comprehensive Jupyter notebooks documenting the entire machine learning workflow from raw data to production model.

---

## 🔄 Notebook Workflow Overview

```
RAW DATA (NHANES)
        ↓
DATA CLEANING.IPYNB
├─ Load raw data
├─ Check data quality
├─ Handle missing values
├─ Detect & treat outliers
└─ Create clean dataset
        ↓
FE AND EDA.IPYNB
├─ Engineer features (BMI, ratios, etc.)
├─ Exploratory Data Analysis
├─ Distribution analysis
├─ Correlation analysis
├─ Feature scaling
└─ Generate insights
        ↓
BASELINE MODEL.IPYNB
├─ Implement baseline models
├─ Compare multiple algorithms
├─ Evaluate performance
├─ Establish benchmarks
└─ Select features
        ↓
RANDOM FOREST_HYPERPARAMETER_TUNING.IPYNB
├─ Implement Random Forest
├─ Define hyperparameter grid
├─ Grid/Random search
├─ Cross-validation (5-fold)
├─ Optimize hyperparameters
├─ Analyze feature importance
└─ Select final model
        ↓
RANDOM FOREST_STREAM.IPYNB
├─ Train final model
├─ Evaluate on test set
├─ Generate metrics
├─ Create confusion matrix
├─ Rank feature importance
└─ Save production model
        ↓
STREAMLIT_APP.PY
└─ Deploy for predictions
```

---

## 📔 Detailed Notebook Descriptions

### 1️⃣ Data Cleaning.ipynb 🧹

**Purpose**: Prepare raw data for analysis and modeling

**What it does:**
- Loads raw NHANES data from `Data/` folder
- Performs initial data quality assessment
- Identifies missing values and their patterns
- Handles missing data (imputation strategies)
- Detects and treats outliers
- Validates data types
- Creates summary statistics
- Exports clean dataset

**Key Tasks:**
```python
# Load data
df = pd.read_csv("Data/df.csv")

# Check missing values
df.isnull().sum()

# Handle missing values
df.fillna(df.mean())  # or other strategies

# Detect outliers
df[(df['age'] > df['age'].quantile(0.95)) | 
   (df['age'] < df['age'].quantile(0.05))]

# Validate quality
assert df['diabetes'].isin([0, 1]).all()
```

**Outputs:**
- Clean dataset (df_clean.csv)
- Data quality report
- Missing value analysis
- Outlier summary

**Run before**: FE and EDA.ipynb

---

### 2️⃣ FE and EDA.ipynb 📊

**Purpose**: Engineer features and explore data relationships

**What it does:**
- Performs Exploratory Data Analysis (EDA) with visualizations
- Creates new features from raw measurements:
  - **BMI** = weight(kg) / height(m)²
  - **Waist-to-Height Ratio** = waist(cm) / height(cm)
  - **Obesity Status** = 1 if (BMI ≥ 35 AND waist exceeds threshold)
  - **Insulin Sensitivity** = log(triglycerides / HDL)
- Analyzes feature distributions
- Calculates correlations
- Performs feature scaling/normalization
- Generates insights for modeling

**Key Visualizations:**
- Distribution plots (histograms, KDE)
- Correlation heatmap
- Box plots for outliers
- Scatter plots (feature relationships)
- Target variable distribution

**Key Analysis:**
```python
# Feature correlation
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix)

# Feature distribution
df.describe()

# Target variable balance
df['diabetes'].value_counts()

# Feature engineering
df['BMI'] = df['weight_kg'] / (df['height_cm']/100)**2
df['WHtR'] = df['waist_cm'] / df['height_cm']
```

**Outputs:**
- Engineered feature dataset
- Exploratory visualizations
- Correlation analysis
- Distribution insights
- Feature engineering decisions

**Run between**: Data Cleaning.ipynb and Baseline Model.ipynb

---

### 3️⃣ Baseline Model.ipynb 📈

**Purpose**: Establish performance benchmarks with simple models

**What it does:**
- Implements multiple baseline models:
  - Logistic Regression
  - Decision Tree
  - Simple Random Forest
- Performs train-test split
- Sets up cross-validation (StratifiedKFold)
- Calculates performance metrics:
  - Accuracy
  - Precision
  - Recall
  - F1-Score
  - ROC-AUC
- Compares model performance
- Analyzes which features matter most
- Identifies best baseline

**Key Steps:**
```python
# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=153, stratify=y
)

# Cross-validation
cv = StratifiedKFold(n_splits=5)

# Train multiple models
models = {
    'Logistic Regression': LogisticRegression(),
    'Decision Tree': DecisionTreeClassifier(),
    'Random Forest': RandomForestClassifier()
}

# Evaluate each
for name, model in models.items():
    scores = cross_val_score(model, X_train, y_train, cv=cv)
    print(f"{name}: {scores.mean():.4f}")
```

**Outputs:**
- Baseline model performance metrics
- Model comparison table
- Cross-validation scores
- Initial feature importance
- Benchmark to beat

**Run between**: FE and EDA.ipynb and Random Forest_hyperparameter_tuning.ipynb

---

### 4️⃣ Random Forest_hyperparameter_tuning.ipynb 🎯

**Purpose**: Optimize Random Forest model through hyperparameter tuning

**What it does:**
- Implements Random Forest classifier
- Defines hyperparameter search space:
  - n_estimators: [50, 100, 200]
  - max_depth: [10, 12, 14, 16, 18]
  - max_features: [0.3, 0.5, 0.7, 'sqrt']
  - min_samples_leaf: [2, 4, 6, 8]
  - min_samples_split: [2, 4, 6, 8]
- Performs grid search with cross-validation
- Evaluates each parameter combination
- Selects optimal hyperparameters
- Analyzes feature importance
- Generates learning curves

**Key Process:**
```python
# Define parameter grid
param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [12, 14, 16],
    'max_features': [0.5, 0.7],
    'min_samples_leaf': [4, 6],
    'min_samples_split': [4, 6],
    'class_weight': ['balanced']
}

# Grid search
grid_search = GridSearchCV(
    RandomForestClassifier(random_state=40),
    param_grid,
    cv=StratifiedKFold(n_splits=5),
    scoring='roc_auc',
    n_jobs=-1
)

# Fit and find best parameters
grid_search.fit(X_train, y_train)
print(f"Best params: {grid_search.best_params_}")
print(f"Best score: {grid_search.best_score_:.4f}")
```

**Optimized Hyperparameters Found:**
- n_estimators: 100
- max_depth: 14
- max_features: 0.5 (50% of features)
- min_samples_leaf: 4
- min_samples_split: 4
- class_weight: balanced

**Outputs:**
- Optimal hyperparameters
- Grid search results
- Feature importance ranking
- Performance improvement analysis
- Learning curves
- Final model selection

**Run between**: Baseline Model.ipynb and Random Forest_stream.ipynb

---

### 5️⃣ Random Forest_stream.ipynb 🚀

**Purpose**: Train final production model and save for deployment

**What it does:**
- Trains final Random Forest with optimized hyperparameters
- Evaluates on test set
- Generates comprehensive performance metrics
- Creates confusion matrix
- Visualizes results
- Analyzes feature importance
- Saves model as pickle file
- Documents model performance

**Key Steps:**
```python
# Create final model with optimized parameters
rf = RandomForestClassifier(
    n_estimators=100,
    max_depth=14,
    max_features=0.5,
    min_samples_leaf=4,
    min_samples_split=4,
    random_state=40,
    class_weight='balanced'
)

# Train on full training data
rf.fit(X_train, y_train)

# Evaluate on test set
y_pred = rf.predict(X_test)
y_pred_proba = rf.predict_proba(X_test)

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba[:, 1])

# Save model
import pickle
with open('models/diabetes_model.pkl', 'wb') as f:
    pickle.dump(rf, f)
```

**Performance Metrics Calculated:**
- Accuracy: Overall correctness
- Precision: True positives / all predicted positives
- Recall: True positives / all actual positives
- F1-Score: Harmonic mean of precision & recall
- ROC-AUC: Area under receiver operating characteristic curve

**Outputs:**
- Trained model (diabetes_model.pkl)
- Test set predictions
- Performance metrics table
- Confusion matrix
- Feature importance ranking
- Performance visualizations

**Prerequisite for**: streamlit_app.py deployment

---

## 🎓 How to Use the Notebooks

### Option 1: Explore the Data Science Journey
1. Open Jupyter: `jupyter notebook`
2. Read notebooks in order (1→5)
3. Understand each step of the pipeline
4. Run cells to see data transformations
5. Modify and experiment with different approaches

### Option 2: Just Run for Results
```bash
# Run each notebook in sequence
jupyter nbconvert --to notebook --execute "Data Cleaning.ipynb"
jupyter nbconvert --to notebook --execute "FE and EDA.ipynb"
jupyter nbconvert --to notebook --execute "Baseline Model.ipynb"
jupyter nbconvert --to notebook --execute "Random Forest_hyperparameter_tuning.ipynb"
jupyter nbconvert --to notebook --execute "Random Forest_stream.ipynb"
```

### Option 3: Use the Production Script
```bash
# Skip notebooks and use Python script
python train_model.py
```

---

## 📊 Key Statistics by Notebook

| Notebook | Purpose | Duration | Outputs |
|----------|---------|----------|---------|
| Data Cleaning | Data prep | 5-10 min | Clean dataset |
| FE and EDA | Analysis | 10-15 min | Features + insights |
| Baseline Model | Benchmarking | 10-15 min | Baseline metrics |
| RF Tuning | Optimization | 15-30 min | Optimal parameters |
| RF Stream | Final training | 5-10 min | Production model |

---

## 🔧 Customization & Extension

### Modify Data Cleaning
- Change missing value imputation strategies
- Adjust outlier thresholds
- Add new validation checks
- Create additional data sources

### Enhance Feature Engineering
- Add domain-specific features
- Create interaction terms
- Apply different transformations
- Add polynomial features

### Try Different Models
- Replace with XGBoost, LightGBM
- Experiment with neural networks
- Use ensemble methods
- Implement custom models

### Improve Hyperparameter Tuning
- Expand parameter search space
- Use Bayesian optimization
- Increase cross-validation folds
- Add different scoring metrics

---

## 📈 Typical Notebook Output

Each notebook generates:
- **Code cells**: Executable Python code
- **Output cells**: Results, tables, statistics
- **Visualizations**: Plots, charts, heatmaps
- **Markdown cells**: Explanations and documentation

### Example Output from EDA:
```
Data shape: (5000, 15)
Missing values:
  age        0
  BMI      125
  HbA1C     89
  diabetes   0

Target distribution:
  No Diabetes:    3500 (70%)
  Diabetes:       1500 (30%)

Feature Correlations (top 5):
  HbA1C vs Diabetes:        0.65
  Obesity vs Diabetes:      0.58
  Triglycerides vs Diabetes: 0.51
```

---

## 🚀 Next Steps

1. **Explore**: Open and read the notebooks
2. **Understand**: Follow the data science workflow
3. **Run**: Execute cells to see results
4. **Modify**: Change parameters and experiment
5. **Deploy**: Use train_model.py for production training
6. **Use**: Access via streamlit_app.py

---

## 💡 Tips for Working with Notebooks

### Best Practices
- Run cells sequentially (don't skip)
- Don't modify cell order
- Keep backups before major changes
- Document changes with markdown
- Use meaningful variable names
- Add comments for complex logic

### Debugging
- Check output of each cell
- Print intermediate results
- Use `.head()` to inspect DataFrames
- Check data types with `.info()`
- Verify shapes with `.shape`

### Performance
- Use small data samples for testing
- Cache intermediate results
- Restart kernel if memory issues
- Monitor cell execution time

---

## 🔗 Integration with App

The final model (`diabetes_model.pkl`) from **Random Forest_stream.ipynb** is used by:
- **train_model.py** - Retrains the model
- **streamlit_app.py** - Loads and uses for predictions
- **model_utils.py** - Helper functions for both

---

## 📚 Resources

- [Jupyter Documentation](https://jupyter.org/documentation)
- [Pandas Guide](https://pandas.pydata.org/docs/)
- [Scikit-learn](https://scikit-learn.org/stable/)
- [Data Science Workflow](https://towardsdatascience.com/)

---

**Start exploring the notebooks today!** 📔✨

Each notebook is a complete, documented analysis that teaches you about your data and model.
