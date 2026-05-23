# 🎬 IMDB MOVIE DATABASE - DJANGO DEBUGGING PRACTICE

**Practice Django debugging for Amazon OA & HackerRank with 27 intentional bugs!**

---

## ⚡ QUICK START (5 Minutes)

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations && python manage.py migrate
python manage.py shell < load_sample_data.py
python manage.py runserver
```

Visit: http://127.0.0.1:8000/api/v1/movies/

---

## 🐛 START DEBUGGING (In Another Terminal)

```bash
python test_endpoints.py
```

**Endpoints failing?** That's the point! These are the 27 bugs to find and fix.

---

## � DOCUMENTATION

| Need | Go To |
|------|-------|
| **Setup details** | [QUICK_START.md](QUICK_START.md) |
| **Bug locations** | [ARCHITECTURE_BUGS.md](ARCHITECTURE_BUGS.md) |
| **All 27 bugs** | [BUGS_GUIDE.md](BUGS_GUIDE.md) |
| **Full docs** | [README.md](README.md) |
| **All guides** | [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) |

---

## 🐛 THE 27 BUGS

- **views.py** (15) - Search API, error handling, HTTP status codes
- **serializers.py** (6) - Missing fields, N+1 queries, division by zero
- **forms.py** (3) - Validation, max_length, whitespace
- **templates** (3) - Variable/queryset access

---

## 🎯 WHAT YOU'LL PRACTICE

✅ Django ORM ✅ REST APIs ✅ Serializers ✅ Forms ✅ Templates

---

## 🚀 NEXT STEPS

1. Run `python test_endpoints.py` to see failures
2. Review [ARCHITECTURE_BUGS.md](ARCHITECTURE_BUGS.md) for bug locations
3. Fix bugs one at a time
4. Reference [BUGS_GUIDE.md](BUGS_GUIDE.md) if stuck
5. All tests pass = Success! 🎉

**Good luck!** 💪
```

---

## 💡 PRO TIPS

1. **Start with test results** - See which endpoints fail
2. **Read error messages** - They point to the bug
3. **Use Django shell** - Test ORM queries
4. **Fix one bug at a time** - Test after each fix
5. **Understand the why** - Not just the fix

---

## 🏆 AMAZON OA TIPS

This project mimics real Amazon OA questions:
- ✅ Similar complexity level
- ✅ Real bug types from HackerRank
- ✅ Full-stack application
- ✅ Time-bound challenge (60 min target)
- ✅ Tests your debugging skills

---

## 📖 FILE STRUCTURE

```
moviedb_app/
├── 📚 Documentation (start here!)
│   ├── QUICK_START.md ............... Setup (5 min)
│   ├── DOCUMENTATION_INDEX.md ....... Navigation
│   ├── ARCHITECTURE_BUGS.md ......... Visual guide
│   ├── BUGS_GUIDE.md ............... All 27 bugs
│   ├── README.md ................... Full docs
│   └── PROJECT_SUMMARY.md .......... Overview
│
├── 🎬 Django Application
│   ├── moviedb/ (project config)
│   │   ├── settings.py ............. Django config
│   │   ├── urls.py ................. URL routing
│   │   └── wsgi.py
│   │
│   └── movies/ (main app)
│       ├── models.py ............... Database models
│       ├── views.py ................ API views (15 BUGS)
│       ├── serializers.py .......... DRF serializers (6 BUGS)
│       ├── forms.py ................ Django forms (3 BUGS)
│       ├── templates/ .............. HTML templates (3 BUGS)
│       └── admin.py ................ Admin config
│
├── 🧪 Testing & Setup
│   ├── manage.py ................... Django CLI
│   ├── requirements.txt ............ Dependencies
│   ├── setup.sh .................... Automated setup
│   ├── load_sample_data.py ......... Sample movies
│   └── test_endpoints.py ........... Test all endpoints
│
└── 📄 Configuration
    ├── SETUP_COMPLETE.md ........... Project summary
    └── Django Skills.md ............ Related files
```

---

## ⏱️ TIME ESTIMATES

- Setup: **5 minutes**
- Understanding bugs: **15 minutes**
- Debugging & fixing: **30-60 minutes** (depending on experience)
- **Total**: ~60-75 minutes

---

## ✨ FEATURES

### What Works:
- Movie CRUD operations
- Database models and relationships
- Admin interface
- Sample data loading

### What's Broken (By Design):
- Search API (exact match, not partial)
- Error handling (crashes on invalid data)
- HTTP status codes (200 instead of 201/204)
- API serialization (raw objects)
- Template rendering (incorrect access)
- Form validation (constraints wrong)

---

## 🎬 GETTING STARTED NOW

### Option 1: Automated Setup
```bash
cd moviedb_app
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup
```bash
cd moviedb_app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py shell < load_sample_data.py
python manage.py runserver
```

### Then Test
```bash
# In another terminal
python test_endpoints.py
```

---

## ❓ FAQ

**Q: Where do I start?**
A: Run `./setup.sh`, then read `QUICK_START.md`

**Q: Which file has the most bugs?**
A: `views.py` (15 bugs) - focus on search API

**Q: Can I see the bugs before debugging?**
A: Yes, read `BUGS_GUIDE.md`, but you'll learn more by finding them first!

**Q: How similar is this to real Amazon OA?**
A: Very! These are modeled on actual HackerRank patterns

**Q: What if I get stuck?**
A: Read `ARCHITECTURE_BUGS.md`, then `BUGS_GUIDE.md`

---

## 🎯 NEXT STEPS

1. **Read** → [QUICK_START.md](QUICK_START.md)
2. **Setup** → Run `./setup.sh`
3. **Test** → Run `python test_endpoints.py`
4. **Debug** → Find the bugs!
5. **Reference** → Use [BUGS_GUIDE.md](BUGS_GUIDE.md) if stuck

---

## 🏆 YOU'VE GOT THIS!

This project is designed to help you:
- ✅ Master Django debugging
- ✅ Prepare for Amazon OA
- ✅ Practice HackerRank-style challenges
- ✅ Build real debugging skills
- ✅ Understand Django deeply

**Good luck! You're ready for your assessment.** 💪

---

**Project Created**: May 2024
**For**: Amazon OA / HackerRank Practice
**Location**: `/Users/rishisrivastava/Downloads/HackerRank_Debugging/moviedb_app`

Start debugging now! 🚀
