from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
from django.http import FileResponse
from .models import Book, WeatherLog
from .serializers import BookSerializer, WeatherLogSerializer

import requests
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Book CRUD viewset
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by("-id")
    serializer_class = BookSerializer


# Weather endpoint: fetch from Open-Meteo and store
@api_view(["GET"])
def fetch_weather(request):
    """
    Example: /api/weather/?lat=19.076&lon=72.8777&city=Mumbai
    Fetch current weather from Open-Meteo and save a WeatherLog.
    """
    lat = request.query_params.get("lat")
    lon = request.query_params.get("lon")
    city = request.query_params.get("city", "")

    if not lat or not lon:
        return Response({"error": "Provide lat and lon query params"}, status=status.HTTP_400_BAD_REQUEST)

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
    except requests.RequestException as e:
        return Response({"error": str(e)}, status=status.HTTP_502_BAD_GATEWAY)

    # Open-Meteo returns current_weather.temperature
    temp = data.get("current_weather", {}).get("temperature")
    if temp is None:
        return Response({"error": "temperature not found in response", "raw": data}, status=status.HTTP_502_BAD_GATEWAY)

    log = WeatherLog.objects.create(
        city=city,
        latitude=float(lat),
        longitude=float(lon),
        temperature_c=float(temp),
    )
    return Response(WeatherLogSerializer(log).data, status=status.HTTP_201_CREATED)


# Reporting endpoint: PNG chart of books per author
@api_view(["GET"])
def report_books_per_author(request):
    """
    Returns a PNG bar chart showing the number of books per author.
    Open in browser: /api/report/
    """
    agg = Book.objects.values("author").annotate(count=Count("id")).order_by("-count")
    authors = [row["author"] for row in agg] or ["(no data)"]
    counts = [row["count"] for row in agg] or [0]

    fig = plt.figure(figsize=(6, 3.5))
    plt.bar(authors, counts)
    plt.title("Books per Author")
    plt.xlabel("Author")
    plt.ylabel("Count")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    return FileResponse(buf, content_type="image/png")
