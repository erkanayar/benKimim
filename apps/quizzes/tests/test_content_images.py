import json
import shutil
import tempfile
from io import StringIO
from pathlib import Path
from unittest import mock

from django.core.files.base import ContentFile
from django.core.management import CommandError, call_command
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from apps.catalog.models import Category, Quiz
from apps.quizzes.art import ART, render_cover, render_outcome
from apps.quizzes.content_loader import (
    CONTENT_DIR,
    IMAGE_DIR_NAME,
    ContentError,
    collect_images,
    load_content,
    read_content,
)
from apps.quizzes.models import Outcome

IMAGE_DIR = CONTENT_DIR / IMAGE_DIR_NAME
IMAGE_COUNT = 197  # 25 covers + 172 outcomes


class ContentImageFilesTests(TestCase):
    """The committed illustrations match the content (Faz 7 step C)."""

    def test_every_quiz_and_outcome_has_art_and_alt_text(self):
        _categories, quizzes = read_content()
        self.assertEqual(set(ART), {spec["slug"] for spec in quizzes})
        total = 0
        for spec in quizzes:
            with self.subTest(spec["slug"]):
                keys = [item["key"] for item in spec["outcomes"]]
                self.assertEqual(set(ART[spec["slug"]][1]), set(keys))
                images = collect_images(spec)
                self.assertIsNotNone(images.cover)
                self.assertEqual(set(images.outcomes), set(keys))
                total += 1 + len(images.outcomes)
        self.assertEqual(total, IMAGE_COUNT)

    def test_files_are_webp_in_the_planned_sizes(self):
        for path in sorted(IMAGE_DIR.glob("*/*.webp")):
            with self.subTest(str(path.relative_to(IMAGE_DIR))), Image.open(path) as image:
                self.assertEqual(image.format, "WEBP")
                expected = (1920, 1080) if path.stem == "cover" else (800, 800)
                self.assertEqual(image.size, expected)
                self.assertLess(path.stat().st_size, 200 * 1024)

    def test_alt_texts_are_unique_and_short(self):
        _categories, quizzes = read_content()
        alts = []
        for spec in quizzes:
            alts.append(spec["cover_alt"])
            alts += [item["image_alt"] for item in spec["outcomes"]]
        self.assertEqual(len(alts), IMAGE_COUNT)
        self.assertEqual(len(alts), len(set(alts)))
        for alt in alts:
            self.assertTrue(10 <= len(alt) <= 150, alt)


class RenderTests(TestCase):
    def test_render_sizes(self):
        cover = render_cover("hangi-kahve-tursun", "brand", width=384)
        self.assertEqual(cover.size, (384, 216))
        self.assertEqual(cover.mode, "RGB")
        outcome = render_outcome("ne-kadar-nostaljiksin", "zaman-yolcusu", "peach", size=96)
        self.assertEqual(outcome.size, (96, 96))

    def test_rendering_is_deterministic(self):
        first = render_outcome("iletisim-tarzin-ne", "arabulucu", "pink", size=64)
        second = render_outcome("iletisim-tarzin-ne", "arabulucu", "pink", size=64)
        self.assertEqual(first.tobytes(), second.tobytes())

    def test_every_motif_draws_something(self):
        for slug, (_hero, outcomes) in ART.items():
            for key in outcomes:
                with self.subTest(f"{slug}/{key}"):
                    image = render_outcome(slug, key, "brand", size=48)
                    colors = image.getcolors(maxcolors=48 * 48)
                    self.assertGreater(len(colors), 20)


class BuildCommandTests(TestCase):
    def setUp(self):
        self.out = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.out)

    def test_writes_cover_and_outcomes(self):
        small = Image.new("RGB", (8, 8), "white")
        with (
            mock.patch(
                "apps.quizzes.management.commands.build_content_images.render_cover",
                return_value=small,
            ) as cover,
            mock.patch(
                "apps.quizzes.management.commands.build_content_images.render_outcome",
                return_value=small,
            ),
        ):
            call_command(
                "build_content_images",
                "--quiz",
                "ne-kadar-meraklisin",
                "--output",
                str(self.out),
                stdout=StringIO(),
            )
        cover.assert_called_once_with("ne-kadar-meraklisin", "peach")
        names = sorted(path.name for path in (self.out / "ne-kadar-meraklisin").iterdir())
        self.assertEqual(
            names,
            [
                "bitmeyen-soru-isareti.webp",
                "cover.webp",
                "dengeli-kasif.webp",
                "hevesli-arastirmaci.webp",
                "merakli-gozlemci.webp",
                "secici-merakli.webp",
            ],
        )

    def test_unknown_quiz(self):
        with self.assertRaisesMessage(CommandError, "unknown quiz"):
            call_command("build_content_images", "--quiz", "yok", "--output", str(self.out))


