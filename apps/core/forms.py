from django import forms
from django.core.files.uploadedfile import UploadedFile

from .images import reencode_image


class SafeImageFormMixin:
    """Re-encode every newly uploaded image in ``clean()`` (see apps.core.images)."""

    def clean(self):
        cleaned = super().clean()
        for name, field in self.fields.items():
            value = cleaned.get(name)
            if isinstance(field, forms.ImageField) and isinstance(value, UploadedFile):
                try:
                    cleaned[name] = reencode_image(value)
                except forms.ValidationError as exc:
                    self.add_error(name, exc)
        return cleaned


class SafeImageModelForm(SafeImageFormMixin, forms.ModelForm):
    """Base for admin forms with image uploads."""
