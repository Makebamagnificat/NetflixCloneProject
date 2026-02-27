from django.contrib import admin
from .models import Movie, MyList, Category


# Register your models here.

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'release_date', 'rating', 'popularity') 
    search_fields = ('title',) 
    list_filter = ('category',)
    fields = ('title', 'category', 'release_date', 'rating', 'popularity')
 

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(MyList)
class MyListAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie')



       