class LoadImagesTests(TestCase):
    def test_images_are_attached_with_alt_texts(self):
        result = load_content()
        self.assertEqual(len(result.images_added), IMAGE_COUNT)
        for quiz in Quiz.objects.all():
            with self.subTest(quiz.slug):
                self.assertTrue(quiz.cover_image)
                self.assertTrue(quiz.cover_alt)
                self.assertTrue(quiz.cover_480 and quiz.cover_960)
                self.assertEqual((quiz.cover_width, quiz.cover_height), (1440, 810))
                self.assertTrue(quiz.cover_image.name.startswith(f"quizzes/covers/{quiz.slug}-"))
        self.assertFalse(Outcome.objects.filter(image="").exists())
        self.assertFalse(Outcome.objects.filter(image_alt="").exists())
        latte = Outcome.objects.get(slug="latte")
        with latte.image.open("rb") as handle:
            self.assertEqual(
                handle.read(), (IMAGE_DIR / "hangi-kahve-tursun" / "latte.webp").read_bytes()
            )

    def test_pages_show_the_images(self):
        load_content()
        quiz = Quiz.objects.get(slug="hangi-kahve-tursun")
        response = self.client.get(quiz.get_absolute_url())
        self.assertContains(response, quiz.cover_480.url)
        self.assertContains(response, f'alt="{quiz.cover_alt}"')
        outcome = quiz.outcomes.get(slug="espresso")
        response = self.client.get(reverse("quizzes:outcome", args=[quiz.slug, outcome.slug]))
        self.assertContains(response, outcome.image.url)
        self.assertContains(response, f'alt="{outcome.image_alt}"')

    def test_dry_run_uploads_nothing(self):
        with mock.patch("apps.quizzes.content_loader._image_upload") as upload:
            result = load_content(dry_run=True)
        upload.assert_not_called()
        self.assertEqual(len(result.images_added), IMAGE_COUNT)
        self.assertFalse(Quiz.objects.exists())

    def test_existing_quizzes_are_not_touched_without_fill(self):
        load_content()
        Quiz.objects.update(cover_image="", cover_alt="")
        result = load_content()
        self.assertEqual(result.images_added, [])
        self.assertFalse(Quiz.objects.exclude(cover_image="").exists())

    def test_fill_images_adds_only_missing_ones(self):
        load_content()
        coffee = Quiz.objects.get(slug="hangi-kahve-tursun")
        Quiz.objects.filter(pk=coffee.pk).update(
            cover_image="", cover_alt="", cover_480="", cover_960=""
        )
        Outcome.objects.filter(quiz=coffee, slug="latte").update(image="", image_alt="")
        espresso = Outcome.objects.get(quiz=coffee, slug="espresso")
        espresso.image = ContentFile(b"admin", name="admin.webp")
        espresso.image_alt = "Admin'den yüklendi"
        espresso.save()
        espresso.refresh_from_db()
        admin_name = espresso.image.name
        coffee.refresh_from_db()
        version = coffee.version

        result = load_content(fill_images=True)

        self.assertEqual(
            result.images_added, ["hangi-kahve-tursun/cover", "hangi-kahve-tursun/latte"]
        )
        coffee.refresh_from_db()
        self.assertTrue(coffee.cover_image and coffee.cover_480 and coffee.cover_960)
        self.assertTrue(coffee.cover_alt)
        latte = Outcome.objects.get(quiz=coffee, slug="latte")
        self.assertTrue(latte.image)
        self.assertTrue(latte.image_alt)
        espresso.refresh_from_db()
        self.assertEqual(espresso.image.name, admin_name)
        self.assertEqual(espresso.image_alt, "Admin'den yüklendi")
        self.assertGreater(coffee.version, version)  # outcome change resets progress/AI cache

    def test_replace_images_uploads_new_files_without_a_version_bump(self):
        load_content()
        coffee = Quiz.objects.get(slug="hangi-kahve-tursun")
        Quiz.objects.filter(pk=coffee.pk).update(cover_1440="")
        old_cover = coffee.cover_image.name
        latte = Outcome.objects.get(quiz=coffee, slug="latte")
        old_latte = latte.image.name
        version = coffee.version

        result = load_content(replace_images=True)

        self.assertIn("hangi-kahve-tursun/cover", result.images_added)
        self.assertIn("hangi-kahve-tursun/latte", result.images_added)
        coffee.refresh_from_db()
        latte.refresh_from_db()
        self.assertNotEqual(coffee.cover_image.name, old_cover)
        self.assertTrue(coffee.cover_1440)
        self.assertNotEqual(latte.image.name, old_latte)
        self.assertTrue(latte.image.storage.exists(old_latte))  # old snapshots keep working
        self.assertEqual(coffee.version, version)

    def test_replace_images_dry_run_writes_nothing(self):
        load_content()
        latte = Outcome.objects.get(slug="latte")
        result = load_content(replace_images=True, dry_run=True)
        self.assertEqual(len(result.images_added), IMAGE_COUNT)
        latte_after = Outcome.objects.get(slug="latte")
        self.assertEqual(latte_after.image.name, latte.image.name)

    def test_fill_images_dry_run_reports_without_writing(self):
        load_content()
        Outcome.objects.filter(slug="latte").update(image="", image_alt="")
        result = load_content(fill_images=True, dry_run=True)
        self.assertEqual(result.images_added, ["hangi-kahve-tursun/latte"])
        self.assertFalse(Outcome.objects.get(slug="latte").image)


