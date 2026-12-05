"""POST /api/sonuc/<uuid>/ai/ — thin view; the flow lives in service.py (§2.2)."""

from django.http import Http404, JsonResponse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from apps.core.clients import client_key, hit_rate_limit
from apps.quizzes import play

from . import service
from .models import AIResult

RATE_LIMIT = 20  # requests per client per minute, polling included

MESSAGES = {
    "quota": _(
        "Bugünlük kişisel yorum hakkın doldu; yarın tekrar deneyebilirsin. "
        "Sonucunun tam açıklaması bu sayfada."
    ),
    "error": _("Kişisel yorum şu an hazırlanamadı. Sonucunun tam açıklaması bu sayfada."),
    "busy": _("Çok hızlı gidiyorsun. Biraz sonra tekrar dene."),
}


def _unavailable(reason: str, status: int = 200) -> JsonResponse:
    return JsonResponse(
        {"status": "unavailable", "reason": reason, "message": str(MESSAGES[reason])},
        status=status,
    )


@never_cache
@require_POST
def personalize(request, public_id):
    attempt = play.owned_attempt(request.session, public_id)
    if attempt is None or not service.eligible(attempt):
        raise Http404
    key = client_key(request)
    if hit_rate_limit("ai", key, RATE_LIMIT):
        return _unavailable("busy", status=429)

    result = service.generate_for_attempt(attempt, key, request.session.session_key)
    if result.status == AIResult.Status.DONE:
        return JsonResponse({"status": "done", "content": result.content})
    if result.status == AIResult.Status.PENDING:
        return JsonResponse({"status": "pending"}, status=202)
    if result.status == AIResult.Status.SKIPPED_QUOTA:
        return _unavailable("quota")
    return _unavailable("error")
