from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "app": "ledger"})


urlpatterns = [
    path("health/", health, name="ledger-health"),
]
