from django.conf import settings

from .meta import build_meta


def site(request):
    """Fallback ``meta`` for pages whose view does not build one (e.g. 404)."""
    return {
        "default_meta": build_meta(title=None, path=request.path),
        # Search Console reads the tag on the home page only.
        "site_verification": settings.GOOGLE_SITE_VERIFICATION if request.path == "/" else "",
    }
