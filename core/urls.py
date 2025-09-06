from django.urls import path
from .views import (
    BookListCreateView,
    BookDetailView,
    weather,
    report,
)

urlpatterns = [
    path("books/", BookListCreateView.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetailView.as_view(), name="book-detail"),
    path("weather/", weather, name="weather"),
    path("report/", report, name="report"),
]
