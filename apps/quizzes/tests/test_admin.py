from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.test import TestCase
from django.urls import reverse

from apps.catalog.models import Quiz
from apps.quizzes.models import OptionWeight, QuizAttempt
from apps.quizzes.services import publish_quiz

from .factories import make_match_quiz, make_range_quiz, make_trait_quiz


def post_data_from(response):
    """Rebuild the POST body of a rendered admin change form (main form + inlines)."""
    data = {}

    def add_form(form):
        for name, field in form.fields.items():
            if field.widget.input_type == "file" if hasattr(field.widget, "input_type") else False:
                continue
            value = form[name].value()
            key = form.add_prefix(name)
            if value is None or value is False:
                continue
            if value is True:
                data[key] = "on"
            elif isinstance(value, list | tuple):
                data[key] = list(value)
            else:
                data[key] = value

    add_form(response.context["adminform"].form)
    for inline in response.context["inline_admin_formsets"]:
        formset = inline.formset
        add_form(formset.management_form)
        for form in formset.forms:
            add_form(form)
    return data


class AdminTestCase(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        self.client.force_login(self.user)

    def messages(self, response):
        return [str(m) for m in get_messages(response.wsgi_request)]


class QuizAdminTests(AdminTestCase):
    def test_changelist_and_change_pages(self):
        quizzes = [make_match_quiz(), make_range_quiz(title="R"), make_trait_quiz(title="T")]
        response = self.client.get(reverse("admin:catalog_quiz_changelist"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "completion_count")
        for quiz in quizzes:
            with self.subTest(strategy=quiz.scoring_strategy):
                response = self.client.get(reverse("admin:catalog_quiz_change", args=[quiz.pk]))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "preview/")
        response = self.client.get(reverse("admin:catalog_quiz_add"))
        self.assertEqual(response.status_code, 200)

    def test_trait_quiz_outcome_has_target_fields(self):
        quiz = make_trait_quiz()
        response = self.client.get(reverse("admin:catalog_quiz_change", args=[quiz.pk]))
        self.assertContains(response, 'name="outcomes-0-target__sosyal"')
        self.assertContains(response, 'name="traits-0-key"')

    def test_range_quiz_outcome_has_score_fields(self):
        quiz = make_range_quiz()
        response = self.client.get(reverse("admin:catalog_quiz_change", args=[quiz.pk]))
        self.assertContains(response, 'name="outcomes-0-min_score"')

    def test_edit_target_profile_and_lines(self):
        quiz = make_trait_quiz()
        url = reverse("admin:catalog_quiz_change", args=[quiz.pk])
        data = post_data_from(self.client.get(url))
        data["outcomes-0-target__sosyal"] = "70"
        data["outcomes-0-strengths"] = "Enerjik\n\n  Neşeli  "
        response = self.client.post(url, data)
        self.assertEqual(
            response.status_code,
            302,
            getattr(response, "context", None) and response.context["errors"],
        )
        outcome = quiz.outcomes.get(title="Sosyal")
        self.assertEqual(outcome.target_profile, {"sosyal": 70})
        self.assertEqual(outcome.strengths, ["Enerjik", "Neşeli"])

    def test_status_cannot_be_set_by_form(self):
        quiz = make_match_quiz()
        url = reverse("admin:catalog_quiz_change", args=[quiz.pk])
        data = post_data_from(self.client.get(url))
        data["status"] = Quiz.Status.PUBLISHED
        self.client.post(url, data)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.DRAFT)

    def test_live_quiz_broken_by_edit_is_unpublished(self):
        quiz = make_match_quiz()
        publish_quiz(quiz)
        url = reverse("admin:catalog_quiz_change", args=[quiz.pk])
        data = post_data_from(self.client.get(url))
        data["outcomes-1-DELETE"] = "on"
        response = self.client.post(url, data, follow=True)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.DRAFT)
        self.assertTrue(any("taslağa" in m for m in self.messages(response)))

    def test_published_quiz_with_attempts_warns(self):
        quiz = make_match_quiz()
        publish_quiz(quiz)
        QuizAttempt.objects.create(quiz=quiz, quiz_version=1, answers_hash="0" * 64)
        response = self.client.get(reverse("admin:catalog_quiz_change", args=[quiz.pk]))
        self.assertTrue(any("1 kez çözüldü" in m for m in self.messages(response)))

    def test_actions(self):
        good, bad = make_match_quiz(), make_match_quiz(title="Bozuk")
        bad.outcomes.all().delete()
        url = reverse("admin:catalog_quiz_changelist")
        ids = [good.pk, bad.pk]

        response = self.client.post(
            url, {"action": "validate_selected", "_selected_action": ids}, follow=True
        )
        text = " ".join(self.messages(response))
        self.assertIn("yayına hazır", text)
        self.assertIn("Hatalar", text)

        response = self.client.post(
            url, {"action": "publish_selected", "_selected_action": ids}, follow=True
        )
        good.refresh_from_db()
        bad.refresh_from_db()
        self.assertEqual(good.status, Quiz.Status.PUBLISHED)
        self.assertEqual(bad.status, Quiz.Status.DRAFT)
        self.assertTrue(any("Yayınlanamadı" in m for m in self.messages(response)))

        self.client.post(url, {"action": "unpublish_selected", "_selected_action": ids})
        good.refresh_from_db()
        self.assertEqual(good.status, Quiz.Status.ARCHIVED)


