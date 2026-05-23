# 📤 GITHUB SETUP & DEPLOYMENT GUIDE

## Pre-Push Checklist ✅

Before pushing to GitHub, ensure you've completed these steps:

### 1. ✅ Removed Sensitive Files
- **db.sqlite3** - Not committed (in .gitignore)
- **venv/** - Not committed (in .gitignore)
- **.env** - Not committed (in .gitignore)
- **__pycache__/** - Not committed (in .gitignore)

### 2. ✅ Created .gitignore
The `.gitignore` file is already included to exclude:
- Database files
- Virtual environments
- Python cache files
- IDE settings
- Environment files

### 3. ✅ Created .env.example
Users can copy this to create their own `.env` file for local development.

### 4. ✅ Updated settings.py
Now uses environment variables (via python-decouple) with safe defaults.

---

## Steps to Push to GitHub

### 1. Create a New Repository on GitHub
```bash
# Go to https://github.com/new and create a new repo called:
# moviedb-debugging-practice
# or similar name
```

### 2. Initialize Git Locally
```bash
cd /Users/rishisrivastava/Downloads/HackerRank_Debugging/moviedb_app

# Remove venv if it exists (it's in .gitignore, but let's verify)
rm -rf venv

# Initialize git
git init

# Add all files (except those in .gitignore)
git add .

# Verify what will be committed (db.sqlite3 should NOT be here)
git status
```

### 3. Create Initial Commit
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"

git commit -m "Initial commit: Django IMDB movie database debugging practice app with 27 intentional bugs"
```

### 4. Add Remote and Push
```bash
# Replace USERNAME and REPO_NAME with your GitHub details
git remote add origin https://github.com/USERNAME/moviedb-debugging-practice.git

# Push to main branch
git branch -M main
git push -u origin main
```

---

## What's Being Pushed

### ✅ INCLUDED:
```
moviedb_app/
├── moviedb/                    # Project config
│   ├── settings.py            # ✅ Now uses .env
│   ├── urls.py
│   └── wsgi.py
│
├── movies/                     # Main app (with 27 bugs)
│   ├── models.py
│   ├── views.py               # 15 bugs
│   ├── serializers.py         # 6 bugs
│   ├── forms.py               # 3 bugs
│   ├── templates/             # 3 bugs
│   └── migrations/
│
├── Documentation
│   ├── README.md
│   ├── QUICK_START.md
│   ├── BUGS_GUIDE.md
│   ├── ARCHITECTURE_BUGS.md
│   └── ... (other docs)
│
├── Configuration
│   ├── requirements.txt        # ✅ Included
│   ├── .gitignore            # ✅ Included
│   ├── .env.example          # ✅ Included
│   └── manage.py             # ✅ Included
│
├── Testing/Data
│   ├── load_sample_data.py   # ✅ Included
│   ├── test_endpoints.py     # ✅ Included
│   └── setup.sh              # ✅ Included
```

### ❌ NOT INCLUDED (in .gitignore):
```
❌ db.sqlite3              # Database (auto-created)
❌ venv/                   # Virtual environment
❌ __pycache__/           # Python cache
❌ *.pyc                   # Compiled Python
❌ .env                    # Secret variables
❌ .DS_Store              # macOS files
❌ .vscode/               # IDE settings
```

---

## After Pushing - What Users Do

Once your repo is on GitHub, users will:

```bash
# 1. Clone your repo
git clone https://github.com/USERNAME/moviedb-debugging-practice.git
cd moviedb-debugging-practice

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy .env example
cp .env.example .env

# 5. Setup database
python manage.py makemigrations
python manage.py migrate

# 6. Load sample data
python manage.py shell < load_sample_data.py

# 7. Run server and debug!
python manage.py runserver
```

---

## Repository README Template

Here's a good GitHub README (already in your project, but this is for reference):

```markdown
# 🎬 IMDB Movie Database - Django Debugging Practice

A deliberately buggy Django application with **27 intentional bugs** to help you practice debugging for HackerRank and Amazon OA assessments.

## Quick Start

```bash
git clone https://github.com/USERNAME/moviedb-debugging-practice.git
cd moviedb-debugging-practice
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations && python manage.py migrate
python manage.py shell < load_sample_data.py
python manage.py runserver
```

Then test endpoints: `python test_endpoints.py`

## 🐛 What's Included

- **27 intentional bugs** (7 critical, 8 major, 9 medium, 3 minor)
- **Full-stack Django app** (models, views, serializers, templates)
- **REST API** with multiple endpoints
- **Search functionality** with bugs
- **Sample data** (6 movies with actors/genres)
- **Comprehensive documentation** (6+ guides)

## 📚 Documentation

- [START_HERE.md](START_HERE.md) - Quick overview
- [QUICK_START.md](QUICK_START.md) - 5-minute setup
- [BUGS_GUIDE.md](BUGS_GUIDE.md) - All 27 bugs explained
- [ARCHITECTURE_BUGS.md](ARCHITECTURE_BUGS.md) - Visual diagrams

## 🎯 Perfect For

✅ Amazon OA preparation
✅ HackerRank practice
✅ Django learning
✅ Debugging skills
✅ API development

## License

MIT License - Feel free to use for learning!
```

---

## Security Check Summary

| Item | Status | Action |
|------|--------|--------|
| SECRET_KEY | ✅ Safe | Uses .env (default provided) |
| Database | ✅ Safe | In .gitignore |
| venv/ | ✅ Safe | In .gitignore |
| .env files | ✅ Safe | In .gitignore |
| __pycache__ | ✅ Safe | In .gitignore |
| Credentials | ✅ Safe | None in code |
| API keys | ✅ Safe | None in code |
| Passwords | ✅ Safe | None in code |

---

## Additional Recommendations

### 1. Add a LICENSE
Create `LICENSE` file (MIT is recommended for learning projects):
- Visit: https://opensource.org/licenses/MIT
- Copy the text into a LICENSE file

### 2. Add Contributing Guidelines
Create `CONTRIBUTING.md` if you want community contributions

### 3. Add GitHub Actions (Optional)
Create `.github/workflows/tests.yml` to run tests on push

### 4. Add Issue Templates
Add templates for bug reports/feature requests in `.github/issue_template.md`

---

## Commands Summary

```bash
# Verify what will be pushed (run in moviedb_app dir)
git status

# See what's in .gitignore
cat .gitignore

# Remove accidentally committed files
git rm --cached db.sqlite3
git rm --cached venv/ -r

# View commit history before push
git log --oneline

# Push to GitHub
git push -u origin main
```

---

## You're Ready! 🚀

Your project is now:
- ✅ Secure (no sensitive files)
- ✅ Well-documented
- ✅ Easy to set up
- ✅ Ready for GitHub

**Final verification:**
```bash
# Run this before pushing:
git status

# Should show only:
# - Your code files
# - Documentation
# - .gitignore
# - .env.example
# - requirements.txt
# - setup files

# Should NOT show:
# ❌ db.sqlite3
# ❌ venv/
# ❌ __pycache__/
# ❌ .env (without .example)
```

Good luck sharing your project! 🌟
