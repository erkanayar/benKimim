"""Keep denormalized quiz fields in sync with content changes.

- ``question_count`` follows question saves/deletes.
- ``version`` goes up when scoring-relevant content of a *published* quiz changes
  (questions, options, weights, outcomes, traits). Every change counts; the number
  only needs to change, not to be contiguous.
"""

from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from apps.catalog.models import Quiz
from apps.catalog.services import bump_cache_generation

from .models import Option, OptionWeight, Outcome, Question, Trait


def _bump(quiz_id) -> None:
    Quiz(pk=quiz_id).bump_version_if_published()


@receiver(post_save, sender=Question)
@receiver(post_delete, sender=Question)
def question_changed(sender, instance, **kwargs):
    # On quiz deletion, questions are removed before the quiz row, so this stays safe.
    Quiz(pk=instance.quiz_id).refresh_question_count()
    _bump(instance.quiz_id)
    bump_cache_generation()  # question_count is shown on public cards


@receiver(post_save, sender=Outcome)
@receiver(post_delete, sender=Outcome)
@receiver(post_save, sender=Trait)
@receiver(post_delete, sender=Trait)
def quiz_part_changed(sender, instance, **kwargs):
    _bump(instance.quiz_id)


@receiver(post_save, sender=Option)
@receiver(post_delete, sender=Option)
def option_changed(sender, instance, **kwargs):
    quiz_id = Question.objects.filter(pk=instance.question_id).values_list("quiz_id", flat=True)
    for value in quiz_id:
        _bump(value)


@receiver(post_save, sender=OptionWeight)
@receiver(post_delete, sender=OptionWeight)
def weight_changed(sender, instance, **kwargs):
    quiz_ids = Option.objects.filter(pk=instance.option_id).values_list(
        "question__quiz_id", flat=True
    )
    for value in quiz_ids:
        _bump(value)
