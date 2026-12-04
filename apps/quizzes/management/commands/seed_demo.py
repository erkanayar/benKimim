from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from apps.quizzes.demo import seed_demo


class Command(BaseCommand):
    help = "Create one published demo quiz per scoring strategy (local/staging only)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--draft", action="store_true", help="Leave the demo quizzes as drafts."
        )

    def handle(self, *args, **options):
        if not settings.DEMO_SEED_ALLOWED:
            raise CommandError(
                "Demo data is disabled here. Set DEMO_SEED_ALLOWED=true only on local/staging."
            )
        created, skipped = seed_demo(publish=not options["draft"])
        for quiz in created:
            self.stdout.write(
                self.style.SUCCESS(f"created: {quiz.slug} ({quiz.get_status_display()})")
            )
        for slug in skipped:
            self.stdout.write(f"exists, skipped: {slug}")