class BrokenImageTests(TestCase):
    """Image problems are found before anything is written."""

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        shutil.copytree(CONTENT_DIR, self.dir, dirs_exist_ok=True)
        self.images = self.dir / IMAGE_DIR_NAME / "hangi-kahve-tursun"

    def edit(self, change):
        path = self.dir / "quizzes" / "hangi-kahve-tursun.json"
        spec = json.loads(path.read_text("utf-8"))
        change(spec)
        path.write_text(json.dumps(spec, ensure_ascii=False), "utf-8")

    def assert_nothing_written(self, message):
        with (
            mock.patch("apps.quizzes.content_loader._image_upload") as upload,
            self.assertRaisesMessage(ContentError, message),
        ):
            load_content(self.dir)
        upload.assert_not_called()
        self.assertFalse(Quiz.objects.exists())
        self.assertFalse(Category.objects.exists())

    def test_image_without_alt(self):
        self.edit(lambda spec: spec["outcomes"][0].__setitem__("image_alt", " "))
        self.assert_nothing_written("hangi-kahve-tursun/espresso: image needs an alt text")

    def test_alt_without_image(self):
        (self.images / "cover.webp").unlink()
        self.assert_nothing_written("hangi-kahve-tursun/cover: alt text given but no image file")

    def test_unknown_image_file(self):
        shutil.copy(self.images / "latte.webp", self.images / "mocha.webp")
        self.assert_nothing_written("image files without a quiz part: mocha")

    def test_invalid_image_file(self):
        (self.images / "latte.webp").write_bytes(b"not an image")
        self.assert_nothing_written("hangi-kahve-tursun/latte: not a valid image")

    def test_disallowed_format(self):
        (self.images / "latte.webp").unlink()
        Image.new("RGB", (8, 8)).save(self.images / "latte.gif", "GIF")
        self.assert_nothing_written("only JPEG, PNG or WebP")

    def test_alt_too_long(self):
        self.edit(lambda spec: spec.__setitem__("cover_alt", "x" * 151))
        self.assert_nothing_written("alt text is longer than 150")

    def test_quiz_without_images_still_loads(self):
        shutil.rmtree(self.images)

        def drop_alts(spec):
            spec.pop("cover_alt")
            for item in spec["outcomes"]:
                item.pop("image_alt")

        self.edit(drop_alts)
        result = load_content(self.dir)
        self.assertEqual(len(result.images_added), IMAGE_COUNT - 9)  # coffee: cover + 8
        coffee = Quiz.objects.get(slug="hangi-kahve-tursun")
        self.assertFalse(coffee.cover_image)
        self.assertEqual(coffee.status, Quiz.Status.PUBLISHED)


class LoadCommandImageTests(TestCase):
    def test_output_and_fill_flag(self):
        out = StringIO()
        call_command("load_content", stdout=out)
        self.assertIn(f"images: {IMAGE_COUNT} added", out.getvalue())
        Outcome.objects.filter(slug="latte").update(image="", image_alt="")
        out = StringIO()
        call_command("load_content", "--fill-images", stdout=out)
        self.assertIn("images: 1 added", out.getvalue())
