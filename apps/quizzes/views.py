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

from . import compare, feedback, play


def _wants_json(request) -> bool:
    return "application/json" in request.headers.get("Accept", "")


def _play_context(quiz, selected=None, error=None, compare_code=""):
    detail_path = reverse("catalog:quiz_detail", args=[quiz.slug])
    return {
        "quiz": quiz,
        "compare_code": compare_code if compare.CODE_PATTERN.match(compare_code or "") else "",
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
    context = _play_context(quiz, compare_code=request.GET.get("karsilastir", ""))
    return render(request, "quizzes/play.html", context)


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
        member = _member(request)
        inviter = compare.inviter_for(
            quiz,
            request.POST.get("compare"),
            request.session.get(play.SESSION_KEY, []),
            member,
        )
        attempt = play.complete_quiz(
            quiz, request.POST.get("version"), answers, key, user=member, compared_with=inviter
        )
    except play.SubmissionError as exc:
        status = 429 if exc.code == "rate_limited" else 400
        if _wants_json(request):
            return JsonResponse(
                {"error": exc.code, "message": exc.message, "question_id": exc.question_id},
                status=status,
            )
        context = _play_context(
            quiz,
            selected=_safe_answers(request.POST),
            error=exc,
            compare_code=request.POST.get("compare", ""),
        )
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
            "compare": compare.panel(attempt),
        },
    )
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


@never_cache
@require_POST
def result_feedback(request, public_id):
    """“Bu sonuç sana uydu mu?”: only the result's owner can answer (and change it)."""
    attempt = play.owned_attempt(request.session, public_id, request.user)
    if attempt is None:
        raise Http404
    fits = feedback.parse(request.POST.get("fit"))
    if fits is None:
        error, status = "invalid", 400
    elif hit_rate_limit("feedback", client_key(request), settings.FEEDBACK_RATE_LIMIT):
        error, status = "rate_limited", 429
    else:
        feedback.record(attempt, fits)
        error, status = None, 200
    if _wants_json(request):
        return JsonResponse({"fit": fits} if error is None else {"error": error}, status=status)
    url = reverse("quizzes:result", args=[attempt.public_id]) + "#geri-bildirim"
    response = HttpResponseRedirect(url)
    response.status_code = 303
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


@never_cache
@require_safe
def compare_invite(request, code):
    """Landing page of a friend's invite: the quiz, never the friend's result or answers."""
    inviter = compare.invite_attempt(code)
    quiz = inviter.quiz if inviter else None
    own = inviter is not None and (
        str(inviter.public_id) in request.session.get(play.SESSION_KEY, [])
        or (request.user.is_authenticated and inviter.user_id == request.user.pk)
    )
    meta = build_meta(
        title=_("Arkadaşınla karşılaştır"),
        path=reverse("quizzes:compare", args=[code]),
        noindex=True,
        image_url=quiz.cover_large_url if quiz else "",
    )
    response = render(
        request,
        "quizzes/compare_invite.html",
        {"quiz": quiz, "code": code, "own": own, "meta": meta},
        status=200 if quiz else 404,
    )
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


def _ai_panel(attempt):
    """None hides the panel; otherwise a ready comment or the button (§2.2)."""
    if not ai.eligible(attempt):
        return None
    return {"content": ai.done_content(attempt)}


def _similar(quiz):
    detail = catalog.quiz_detail(quiz.slug)
    return detail.similar if detail else []
