"""Quiz solving and result pages. Logic lives in play.py; views stay thin."""

from urllib.parse import urlsplit

from django.conf import settings
from django.http import Http404, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST, require_safe

from apps.ai import service as ai
from apps.catalog import services as catalog
from apps.core.clients import client_key, hit_rate_limit
from apps.core.http import public_cache
from apps.seo.meta import absolute_url, build_meta

from . import play


def _wants_json(request) -> bool:
    return "application/json" in request.headers.get("Accept", "")


def _play_context(quiz, selected=None, error=None):
    detail_path = reverse("catalog:quiz_detail", args=[quiz.slug])
    return {
        "quiz": quiz,
        "questions": play.play_questions(quiz),
        "selected": set((selected or {}).values()),  # checked option ids
        "error": error,
        # Not indexed; canonical points at the quiz page (docs/SEO.md §3).
        "meta": build_meta(title=quiz.title, path=detail_path, noindex=True),
    }


@never_cache  # carries a CSRF cookie/token: never cache on the CDN or in browsers
@require_safe
def play_quiz(request, slug):
    quiz = play.published_quiz(slug)
    if quiz is None:
        raise Http404
    return render(request, "quizzes/play.html", _play_context(quiz))


@never_cache
@require_POST
def complete_quiz(request, slug):
    quiz = play.published_quiz(slug)
    if quiz is None:
        raise Http404
    key = client_key(request)
    try:
        if hit_rate_limit("complete", key, settings.COMPLETE_RATE_LIMIT):
            raise play.SubmissionError(
                "rate_limited", _("Çok hızlı gidiyorsun. Bir dakika sonra tekrar dene.")
            )
        answers = play.parse_answers(request.POST)
        attempt = play.complete_quiz(
            quiz, request.POST.get("version"), answers, key, user=_member(request)
        )
    except play.SubmissionError as exc:
        status = 429 if exc.code == "rate_limited" else 400
        if _wants_json(request):
            return JsonResponse(
                {"error": exc.code, "message": exc.message, "question_id": exc.question_id},
                status=status,
            )
        context = _play_context(quiz, selected=_safe_answers(request.POST), error=exc)
        return render(request, "quizzes/play.html", context, status=status)

    play.remember_attempt(request.session, attempt)
    url = reverse("quizzes:result", args=[attempt.public_id])
    if _wants_json(request):
        return JsonResponse({"redirect": url})
    response = HttpResponseRedirect(url)
    response.status_code = 303  # See Other: the browser follows with GET
    return response


def _member(request):
    return request.user if request.user.is_authenticated else None


def _safe_answers(data) -> dict[int, int]:
    try:
        return play.parse_answers(data)
    except play.SubmissionError:
        return {}


@never_cache
@require_safe
def result(request, public_id):
    attempt = play.owned_attempt(request.session, public_id, request.user)
    if attempt is None:
        raise Http404
    quiz = attempt.quiz
    meta = build_meta(
        title=_("%(title)s sonucun") % {"title": quiz.title},
        path=reverse("catalog:quiz_detail", args=[quiz.slug]),
        noindex=True,
    )
    snapshot = attempt.outcome_snapshot["outcome"]
    share_url = absolute_url(reverse("quizzes:outcome", args=[quiz.slug, snapshot["slug"]]))
    card = {  # drawn in the browser (static/js/result.js); no personal data on it
        "quiz": quiz.title,
        "title": snapshot["title"],
        "text": snapshot["short_description"],
        "image": snapshot.get("image", {}).get("url", ""),
        "site": urlsplit(settings.SITE_URL).netloc,
        "filename": f"benkimim-{quiz.slug}.png",
    }
    response = render(
        request,
        "quizzes/result.html",
        {
            "attempt": attempt,
            "quiz": quiz,
            "result": attempt.outcome_snapshot,
            "share_url": share_url,
            "card": card,
            "similar": _similar(quiz),
            "meta": meta,
            "ai": _ai_panel(attempt),
        },
    )
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


@require_safe
@public_cache
def outcome(request, slug, outcome_slug):
    quiz = play.published_quiz(slug)
    item = play.public_outcome(quiz, outcome_slug) if quiz else None
    if item is None:
        raise Http404
    if item.share_image:
        image_url = item.share_image.url
    elif quiz.og_image:
        image_url = quiz.og_image.url
    else:
        image_url = quiz.cover_large_url
    meta = build_meta(
        title=_("%(outcome)s – %(quiz)s sonucu") % {"outcome": item.title, "quiz": quiz.title},
        description=item.short_description,
        path=reverse("catalog:quiz_detail", args=[quiz.slug]),
        noindex=True,
        image_url=image_url,
        image_alt=item.image_alt or item.title,
    )
    return render(
        request,
        "quizzes/outcome.html",
        {
            "quiz": quiz,
            "outcome": item,
            "image_url": item.image.url if item.image else "",
            "similar": _similar(quiz),
            "meta": meta,
        },
    )


def _ai_panel(attempt):
    """None hides the panel; otherwise a ready comment or the button (§2.2)."""
    if not ai.eligible(attempt):
        return None
    return {"content": ai.done_content(attempt)}


def _similar(quiz):
    detail = catalog.quiz_detail(quiz.slug)
    return detail.similar if detail else []
