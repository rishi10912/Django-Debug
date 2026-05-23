from django.urls import path
from . import views

app_name = 'movies'

urlpatterns = [
    # Template Views
    path('movies/', views.movie_list, name='movie_list'),
    path('movies/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('search/', views.movie_search, name='movie_search'),
    
    # API Endpoints
    path('v1/movies/', views.movie_list_api, name='movie_list_api'),
    path('v1/movies/<int:movie_id>/', views.movie_detail_api, name='movie_detail_api'),
    path('v1/search/', views.movie_search_api, name='movie_search_api'),
    path('v1/search/genre/', views.search_by_genre, name='search_by_genre'),
    path('v1/search/actor/', views.search_by_actor, name='search_by_actor'),
    path('v1/movies/<int:movie_id>/reviews/', views.add_review, name='add_review'),
    path('v1/stats/', views.movie_stats, name='movie_stats'),
]
