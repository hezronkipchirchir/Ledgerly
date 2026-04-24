from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "members"})


urlpatterns = [
    path("health/", health, name="members-health"),
]
