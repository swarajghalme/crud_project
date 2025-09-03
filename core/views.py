from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
from django.http import FileResponse
from .models import Book, WeatherLog
from .serializers import BookSerializer, WeatherLogSerializer

import io
import requests
import matplotlib
matplotlib.use("Agg")  # headless backend
import matplotlib.pyplot as plt

# CRUD with DRF
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("-id")
    serializer_class = BookSerializer

@api_view(["GET"])
def weather(request):
    """Fetch current temperature from Open-Meteo (no API key needed),
    store it into DB as WeatherLog, and return the saved row."""
    lat = float(request.query_params.get("lat", 19.076))       # default Mumbai
    lon = float(request.query_params.get("lon", 72.8777))
    city = request.query_params.get("city", "")

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
    r = requests.get(url, timeout=10)
    data = r.json()
    temp = data.get("current", {}).get("temperature_2m", None)

    if temp is None:
        return Response({"error": "Unable to fetch temperature"}, status=status.HTTP_502_BAD_GATEWAY)

    log = WeatherLog.objects.create(
        city=city,
        latitude=lat,
        longitude=lon,
        temperature_c=temp,
    )
    return Response(WeatherLogSerializer(log).data, status=201)

@api_view(["GET"])
def report(request):
    """Simple bar chart: number of books per author."""
    agg = Book.objects.values("author").annotate(count=Count("id")).order_by("-count")
    authors = [row["author"] for row in agg] or ["(no data)"]
    counts = [row["count"] for row in agg] or [0]

    fig = plt.figure(figsize=(6, 3.5))
    plt.bar(authors, counts)
    plt.title("Books per Author")
    plt.xlabel("Author")
    plt.ylabel("Count")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    return FileResponse(buf, content_type="image/png")