class PreviewTests(AdminTestCase):
    def test_preview_scores_answers(self):
        quiz = make_match_quiz()
        url = reverse("admin:catalog_quiz_preview", args=[quiz.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "yayına hazır")

        data = {"action": "score"}
        for question in quiz.questions.all():
            data[f"q{question.id}"] = question.options.order_by("order").last().id
        response = self.client.post(url, data)
        self.assertContains(response, "Tilki")
        self.assertEqual(response.context["result"]["outcome"].title, "Tilki")

    def test_preview_scores_trait_and_range(self):
        for quiz in (make_trait_quiz(), make_range_quiz(title="R")):
            with self.subTest(strategy=quiz.scoring_strategy):
                url = reverse("admin:catalog_quiz_preview", args=[quiz.pk])
                data = {
                    f"q{q.id}": q.options.order_by("order").first().id for q in quiz.questions.all()
                }
                response = self.client.post(url, {"action": "score", **data})
                self.assertIsNotNone(response.context["result"])

    def test_preview_reports_scoring_error(self):
        quiz = make_range_quiz()
        quiz.outcomes.filter(title="Yüksek").delete()
        url = reverse("admin:catalog_quiz_preview", args=[quiz.pk])
        question = quiz.questions.first()
        data = {"action": "score", f"q{question.id}": question.options.get(order=2).id}
        response = self.client.post(url, data, follow=True)
        self.assertIsNone(response.context["result"])
        self.assertTrue(any("Puanlanamadı" in m for m in self.messages(response)))

    def test_preview_publish_and_unpublish(self):
        quiz = make_match_quiz()
        url = reverse("admin:catalog_quiz_preview", args=[quiz.pk])
        self.client.post(url, {"action": "publish"})
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.PUBLISHED)
        self.assertContains(self.client.get(url), 'value="unpublish"')
        self.client.post(url, {"action": "unpublish"})
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.ARCHIVED)

    def test_preview_requires_staff(self):
        quiz = make_match_quiz()
        self.client.logout()
        response = self.client.get(reverse("admin:catalog_quiz_preview", args=[quiz.pk]))
        self.assertEqual(response.status_code, 302)

    def test_view_only_staff_cannot_publish(self):
        from django.contrib.auth.models import Permission

        quiz = make_match_quiz()
        viewer = get_user_model().objects.create_user("viewer", password="pw-12345!", is_staff=True)
        viewer.user_permissions.add(Permission.objects.get(codename="view_quiz"))
        self.client.force_login(viewer)
        url = reverse("admin:catalog_quiz_preview", args=[quiz.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.post(url, {"action": "publish"}).status_code, 403)


class QuestionAdminTests(AdminTestCase):
    def test_weight_matrix_saves_weights(self):
        quiz = make_match_quiz()
        question = quiz.questions.get(order=1)
        baykus = quiz.outcomes.get(title="Baykuş")
        url = reverse("admin:quizzes_question_change", args=[question.pk])
        response = self.client.get(url)
        field = f"options-0-w__o{baykus.pk}"
        self.assertContains(response, f'name="{field}"')

        data = post_data_from(response)
        self.assertEqual(str(data[field]), "1")
        data[field] = "5"
        tilki = quiz.outcomes.get(title="Tilki")
        data[f"options-1-w__o{tilki.pk}"] = ""  # clearing removes the weight
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)

        first, second = question.options.order_by("order")
        self.assertEqual(OptionWeight.objects.get(option=first, outcome=baykus).weight, 5)
        self.assertFalse(OptionWeight.objects.filter(option=second).exists())

    def test_new_option_with_weight(self):
        quiz = make_trait_quiz()
        question = quiz.questions.first()
        trait = quiz.traits.first()
        url = reverse("admin:quizzes_question_change", args=[question.pk])
        data = post_data_from(self.client.get(url))
        data.update(
            {"options-2-order": "3", "options-2-text": "Belki", f"options-2-w__t{trait.pk}": "1"}
        )
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        option = question.options.get(order=3)
        self.assertEqual(option.weights.get().weight, 1)

    def test_range_question_shows_points(self):
        quiz = make_range_quiz()
        url = reverse("admin:quizzes_question_change", args=[quiz.questions.first().pk])
        self.assertContains(self.client.get(url), 'name="options-0-points"')

    def test_add_and_delete_question(self):
        quiz = make_match_quiz()
        publish_quiz(quiz)
        response = self.client.get(reverse("admin:quizzes_question_add"))
        self.assertEqual(response.status_code, 200)
        self.client.get(reverse("admin:quizzes_question_changelist"))
        question = quiz.questions.first()
        response = self.client.post(
            reverse("admin:quizzes_question_delete", args=[question.pk]),
            {"post": "yes"},
            follow=True,
        )
        quiz.refresh_from_db()
        # One question left, still valid → stays published.
        self.assertEqual(quiz.status, Quiz.Status.PUBLISHED)


