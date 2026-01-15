#!/usr/bin/env python
# coding: utf-8

# In[7]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import randint, uniform
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold, RandomizedSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, ConfusionMatrixDisplay, roc_auc_score
)
import warnings
warnings.filterwarnings('ignore')


# In[8]:


df = pd.read_csv("../Data/df.csv")
df.drop(["Unnamed: 0"], axis=1, inplace=True)


# In[1]:


# Features

#'age' - how old in years?
# pov_lev - poverty level 1 to 5 - Low Income:  < 1.3 (below 130% of poverty). Middle Income:  1.3 to < 3.5. High Income: ≥ 3.5
# Gender - Male (1) or female (0)
# BMI - get height and weight and calculate
# sys_bp - systolic blood pressure
# dia_bp - diastolic
# HbA1C 
# has_hyp - do you have hypertension or not (1 0r 0)
# smoking - have you smoked 100 or more cigarettes
# waist - get waist circumference and then calculate waist to height ratio using the height from above question
# obese - mark obese if (bmi >= 35) &
#     (
#         ((df["gender"] == 1) & (df["waist"] > 102)) |   # men
#         ((df["gender"] == 2) & (df["waist"] > 89))      # women
#     )

# wthr_high - 1 of waist to height ratio is above 0.6 and zero otherwise
# insulin_sen_log - log value of tryglycerides to HDL cholesterol levels (TG:HDL) - ask tryglycerides and HDL and calculate this 
# ignore SEQN
# diabetes is the target variable.


# In[9]:


X = df.drop(columns=["diabetes", "SEQN"])
y = df["diabetes"]

# Train-test split (same as your baseline approach)
X_train, X_test, y_train, y_test = train_test_split(
    X.copy(), y.copy(),
    shuffle=True,
    random_state=153,
    stratify=y,
    test_size=0.3
)


# In[10]:


# -----------------------------
# CV setup (Stratified K-Fold)
# -----------------------------
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=153)

# -----------------------------
# Model + hyperparameter grid
# -----------------------------
rf = RandomForestClassifier(
    n_estimators = 100,
    max_depth = 14,
    max_features = 0.5,
    min_samples_leaf = 4,
    min_samples_split = 4,
    random_state=40,
#     n_jobs=-1,
     class_weight="balanced"  # helps with class imbalance; remove if you don't want it
)





rf.fit(X_train, y_train)


# In[11]:


# -----------------------------
# Test set evaluation
# -----------------------------
y_pred = rf.predict(X_test)
y_prob = rf.predict_proba(X_test)[:, 1]  # for ROC AUC

summary = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "F1 Score", "ROC AUC"],
    "Value": [
        accuracy_score(y_test, y_pred),
        precision_score(y_test, y_pred),
        recall_score(y_test, y_pred),
        f1_score(y_test, y_pred),
        roc_auc_score(y_test, y_prob),
    ]
})

print(summary)



# In[12]:


# -----------------------------
# Confusion matrix plot
# -----------------------------
sns.set_theme(style="white")

cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["No Diabetes", "Diabetes"])
disp.plot(values_format="d")
plt.title("Random Forest Confusion Matrix (Test Set)")
plt.show()

# -----------------------------
# Optional: show top feature importances (nice sanity check)
# -----------------------------
importances = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nTop 15 feature importances:")
print(importances.head(15))

plt.figure(figsize=(7, 5))
importances.head(15).sort_values().plot(kind="barh")
plt.title("Top 15 Feature Importances (Random Forest)")
plt.xlabel("Importance")
plt.tight_layout()
plt.show()

