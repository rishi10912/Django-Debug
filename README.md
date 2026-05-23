# IMDB Movie Database - Buggy Django App

This is a deliberately buggy Django application designed to help you practice debugging for HackerRank-style assessments. The app is a movie database with search functionality, similar to IMDB.

## Setup Instructions

### 1. Create Virtual Environment
```bash
cd moviedb_app
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 5. Load Sample Data (Optional)
```bash
python manage.py shell < load_sample_data.py
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The app will be available at:
- **Frontend**: http://127.0.0.1:8000/api/movies/
- **Admin**: http://127.0.0.1:8000/admin/
- **Search**: http://127.0.0.1:8000/api/search/
- **API**: http://127.0.0.1:8000/api/v1/movies/

## Features (What Should Work)

1. **Movie List View** - Display all movies
2. **Movie Detail View** - Show single movie details with cast, genres, reviews
3. **Movie Search** - Search movies by title (Frontend)
4. **REST API Endpoints**:
   - GET /api/v1/movies/ - List all movies
   - POST /api/v1/movies/ - Create new movie
   - GET /api/v1/movies/{id}/ - Get movie detail
   - PUT /api/v1/movies/{id}/ - Update movie
   - DELETE /api/v1/movies/{id}/ - Delete movie
   - GET /api/v1/search/?q=... - Search movies
   - GET /api/v1/search/genre/?genre_id=... - Search by genre
   - GET /api/v1/search/actor/?actor=... - Search by actor
   - POST /api/v1/movies/{id}/reviews/ - Add review
   - GET /api/v1/stats/ - Get stats

## Bugs to Find and Fix

The app has been intentionally embedded with bugs commonly found in HackerRank debugging challenges. These include:

1. **ORM Query Bugs** - Incorrect use of Django ORM methods
2. **Search Feature Bugs** - Search not working correctly, using exact match instead of partial
3. **Serialization Bugs** - Returning model objects instead of serialized data
4. **Type Mismatch Bugs** - String vs Integer comparisons
5. **Missing Error Handling** - No try-except for database lookups
6. **Field Access Bugs** - Accessing non-existent fields or incorrect relationships
7. **API Response Bugs** - Incorrect status codes (200 instead of 201/204)
8. **Template Bugs** - Incorrect template variable access
9. **Form Validation Bugs** - Missing validation or incorrect constraints
10. **Performance Bugs** - Using len() on querysets instead of .count()

## Testing Endpoints

### Test Search API
```bash
# Should return movies with title containing "Matrix"
curl "http://127.0.0.1:8000/api/v1/search/?q=Matrix"

# Should return movies with rating >= 7.0
curl "http://127.0.0.1:8000/api/v1/search/?q=&min_rating=7.0"

# Should sort by rating descending
curl "http://127.0.0.1:8000/api/v1/search/?sort=rating_desc"
```

### Test Movie List API
```bash
curl http://127.0.0.1:8000/api/v1/movies/
```

### Test Movie Detail API
```bash
curl http://127.0.0.1:8000/api/v1/movies/1/
```

### Test Create Movie
```bash
curl -X POST http://127.0.0.1:8000/api/v1/movies/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Movie",
    "description": "A great movie",
    "release_date": "2024-01-01",
    "rating": 8.5,
    "director": "John Doe",
    "runtime": 120,
    "genres": [1],
    "cast": [1]
  }'
```

## Key Files to Review

- **movies/models.py** - Data models (Movie, Actor, Genre, Review)
- **movies/views.py** - API and template views (MAIN BUG LOCATION)
- **movies/serializers.py** - DRF serializers (SECONDARY BUG LOCATION)
- **movies/forms.py** - Search form
- **movies/templates/** - HTML templates
- **moviedb/settings.py** - Django configuration

## Tips for Debugging

1. **Read error messages carefully** - They often point to the exact bug
2. **Check the ORM chain** - URLs → Views → Serializers → Models
3. **Test endpoints individually** - Use curl or Postman
4. **Use Django shell** - `python manage.py shell` to test queries
5. **Check status codes** - Make sure correct HTTP codes are returned
6. **Validate data types** - String vs Integer comparisons
7. **Review template syntax** - Django templates have specific syntax

## Difficulty Levels

### Easy Bugs (Easy to spot)
- Incorrect HTTP status codes (200 vs 201)
- Missing try-except blocks
- Raw model objects in API responses

### Medium Bugs (Need ORM knowledge)
- Incorrect field lookups (exact vs icontains)
- Type mismatches in queries
- Missing serializer fields

### Hard Bugs (Logic errors)
- Search not matching partial strings
- Filtering not including all relevant fields
- Performance issues (len vs count)

---

**Good luck with your Amazon OA practice!** Remember to:
- Read error messages
- Test incrementally
- Understand the full request-response flow
- Check Django documentation for correct method usage
