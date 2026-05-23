# DEBUGGING GUIDE - All Bugs Listed

This guide lists ALL the bugs intentionally inserted into the application. Use this after you've tried to debug on your own!

## BUG SEVERITY LEVELS
- 🔴 **CRITICAL**: App crashes or won't run
- 🟠 **MAJOR**: Feature completely broken
- 🟡 **MEDIUM**: Feature partially broken
- 🟢 **MINOR**: Edge case or performance issue

---

## BUGS BY FILE

### 1. movies/models.py

#### Bug #1: Float Field Type Mismatch 🟡
**Location**: Movie model, `rating` field
```python
# WRONG
rating = models.FloatField(default=0.0)

# SHOULD BE
rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
```
**Reason**: FloatField can have precision issues in databases. DecimalField is better for ratings.
**Impact**: Rating calculations might be inaccurate.

---

### 2. movies/serializers.py

#### Bug #2: Missing Serializer Fields 🟡
**Location**: ReviewSerializer, fields tuple
```python
# WRONG
fields = ['movie', 'rating', 'comment', 'username']

# SHOULD BE
fields = ['id', 'movie', 'rating', 'comment', 'username', 'created_at']
```
**Reason**: Clients need ID and timestamp for proper data handling.
**Impact**: Frontend can't properly track or manage reviews.

#### Bug #3: Inefficient Serialization 🟡
**Location**: MovieListSerializer
```python
# WRONG - Includes full nested actor data
cast = ActorSerializer(many=True, read_only=True)

# SHOULD BE - Use IDs for list view
cast = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
```
**Reason**: List view should be lightweight. Full data should only be in detail view.
**Impact**: Slow API responses when listing many movies.

#### Bug #4: Division by Zero 🔴
**Location**: MovieListSerializer.get_average_rating()
```python
# WRONG
if reviews.exists():
    return sum([r.rating for r in reviews]) / len(reviews)

# SHOULD BE
if reviews.count() > 0:
    return sum([r.rating for r in reviews]) / reviews.count()
# OR better yet:
from django.db.models import Avg
return reviews.aggregate(Avg('rating'))['rating__avg'] or 0
```
**Reason**: Current code uses len() which is inefficient; also doesn't handle empty case.
**Impact**: API crashes if no reviews.

#### Bug #5: N+1 Query Problem 🟡
**Location**: MovieDetailSerializer.get_review_count()
```python
# WRONG - Executes separate query for each movie
return len(obj.reviews.all())

# SHOULD BE - Use count() for efficiency
return obj.reviews.count()
```
**Reason**: len() forces full queryset evaluation; count() uses SQL COUNT.
**Impact**: Major performance degradation with many movies.

#### Bug #6: Missing Serializer Field 🔴
**Location**: MovieCreateUpdateSerializer, fields tuple
```python
# WRONG
fields = ['title', 'description', 'release_date', 'rating', 'runtime', 'genres', 'cast', 'poster_url']

# SHOULD BE
fields = ['title', 'description', 'release_date', 'rating', 'director', 'runtime', 'genres', 'cast', 'poster_url']
```
**Reason**: 'director' is a required Movie model field but missing from serializer.
**Impact**: Can't create movies via API; director field ignored.

---

### 3. movies/views.py (MOST BUGS HERE)

#### Bug #7: No Error Handling for DoesNotExist 🔴
**Location**: movie_detail (template view)
```python
# WRONG
movie = Movie.objects.get(id=movie_id)  # Crashes if not found

# SHOULD BE
from django.shortcuts import get_object_or_404
movie = get_object_or_404(Movie, id=movie_id)
```
**Reason**: .get() raises Movie.DoesNotExist exception if not found.
**Impact**: App crashes with 500 error; should return 404.

#### Bug #8: Exact Match Instead of Partial Search 🟠
**Location**: movie_search (template view)
```python
# WRONG - Only finds exact matches
movies = Movie.objects.filter(title=search_term)

# SHOULD BE - Case-insensitive partial match
movies = Movie.objects.filter(
    Q(title__icontains=search_term) |
    Q(description__icontains=search_term) |
    Q(director__icontains=search_term)
)
```
**Reason**: Users expect partial matching (e.g., "Matrix" finds "The Matrix").
**Impact**: Search returns 0 results unless exact title match.

#### Bug #9: Using len() on Queryset 🟡
**Location**: movie_search (template view)
```python
# WRONG
'movie_count': len(movies)

# SHOULD BE
'movie_count': movies.count()
```
**Reason**: len() forces full queryset into memory; count() uses SQL COUNT.
**Impact**: Slow performance with large result sets.

#### Bug #10: Wrong HTTP Status Code 🟠
**Location**: movie_list_api, POST response
```python
# WRONG - Creation should return 201
return Response(serializer.data, status=status.HTTP_200_OK)

# SHOULD BE
return Response(serializer.data, status=status.HTTP_201_CREATED)
```
**Reason**: HTTP 201 Created is the correct status for successful resource creation.
**Impact**: REST API clients can't properly detect creation vs retrieval.

