from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
from django.http import FileResponse
from .models import Book, WeatherLog
from .serializers import BookSerializer, WeatherLogSerializer

import requests
import io
import matplotlib
matplotlib.use("Agg")   # headless backend for servers
import matplotlib.pyplot as plt


# ---------- Book CRUD ----------
class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all().order_by("-id")
    serializer_class = BookSerializer


class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# ---------- Weather integration (third-party) ----------
@api_view(["GET"])
def weather(request):
    """
    Call Open-Meteo (no API key) using lat/lon, save WeatherLog and return it.
    Example: /api/weather/?lat=19.076&lon=72.8777&city=Mumbai
    """
    lat = request.query_params.get("lat", "19.076")
    lon = request.query_params.get("lon", "72.8777")
    city = request.query_params.get("city", "")

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        return Response({"error": str(e)}, status=status.HTTP_502_BAD_GATEWAY)

    # parse temperature (Open-Meteo returns current_weather.temperature)
    temp = None
    if "current_weather" in data:
        temp = data["current_weather"].get("temperature")
    elif "current" in data:
        # fallback if a different shape
        temp = data["current"].get("temperature_2m")

    if temp is None:
        return Response({"error": "temperature not found", "raw": data}, status=status.HTTP_502_BAD_GATEWAY)

    log = WeatherLog.objects.create(
        city=city, latitude=float(lat), longitude=float(lon), temperature_c=float(temp)
    )
    return Response(WeatherLogSerializer(log).data, status=status.HTTP_201_CREATED)


# ---------- Simple reporting (PNG chart) ----------
@api_view(["GET"])
def report(request):
    """
    Return a PNG bar chart of Books per Author.
    Use a browser to open /api/report/ to view it as an image.
    """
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
