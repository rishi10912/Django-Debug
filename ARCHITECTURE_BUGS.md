# Application Architecture & Bug Locations

## Request Flow Diagram

```
User Request
    ↓
    └─→ Django URL Router (urls.py)
         ↓
         └─→ View Function (views.py) ⚠️ MANY BUGS HERE
              ↓
              ├─→ ORM Query (models.py)
              │   ├─ filter() ⚠️ BUGS: Wrong lookups, type mismatches
              │   ├─ get() ⚠️ BUGS: No exception handling
              │   └─ all() ⚠️ BUGS: Using len() instead of count()
              │
              ├─→ Serializer (serializers.py) ⚠️ BUGS HERE
              │   ├─ Validate data
              │   ├─ Convert model → JSON ⚠️ BUGS: Missing fields, division by zero
              │   └─ Check required fields ⚠️ BUGS: Missing 'director'
              │
              └─→ Response (JSON) ⚠️ BUGS: Wrong status codes, raw objects

Template Rendering
    ↓
    └─→ Template Engine (templates/*.html) ⚠️ BUGS HERE
         ├─ Access context variables
         ├─ Loop through querysets ⚠️ BUGS: Incorrect access patterns
         └─ Render HTML ⚠️ BUGS: Non-existent fields
```

---

## Bug Hotspots

### 🔴 CRITICAL - Search API (views.py, line ~85)
```
User searches for "Matrix"
         ↓
views.movie_search_api()  ← BUG: Using exact match filter
         ↓
Movie.objects.filter(title__iexact="Matrix")  ← BUG: Should be icontains
         ↓
Result: [] (empty, no matches!)
```

### 🔴 CRITICAL - Serialization (views.py, line ~70)
```
Movie objects in queryset
         ↓
return Response(movies, status=...)  ← BUG: Can't serialize Movie objects
         ↓
Error: "Object of type Movie is not JSON serializable"
```

### 🟠 MAJOR - Missing Error Handling (views.py, line ~50)
```
User requests GET /api/v1/movies/9999/
         ↓
Movie.objects.get(id=9999)  ← BUG: No try-except
         ↓
Movie.DoesNotExist exception
         ↓
Server returns 500 (should be 404)
```

### 🟡 MEDIUM - Serializer Missing Fields (serializers.py, line ~25)
```
ReviewSerializer doesn't include 'id', 'created_at'
         ↓
API Response missing important data
         ↓
Frontend can't track reviews properly
```

### 🟡 MEDIUM - Query Inefficiency (serializers.py, line ~40)
```
For each movie, count reviews:
len(obj.reviews.all())  ← BUG: Loads ALL reviews into memory
         ↓
obj.reviews.count()  ← CORRECT: Uses SQL COUNT
         ↓
Performance impact: Huge with many reviews
```

### 🟢 MINOR - Form Validation (forms.py, line ~10)
```
User searches for "The Lord of the Rings: The Fellowship of the Ring"
         ↓
max_length=20  ← BUG: Too short!
         ↓
Form rejects valid title
```

---

## Model Relationships

```
User (Django built-in)
  ↓ OneToOne
  └─→ Watchlist
       ↓ ManyToMany
       └─→ Movie

Review
  ├─ ForeignKey → Movie (CASCADE delete)
  └─ ForeignKey → User (CASCADE delete)

Movie
  ├─ ManyToMany → Genre
  ├─ ManyToMany → Actor
  └─ OneToMany ← Review

Genre
  └─ ManyToMany ← Movie

Actor
  └─ ManyToMany ← Movie
```

---

## API Endpoint Map

```
/api/
├── v1/
│   ├── movies/
│   │   ├── GET   ✓ Works (lists all)
│   │   ├── POST  ✗ Wrong status code (200 not 201)
│   │   └── /{id}/
│   │       ├── GET    ✗ Crashes on invalid ID
│   │       ├── PUT    ✓ Mostly works
│   │       ├── DELETE ✗ Wrong status code (200 not 204)
│   │       └── /reviews/
│   │           └── POST ✗ Missing movie/user association
│   │
│   ├── search/
│   │   ├── GET ✗ MAJOR BUGS:
│   │   │   ├─ Exact match instead of partial
│   │   │   ├─ Type mismatch with min_rating
│   │   │   ├─ Invalid field in order_by
│   │   │   └─ Returns raw model objects
│   │   │
│   │   ├── /genre/
│   │   │   └── GET ✗ Type mismatch, returns raw objects
│   │   │
│   │   └── /actor/
│   │       └── GET ✗ Exact match, returns raw objects
│   │
│   └── stats/
│       └── GET ✗ Division by zero crash
│
└── /search/ (Template view)
    └── GET ✗ Search uses exact match, max_length too small
```

