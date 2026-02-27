# streaming/views.py
from .models import Movie
from django.shortcuts import render
from .models import Movie, Category

def home(request):
    categories = Category.objects.prefetch_related('movies').all()
    movies = Movie.objects.all()
    # Trending movies (top 10 by popularity)
    trending = Movie.objects.order_by('-popularity')[:10]
    
    # Top-rated movies (top 10 by rating)
    top_rated = Movie.objects.order_by('-rating')[:10]

    return render(request, 'streaming/home.html', {'categories': categories,'movies': movies, 'trending': trending,'top_rated': top_rated
    
    })


def movie_detail(request, movie_id):
    # code for movie details
    pass

def mylist_view(request):
    # code to show favorite movies
    pass

def add_to_mylist(request, movie_id):
    # code to add movie to favorites
    pass

def remove_from_mylist(request, movie_id):
    # code to remove movie from favorites
    pass

def category_movies(request, category_id):
    # code to show movies in a category
    pass

def trending_movies(request):
    # code to show trending movies
    pass

def upload_movie(request):
    # code to upload a movie
    pass

def search_movies(request):
    # code to search movies
    pass
