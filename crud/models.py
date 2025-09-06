from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return f"{self.title} by {self.author}"

class WeatherLog(models.Model):
    city = models.CharField(max_length=120, blank=True, default="")
    latitude = models.FloatField()
    longitude = models.FloatField()
    temperature_c = models.FloatField()
    fetched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city or 'LatLon'} @ {self.fetched_at:%Y-%m-%d %H:%M} - {self.temperature_c}°C"
