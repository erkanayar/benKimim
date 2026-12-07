from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from apps.quizzes.art import ART, render_cover, render_outcome
from apps.quizzes.content_loader import CONTENT_DIR, IMAGE_DIR_NAME, read_content

# High enough that the flat colours and sharp edges stay clean after the site makes its
# own 480/960/1440 px copies of the cover (86 until 2026-12-08).
QUALITY = 94


class Command(BaseCommand):
    help = (
        "Draw the cover and result illustrations of the launch content into "
        "apps/quizzes/content/images/<quiz>/ (cover.webp, <outcome>.webp)."
    )

    def add_arguments(self, parser):
        parser.add_argument("--quiz", help="Only this quiz slug.")
        parser.add_argument("--output", type=Path, help="Write here instead of the content dir.")

    def handle(self, *args, **options):
        categories, quizzes = read_content()
        tones = {category["slug"]: category["color"] for category in categories}
        if options["quiz"]:
            quizzes = [spec for spec in quizzes if spec["slug"] == options["quiz"]]
            if not quizzes:
                raise CommandError(f"unknown quiz {options['quiz']!r}")
        root = options["output"] or CONTENT_DIR / IMAGE_DIR_NAME
        for spec in quizzes:
            slug = spec["slug"]
            if slug not in ART:
                raise CommandError(f"{slug}: no illustration is defined")
            folder = root / slug
            folder.mkdir(parents=True, exist_ok=True)
            tone = tones[spec["category"]]
            images = {"cover": render_cover(slug, tone)}
            for outcome in spec["outcomes"]:
                images[outcome["key"]] = render_outcome(slug, outcome["key"], tone)
            for name, image in images.items():
                path = folder / f"{name}.webp"
                image.save(path, "WEBP", quality=QUALITY, method=6)
                self.stdout.write(f"{path.relative_to(root)} ({path.stat().st_size // 1024} KB)")
