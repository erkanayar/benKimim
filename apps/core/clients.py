"""Pseudonymous client keys and a small cache-backed rate limiter.

Raw IP addresses are never stored: the key is an HMAC of the IP with a salt that
changes every day (docs/SECURITY_PRIVACY.md §2), so keys cannot be linked across days.
"""

import hashlib
import hmac

from django.conf import settings
from django.core.cache import cache
from django.utils import timezone

from .net import client_ip


def client_key(request) -> str:
    salt = settings.CLIENT_KEY_SALT or settings.SECRET_KEY
    day = timezone.localdate().isoformat()
    message = f"{day}:{client_ip(request) or 'unknown'}".encode()
    return hmac.new(salt.encode(), message, hashlib.sha256).hexdigest()


def hit_rate_limit(scope: str, key: str, limit: int, window_seconds: int = 60) -> bool:
    """Count one request; True when the client is over ``limit`` in the current window.

    Fixed windows in the shared DatabaseCache (no Redis). Not strictly atomic across
    instances, which is acceptable for abuse protection.
    """
    bucket = int(timezone.now().timestamp()) // window_seconds
    cache_key = f"rl:{scope}:{key}:{bucket}"
    if cache.add(cache_key, 1, window_seconds + 5):
        return False
    try:
        count = cache.incr(cache_key)
    except ValueError:  # expired between add() and incr()
        cache.set(cache_key, 1, window_seconds + 5)
        return False
    return count > limit
