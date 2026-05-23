from rest_framework import serializers
from .models import Movie, Actor, Review, Genre, Watchlist


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'name', 'bio', 'birth_date', 'profile_image']


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'description']


class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Review
        # BUG
        fields = ['movie', 'rating', 'comment', 'username']


class MovieListSerializer(serializers.ModelSerializer):
    """Serializer for movie list view - lighter weight"""
    genres = GenreSerializer(many=True, read_only=True)
    # BUG
    cast = ActorSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'rating', 'poster_url', 'release_date', 'genres', 'cast', 'average_rating']
    
    def get_average_rating(self, obj):
        # BUG
        reviews = obj.reviews.all()
        if reviews.exists():
            return sum([r.rating for r in reviews]) / len(reviews)
        return 0


class MovieDetailSerializer(serializers.ModelSerializer):
    """Serializer for movie detail view"""
    genres = GenreSerializer(many=True, read_only=True)
    cast = ActorSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    review_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'description', 'release_date', 'rating', 
                  'director', 'runtime', 'genres', 'cast', 'reviews', 'review_count', 'poster_url']
    
    def get_review_count(self, obj):
        # BUG
        return len(obj.reviews.all())


class MovieCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating movies"""
    genres = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(),
        many=True
    )
    cast = serializers.PrimaryKeyRelatedField(
        queryset=Actor.objects.all(),
        many=True
    )
    
    class Meta:
        model = Movie
        # BUG
        fields = ['title', 'description', 'release_date', 'rating', 'runtime', 'genres', 'cast', 'poster_url']


class WatchlistSerializer(serializers.ModelSerializer):
    movies = MovieListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Watchlist
        fields = ['id', 'user', 'movies', 'created_at']
