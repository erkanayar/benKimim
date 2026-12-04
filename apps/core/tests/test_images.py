import io

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from PIL import Image

from apps.core.forms import SafeImageFormMixin
from apps.core.images import MAX_IMAGE_BYTES, reencode_image, validate_image_size


def image_upload(fmt="PNG", size=(20, 10), name="foto.png", exif=False):
    buffer = io.BytesIO()
    image = Image.new("RGB", size, "purple")
    kwargs = {}
    if exif:
        data = Image.Exif()
        data[0x010F] = "GizliKamera"  # Make
        kwargs["exif"] = data
    image.save(buffer, fmt, **kwargs)
    return SimpleUploadedFile(name, buffer.getvalue())


class ReencodeTests(SimpleTestCase):
    def test_formats_are_reencoded_with_random_names(self):
        for fmt, ext in (("PNG", "png"), ("JPEG", "jpg"), ("WEBP", "webp")):
            with self.subTest(fmt=fmt):
                result = reencode_image(image_upload(fmt, name=f"benim fotoğrafım.{ext}"))
                self.assertRegex(result.name, rf"^[0-9a-f]{{32}}\.{ext}$")
                with Image.open(result) as reopened:
                    self.assertEqual(reopened.format, fmt)
                    self.assertEqual(reopened.size, (20, 10))

    def test_exif_is_removed(self):
        result = reencode_image(image_upload("JPEG", name="a.jpg", exif=True))
        with Image.open(result) as reopened:
            self.assertNotIn(0x010F, reopened.getexif())

    def test_not_an_image(self):
        with self.assertRaises(ValidationError):
            reencode_image(SimpleUploadedFile("a.png", b"<svg onload=alert(1)>"))

    def test_disallowed_format(self):
        with self.assertRaises(ValidationError) as ctx:
            reencode_image(image_upload("GIF", name="a.gif"))
        self.assertEqual(ctx.exception.code, "invalid_format")

    def test_too_many_pixels(self):
        with self.assertRaises(ValidationError) as ctx:
            reencode_image(image_upload("PNG", size=(4001, 1)))
        self.assertEqual(ctx.exception.code, "image_too_big")

    def test_size_limit(self):
        big = SimpleUploadedFile("a.png", b"0" * (MAX_IMAGE_BYTES + 1))
        with self.assertRaises(ValidationError):
            validate_image_size(big)


class SafeImageFormTests(SimpleTestCase):
    def test_form_reencodes_and_reports_errors(self):
        from django import forms

        class PlainForm(SafeImageFormMixin, forms.Form):
            image = forms.ImageField()

        upload = image_upload()
        form = PlainForm(files={"image": upload})
        self.assertTrue(form.is_valid(), form.errors)
        self.assertNotEqual(form.cleaned_data["image"].name, "foto.png")

        gif = image_upload("GIF", name="a.gif")
        form = PlainForm(files={"image": gif})
        self.assertFalse(form.is_valid())
        self.assertIn("image", form.errors)
