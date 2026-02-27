# streaming/utils.py
from .models import Movie

def fetch_thumbnail_for_movie(movie: Movie):
    """
    Dummy thumbnail fetcher:
    Sets a placeholder image if none exists.
    """
    if not movie.thumbnail:
        movie.thumbnail = "placeholders/default.jpg"  # make sure this file exists under media/
        movie.save()