from django.conf import settings

MEMBER_HINT_COOKIE = "bk_member"


class MemberHintCookieMiddleware:
    """Keeps a tiny "logged in" hint cookie in step with the session.

    Public pages are CDN-cached and identical for everyone, so the navbar cannot know
    who is logged in; nav.js reads this cookie to pick the guest or member menu. It
    holds only "1": no identity, and it grants nothing (every account page still
    checks the session). It is only touched on responses that are not publicly
    cached, so a Set-Cookie never ends up in the CDN.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if "public" in response.get("Cache-Control", ""):
            return response
        has_hint = MEMBER_HINT_COOKIE in request.COOKIES
        member = request.user.is_authenticated  # no DB query without a session cookie
        if member and not has_hint:
            response.set_cookie(
                MEMBER_HINT_COOKIE,
                "1",
                max_age=settings.SESSION_COOKIE_AGE,
                secure=settings.SESSION_COOKIE_SECURE,
                httponly=False,  # read by nav.js
                samesite="Lax",
            )
        elif has_hint and not member:
            response.delete_cookie(MEMBER_HINT_COOKIE, samesite="Lax")
        return response
