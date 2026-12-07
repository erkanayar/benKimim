"""Single-use e-mail links: account verification and e-mail change."""

from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core import signing


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """Like the password reset token, but void once the account is active."""

    key_salt = "apps.accounts.tokens.EmailVerificationTokenGenerator"

    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}{user.email}{user.is_active}{timestamp}"


verification_token = EmailVerificationTokenGenerator()

EMAIL_CHANGE_SALT = "apps.accounts.email-change"


def email_change_token(user, new_email: str) -> str:
    # The current address is included, so the link stops working once it was used.
    data = {"u": user.pk, "old": user.email, "new": new_email}
    return signing.dumps(data, salt=EMAIL_CHANGE_SALT)


def read_email_change_token(token: str) -> dict | None:
    try:
        return signing.loads(token, salt=EMAIL_CHANGE_SALT, max_age=settings.PASSWORD_RESET_TIMEOUT)
    except signing.BadSignature:  # also covers SignatureExpired
        return None
