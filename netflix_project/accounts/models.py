from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

class CustomUser(AbstractUser):
    is_subscribed = models.BooleanField(default=False)

class Profile(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.user.username})" 


class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='thumbnails/')
    file = models.FileField(upload_to='movies/')
    preview = models.FileField(upload_to='previews/', blank=True, null=True)  # optional preview
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True, blank=True, related_name='movies')

class WatchHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    movie = models.ForeignKey('Movie', on_delete=models.CASCADE)
    watched_at = models.DateTimeField(auto_now=True)
    progress = models.FloatField(default=0.0)  # 0.0 to 1.0

    class Meta:
        unique_together = ('user', 'movie')    


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name