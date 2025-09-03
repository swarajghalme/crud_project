from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def root(_):
    return JsonResponse({
        "message": "Demo Project API",
        "docs": {
            "books": "/api/books/",
            "weather": "/api/weather/?lat=19.076&lon=72.8777&city=Mumbai",
            "report": "/api/report/"
        }
    })

urlpatterns = [
    path("", root),
    path("admin/", admin.site.urls),
    path("api/", include("core.urls")),
]
