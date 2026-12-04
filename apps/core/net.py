"""Client IP resolution behind the Vercel proxy."""

from django.conf import settings


def client_ip(request) -> str | None:
    """Best-effort client IP.

    On Vercel the platform sets ``X-Real-IP`` / ``X-Forwarded-For`` itself, so they are
    trusted only when ``TRUST_PROXY_IP_HEADERS`` is on (prod settings). Locally and in
    tests ``REMOTE_ADDR`` is used, so a spoofed header cannot dodge rate limits.
    """
    meta = request.META
    if getattr(settings, "TRUST_PROXY_IP_HEADERS", False):
        real_ip = meta.get("HTTP_X_REAL_IP", "").strip()
        if real_ip:
            return real_ip
        forwarded = meta.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            return forwarded.split(",")[0].strip() or None
    return meta.get("REMOTE_ADDR") or None
