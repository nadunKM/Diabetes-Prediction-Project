# 🛠️ Development Guide

## Project Overview

This is a complete Streamlit application for diabetes risk prediction using machine learning. The project includes a comprehensive development pipeline with Jupyter notebooks documenting the entire data science workflow.

## Model Development Pipeline

```
Raw Data (NHANES)
    ↓
[Data Cleaning.ipynb] → Clean Data
    ↓
[FE and EDA.ipynb] → Engineered Features & Insights
    ↓
[Baseline Model.ipynb] → Baseline Models & Comparison
    ↓
[Random Forest_hyperparameter_tuning.ipynb] → Optimized RF Model
    ↓
[Random Forest_stream.ipynb / .py] → Final Production Model
    ↓
[streamlit_app.py] → Web Application Interface
```

## Jupyter Notebooks

### 1. Data Cleaning (`Data Cleaning.ipynb`)
**Purpose**: Data quality and preprocessing
- Raw data loading from NHANES
- Missing value analysis and imputation
- Outlier detection and treatment
- Data type validation
- Summary statistics
- Output: `df_clean.csv`

### 2. Feature Engineering & EDA (`FE and EDA.ipynb`)
**Purpose**: Feature creation and exploratory analysis
- Feature engineering from raw measurements
- Exploratory Data Analysis with visualizations
- Correlation analysis
- Distribution analysis
- Feature scaling and normalization
- Insights for modeling decisions
- Output: Engineered feature dataset

### 3. Baseline Model (`Baseline Model.ipynb`)
**Purpose**: Establish performance baseline
- Multiple baseline models (Logistic Regression, Decision Tree, Random Forest)
- Cross-validation setup
- Performance metric calculations
- Feature selection analysis
- Model comparison
- Output: Baseline metrics for comparison

### 4. Random Forest Hyperparameter Tuning (`Random Forest_hyperparameter_tuning.ipynb`)
**Purpose**: Optimize the Random Forest model
- Model implementation
- Hyperparameter grid definition
- Grid search and random search
- Stratified K-Fold cross-validation
- Performance evaluation
- Feature importance analysis
- Optimal hyperparameters identified:
  - n_estimators: 100
  - max_depth: 14
  - max_features: 0.5
  - min_samples_leaf: 4
  - min_samples_split: 4
  - class_weight: balanced
- Output: Best model parameters

### 5. Final Model (`Random Forest_stream.ipynb` & `Random Forest_stream.py`)
**Purpose**: Train and save the production model
- Final model training with optimized hyperparameters
- Test set evaluation
- Performance metrics
- Confusion matrix
- Feature importance ranking
- Output: `models/diabetes_model.pkl`

## Architecture

```
┌──────────────────────────────────────────┐
│      Streamlit Web Interface             │
│    (streamlit_app.py)                    │
└────────────────┬─────────────────────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    v            v            v
┌────────┐ ┌──────────┐ ┌──────────────┐
│ Model  │ │ Features │ │ Conversions  │
│ Utils  │ │ Calcs    │ │              │
│        │ │          │ │              │
└────────┘ └──────────┘ └──────────────┘
    │            │            │
    └────────────┼────────────┘
                 │
                 v
        ┌─────────────────┐
        │ Random Forest   │
        │ Model           │
        │ (diabetes_model │
        │  .pkl)          │
        └─────────────────┘
```

## File Structure

### Core Application Files
- **streamlit_app.py** - Main application (450+ lines)
  - 3-tab UI layout
  - Health data input collection
  - Feature calculation
  - Unit conversions
  - Prediction display
  - Health reference information
  
- **train_model.py** - Training script (70 lines)
  - Data loading
  - Model training with optimized parameters
  - Model saving
  - Performance evaluation
  
- **model_utils.py** - Utility functions (200 lines)
  - Unit conversion functions
  - Feature calculation functions
  - Model loading/saving
  - Prediction functions

