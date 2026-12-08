"""Public catalog pages. Queries and caching live in services.py; views stay thin."""

from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_safe

from apps.core.http import public_cache
from apps.seo.meta import breadcrumbs_jsonld, build_meta, site_jsonld

from . import services


def _page_suffix(page) -> str:
    return _(" – Sayfa %(number)s") % {"number": page.number} if page.number > 1 else ""


def _page_path(path: str, page) -> str:
    """Canonical: parameter-free page 1, ``?sayfa=N`` for later pages (docs/SEO.md §2)."""
    return f"{path}?sayfa={page.number}" if page.number > 1 else path


@require_safe
@public_cache
def home(request):
    blocks = services.home_blocks()
    meta = build_meta(title=None, path=reverse("catalog:home"), jsonld=site_jsonld())
    return render(request, "catalog/home.html", {"blocks": blocks, "meta": meta})


@require_safe
@public_cache
def quiz_list(request):
    sort = services.normalize_sort(request.GET.get("siralama"))
    page = services.quiz_list_page(sort, request.GET.get("sayfa"))
    path = reverse("catalog:quiz_list")
    meta = build_meta(
        title=_("Tüm Testler") + _page_suffix(page),
        description=_("Kişilikten eğlenceye, benkimim?'deki tüm ücretsiz testler."),
        path=_page_path(path, page),
    )
    context = {
        "page_obj": page,
        "sort": sort,
        "sorts": services.Sort,
        "categories": services.categories(),
        "meta": meta,
    }
    return render(request, "catalog/quiz_list.html", context)


@require_safe
@public_cache
def category_detail(request, slug):
    category = services.get_visible_category(slug)
    if category is None:
        raise Http404
    sort = services.normalize_sort(request.GET.get("siralama"))
    page = services.quiz_list_page(sort, request.GET.get("sayfa"), category=category)
    path = category_path = reverse("catalog:category", args=[category.slug])
    meta = build_meta(
        title=(category.seo_title or _("%(name)s Testleri") % {"name": category.name})
        + _page_suffix(page),
        description=category.seo_description or category.description,
        path=_page_path(path, page),
        jsonld=[
            breadcrumbs_jsonld(
                [(_("Ana sayfa"), reverse("catalog:home")), (category.name, category_path)]
            )
        ],
    )
    context = {
        "category": category,
        "page_obj": page,
        "sort": sort,
        "sorts": services.Sort,
        "categories": services.categories(),
        "meta": meta,
    }
    return render(request, "catalog/category_detail.html", context)


@require_safe
def search(request):
    query = request.GET.get("q", "").strip()[: services.SEARCH_MAX_LENGTH]
    page = services.search_page(query, request.GET.get("sayfa")) if query else None
    meta = build_meta(
        title=_("“%(query)s” için arama") % {"query": query} if query else _("Ara"),
        path=reverse("catalog:search"),
        noindex=True,
    )
    context = {
        "query": query,
        "page_obj": page,
        "categories": services.categories(),
        "meta": meta,
    }
    return render(request, "catalog/search.html", context)


@require_safe
@cache_control(public=True, max_age=60, s_maxage=60, stale_while_revalidate=300)
def search_suggestions(request):
    """JSON for the search box dropdown (static/js/search-suggest.js)."""
    results = services.search_suggestions(request.GET.get("q", ""))
    return JsonResponse({"results": results})


@require_safe
@public_cache
def quiz_detail(request, slug):
    detail = services.quiz_detail(slug)
    if detail is None:
        raise Http404
    quiz = detail.quiz
    path = reverse("catalog:quiz_detail", args=[quiz.slug])
    meta = build_meta(
        title=quiz.seo_title or quiz.title,
        description=quiz.seo_description or quiz.short_description,
        path=path,
        image_url=(quiz.og_image.url if quiz.og_image else quiz.cover_large_url),
        image_alt=quiz.cover_alt,
        jsonld=[
            breadcrumbs_jsonld(
                [
                    (_("Ana sayfa"), reverse("catalog:home")),
                    (quiz.category.name, reverse("catalog:category", args=[quiz.category.slug])),
                    (quiz.title, path),
                ]
            )
        ],
    )
    return render(
        request,
        "catalog/quiz_detail.html",
        {"quiz": quiz, "similar": detail.similar, "meta": meta},
    )
