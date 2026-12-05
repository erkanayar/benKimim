from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.http import require_safe

from apps.core.http import public_cache
from apps.seo.meta import build_meta


@require_safe
@public_cache
def about(request):
    meta = build_meta(
        title=_("Hakkımızda"),
        description=_(
            "benkimim? kendini keşfetmeyi eğlenceli hale getiren, tamamen ücretsiz bir test "
            "platformudur."
        ),
        path=reverse("pages:about"),
    )
    return render(request, "pages/about.html", {"meta": meta})
