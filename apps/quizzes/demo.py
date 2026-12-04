"""Demo content: one quiz per scoring strategy (local/staging only, via seed_demo)."""

from django.db import transaction

from apps.catalog.models import Category, Quiz

from .models import Option, OptionWeight, Outcome, Question, Trait
from .services import publish_quiz

DEMO_CATEGORY = {
    "slug": "demo",
    "name": "Demo",
    "description": "Örnek testler (yalnızca geliştirme).",
}

RANGE_QUIZ = {
    "slug": "demo-zihinsel-yasin-kac",
    "title": "Zihinsel yaşın kaç? (demo)",
    "short_description": "Klasik puanlama stratejisi için örnek test.",
    "strategy": Quiz.ScoringStrategy.RANGE,
    "questions": [
        (
            "Cumartesi sabahı ne yaparsın?",
            [
                ("Erkenden koşuya çıkarım", 2),
                ("Kahvaltı hazırlarım", 1),
                ("Öğlene kadar uyurum", 0),
            ],
        ),
        ("En sevdiğin müzik hangisi?", [("Klasik müzik", 2), ("Pop", 1), ("Ne çıkarsa", 0)]),
        (
            "Yeni bir uygulama denerken…",
            [("Önce kılavuzu okurum", 2), ("Biraz kurcalarım", 1), ("Hemen her tuşa basarım", 0)],
        ),
    ],
    "outcomes": [
        ("Genç ruhlu", "İçindeki çocuk hâlâ oyun oynuyor.", 0, 2),
        ("Tam kıvamında", "Enerjin ve olgunluğun dengede.", 3, 4),
        ("Bilge ruh", "Sakin, planlı ve derin düşünen birisin.", 5, 6),
    ],
}

MATCH_QUIZ = {
    "slug": "demo-hangi-orman-hayvanisin",
    "title": "Hangi orman hayvanısın? (demo)",
    "short_description": "Kategori eşleştirme stratejisi için örnek test.",
    "strategy": Quiz.ScoringStrategy.OUTCOME_MATCH,
    "outcomes": [
        ("Baykuş", "Gözlemci ve sakin birisin."),
        ("Tilki", "Meraklı ve pratik zekâlısın."),
        ("Ayı", "Güçlü ve korumacısın."),
    ],
    # option text → outcome index it supports
    "questions": [
        (
            "Bir partide genelde…",
            [("Kenardan izlerim", 0), ("Herkesle tanışırım", 1), ("Arkadaşlarımı kollarım", 2)],
        ),
        (
            "Bir sorunla karşılaşınca…",
            [("Önce düşünürüm", 0), ("Hızlı bir çözüm bulurum", 1), ("Göğüs gererim", 2)],
        ),
        (
            "Hafta sonu planın?",
            [("Kitap okumak", 0), ("Yeni bir yer keşfetmek", 1), ("Ailemle vakit geçirmek", 2)],
        ),
    ],
}

TRAIT_QUIZ = {
    "slug": "demo-calisma-tarzin-nasil",
    "title": "Çalışma tarzın nasıl? (demo)",
    "short_description": "Özellik profili stratejisi için örnek test.",
    "strategy": Quiz.ScoringStrategy.TRAIT_PROFILE,
    "traits": [("sosyal", "Sosyallik"), ("planli", "Planlılık")],
    "outcomes": [
        (
            "Takım oyuncusu",
            "İnsanlarla birlikte ve akışta çalışırsın.",
            {"sosyal": 90, "planli": 30},
        ),
        ("Stratejist", "Tek başına, planlı ve odaklı çalışırsın.", {"sosyal": 20, "planli": 90}),
        ("Orkestra şefi", "Hem plan yapar hem ekibi toplarsın.", {"sosyal": 80, "planli": 80}),
        ("Özgür ruh", "Yalnız ve doğaçlama çalışmayı seversin.", {"sosyal": 20, "planli": 20}),
    ],
    # option text → {trait key: weight}
    "questions": [
        (
            "Yeni bir projeye nasıl başlarsın?",
            [
                ("Ekiple beyin fırtınası", {"sosyal": 2}),
                ("Ayrıntılı plan", {"planli": 2}),
                ("Hemen denemeye başlarım", {}),
            ],
        ),
        (
            "Toplantılar senin için…",
            [
                ("Enerji kaynağı", {"sosyal": 2}),
                ("Gündemi olmalı", {"planli": 1}),
                ("Kaçınılacak şey", {"sosyal": -1}),
            ],
        ),
        (
            "Son teslim tarihine…",
            [
                ("Günler önce hazırım", {"planli": 2}),
                ("Son gün ekiple yetiştiririz", {"sosyal": 1}),
                ("Son dakikaya kalır", {"planli": -1}),
            ],
        ),
    ],
}


