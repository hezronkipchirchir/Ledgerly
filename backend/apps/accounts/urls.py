from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "accounts"})


urlpatterns = [
    path("health/", health, name="accounts-health"),
]
