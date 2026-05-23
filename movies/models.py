from django.db import models
from django.contrib.auth.models import User

class Genre(models.Model):
    """Movie Genre Model"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class Actor(models.Model):
    """Actor/Cast Member Model"""
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    profile_image = models.CharField(max_length=500, default='')
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']


class Movie(models.Model):
    """Movie Model"""
    title = models.CharField(max_length=300)
    description = models.TextField()
    release_date = models.DateField()
    rating = models.FloatField()  # BUG
    director = models.CharField(max_length=200)
    runtime = models.IntegerField(default=120)  # in minutes
    genres = models.ManyToManyField(Genre, related_name='movies')
    cast = models.ManyToManyField(Actor, related_name='movies')
    poster_url = models.CharField(max_length=500, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-release_date']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['director']),
        ]


class Review(models.Model):
    """User Review for Movies"""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(default=5)  # 1-10
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"
    
    class Meta:
        unique_together = ('movie', 'user')
        ordering = ['-created_at']


class Watchlist(models.Model):
    """User Watchlist"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='watchlist')
    movies = models.ManyToManyField(Movie, related_name='in_watchlists')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username}'s Watchlist"
