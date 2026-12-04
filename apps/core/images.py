"""Upload validation and re-encoding for admin-uploaded images.

Rules (docs/SECURITY_PRIVACY.md): JPEG/PNG/WebP only (no SVG), ≤ 4 MB, the file must
open with Pillow, and it is re-encoded (drops EXIF/metadata) under a random name.
"""

import io
import uuid

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.core.validators import FileExtensionValidator
from django.utils.translation import gettext as _
from PIL import Image, ImageOps, UnidentifiedImageError

MAX_IMAGE_BYTES = 4 * 1024 * 1024
MAX_IMAGE_SIDE = 4000
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png", "webp"]
# Pillow format name → (extension, content type)
ALLOWED_FORMATS = {
    "JPEG": ("jpg", "image/jpeg"),
    "PNG": ("png", "image/png"),
    "WEBP": ("webp", "image/webp"),
}

validate_image_extension = FileExtensionValidator(ALLOWED_EXTENSIONS)


def validate_image_size(file) -> None:
    if file.size > MAX_IMAGE_BYTES:
        raise ValidationError(_("Görsel en fazla 4 MB olabilir."), code="image_too_large")


IMAGE_VALIDATORS = [validate_image_extension, validate_image_size]


def reencode_image(file):
    """Validate the real image content and return a re-encoded upload with a random name."""
    validate_image_size(file)
    file.seek(0)
    try:
        with Image.open(file) as probe:
            fmt = probe.format
            probe.verify()
    except (UnidentifiedImageError, OSError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValidationError(_("Dosya geçerli bir görsel değil."), code="invalid_image") from exc

    if fmt not in ALLOWED_FORMATS:
        raise ValidationError(
            _("Yalnızca JPEG, PNG veya WebP görsel yüklenebilir."), code="invalid_format"
        )

    file.seek(0)
    with Image.open(file) as image:
        if max(image.size) > MAX_IMAGE_SIDE:
            raise ValidationError(
                _("Görselin kenarı en fazla %(max)s piksel olabilir.") % {"max": MAX_IMAGE_SIDE},
                code="image_too_big",
            )
        image = ImageOps.exif_transpose(image)
        buffer = io.BytesIO()
        if fmt == "JPEG":
            image.convert("RGB").save(buffer, "JPEG", quality=85, optimize=True)
        elif fmt == "PNG":
            image.save(buffer, "PNG", optimize=True)
        else:
            image.save(buffer, "WEBP", quality=85)

    extension, content_type = ALLOWED_FORMATS[fmt]
    size = buffer.tell()
    buffer.seek(0)
    return InMemoryUploadedFile(
        buffer, None, f"{uuid.uuid4().hex}.{extension}", content_type, size, None
    )
