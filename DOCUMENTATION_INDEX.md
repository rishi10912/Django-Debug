# 📚 Documentation Index

Start here! This guide helps you navigate all documentation for the IMDB Movie Database debugging project.

---

## 🚀 WHERE TO START

### First Time Setup (Do This First!)
1. Read: **QUICK_START.md** - 5 minute setup
2. Run: `python manage.py shell < load_sample_data.py`
3. Test: Open browser to http://127.0.0.1:8000/api/v1/movies/

### Start Debugging
1. Run: `python test_endpoints.py`
2. Note which endpoints fail
3. Read the error messages carefully

### When You Get Stuck
1. Check: **ARCHITECTURE_BUGS.md** - Visual bug locations
2. Reference: **BUGS_GUIDE.md** - Detailed explanations of all 27 bugs
3. Study: **README.md** - Full technical documentation

---

## 📄 ALL DOCUMENTATION FILES

### For Setup & Getting Started
| File | Purpose | Read Time |
|------|---------|-----------|
| **START_HERE.md** | Quick overview & 5-minute start | 3 min |
| **QUICK_START.md** | Detailed setup steps | 5 min |
| **README.md** | Full technical documentation | 15 min |

### For Understanding Bugs
| File | Purpose | Read Time |
|------|---------|-----------|
| **ARCHITECTURE_BUGS.md** | Visual diagrams of bug locations | 15 min |
| **BUGS_GUIDE.md** | All 27 bugs with full explanations | 30 min |

### Reference Materials
| File | Purpose |
|------|---------|
| **requirements.txt** | Python dependencies |
| **.env.example** | Environment variable template |
| **.gitignore** | Files excluded from git |

---

## 🎯 QUICK NAVIGATION BY TASK

### "I want to understand what bugs exist"
→ Start with **ARCHITECTURE_BUGS.md** (visual)
→ Then **BUGS_GUIDE.md** (detailed)

### "I want to set up and run the app"
→ **QUICK_START.md**

### "I want to debug a specific feature"
→ **README.md** (features section)
→ **test_endpoints.py** (test that feature)
→ **BUGS_GUIDE.md** (find relevant bugs)

### "I need to understand Django better"
→ **Django Skills.md**
→ **DJANGO CheatSheet.md**
→ **README.md** (concepts section)

### "I want to understand the full architecture"
→ **README.md** (full documentation)
→ **ARCHITECTURE_BUGS.md** (request flow)
→ **PROJECT_SUMMARY.md** (file structure)

---

## 📊 BUG DISTRIBUTION

**By File:**
- views.py: 15 bugs
- serializers.py: 6 bugs
- forms.py: 3 bugs
- templates: 3 bugs
- models.py: 1 bug
- settings.py: 0 bugs

**By Severity:**
- 🔴 Critical (crashes): 7 bugs
- 🟠 Major (broken): 8 bugs
- 🟡 Medium: 9 bugs
- 🟢 Minor: 3 bugs

**By Category:**
- ORM/Query bugs: 10
- Serialization bugs: 6
- HTTP status: 2
- Error handling: 3
- Form/Template: 6

---

## 🔍 HOW TO USE BUGS_GUIDE.MD

The **BUGS_GUIDE.md** file contains all 27 bugs with:
- **Location** - Which file and line
- **WRONG code** - What's broken
- **SHOULD BE code** - The correct version
- **Reason** - Why it's wrong
- **Impact** - What breaks as a result

### Bug Severity Levels
- 🔴 **CRITICAL** - App crashes or completely broken feature
- 🟠 **MAJOR** - Feature doesn't work at all
- 🟡 **MEDIUM** - Feature partially broken or slow
- 🟢 **MINOR** - Edge case or performance issue

### Bug Numbers
Each bug is numbered #1-#27 for easy reference.

---

## 📝 KEY FILES IN PROJECT

### Main Application Code (What You'll Debug)
```
movies/views.py ..................... API endpoints (15 bugs)
movies/serializers.py ............... Data serialization (6 bugs)
movies/forms.py ..................... Search form (3 bugs)
movies/templates/ ................... HTML templates (3 bugs)
movies/models.py .................... Database models (1 bug)
```

### Configuration (Should be mostly clean)
```
moviedb/settings.py ................. Django config
moviedb/urls.py ..................... URL routing
movies/urls.py ....................... App URLs
movies/admin.py ..................... Admin configuration
```

### Data & Testing
```
load_sample_data.py ................. Populate database
test_endpoints.py ................... Test all endpoints
requirements.txt .................... Dependencies
```

---

## ⚡ COMMON DEBUGGING WORKFLOWS

