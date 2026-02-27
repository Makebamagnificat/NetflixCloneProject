print("✅ SIGNALS FILE LOADED")
# movies/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from streaming.models import Movie
from .utils import fetch_thumbnail_for_movie  # your existing function



@receiver(post_save, sender=Movie)
def add_thumbnail(sender, instance, created, **kwargs):
    if created:
        # This runs only when a new movie is added
        print("🔥 SIGNAL TRIGGERED")
        fetch_thumbnail_for_movie(instance)
        print(f"Thumbnail fetched for new movie: {instance.title}")