---

## Database Query Bug Patterns

### Pattern 1: Too Strict Filtering
```python
# WRONG - Only exact title match
Movie.objects.filter(title="The Matrix")

# CORRECT - Partial, case-insensitive match
Movie.objects.filter(title__icontains="Matrix")
```

### Pattern 2: No Error Handling
```python
# WRONG - Crashes if movie doesn't exist
movie = Movie.objects.get(id=123)

# CORRECT - Graceful 404
movie = Movie.objects.get(id=123)  # Wrap in try-except
# OR
from django.shortcuts import get_object_or_404
movie = get_object_or_404(Movie, id=123)
```

### Pattern 3: N+1 Query Problem
```python
# WRONG - Multiple DB queries
for movie in Movie.objects.all():
    len(movie.reviews.all())  # Query per movie!

# CORRECT - Single query
movies = Movie.objects.prefetch_related('reviews')
for movie in movies:
    movie.reviews.count()  # Pre-cached
```

### Pattern 4: Type Mismatch
```python
# WRONG - min_rating from query params is string
min_rating = request.query_params.get('min_rating', 0)
Movie.objects.filter(rating__gte=min_rating)  # String vs Float

# CORRECT - Type conversion
min_rating = float(request.query_params.get('min_rating', 0))
Movie.objects.filter(rating__gte=min_rating)
```

### Pattern 5: Raw Model in Response
```python
# WRONG - Can't serialize Django model
return Response(movie)

# CORRECT - Use serializer
serializer = MovieSerializer(movie)
return Response(serializer.data)
```

---

## Serializer Data Flow Bug

```
Input JSON:
{
  "title": "New Movie",
  "description": "...",
  "director": "John Doe",  ← NOT in serializer fields!
  "rating": 8.5,
  "genres": [1],
  "cast": [1]
}
        ↓
MovieCreateUpdateSerializer
  - Validates all fields
  - Missing 'director' field
  - director value is IGNORED
        ↓
saved() is called
  - Movie created without director ← BUG!
        ↓
Output: Movie without director field
```

---

## Template Bug Example

```django
<!-- WRONG - movie.rating is float, not object -->
<p>{{ movie.rating.stars }}</p>

<!-- CORRECT -->
<p>{{ movie.rating }}</p>

<!-- WRONG - Only shows one genre -->
<p>{{ movie.genres.all.first.name }}</p>

<!-- CORRECT -->
{% for genre in movie.genres.all %}
  <span>{{ genre.name }}</span>
{% endfor %}
```

---

## HTTP Status Code Bugs

```
Scenario          Expected    Actual Bug
─────────────────────────────────────────
Create movie      201        200 ← WRONG
Delete movie      204        200 ← WRONG
Get movie         404        500 ← WRONG (should catch exception)
Forbidden         403        500 ← Missing permission check
```

---

## Data Validation Bug Chain

```
Form: MovieSearchForm
  ├─ max_length=20 ← BUG: Too restrictive
  ├─ clean_search_term() ← BUG: Not stripping whitespace
  └─ Missing min_rating field
           ↓
API: movie_search_api()
  ├─ Exact match filter ← BUG
  ├─ No type conversion ← BUG
  └─ Raw model response ← BUG
           ↓
Serializer: MovieListSerializer
  ├─ N+1 query problem ← BUG
  ├─ Missing review_count calculation
  └─ No error handling
           ↓
Response: JSON
  └─ Invalid/incomplete data
```

---

## Common Bug Fixes Quick Reference

| Bug Type | View | Serializer | Form | Template |
|----------|------|-----------|------|----------|
| Type Mismatch | ✓ | - | ✓ | - |
| Missing Fields | - | ✓ | - | - |
| Query Too Strict | ✓ | - | - | - |
| N+1 Queries | ✓ | ✓ | - | - |
| Wrong Status | ✓ | - | - | - |
| No Error Handle | ✓ | - | - | ✓ |
| Raw Model | ✓ | - | - | - |
| Template Access | - | - | - | ✓ |

---

## Debugging Flow Chart

```
User reports bug
    ↓
Check error message
    ├─ "Object X not found" → Check model lookups (views.py)
    ├─ "Not JSON serializable" → Check Response format (views.py)
    ├─ "Type error" → Check type conversion (views.py)
    ├─ "Field not found" → Check serializer fields (serializers.py)
    ├─ "SQL error" → Check ORM query (views.py)
    ├─ "Template error" → Check variable access (templates)
    └─ "Validation error" → Check form/serializer validation
         ↓
Fix the bug
    ↓
Test endpoint
    ↓
Verify response format, status code, data completeness
         ↓
Move to next bug!
```

---

Good luck with your debugging! Use this diagram to understand the flow and locate bugs! 🎯
