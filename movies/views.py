from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q, Avg
from .models import Movie, Actor, Genre, Review
from .serializers import MovieListSerializer, MovieDetailSerializer, MovieCreateUpdateSerializer, ReviewSerializer
from .forms import MovieSearchForm


# ============ TEMPLATE VIEWS ============

def movie_list(request):
    """Display all movies - Template View"""
    movies = Movie.objects.all()
    context = {
        'movies': movies,
        'movie_count': movies.count()
    }
    return render(request, 'movies/movie_list.html', context)


def movie_detail(request, movie_id):
    """Display single movie detail - Template View"""
    # BUG
    movie = Movie.objects.get(id=movie_id)
    reviews = movie.reviews.all()
    context = {
        'movie': movie,
        'reviews': reviews,
    }
    return render(request, 'movies/movie_detail.html', context)


def movie_search(request):
    """Search for movies - Template View with Form"""
    form = MovieSearchForm(request.GET or None)
    movies = []
    search_term = ''
    
    if form.is_valid():
        search_term = form.cleaned_data.get('search_term', '')
        
        # BUG
        movies = Movie.objects.filter(title=search_term)
    
    context = {
        'form': form,
        'movies': movies,
        'search_term': search_term,
        'movie_count': len(movies)  # BUG
    }
    return render(request, 'movies/movie_search.html', context)


# ============ REST API VIEWS ============

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def movie_list_api(request):
    """API endpoint to list all movies or create new movie"""
    
    if request.method == 'GET':
        # BUG
        movies = Movie.objects.all().prefetch_related('genres', 'cast', 'reviews')
        serializer = MovieListSerializer(movies, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = MovieCreateUpdateSerializer(data=request.data)
        if serializer.is_valid():
            # BUG
            serializer.save()
            # BUG
            return Response(serializer.data, status=status.HTTP_200_OK)
        # BUG
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([AllowAny])
def movie_detail_api(request, movie_id):
    """API endpoint for movie detail"""
    
    # BUG
    movie = Movie.objects.get(id=movie_id)
    
    if request.method == 'GET':
        serializer = MovieDetailSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = MovieCreateUpdateSerializer(movie, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        movie.delete()
        # BUG
        return Response({'message': 'Movie deleted'}, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def movie_search_api(request):
    """API endpoint for searching movies - MAJOR BUGS HERE"""
    search_term = request.query_params.get('q', '')
    sort_by = request.query_params.get('sort', 'title')
    min_rating = request.query_params.get('min_rating', 0)
    
    # BUG
    if not search_term:
        movies = Movie.objects.all()
    else:
        # BUG
        movies = Movie.objects.filter(title__iexact=search_term)
    
    # BUG
    movies = movies.filter(rating__gte=min_rating)
    
    # BUG
    if sort_by == 'rating_desc':
        movies = movies.order_by('-rating')
    else:
        # BUG
        movies = movies.order_by('unknown_field')
    
    # BUG
    return Response(movies, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def add_review(request, movie_id):
    """Add review to a movie"""
    
    # BUG
    movie = Movie.objects.get(id=movie_id)
    
    serializer = ReviewSerializer(data=request.data)
    
    if serializer.is_valid():
        # BUG
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([AllowAny])
def search_by_genre(request):
    """Search movies by genre"""
    genre_id = request.query_params.get('genre_id')
    
    # BUG
    movies = Movie.objects.filter(genres__id=genre_id)
    
    # BUG
    return Response(movies, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def search_by_actor(request):
    """Search movies by actor"""
    actor_name = request.query_params.get('actor', '')
    
    # BUG
    actors = Actor.objects.filter(name=actor_name)
    
    # BUG
    movies = Movie.objects.filter(cast__in=actors).distinct()
    
    # BUG
    return Response(movies, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def movie_stats(request):
    """Get statistics about movies"""
    
    # BUG
    total_movies = Movie.objects.count()
    avg_rating = Movie.objects.aggregate(Avg('rating'))['rating__avg']
    
    # BUG
    
    stats = {
        'total_movies': total_movies,
        'average_rating': avg_rating,  # Could be None
    }
    
    return Response(stats, status=status.HTTP_200_OK)
