# movies/utils.py
def fetch_thumbnail_for_movie(movie):
    # Your existing logic to fetch the thumbnail
    # Example:
    if not movie.thumbnail:
        # fetch thumbnail from API or URL
        movie.thumbnail = "some_thumbnail_url"
        movie.save()
       