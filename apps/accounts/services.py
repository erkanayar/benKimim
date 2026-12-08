"""Membership logic: sign-up, e-mail links, claiming guest results, favorites, deletion."""

import logging
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.db import IntegrityError, transaction
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import constant_time_compare
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from apps.catalog.models import Quiz
from apps.pages.models import LegalPage
from apps.quizzes import play
from apps.quizzes.models import QuizAttempt

from .models import Favorite, Profile
from .tokens import (
    email_change_digest,
    email_change_token,
    read_email_change_token,
    verification_token,
)

User = get_user_model()
logger = logging.getLogger(__name__)


def _absolute(path: str) -> str:
    return settings.SITE_URL.rstrip("/") + path


def _send(template: str, to: str, context: dict) -> None:
    """Plain-text e-mail from templates/accounts/email/<template>_{subject,body}.txt."""
    context = {"site_url": settings.SITE_URL.rstrip("/"), **context}
    subject = render_to_string(f"accounts/email/{template}_subject.txt", context).strip()
    body = render_to_string(f"accounts/email/{template}_body.txt", context)
    try:
        send_mail(subject, body, None, [to])
    except Exception:  # SMTP problems must not turn into a 500 for the visitor
        logger.exception("e-mail %s could not be sent", template)  # no address in the log


def email_in_use(email: str) -> bool:
    return User.objects.filter(email__iexact=email).exists()


# --- Sign-up and verification ---------------------------------------------------------


def _never_verified(email: str):
    """Sign-ups for this address that nobody has confirmed (no click on the e-mail link)."""
    return User.objects.filter(
        email__iexact=email,
        is_active=False,
        is_staff=False,
        last_login__isnull=True,
        profile__isnull=False,
        profile__email_verified_at__isnull=True,
    )


def _terms_version():
    """The "son güncelleme" date of the Kullanım Koşulları the member is accepting."""
    return (
        LegalPage.objects.filter(kind=LegalPage.Kind.TERMS)
        .values_list("last_updated", flat=True)
        .first()
    )


def register(form) -> User | None:
    """Create an inactive member from a valid SignupForm and send the verification link.

    Returns None when the address already has an account: that owner gets a notice
    instead, and the visitor sees the same page either way (no account enumeration).

    A never-verified sign-up for the same address is replaced: whoever made it never
    proved they own the mailbox, and keeping it would let a stranger pick the password
    of an account the real owner later verifies (account pre-hijacking).
    """
    email = form.cleaned_data["email"]
    _never_verified(email).delete()
    if email_in_use(email):
        _send("existing", email, {"login_url": _absolute(reverse("accounts:login"))})
        return None
    now = timezone.now()
    try:
        with transaction.atomic():
            user = form.save(commit=False)
            user.email = email
            user.is_active = False
            user.save()
            Profile.objects.create(
                user=user,
                age_confirmed_at=now,
                terms_accepted_at=now,
                terms_version=_terms_version(),
            )
    except IntegrityError:  # same address registered at the same moment
        return None
    send_verification(user)
    return user


def send_verification(user) -> None:
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = verification_token.make_token(user)
    url = _absolute(reverse("accounts:verify", args=[uid, token]))
    _send("verify", user.email, {"user": user, "verify_url": url})


def resend_verification(email: str) -> None:
    """Silently does nothing for unknown or already verified addresses."""
    user = (
        User.objects.filter(email__iexact=email, is_active=False, profile__isnull=False)
        .select_related("profile")
        .first()
    )
    if user is not None and user.profile.email_verified_at is None:
        send_verification(user)


def user_from_link(uidb64: str, token: str):
    """The inactive member a verification link belongs to, or None."""
    try:
        pk = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.select_related("profile").get(pk=pk)
    except TypeError, ValueError, OverflowError, User.DoesNotExist:
        return None
    if user.is_active or not verification_token.check_token(user, token):
        return None
    return user


