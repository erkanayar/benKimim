from django.core.management.base import BaseCommand, CommandError

from apps.quizzes.content_loader import ContentError, load_content


class Command(BaseCommand):
    help = (
        "Load the approved launch content (apps/quizzes/content/). New quizzes are created "
        "and published; existing quiz slugs are skipped. All or nothing."
    )

    def add_arguments(self, parser):
        parser.add_argument("--draft", action="store_true", help="Create quizzes as drafts.")
        parser.add_argument(
            "--dry-run", action="store_true", help="Validate everything, then roll back."
        )

    def handle(self, *args, **options):
        try:
            result = load_content(publish=not options["draft"], dry_run=options["dry_run"])
        except ContentError as exc:
            raise CommandError(f"Nothing was written. {exc}") from exc

        prefix = "[dry run, rolled back] " if options["dry_run"] else ""
        self.stdout.write(
            f"{prefix}categories: {len(result.categories_created)} created, "
            f"{len(result.categories_updated)} updated"
        )
        for quiz in result.quizzes_created:
            self.stdout.write(
                self.style.SUCCESS(f"{prefix}created: {quiz.slug} ({quiz.get_status_display()})")
            )
        for slug in result.quizzes_skipped:
            self.stdout.write(f"exists, skipped: {slug}")
        for slug, warnings in result.warnings.items():
            for warning in warnings:
                self.stdout.write(self.style.WARNING(f"{slug}: {warning}"))
