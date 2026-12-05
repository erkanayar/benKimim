import re

from django.http import HttpResponsePermanentRedirect

from .models import Quiz, QuizSlugHistory

QUIZ_PATH = re.compile(r"^/test/(?P<slug>[-a-zA-Z0-9_]+)/(?P<rest>.*)$")


class QuizSlugRedirectMiddleware:
    """Turns a 404 under /test/<old-slug>/ into a 301 to the quiz's current address.

    Runs only for 404 responses, so normal pages pay no extra query.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if response.status_code != 404 or request.method not in ("GET", "HEAD"):
            return response
        match = QUIZ_PATH.match(request.path_info)
        if not match:
            return response
        history = (
            QuizSlugHistory.objects.select_related("quiz")
            .filter(old_slug=match["slug"], quiz__status=Quiz.Status.PUBLISHED)
            .first()
        )
        if history is None:
            return response
        target = f"/test/{history.quiz.slug}/{match['rest']}"
        if request.META.get("QUERY_STRING"):
            target += "?" + request.META["QUERY_STRING"]
        return HttpResponsePermanentRedirect(target)
