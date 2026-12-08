from django.core.management.base import BaseCommand, CommandError

from apps.quizzes.content_loader import ContentError, load_content


class Command(BaseCommand):
    help = (
        "Load the approved launch content (apps/quizzes/content/) with its images. New "
        "quizzes are created and published; existing quiz slugs are skipped. All or nothing."
    )

    def add_arguments(self, parser):
        parser.add_argument("--draft", action="store_true", help="Create quizzes as drafts.")
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate everything (image files too), upload nothing, then roll back.",
        )
        parser.add_argument(
            "--fill-images",
            action="store_true",
            help="Also give existing quizzes the images they are missing (never replaces one).",
        )
        parser.add_argument(
            "--replace-images",
            action="store_true",
            help=(
                "Replace existing quizzes' cover and outcome images with the files in the "
                "content folder. Old files are kept: past results still point at them."
            ),
        )
        parser.add_argument(
            "--sync-questions",
            action="store_true",
            help=(
                "Update existing quizzes' question/option texts, points, weights and AI mode "
                "from the JSON (matched by order; options may be added or removed)."
            ),
        )

        parser.add_argument(
            "--rebuild",
            action="append",
            default=[],
            metavar="SLUG",
            help=(
                "Rebuild this existing quiz from its JSON: fields, outcomes (matched by key; "
                "missing keys are deleted), questions and images. Past results keep their "
                "snapshots. Repeat for more quizzes."
            ),
        )

    def handle(self, *args, **options):
        try:
            result = load_content(
                publish=not options["draft"],
                dry_run=options["dry_run"],
                fill_images=options["fill_images"],
                sync_questions=options["sync_questions"],
                replace_images=options["replace_images"],
                rebuild=options["rebuild"],
            )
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
        for slug in result.quizzes_synced:
            self.stdout.write(self.style.SUCCESS(f"{prefix}synced: {slug}"))
        for slug in result.quizzes_rebuilt:
            self.stdout.write(self.style.SUCCESS(f"{prefix}rebuilt: {slug}"))
        for slug in result.quizzes_skipped:
            self.stdout.write(f"exists, skipped: {slug}")
        self.stdout.write(f"{prefix}images: {len(result.images_added)} added")
        for slug, warnings in result.warnings.items():
            for warning in warnings:
                self.stdout.write(self.style.WARNING(f"{slug}: {warning}"))
