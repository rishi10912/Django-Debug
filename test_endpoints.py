"""
Quick Test Script - Run after server is running
python test_endpoints.py (in a separate terminal after running: python manage.py runserver)

Or run individual curl commands to test endpoints
"""

import requests
import json

BASE_URL = 'http://127.0.0.1:8000/api'

def test_endpoint(name, method, endpoint, data=None, params=None):
    """Test an endpoint and report results"""
    url = f"{BASE_URL}{endpoint}"
    try:
        if method == 'GET':
            response = requests.get(url, params=params)
        elif method == 'POST':
            response = requests.post(url, json=data, headers={'Content-Type': 'application/json'})
        elif method == 'PUT':
            response = requests.put(url, json=data)
        elif method == 'DELETE':
            response = requests.delete(url)
        
        status = '✓' if 200 <= response.status_code < 300 else '✗'
        print(f"{status} [{response.status_code}] {name}")
        
        # Try to print response for debugging
        try:
            resp_json = response.json()
            if isinstance(resp_json, dict) and 'detail' in resp_json:
                print(f"   Error: {resp_json['detail']}")
            elif isinstance(resp_json, dict) and 'error' in resp_json:
                print(f"   Error: {resp_json['error']}")
        except:
            pass
            
        return response.status_code
    except requests.exceptions.ConnectionError:
        print(f"✗ CANNOT CONNECT - Make sure server is running: python manage.py runserver")
        return None
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return None


print("="*60)
print("MOVIE DATABASE - ENDPOINT TESTS")
print("="*60)
print("\nTesting API endpoints for bugs...\n")

print("📋 LIST ENDPOINTS:")
test_endpoint("GET all movies", 'GET', '/v1/movies/')
test_endpoint("GET movie #1 details", 'GET', '/v1/movies/1/')
test_endpoint("GET stats", 'GET', '/v1/stats/')

print("\n🔍 SEARCH ENDPOINTS (MAIN BUG AREA):")
test_endpoint("Search by title 'Matrix'", 'GET', '/v1/search/', params={'q': 'Matrix'})
test_endpoint("Search with min rating 8.0", 'GET', '/v1/search/', params={'q': '', 'min_rating': 8.0})
test_endpoint("Search sorted by rating", 'GET', '/v1/search/', params={'sort': 'rating_desc'})
test_endpoint("Search by genre (id=1)", 'GET', '/v1/search/genre/', params={'genre_id': 1})
test_endpoint("Search by actor 'Keanu'", 'GET', '/v1/search/actor/', params={'actor': 'Keanu'})

print("\n✏️  CREATE/UPDATE/DELETE ENDPOINTS:")
test_endpoint("POST - Create new movie", 'POST', '/v1/movies/', data={
    "title": "Test Movie",
    "description": "A test",
    "release_date": "2024-01-01",
    "rating": 7.5,
    "director": "Test Director",
    "runtime": 120,
    "genres": [],
    "cast": []
})

print("\n💬 REVIEW ENDPOINTS:")
test_endpoint("POST - Add review to movie #1", 'POST', '/v1/movies/1/reviews/', data={
    "rating": 9,
    "comment": "Amazing movie!"
})

print("\n⚠️  ERROR HANDLING TESTS:")
test_endpoint("GET non-existent movie (should be 404)", 'GET', '/v1/movies/9999/')
test_endpoint("Search with invalid min_rating", 'GET', '/v1/search/', params={'q': '', 'min_rating': 'abc'})

print("\n" + "="*60)
print("INTERPRETATION GUIDE:")
print("="*60)
print("""
✓ Green checks = Working correctly
✗ Red X = Bug found!

Common issues to look for:
1. 500 errors = Exception in code (check logs)
2. Missing fields = Serializer bug
3. No results for search = ORM query bug
4. Wrong status code = HTTP status bug
5. Non-serializable object = Response format bug

Run: python manage.py runserver
Then: python test_endpoints.py
""")
