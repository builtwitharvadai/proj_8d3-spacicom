import datetime

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def health_check(request):
    return JsonResponse(
        {
            "status": "healthy",
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        }
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", health_check, name="health"),
    path("api/v1/", include("config.api_urls")),
]

try:
    from django.conf import settings

    if settings.DEBUG:
        import debug_toolbar

        urlpatterns = [path("__debug__/", include(debug_toolbar.urls))] + urlpatterns
except ImportError:
    pass
