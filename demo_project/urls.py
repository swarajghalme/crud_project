# from django.contrib import admin
# from django.urls import path, include
# from django.http import JsonResponse
#
# def root(_):
#     return JsonResponse({
#         "message": "Demo Project API",
#         "docs": {
#             "books": "/api/books/",
#             "weather": "/api/weather/?lat=19.076&lon=72.8777&city=Mumbai",
#             "report": "/api/report/"
#         }
#     })
#
# urlpatterns = [
#     path("", root),
#     path("admin/", admin.site.urls),
#     path("api/", include("crud.urls")),
# ]

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from crud.views import BookViewSet, fetch_weather, report_books_per_author

# Router for ViewSets
router = DefaultRouter()
router.register(r"books", BookViewSet, basename="book")

urlpatterns = [
    path("admin/", admin.site.urls),         # 👈 Only one admin route here
    path("api/", include(router.urls)),      # REST framework router
    path("api/weather/", fetch_weather, name="fetch-weather"),
    path("api/report/", report_books_per_author, name="report-books"),
]
