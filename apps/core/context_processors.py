from django.conf import settings


def features(request):
    """Site-wide switches for templates. Static values only: pages stay CDN-cacheable."""
    return {"accounts_enabled": settings.ACCOUNTS_ENABLED}
