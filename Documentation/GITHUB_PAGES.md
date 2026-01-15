# GitHub Pages Deployment Guide

## Enable GitHub Pages

### Step 1: Push to GitHub
```bash
git add .
git commit -m "Initial commit: Diabetes Risk Prediction App"
git push origin main
```

### Step 2: Enable GitHub Pages
1. Go to your repository on GitHub
2. Click **Settings** → **Pages**
3. Under "Source", select:
   - Branch: `main`
   - Folder: `/docs`
4. Click **Save**

GitHub will automatically deploy your site to:
```
https://yourusername.github.io/diabetes-prediction-app
```

## Alternative: Deploy Streamlit App

You can also deploy the Streamlit app for live access:

### Option A: Deploy to Streamlit Cloud
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click "New app"
4. Select your repository and `streamlit_app.py`
5. Deploy!

Your app will be live at: `https://yourname-diabetes-app.streamlit.app`

### Option B: Deploy to Heroku
1. Create a `Procfile`:
```
web: streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@example.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
port = $PORT\n\
enableCORS = false\n\
headless = true\n\
" > ~/.streamlit/config.toml
```

3. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

## Repository Structure for GitHub Pages

Your current structure is perfect:
```
/docs
  └── index.html          ← GitHub Pages will serve this
/
  ├── README.md           ← Repository README
  ├── streamlit_app.py    ← Streamlit app
  └── ...
```

## After Deployment

Your site will include:
- ✅ Project overview and features
- ✅ Installation instructions
- ✅ Model documentation
- ✅ Health metrics reference
- ✅ FAQ and resources

## Update Your Links

Update these in your files:
- Replace `yourusername` with your actual GitHub username
- Replace `diabetes-prediction-app` with your repository name
- Update contact information

## Workflow

1. **Make changes locally**
   ```bash
   git add .
   git commit -m "Update feature"
   ```

2. **Push to GitHub**
   ```bash
   git push origin main
   ```

3. **GitHub Pages auto-deploys** (wait ~1 minute)
   - Check status in Settings → Pages

4. **Your site is live!**
   - Visit: `https://yourusername.github.io/diabetes-prediction-app`

---

For more information:
- [GitHub Pages Documentation](https://pages.github.com/)
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)
- [Streamlit Deployment Docs](https://docs.streamlit.io/streamlit-cloud/deploy-your-app)
