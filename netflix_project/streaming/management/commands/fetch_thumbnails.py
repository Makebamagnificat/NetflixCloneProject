# streaming/management/commands/fetch_thumbnails.py

import requests
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from streaming.models import Movie

TMDB_API_KEY = '9105aa1275305acf53f006a4d973cb99'
TMDB_IMAGE_URL = 'https://image.tmdb.org/t/p/w500'

class Command(BaseCommand):
    help = 'Fetch movie posters from TMDb'

    def handle(self, *args, **options):
        movies = Movie.objects.all()
        for movie in movies:
            query = movie.title
            url = f'https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={query}'
            response = requests.get(url).json()
            results = response.get('results')
            if results:
                poster_path = results[0].get('poster_path')
                if poster_path:
                    poster_url = TMDB_IMAGE_URL + poster_path
                    img_data = requests.get(poster_url).content
                    movie.thumbnail.save(f"{movie.title}.jpg", ContentFile(img_data), save=True)
                    self.stdout.write(f"Added thumbnail for {movie.title}")
            else:
                self.stdout.write(f"No poster found for {movie.title}")