# How to Push This Project to Your GitHub Account

Follow these steps on your own computer (after downloading and unzipping `digital-banking-prediction.zip`).

## 1. Create a new repository on GitHub
- Go to https://github.com/new
- Repository name: `digital-banking-prediction` (or any name you like)
- Leave it EMPTY (do not initialize with README, .gitignore, or license — we already have those)
- Click "Create repository"
- Copy the repository URL it gives you, e.g.
  `https://github.com/<your-username>/digital-banking-prediction.git`

## 2. Unzip the project folder
Unzip `digital-banking-prediction.zip` — you'll get a folder called `gh_project`.
Rename it to whatever you want your local project folder to be called, e.g. `digital-banking-prediction`.

## 3. Open a terminal inside that folder and run:

```bash
cd path/to/digital-banking-prediction

# Initialize git
git init

# Set your identity (only needed once per machine, skip if already set)
git config user.name "HABIMANA Vedaste"
git config user.email "your-email@example.com"

# Stage all files
git add .

# Commit
git commit -m "Initial commit: Digital Banking Usage Prediction project (EDA + ML + Report)"

# Set the main branch name
git branch -M main

# Link to your GitHub repo (replace with your actual URL)
git remote add origin https://github.com/<your-username>/digital-banking-prediction.git

# Push to GitHub
git push -u origin main
```

## 4. Authentication
If prompted for a password, GitHub no longer accepts your account password directly for `git push`. Use one of these instead:
- **Personal Access Token (PAT)**: GitHub Settings → Developer settings → Personal access tokens → Generate new token (classic), give it `repo` scope, then use it as the password when prompted.
- **GitHub CLI**: Install `gh`, run `gh auth login`, then `git push` will work seamlessly.
- **GitHub Desktop**: Easiest option if you prefer a GUI — just add the local folder as a repository and click "Publish repository".

## 5. Done!
Your project (notebook, scripts, dataset, figures, and Word report) will now be live on your GitHub profile.

---

### Future updates
Whenever you make changes locally:
```bash
git add .
git commit -m "Describe what changed"
git push
```
