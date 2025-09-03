from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, weather, report

router = DefaultRouter()
router.register(r"books", BookViewSet, basename="book")

urlpatterns = [
    path("", include(router.urls)),
    path("weather/", weather, name="weather"),
    path("report/", report, name="report"),
]
