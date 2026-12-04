"""Invalidate cached catalog blocks when categories or quizzes change."""

from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import Category, Quiz
from .services import bump_cache_generation


@receiver(post_save, sender=Category)
@receiver(post_delete, sender=Category)
@receiver(post_save, sender=Quiz)
@receiver(post_delete, sender=Quiz)
def catalog_changed(sender, **kwargs):
    bump_cache_generation()
