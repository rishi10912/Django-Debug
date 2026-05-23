# ⚡ QUICK START - 5 MINUTES

## Setup (Copy & Paste)
```bash
cd moviedb_app
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py shell < load_sample_data.py
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/api/v1/movies/**

---

## Test the Bugs

In another terminal:
```bash
python test_endpoints.py
```

You'll see failures - these are the 27 bugs to find and fix!

---

## Bug Locations (In Order of Difficulty)

| File | Bugs | Focus |
|------|------|-------|
| `movies/views.py` | 15 | Search endpoints especially |
| `movies/serializers.py` | 6 | Missing fields, type errors |
| `movies/forms.py` | 3 | Form validation |
| `templates/` | 3 | HTML rendering |

---

## Quick API Testing

```bash
# These should work but some have bugs:
curl http://127.0.0.1:8000/api/v1/movies/
curl "http://127.0.0.1:8000/api/v1/search/?q=Matrix"
curl "http://127.0.0.1:8000/api/v1/search/actor/?actor=Keanu"
```

---

## Common Issues to Look For

- 🔴 Exact match instead of partial search
- 🔴 Raw Django models in API responses (not serialized)
- 🔴 No error handling for .get() queries
- 🔴 Type mismatches in query parameters
- 🔴 N+1 query problems (len() instead of count())
- 🔴 Division by zero errors
- 🔴 Wrong HTTP status codes

---

## Next Steps

1. Run test script to see failures
2. Pick one failing test
3. Check the view/serializer code mentioned in error
4. Reference [BUGS_GUIDE.md](BUGS_GUIDE.md) if stuck
5. Fix, test, repeat

---

**Need more details?** See [README.md](README.md) for full documentation.