def _category():
    category, _created = Category.objects.get_or_create(
        slug=DEMO_CATEGORY["slug"],
        defaults={"name": DEMO_CATEGORY["name"], "description": DEMO_CATEGORY["description"]},
    )
    return category


def _quiz(category, spec):
    return Quiz.objects.create(
        category=category,
        slug=spec["slug"],
        title=spec["title"],
        short_description=spec["short_description"],
        description=spec["short_description"],
        scoring_strategy=spec["strategy"],
    )


def _questions(quiz, rows):
    """Create questions; yield (Option, payload) for each option."""
    for q_index, (text, options) in enumerate(rows, start=1):
        question = Question.objects.create(quiz=quiz, text=text, order=q_index)
        for o_index, (option_text, payload) in enumerate(options, start=1):
            points = payload if isinstance(payload, int) and quiz.scoring_strategy == "range" else 0
            option = Option.objects.create(
                question=question, text=option_text, order=o_index, points=points
            )
            yield option, payload


def build_range(category):
    quiz = _quiz(category, RANGE_QUIZ)
    for order, (title, desc, low, high) in enumerate(RANGE_QUIZ["outcomes"]):
        Outcome.objects.create(
            quiz=quiz,
            title=title,
            short_description=desc,
            min_score=low,
            max_score=high,
            tie_break_order=order,
        )
    list(_questions(quiz, RANGE_QUIZ["questions"]))
    return quiz


def build_match(category):
    quiz = _quiz(category, MATCH_QUIZ)
    outcomes = [
        Outcome.objects.create(quiz=quiz, title=title, short_description=desc, tie_break_order=i)
        for i, (title, desc) in enumerate(MATCH_QUIZ["outcomes"])
    ]
    for option, index in _questions(quiz, MATCH_QUIZ["questions"]):
        OptionWeight.objects.create(option=option, outcome=outcomes[index], weight=2)
    return quiz


def build_trait(category):
    quiz = _quiz(category, TRAIT_QUIZ)
    traits = {
        key: Trait.objects.create(quiz=quiz, key=key, name=name, order=i)
        for i, (key, name) in enumerate(TRAIT_QUIZ["traits"])
    }
    for i, (title, desc, target) in enumerate(TRAIT_QUIZ["outcomes"]):
        Outcome.objects.create(
            quiz=quiz,
            title=title,
            short_description=desc,
            target_profile=target,
            tie_break_order=i,
        )
    for option, weights in _questions(quiz, TRAIT_QUIZ["questions"]):
        for key, weight in weights.items():
            OptionWeight.objects.create(option=option, trait=traits[key], weight=weight)
    return quiz


BUILDERS = [
    (RANGE_QUIZ["slug"], build_range),
    (MATCH_QUIZ["slug"], build_match),
    (TRAIT_QUIZ["slug"], build_trait),
]


@transaction.atomic
def seed_demo(publish: bool = True) -> tuple[list[Quiz], list[str]]:
    """Create missing demo quizzes. Existing ones (by slug) are left untouched."""
    category = _category()
    created, skipped = [], []
    for slug, builder in BUILDERS:
        if Quiz.objects.filter(slug=slug).exists():
            skipped.append(slug)
            continue
        quiz = builder(category)
        if publish:
            publish_quiz(quiz)
        created.append(quiz)
    return created, skipped
