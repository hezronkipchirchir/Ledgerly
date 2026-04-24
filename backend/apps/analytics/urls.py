from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "analytics"})


urlpatterns = [
    path("health/", health, name="analytics-health"),
]