### Workflow 1: API Returns Wrong Data
1. Check `BUGS_GUIDE.md` for serializer bugs (#2-#6)
2. Verify serializer has all needed fields
3. Check if data is actually missing or just not serialized
4. Look for missing foreign key associations

### Workflow 2: Search Doesn't Work
1. Check `BUGS_GUIDE.md` for search bugs (#8, #14, #17)
2. Look in `views.py` at `movie_search_api()` function
3. Check filter() call - is it exact or partial match?
4. Verify error handling and response format

### Workflow 3: API Crashes with 500 Error
1. Check `BUGS_GUIDE.md` for exception handling bugs (#7, #21)
2. Look for `.get()` calls without try-except
3. Check for type mismatches in comparisons
4. Look for invalid ORM field names

### Workflow 4: Template Doesn't Render
1. Check `BUGS_GUIDE.md` for template bugs (#25-#27)
2. Check template variable access syntax
3. Verify fields exist in models
4. Check for incorrect queryset access

---

## 📖 READING RECOMMENDATIONS

### By Experience Level

**Beginner Django:**
1. QUICK_START.md
2. Django Skills.md
3. DJANGO CheatSheet.md
4. README.md
5. BUGS_GUIDE.md

**Intermediate Django:**
1. QUICK_START.md
2. PROJECT_SUMMARY.md
3. ARCHITECTURE_BUGS.md
4. BUGS_GUIDE.md

**Advanced / HackerRank Prep:**
1. QUICK_START.md
2. BUGS_GUIDE.md (scan for relevant bugs)
3. Code review - find and fix bugs
4. ARCHITECTURE_BUGS.md (verify understanding)

---

## 💡 DEBUGGING TIPS

### Before Reading BUGS_GUIDE.md
- Try to fix bugs yourself first
- Read error messages carefully
- Test one endpoint at a time
- Use curl or browser to test API

### While Debugging
- Modify ONE thing at a time
- Test after each fix
- Document what you changed
- Understand WHY it was wrong

### After Fixing Bugs
- Run `python test_endpoints.py`
- Verify all endpoints work
- Check both happy path and error cases
- Review code quality of fixes

---

## 🔗 CROSS-REFERENCES

### Django Concepts Used
| Concept | File | Bug Numbers |
|---------|------|-------------|
| ORM Queries | views.py | #7, #8, #12, #13, #14, #17 |
| Serializers | serializers.py | #2, #4, #5, #6 |
| Forms | forms.py | #22, #23, #24 |
| Templates | templates/*.html | #25, #26, #27 |
| Error Handling | views.py | #7, #10, #20, #21 |
| REST APIs | views.py | #10, #11, #18, #19, #20 |
| Models | models.py | #1 |

### HackerRank Skills Tested
| Skill | Related Bugs |
|-------|-------------|
| Model/ORM | #1, #7, #8, #12, #13, #14, #17 |
| Views | #7, #8, #10, #11, #12, #13, #14, #15, #16, #17, #18, #19, #20, #21 |
| Serializers | #2, #4, #5, #6, #11, #15, #18 |
| Forms | #22, #23, #24 |
| Templates | #25, #26, #27 |
| URLs | (None - URL config is clean) |
| REST APIs | #10, #11, #18, #19, #20 |

---

## ❓ FAQ

**Q: Where do I start?**
A: Read QUICK_START.md, get the app running, then run test_endpoints.py

**Q: Can I see the bugs before debugging?**
A: Yes, read BUGS_GUIDE.md, but you'll learn more by finding them yourself first!

**Q: Which file has the most bugs?**
A: views.py (15 bugs) - especially the search functions

**Q: How long should debugging take?**
A: 30-60 minutes depending on Django experience

**Q: Are these similar to real HackerRank bugs?**
A: Yes! These are modeled on common bugs HackerRank tests

**Q: What if I get stuck?**
A: Read ARCHITECTURE_BUGS.md for visual help, then BUGS_GUIDE.md for answers

---

## 📋 CHECKLIST: Have You...

- [ ] Read QUICK_START.md?
- [ ] Successfully set up the app?
- [ ] Run the app server?
- [ ] Loaded sample data?
- [ ] Run test_endpoints.py?
- [ ] Identified failing endpoints?
- [ ] Read ARCHITECTURE_BUGS.md?
- [ ] Attempted to debug?
- [ ] Used BUGS_GUIDE.md as reference?
- [ ] Fixed all 27 bugs?
- [ ] Tested all endpoints pass?
- [ ] Understood why each bug was wrong?

---

## 🏆 Success Criteria

You've completed the debugging challenge when:
✓ All endpoints return 200/201/204 (appropriate status)
✓ Search works with partial matches
✓ API responses are properly serialized JSON
✓ No 500 errors on valid requests (404 when needed)
✓ All templates render without errors
✓ Forms validate correctly
✓ You can explain what was wrong in each bug

---

**Ready? Start with QUICK_START.md!** 🚀

Good luck with your Amazon OA preparation! 💪
