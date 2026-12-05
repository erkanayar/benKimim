from django.conf import settings


class PermissionsPolicyMiddleware:
    """Turns off browser features the site never uses (docs/SECURITY_PRIVACY.md §1).

    Web Share and clipboard writing stay allowed: the result page uses them.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.value = ", ".join(f"{feature}=()" for feature in settings.PERMISSIONS_POLICY_OFF)

    def __call__(self, request):
        response = self.get_response(request)
        response.headers.setdefault("Permissions-Policy", self.value)
        return response
