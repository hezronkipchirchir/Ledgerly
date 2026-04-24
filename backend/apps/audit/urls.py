from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "audit"})


urlpatterns = [
    path("health/", health, name="audit-health"),
]
