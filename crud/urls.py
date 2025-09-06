# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import BookViewSet, fetch_weather, report_books_per_author
# from django.contrib import admin
# router = DefaultRouter()
# router.register(r"books", BookViewSet, basename="book")
#
# urlpatterns = [
#     path("", include(router.urls)),
#     path("weather/", fetch_weather, name="fetch-weather"),
#     path("report/", report_books_per_author, name="report-books"),
#     path("admin/", admin.site.urls),
#
# ]

from django.urls import path
from .views import BookListCreateView, BookDetailView

urlpatterns = [
    path("books/", BookListCreateView.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetailView.as_view(), name="book-detail"),
]