#### Bug #11: Returning Model Instead of Serialized Data 🔴
**Location**: movie_search_api
```python
# WRONG - Movie objects aren't JSON serializable
return Response(movies, status=status.HTTP_200_OK)

# SHOULD BE
serializer = MovieListSerializer(movies, many=True)
return Response(serializer.data, status=status.HTTP_200_OK)
```
**Reason**: Django models can't be directly converted to JSON.
**Impact**: API crashes with "Object of type Movie is not JSON serializable".

#### Bug #12: Type Mismatch in Query 🟠
**Location**: movie_search_api
```python
# WRONG - min_rating is string from query params
min_rating = request.query_params.get('min_rating', 0)
movies = movies.filter(rating__gte=min_rating)  # String vs Float

# SHOULD BE
try:
    min_rating = float(request.query_params.get('min_rating', 0))
    movies = movies.filter(rating__gte=min_rating)
except ValueError:
    pass
```
**Reason**: Query parameters are strings; must convert to proper types.
**Impact**: Filtering by rating fails or gives wrong results.

#### Bug #13: Invalid Order Field 🔴
**Location**: movie_search_api
```python
# WRONG - 'unknown_field' doesn't exist in Movie model
movies = movies.order_by('unknown_field')

# SHOULD BE
movies = movies.order_by('title')  # Or other valid field
```
**Reason**: OrderBy requires valid model fields.
**Impact**: API crashes with "Unknown field name 'unknown_field'".

#### Bug #14: Only Exact Title Search 🟠
**Location**: movie_search_api
```python
# WRONG - Uses iexact (case-insensitive exact match)
movies = Movie.objects.filter(title__iexact=search_term)

# SHOULD BE - Use icontains for partial matching
movies = Movie.objects.filter(title__icontains=search_term)
```
**Reason**: Users expect substring matching, not exact match.
**Impact**: Search returns no results for most queries.

#### Bug #15: Wrong Response Format for Reviews 🟡
**Location**: add_review
```python
# WRONG - Review needs movie and user associations
serializer.save()

# SHOULD BE
serializer.save(movie=movie, user=request.user)
```
**Reason**: Foreign keys must be explicitly set.
**Impact**: Reviews saved without movie or user reference.

#### Bug #16: Type Mismatch in Genre Filter 🟠
**Location**: search_by_genre
```python
# WRONG - genre_id is string, needs to be int
genre_id = request.query_params.get('genre_id')
movies = Movie.objects.filter(genres__id=genre_id)

# SHOULD BE
try:
    genre_id = int(request.query_params.get('genre_id'))
    movies = Movie.objects.filter(genres__id=genre_id)
except (ValueError, TypeError):
    return Response({'error': 'Invalid genre_id'}, status=status.HTTP_400_BAD_REQUEST)
```
**Reason**: Query parameters are strings.
**Impact**: Genre filter doesn't work.

#### Bug #17: Exact Actor Name Match 🟠
**Location**: search_by_actor
```python
# WRONG - Exact match only
actors = Actor.objects.filter(name=actor_name)

# SHOULD BE - Case-insensitive partial match
actors = Actor.objects.filter(name__icontains=actor_name)
```
**Reason**: Users expect partial name matching.
**Impact**: Actor search fails for partial names.

#### Bug #18: Raw Model in Response 🔴
**Location**: search_by_genre and search_by_actor
```python
# WRONG - Can't serialize Movie model directly
return Response(movies, status=status.HTTP_200_OK)

# SHOULD BE
serializer = MovieListSerializer(movies, many=True)
return Response(serializer.data, status=status.HTTP_200_OK)
```
**Reason**: Django models aren't JSON serializable.
**Impact**: API crashes with serialization error.

#### Bug #19: Division by Zero Crash 🔴
**Location**: movie_stats
```python
# WRONG - No handling for None result
avg_rating = Movie.objects.aggregate(Avg('rating'))['rating__avg']

# SHOULD BE
result = Movie.objects.aggregate(Avg('rating'))
avg_rating = result['rating__avg'] or 0.0
```
**Reason**: If no movies, aggregate returns None which breaks calculations.
**Impact**: Stats endpoint crashes if database is empty.

#### Bug #20: Wrong Status Code for Deletion 🟡
**Location**: movie_detail_api DELETE
```python
# WRONG
return Response({'message': 'Movie deleted'}, status=status.HTTP_200_OK)

# SHOULD BE
return Response(status=status.HTTP_204_NO_CONTENT)
```
**Reason**: HTTP 204 No Content is standard for successful deletion.
**Impact**: REST clients expect 204, not 200, for proper semantics.

