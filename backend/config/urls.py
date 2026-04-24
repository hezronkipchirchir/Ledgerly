"""Root URL config for Ledgerly backend."""
from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)


def api_root(_request):
    return JsonResponse(
        {
            "service": "Ledgerly API",
            "version": "v1",
            "endpoints": {
                "health": "/api/health/",
                "token": "/api/auth/token/",
                "token_refresh": "/api/auth/token/refresh/",
                "token_verify": "/api/auth/token/verify/",
            },
        }
    )


def health_check(_request):
    return JsonResponse(
        {
            "status": "ok",
            "service": "Ledgerly API",
            "database": "Supabase PostgreSQL",
            "auth": "Django JWT",
        }
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api_root, name="api-root"),
    path("api/health/", health_check, name="api-health"),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("api/auth/token/verify/", TokenVerifyView.as_view(), name="token-verify"),
    path("api/accounts/", include("apps.accounts.urls")),
    path("api/groups/", include("apps.groups.urls")),
    path("api/members/", include("apps.members.urls")),
    path("api/ledger/", include("apps.ledger.urls")),
    path("api/mpesa/", include("apps.mpesa.urls")),
    path("api/notifications/", include("apps.notifications.urls")),
    path("api/audit/", include("apps.audit.urls")),
    path("api/analytics/", include("apps.analytics.urls")),
]
