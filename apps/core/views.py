import hmac
import logging

from django.conf import settings
from django.http import Http404, JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from . import cron

logger = logging.getLogger(__name__)


@csrf_exempt  # machine-to-machine; authenticated by the bearer secret below
@never_cache
@require_http_methods(["GET", "POST"])
def cron_cleanup(request):
    """Vercel Cron target. Without the right ``Authorization: Bearer`` header → 404."""
    expected = settings.CRON_SECRET
    given = request.headers.get("Authorization", "")
    if not expected or not hmac.compare_digest(given, f"Bearer {expected}"):
        raise Http404
    counts = cron.cleanup()
    logger.info("cron cleanup: %s", counts)
    return JsonResponse(counts)
