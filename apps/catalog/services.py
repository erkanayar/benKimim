"""Read side of the catalog: public queries and their cache (docs/ARCHITECTURE.md §6).

Cached blocks live under a *generation* token; any catalog content change replaces the
token (``bump_cache_generation``) so every cached block is invalidated at once without
knowing individual keys. Entries also expire after the cache TTL (5 min).
"""

import uuid
from dataclasses import dataclass

from django.core.cache import cache
from django.core.paginator import Paginator
from django.db.models import Count, Q

from apps.core.text import tr_normalize

from .models import Category, Quiz

GENERATION_KEY = "catalog:generation"
PAGE_SIZE = 12
HOME_BLOCK_SIZE = 8
FEATURED_SIZE = 4
SIMILAR_SIZE = 3
SEARCH_MAX_LENGTH = 100
SEARCH_MAX_TERMS = 5
SUGGEST_MIN_LENGTH = 2
SUGGEST_SIZE = 6


class Sort:
    POPULAR = "populer"
    NEW = "yeni"
    CHOICES = (POPULAR, NEW)
    ORDERING = {POPULAR: ("-completion_count", "-published_at"), NEW: ("-published_at", "-id")}


def bump_cache_generation() -> None:
    cache.set(GENERATION_KEY, uuid.uuid4().hex, None)


def _generation() -> str:
    value = cache.get(GENERATION_KEY)
    if value is None:
        value = uuid.uuid4().hex
        cache.set(GENERATION_KEY, value, None)
    return value


def _cached(name: str, builder):
    key = f"catalog:{_generation()}:{name}"
    value = cache.get(key)
    if value is None:
        value = builder()
        if value is not None:  # misses are not cached (random slugs must not fill the table)
            cache.set(key, value)
    return value


def published_quizzes():
    """Quizzes visible to the public: published and in an active category."""
    return Quiz.objects.filter(
        status=Quiz.Status.PUBLISHED, category__is_active=True
    ).select_related("category")


def visible_categories():
    """Active categories that have at least one published quiz."""
    return (
        Category.objects.filter(is_active=True)
        .annotate(published_count=Count("quizzes", filter=Q(quizzes__status=Quiz.Status.PUBLISHED)))
        .filter(published_count__gt=0)
        .order_by("sort_order", "name")  # Meta.ordering is ignored in GROUP BY queries
    )


@dataclass
class HomeBlocks:
    featured: list
    popular: list
    newest: list
    categories: list
    quiz_count: int = 0


def home_blocks() -> HomeBlocks:
    def build():
        quizzes = published_quizzes()
        categories = list(visible_categories())
        return HomeBlocks(
            featured=list(
                quizzes.filter(is_featured=True).order_by("-published_at")[:FEATURED_SIZE]
            ),
            popular=list(quizzes.order_by(*Sort.ORDERING[Sort.POPULAR])[:HOME_BLOCK_SIZE]),
            newest=list(quizzes.order_by(*Sort.ORDERING[Sort.NEW])[:HOME_BLOCK_SIZE]),
            categories=categories,
            # Same filter as published_quizzes(), so no extra COUNT query.
            quiz_count=sum(category.published_count for category in categories),
        )

    return _cached("home", build)


def categories() -> list:
    return _cached("categories", lambda: list(visible_categories()))


def normalize_sort(value: str | None) -> str:
    return value if value in Sort.CHOICES else Sort.POPULAR


def paginate(queryset, page_number):
    """Page of results; invalid or too-large page numbers fall back to the nearest page."""
    return Paginator(queryset, PAGE_SIZE).get_page(page_number)


def quiz_list_page(sort: str, page_number, category: Category | None = None):
    queryset = published_quizzes().order_by(*Sort.ORDERING[sort])
    if category is not None:
        queryset = queryset.filter(category=category)
    return paginate(queryset, page_number)


def get_visible_category(slug: str) -> Category | None:
    return Category.objects.filter(slug=slug, is_active=True).first()


def search_terms(query: str) -> list[str]:
    """Turkish-normalized search words ("IŞIK" → "isik"), at most SEARCH_MAX_TERMS."""
    words = tr_normalize(query[:SEARCH_MAX_LENGTH]).split()
    return list(dict.fromkeys(words))[:SEARCH_MAX_TERMS]


def search_page(query: str, page_number):
    terms = search_terms(query)
    if not terms:
        return None
    queryset = published_quizzes()
    for term in terms:
        queryset = queryset.filter(search_text__contains=term)
    return paginate(queryset.order_by(*Sort.ORDERING[Sort.POPULAR]), page_number)


def search_suggestions(query: str) -> list[dict]:
    """Search-as-you-type: the top published matches as plain display data (one query).

    Same matching as ``search_page``; only what the dropdown shows leaves the server
    (no scores or result data). Queries under SUGGEST_MIN_LENGTH characters return nothing.
    """
    query = query.strip()[:SEARCH_MAX_LENGTH]
    terms = search_terms(query)
    if len(query) < SUGGEST_MIN_LENGTH or not terms:
        return []
    queryset = published_quizzes()
    for term in terms:
        queryset = queryset.filter(search_text__contains=term)
    quizzes = queryset.order_by(*Sort.ORDERING[Sort.POPULAR])[:SUGGEST_SIZE]
    return [
        {
            "title": quiz.title,
            "url": quiz.get_absolute_url(),
            "category": quiz.category.name,
            "color": quiz.category.color,
            "image": quiz.cover_src,
        }
        for quiz in quizzes
    ]


@dataclass
class QuizDetail:
    quiz: Quiz
    similar: list


def quiz_detail(slug: str) -> QuizDetail | None:
    """Published quiz + up to 3 similar ones (same category first, then popular)."""

    def build():
        quiz = published_quizzes().filter(slug=slug).first()
        if quiz is None:
            return None
        others = published_quizzes().exclude(pk=quiz.pk)
        similar = list(
            others.filter(category=quiz.category).order_by(*Sort.ORDERING[Sort.POPULAR])[
                :SIMILAR_SIZE
            ]
        )
        if len(similar) < SIMILAR_SIZE:
            seen = [q.pk for q in similar]
            similar += list(
                others.exclude(pk__in=seen).order_by(*Sort.ORDERING[Sort.POPULAR])[
                    : SIMILAR_SIZE - len(similar)
                ]
            )
        return QuizDetail(quiz=quiz, similar=similar)

    return _cached(f"quiz:{slug}", build)
