import io

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from apps.catalog import services
from apps.catalog.models import Quiz
from apps.quizzes.tests.factories import make_quiz


def png(size):
    buffer = io.BytesIO()
    Image.new("RGB", size, "purple").save(buffer, "PNG")
    return SimpleUploadedFile("kapak.png", buffer.getvalue(), content_type="image/png")


class CoverVariantTests(TestCase):
    def test_upload_builds_three_webp_sizes(self):
        quiz = make_quiz(cover_image=png((1600, 900)), cover_alt="Mor kapak")
        quiz.refresh_from_db()
        for field, width in (("cover_480", 480), ("cover_960", 960), ("cover_1440", 1440)):
            with self.subTest(field=field), getattr(quiz, field).open() as file:
                with Image.open(file) as image:
                    self.assertEqual(image.format, "WEBP")
                    self.assertEqual(image.width, width)
        self.assertEqual((quiz.cover_width, quiz.cover_height), (1440, 810))
        self.assertRegex(quiz.cover_960.name, r"^quizzes/covers/[0-9a-f]{32}-960\.webp$")
        self.assertEqual(
            quiz.cover_srcset,
            f"{quiz.cover_480.url} 480w, {quiz.cover_960.url} 960w, {quiz.cover_1440.url} 1440w",
        )
        self.assertEqual(quiz.cover_large_url, quiz.cover_1440.url)

    def test_older_covers_without_the_large_copy_still_work(self):
        quiz = make_quiz(cover_image=png((1600, 900)), cover_alt="Mor kapak")
        Quiz.objects.filter(pk=quiz.pk).update(cover_1440="")
        quiz.refresh_from_db()
        self.assertEqual(quiz.cover_srcset, f"{quiz.cover_480.url} 480w, {quiz.cover_960.url} 960w")
        self.assertEqual(quiz.cover_large_url, quiz.cover_960.url)

    def test_card_sizes_match_the_grid(self):
        quiz = make_quiz(cover_image=png((1600, 900)), cover_alt="Mor kapak", is_featured=True)
        Quiz.objects.filter(pk=quiz.pk).update(status=Quiz.Status.PUBLISHED)
        services.bump_cache_generation()
        html = self.client.get(reverse("catalog:quiz_list")).content.decode()
        self.assertIn('sizes="(min-width: 1152px) 355px, (min-width: 1024px) 33vw', html)
        self.assertNotIn('sizes="(min-width: 1024px) 360px', html)

    def test_small_images_are_not_upscaled(self):
        quiz = make_quiz(cover_image=png((300, 200)), cover_alt="Küçük")
        with quiz.cover_960.open() as file, Image.open(file) as image:
            self.assertEqual(image.size, (300, 200))
        self.assertEqual((quiz.cover_width, quiz.cover_height), (300, 200))

    def test_plain_saves_do_not_rebuild_and_removal_clears(self):
        quiz = make_quiz(cover_image=png((1000, 500)), cover_alt="Kapak")
        name = quiz.cover_960.name
        quiz.title = "Yeni başlık"
        quiz.save()
        self.assertEqual(quiz.cover_960.name, name)

        quiz.cover_image = None
        quiz.save()
        quiz.refresh_from_db()
        self.assertFalse(quiz.cover_480)
        self.assertFalse(quiz.cover_960)
        self.assertIsNone(quiz.cover_width)

    def test_card_uses_srcset_and_lazy_loading(self):
        quiz = make_quiz(cover_image=png((1600, 900)), cover_alt="Mor kapak")
        Quiz.objects.filter(pk=quiz.pk).update(status=Quiz.Status.PUBLISHED)
        services.bump_cache_generation()
        quiz.refresh_from_db()
        html = self.client.get(reverse("catalog:quiz_list")).content.decode()
        self.assertIn(f'srcset="{quiz.cover_srcset}"', html)
        self.assertIn('width="1440" height="810" alt="Mor kapak"', html)
        self.assertIn('fetchpriority="high"', html)  # first card is the LCP candidate

        detail = self.client.get(quiz.get_absolute_url()).content.decode()
        self.assertIn(
            f'<meta property="og:image" content="http://localhost:8000{quiz.cover_1440.url}">',
            detail,
        )
