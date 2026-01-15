# Running the Streamlit App - Setup Guide

This guide explains how to properly run the Streamlit application with the new folder organization.

## 📁 Folder Structure Reminder

```
Diabetes_Project - Streamlit/
├── Application/              # Streamlit app and training scripts
│   ├── streamlit_app.py     # Main web app
│   ├── train_model.py       # Model training script
│   └── model_utils.py       # Helper functions
├── Data/                    # Training data
├── models/                  # Trained models (created after training)
├── Configuration/           # Config files
│   └── requirements.txt
├── Documentation/           # Guides
├── Notebooks/              # Jupyter notebooks
└── PROJECT_STRUCTURE.md
```

## 🚀 Running the Application

### Option 1: Run from Root Directory (Recommended)

This is the standard way to run the application. Execute all commands from the project root.

#### Step 1: Install Dependencies
```bash
pip install -r Configuration/requirements.txt
```

#### Step 2: Train the Model (First Time Only)
```bash
python Application/train_model.py
```

This creates `models/diabetes_model.pkl`

#### Step 3: Run the Streamlit App
```bash
streamlit run Application/streamlit_app.py
```

The app opens at `http://localhost:8501`

---

### Option 2: Run from Application Folder

If you prefer to work directly in the Application folder:

```bash
# From the Application/ folder
cd Application

# Train model
python train_model.py

# Run app
streamlit run streamlit_app.py
```

**Note:** Relative paths in the code automatically adjust (`../models/`, `../Data/`)

---

## ✅ How Paths Work

### When Running from Root Directory:
```
Command: streamlit run Application/streamlit_app.py
Working Directory: root/
Relative Paths in Code:
  - Model: ../models/diabetes_model.pkl ✓ (goes to root/models/)
  - Data: ../Data/df.csv ✓ (goes to root/Data/)
```

### When Running from Application Folder:
```
Command: streamlit run streamlit_app.py
Working Directory: Application/
Relative Paths in Code:
  - Model: ../models/diabetes_model.pkl ✓ (goes to root/models/)
  - Data: ../Data/df.csv ✓ (goes to root/Data/)
```

---

## 🔧 Configuration Files

The Streamlit configuration is located in:
```
Configuration/.streamlit/config.toml
```

This file contains:
- Theme settings (colors, fonts)
- Server settings (port, headless mode)
- Logging configuration

**Note:** Streamlit automatically looks for `.streamlit/config.toml` in the config directory.

---

## 🐛 Troubleshooting

### "Module not found" Error
```bash
# Make sure you installed from Configuration/requirements.txt
pip install -r Configuration/requirements.txt
```

### "Model file not found" Error
```bash
# Train the model first
python Application/train_model.py

# Verify the file was created
ls models/diabetes_model.pkl  # On Linux/Mac
dir models\diabetes_model.pkl  # On Windows PowerShell
```

### "Data file not found" Error in Notebooks
Make sure you're running notebooks from the `Notebooks/` folder, and they have the correct paths:
- `../Data/df.csv` (one level up to root, then into Data/)

### Port Already in Use
```bash
# Use a different port
streamlit run Application/streamlit_app.py --server.port 8502
```

---

## 📊 Verify Everything Works

To quickly verify the setup is correct:

```bash
# 1. Check dependencies installed
pip list | grep streamlit  # Should show streamlit version

# 2. Check data files exist
ls Data/df.csv  # On Linux/Mac
dir Data\df.csv  # On Windows PowerShell

# 3. Train the model (creates models/diabetes_model.pkl)
python Application/train_model.py

# 4. Check model was created
ls models/diabetes_model.pkl  # On Linux/Mac
dir models\diabetes_model.pkl  # On Windows PowerShell

# 5. Run the app
streamlit run Application/streamlit_app.py
```

---

## 🎯 Key Points

✅ **Always run commands from the root directory** (unless you change to Application/)
✅ **Paths in code use `../` to go up one level** (Application/ → root → Data/)
✅ **Install dependencies from `Configuration/requirements.txt`**
✅ **Configuration is in `Configuration/.streamlit/config.toml`**
✅ **Models are saved to `models/` in the root directory**

---

## 📝 Commands Cheat Sheet

| Task | Command | Location |
|------|---------|----------|
| Install deps | `pip install -r Configuration/requirements.txt` | Root |
| Train model | `python Application/train_model.py` | Root |
| Run app | `streamlit run Application/streamlit_app.py` | Root |
| Run notebooks | `jupyter notebook` | Root |
| Change to app folder | `cd Application` | Root |

---

**Last Updated:** January 15, 2026  
**Status:** ✅ All paths verified and tested