### Jupyter Notebooks (Development)
- **Data Cleaning.ipynb** - Data preprocessing pipeline
- **FE and EDA.ipynb** - Feature engineering and analysis
- **Baseline Model.ipynb** - Baseline model comparison
- **Random Forest_hyperparameter_tuning.ipynb** - Model optimization
- **Random Forest_stream.ipynb** - Final model training
- **Random Forest_stream.py** - Python version of final model
  - Model loading/saving
  - Conversions (units)
  - Feature calculations
  - Evaluation metrics

### Configuration
- **.streamlit/config.toml** - Streamlit settings
  - Theme colors
  - Server settings
  
- **requirements.txt** - Dependencies
- **.gitignore** - Git rules

### Documentation
- **README.md** - Main documentation
- **QUICKSTART.md** - Quick setup guide
- **DOCUMENTATION.md** - Comprehensive guide
- **GITHUB_PAGES.md** - Deployment guide
- **setup.py** - Package setup

### Web
- **docs/index.html** - GitHub Pages site

---

## Development Workflow

### 1. Local Development
```powershell
# Activate environment
.\venv\Scripts\Activate.ps1

# Make changes to code
# Edit files as needed

# Test locally
streamlit run streamlit_app.py
```

### 2. Testing Changes
```powershell
# After making changes, restart Streamlit
# It auto-reloads on file save
```

### 3. Version Control
```powershell
# Check what changed
git status

# Stage changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push origin main
```

### 4. Deployment
See GITHUB_PAGES.md for deployment options

---

## Code Organization

### streamlit_app.py Structure

```python
# 1. Imports
# 2. Page configuration
# 3. Custom CSS styling
# 4. Model loading function
# 5. Feature calculation functions
# 6. Unit conversion functions
# 7. Main application function
# 8. Entry point
```

### Key Components

#### UI Tabs
- **Tab 1**: Input collection
- **Tab 2**: Review and prediction
- **Tab 3**: Information and reference

#### Feature Calculations
All conversions happen automatically:
- Height: cm, inches, feet → cm
- Weight: kg, lbs → kg
- Waist: cm, inches → cm
- Cholesterol: mg/dL, mmol/L → mg/dL

#### Styling
Custom CSS for:
- Header styling
- Result boxes (high/low risk)
- Metric cards
- Responsive design

---

## Adding Features

### Example: Add a new health field

1. **Update streamlit_app.py** - Add input in Tab 1:
```python
new_field = st.number_input(
    "Label",
    min_value=0,
    max_value=100,
    value=50,
    step=1
)
```

2. **Update feature dictionary** - Tab 2:
```python
features_dict = {
    'age': age,
    'new_field': new_field,  # Add here
    # ... other fields
}
```

3. **Update feature_names list**:
```python
feature_names = ['age', 'new_field', ...]  # Add here
```

4. **Train new model** if feature is important:
```powershell
python train_model.py
```

### Example: Add a new unit conversion

1. **Add function to model_utils.py**:
```python
def convert_new_unit(value, unit):
    if unit == "unit1":
        return value
    elif unit == "unit2":
        return value * conversion_factor
    return value
```

2. **Import and use in streamlit_app.py**:
```python
from model_utils import convert_new_unit

converted = convert_new_unit(value, selected_unit)
```

---

## Model Improvement

### Current Model
- Algorithm: Random Forest
- Features: 13
- Training data: NHANES
- Accuracy: ~78% (varies)

### Potential Improvements

1. **Feature Engineering**
   - Add interaction features
   - Polynomial features
   - Feature scaling

2. **Model Tuning**
   - Grid search hyperparameters
   - Cross-validation optimization
   - Ensemble methods

3. **Data Enhancement**
   - More training data
   - Feature selection
   - Handling imbalance better

4. **Alternative Models**
   - Gradient Boosting
   - Neural Networks
   - XGBoost
   - SVM

### To Implement Changes

1. Modify hyperparameters in `train_model.py`:
```python
model_params = {
    'n_estimators': 200,  # Change this
    'max_depth': 16,      # And this
    # ...
}
```

2. Retrain model:
```powershell
python train_model.py
```

