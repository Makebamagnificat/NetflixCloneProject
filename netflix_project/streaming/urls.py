from django.urls import path
from . import views

app_name = 'streaming'

urlpatterns = [
    # Home page
    path('', views.home, name='home'),

    # Movie details
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),

    # My List (favorites)
    path('mylist/', views.mylist_view, name='mylist'),
    path('mylist/add/<int:movie_id>/', views.add_to_mylist, name='add_to_mylist'),
    path('mylist/remove/<int:movie_id>/', views.remove_from_mylist, name='remove_from_mylist'),

    # Categories
    path('category/<int:category_id>/', views.category_movies, name='category_movies'),

    # Trending movies
    path('trending/', views.trending_movies, name='trending_movies'),

    # Upload movies (admin/creator only)
    path('upload/', views.upload_movie, name='upload_movie'),

    # Search
    path('search/', views.search_movies, name='search_movies'),
]