from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.http import require_safe

from apps.core.http import public_cache
from apps.seo.meta import build_meta

from .legal import parse_body
from .models import LegalPage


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


@require_safe
@public_cache
def legal_page(request, kind):
    page = get_object_or_404(LegalPage, kind=kind)
    meta = build_meta(title=page.title, description=page.description, path=request.path)
    return render(
        request,
        "pages/legal_page.html",
        {"page": page, "blocks": parse_body(page.body), "meta": meta},
    )
