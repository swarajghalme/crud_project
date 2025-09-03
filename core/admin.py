from django.contrib import admin
from .models import Book, WeatherLog

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "published_date")
    search_fields = ("title", "author")

@admin.register(WeatherLog)
class WeatherLogAdmin(admin.ModelAdmin):
    list_display = ("id", "city", "latitude", "longitude", "temperature_c", "fetched_at")
    list_filter = ("city",)
