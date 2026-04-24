from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "notifications"})


urlpatterns = [
    path("health/", health, name="notifications-health"),
]