#### Bug #21: No Exception Handling in Detail API 🔴
**Location**: movie_detail_api
```python
# WRONG - Crashes if movie_id doesn't exist
movie = Movie.objects.get(id=movie_id)

# SHOULD BE
try:
    movie = Movie.objects.get(id=movie_id)
except Movie.DoesNotExist:
    return Response(
        {'error': 'Movie not found'},
        status=status.HTTP_404_NOT_FOUND
    )
```
**Reason**: .get() raises exception for missing records.
**Impact**: Returns 500 instead of 404.

---

### 4. movies/forms.py

#### Bug #22: max_length Too Restrictive 🟡
**Location**: MovieSearchForm, search_term field
```python
# WRONG - Movie titles can be longer than 20 chars
max_length=20

# SHOULD BE
max_length=300  # Match the Model's max_length
```
**Reason**: Many movie titles are longer than 20 characters.
**Impact**: Form won't accept valid movie titles.

#### Bug #23: Not Stripping Whitespace 🟡
**Location**: MovieSearchForm.clean_search_term()
```python
# WRONG
return search_term

# SHOULD BE
return search_term.strip() if search_term else ''
```
**Reason**: Spaces around search terms cause incorrect matching.
**Impact**: " Matrix " won't find "Matrix".

#### Bug #24: Missing Form Field 🟡
**Location**: MovieSearchForm
```python
# Missing min_rating field that API expects
# SHOULD ADD
min_rating = forms.FloatField(
    required=False,
    min_value=0.0,
    max_value=10.0
)
```
**Reason**: Form should include all filter options available in API.
**Impact**: Frontend search can't filter by rating.

---

### 5. movies/templates/movies/movie_list.html

#### Bug #25: Accessing Non-Existent Field 🔴
**Location**: movie.rating.stars
```html
<!-- WRONG -->
<div class="movie-rating">Rating: {{ movie.rating.stars }} / 10</div>

<!-- SHOULD BE -->
<div class="movie-rating">Rating: {{ movie.rating }} / 10</div>
```
**Reason**: movie.rating is a float, not an object with a .stars attribute.
**Impact**: Template renders nothing for rating; shows empty.

---

### 6. movies/templates/movies/movie_detail.html

#### Bug #26: Incorrect Many-to-Many Access 🟡
**Location**: movie.genres display
```html
<!-- WRONG -->
<p>{{ movie.genres.all.first.name }}</p>

<!-- SHOULD BE -->
{% for genre in movie.genres.all %}
    <p>- {{ genre.name }}</p>
{% empty %}
    <p>No genres available</p>
{% endfor %}
```
**Reason**: .all returns queryset; .first returns object, but syntax is wrong.
**Impact**: Only shows one genre instead of all; syntax error.

---

### 7. movies/templates/movies/movie_search.html

#### Bug #27: Hard-Coded Value Instead of Dynamic 🟡
**Location**: Movie count message
```html
<!-- WRONG -->
<p>Try searching for something else. We have 10 movies in our database.</p>

<!-- SHOULD BE -->
{% comment %}First get total count in view context{% endcomment %}
<p>Try searching for something else. We have {{ total_movies }} movies in our database.</p>
```
**Reason**: Database might not have exactly 10 movies.
**Impact**: Misleading message to users.

---

## SUMMARY BY CATEGORY

### ORM/Query Bugs (Most Common in HackerRank)
- Bug #7: No error handling for .get()
- Bug #8: Exact match instead of partial
- Bug #12: Type mismatch in filtering
- Bug #13: Invalid field in order_by()
- Bug #16: Type mismatch with genre_id
- Bug #17: Exact actor name match
- Bug #21: No exception handling in API

### Serialization Bugs
- Bug #2: Missing fields in serializer
- Bug #4: Division by zero in get_average_rating()
- Bug #5: N+1 query with len()
- Bug #6: Missing 'director' field
- Bug #11: Raw model in Response
- Bug #18: Raw model in Response
- Bug #19: Division by zero in stats

### HTTP/API Bugs
- Bug #10: Wrong status code (200 vs 201)
- Bug #20: Wrong status code (200 vs 204)

### Form Bugs
- Bug #22: max_length too restrictive
- Bug #23: Not trimming whitespace
- Bug #24: Missing form field

### Template Bugs
- Bug #25: Accessing non-existent field
- Bug #26: Incorrect queryset access
- Bug #27: Hard-coded value

---

## TESTING CHECKLIST

- [ ] Search with partial string ("Matrix" finds movies)
- [ ] Search returns correct number of results
- [ ] Can create movie via API (201 status)
- [ ] Can get movie details without crash (404 if not found)
- [ ] Can delete movie (204 status)
- [ ] Can add review to movie
- [ ] Can search by genre
- [ ] Can search by actor
- [ ] Stats endpoint doesn't crash with no movies
- [ ] Templates render without errors
- [ ] All foreign key relationships work
- [ ] Pagination works if implemented
- [ ] All serializer fields present
- [ ] No N+1 query problems

---

**Total Bugs**: 27 intentional bugs to find and fix!

Good luck debugging! 🚀