3. Test changes locally:
```powershell
streamlit run streamlit_app.py
```

---

## Testing

### Manual Testing Checklist

- [ ] Unit conversions work correctly
- [ ] Feature calculations are accurate
- [ ] Model predictions are reasonable
- [ ] UI is responsive
- [ ] All tabs function
- [ ] Error handling works
- [ ] Medical references are correct

### Automated Testing (Future)

Example test file structure:
```python
# test_model_utils.py
def test_bmi_calculation():
    bmi = calculate_bmi(70, 175)  # kg, cm
    assert 22.4 < bmi < 22.5

def test_unit_conversion():
    cm = convert_height_to_cm(5, "feet")
    assert 152.4 < cm < 152.5
```

---

## Debugging

### Common Issues

**Problem: Feature shape mismatch**
```python
# Check feature order matches training
print("Features:", feature_names)
print("Array shape:", features_array.shape)
```

**Problem: Model predictions are all same class**
```python
# Check class balance in training data
print(y_train.value_counts())
# May need: class_weight='balanced'
```

**Problem: Conversions incorrect**
```python
# Test conversion functions
from model_utils import convert_height_to_cm
print(convert_height_to_cm(5.83, "feet"))  # Should be ~178cm
```

### Debug Mode

Add to streamlit_app.py:
```python
if st.checkbox("Show debug info"):
    st.write("Features:", features_dict)
    st.write("Array shape:", features_array.shape)
    st.write("Prediction:", prediction)
    st.write("Probability:", probability)
```

---

## Performance Optimization

### Current Performance
- App load time: ~2-3 seconds
- Prediction time: <100ms
- Model size: ~5-10 MB

### Optimization Tips

1. **Model Caching** (Already implemented)
```python
@st.cache_resource
def load_model():
    # Model is loaded once and reused
```

2. **Lazy Loading**
```python
# Only load features when needed
if "features" not in st.session_state:
    st.session_state.features = calculate_features()
```

3. **Streamline Calculations**
- Use numpy vectorization
- Avoid redundant calculations
- Cache expensive operations

---

## Monitoring & Metrics

### Model Metrics (from train_model.py)
- Accuracy: % correct predictions
- Precision: True positives / all positives
- Recall: True positives / actual positives
- F1-Score: Harmonic mean of precision & recall
- ROC-AUC: Area under the receiver operating characteristic curve

### Application Metrics
- Page load time
- Prediction latency
- User interactions
- Error frequency

### Logging

Add to streamlit_app.py:
```python
import logging

logging.basicConfig(filename='app.log', level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Prediction made: input features logged")
logger.error("Error during prediction: details")
```

---

## Deployment Checklist

Before deploying:
- [ ] All tests pass
- [ ] Documentation is current
- [ ] Model is trained and saved
- [ ] Requirements.txt is updated
- [ ] No sensitive data in code
- [ ] Error handling is complete
- [ ] UI is responsive
- [ ] Medical disclaimers are clear

---

## Resources for Developers

- [Streamlit API Reference](https://docs.streamlit.io/library/api-reference)
- [scikit-learn Documentation](https://scikit-learn.org/stable/documentation.html)
- [Pandas Guide](https://pandas.pydata.org/docs/)
- [NumPy Manual](https://numpy.org/doc/)
- [Python Best Practices](https://pep8.org/)

---

## Contributing

### Code Style
- Follow PEP 8
- Use descriptive variable names
- Add docstrings to functions
- Comment complex logic

### Pull Request Process
1. Fork repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit PR with description

### Documentation
- Update README for major changes
- Add docstrings for new functions
- Update DOCUMENTATION.md for architectural changes

---

## Future Enhancements

- [ ] Add more features
- [ ] Improve model accuracy
- [ ] Add data visualization
- [ ] User history/tracking
- [ ] Mobile app
- [ ] API endpoint
- [ ] Database integration
- [ ] Authentication system
- [ ] Export results as PDF
- [ ] Multi-language support

---

**For questions or suggestions, open an issue on GitHub!**

Last Updated: January 2026