def activate(user) -> None:
    with transaction.atomic():
        user.is_active = True
        user.save(update_fields=["is_active"])
        Profile.objects.filter(user=user).update(email_verified_at=timezone.now())


def delete_unverified(now=None) -> int:
    """Sign-ups never verified within UNVERIFIED_ACCOUNT_DAYS (daily cron)."""
    now = now or timezone.now()
    _, deleted = User.objects.filter(
        is_active=False,
        is_staff=False,
        last_login__isnull=True,
        date_joined__lt=now - timedelta(days=settings.UNVERIFIED_ACCOUNT_DAYS),
        profile__isnull=False,  # sign-ups only; never users made another way
        profile__email_verified_at__isnull=True,
    ).delete()
    return deleted.get(User._meta.label, 0)


# --- Guest results --------------------------------------------------------------------

CLAIMED_SESSION_KEY = "accounts_claimed"


def claim_session_attempts(session, user) -> int:
    """Move the guest results of this browser session to the member; they stop expiring."""
    ids = session.get(play.SESSION_KEY, [])
    if not ids:
        return 0
    claimed = (
        QuizAttempt.objects.filter(public_id__in=ids, user__isnull=True)
        .exclude(expires_at__lt=timezone.now())
        .update(user=user, expires_at=None)
    )
    if claimed:
        session[CLAIMED_SESSION_KEY] = session.get(CLAIMED_SESSION_KEY, 0) + claimed
    return claimed


def member_attempts(user):
    return (
        QuizAttempt.objects.filter(user=user)
        .select_related("quiz")
        .only(
            "public_id",
            "created_at",
            "outcome_snapshot",
            "quiz__title",
            "quiz__slug",
            "quiz__status",
        )
        .order_by("-created_at")
    )


def delete_attempt(user, public_id) -> bool:
    deleted, _ = QuizAttempt.objects.filter(user=user, public_id=public_id).delete()
    return bool(deleted)


# --- Favorites ------------------------------------------------------------------------


def favorite_quizzes(user):
    return (
        Quiz.objects.filter(
            favorites__user=user, status=Quiz.Status.PUBLISHED, category__is_active=True
        )
        .select_related("category")
        .order_by("-favorites__created_at")
    )


def is_favorite(user, quiz) -> bool:
    return Favorite.objects.filter(user=user, quiz=quiz).exists()


def set_favorite(user, quiz, on: bool) -> None:
    if on:
        Favorite.objects.get_or_create(user=user, quiz=quiz)
    else:
        Favorite.objects.filter(user=user, quiz=quiz).delete()


# --- E-mail change --------------------------------------------------------------------


def request_email_change(user, new_email: str) -> None:
    """Link goes to the new address; if it is taken, nothing is sent (same response).

    The new address waits on the profile; the link only proves who asked for which change.
    """
    if email_in_use(new_email):
        return
    Profile.objects.filter(user=user).update(pending_email=new_email)
    url = _absolute(reverse("accounts:email_confirm", args=[email_change_token(user, new_email)]))
    _send("email_change", new_email, {"user": user, "confirm_url": url})


def confirm_email_change(user, token: str) -> bool:
    data = read_email_change_token(token)
    if not data or data["u"] != user.pk:
        return False
    new = Profile.objects.filter(user=user).values_list("pending_email", flat=True).first()
    if not new or not constant_time_compare(
        data["d"], email_change_digest(user.pk, user.email, new)
    ):
        return False
    if email_in_use(new):
        return False
    user.email = new
    try:
        with transaction.atomic():
            user.save(update_fields=["email"])
            Profile.objects.filter(user=user).update(pending_email="")
    except IntegrityError:
        return False
    return True


# --- Deletion -------------------------------------------------------------------------


def delete_account(user) -> None:
    """Remove the member and everything tied to them (results with AI comments,
    favorites, profile). Staff accounts are managed in the admin, not here."""
    if user.is_staff:
        raise PermissionError("staff accounts cannot delete themselves here")
    with transaction.atomic():
        QuizAttempt.objects.filter(user=user).delete()
        user.delete()