class OtherAdminTests(AdminTestCase):
    def test_category_and_attempt_admin(self):
        quiz = make_match_quiz()
        attempt = QuizAttempt.objects.create(
            quiz=quiz, quiz_version=1, answers_hash="0" * 64, client_key="secret-hash"
        )
        self.assertEqual(
            self.client.get(reverse("admin:catalog_category_changelist")).status_code, 200
        )
        self.assertEqual(
            self.client.get(reverse("admin:quizzes_quizattempt_changelist")).status_code, 200
        )
        response = self.client.get(reverse("admin:quizzes_quizattempt_change", args=[attempt.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "secret-hash")
        self.assertEqual(self.client.get(reverse("admin:quizzes_quizattempt_add")).status_code, 403)


class AdminLoginLockoutTests(TestCase):
    def test_lockout_after_five_failures(self):
        get_user_model().objects.create_superuser("admin", "a@example.com", "right-pw-123!")
        url = reverse("admin:login")
        for _ in range(4):
            response = self.client.post(url, {"username": "admin", "password": "wrong"})
            self.assertEqual(response.status_code, 200)
        response = self.client.post(url, {"username": "admin", "password": "wrong"})
        self.assertEqual(response.status_code, 429)  # 5th failure locks
        response = self.client.post(url, {"username": "admin", "password": "right-pw-123!"})
        self.assertEqual(response.status_code, 429)  # even the right password while locked
