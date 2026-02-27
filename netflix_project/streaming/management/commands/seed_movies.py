from django.core.management.base import BaseCommand
from streaming.models import Movie, Category
import csv
from datetime import datetime


class Command(BaseCommand):
    help = "Seed movies from CSV file"

    def handle(self, *args, **kwargs):
        with open('movies.csv', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                category_obj, created = Category.objects.get_or_create(
                    name=row['category']
                )

                Movie.objects.get_or_create(
                    title=row['title'],
                    category=category_obj,
                    # parse year only
                    release_date=datetime.strptime(row['release_year'], "%Y").date(),
                    rating=float(row['imdb_rating']),
                    popularity={
                        "Extremely High": 5,
                        "Very High": 4,
                        "High": 3
                    }.get(row['popularity'], 1)  # default 1 if unknown
                )

        self.stdout.write(self.style.SUCCESS("Movies seeded successfully!"))