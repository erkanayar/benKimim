from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from apps.quizzes import compare
from apps.quizzes.models import QuizAttempt
from apps.quizzes.services import publish_quiz
from apps.quizzes.tests.factories import make_match_quiz, make_range_quiz, make_trait_quiz
from apps.quizzes.tests.test_play import answer_data


def solve(client, quiz, pick=0, code=None):
    data = answer_data(quiz, pick)
    if code is not None:
        data["compare"] = code
    response = client.post(
        reverse("quizzes:complete", args=[quiz.slug]), data, HTTP_ACCEPT="application/json"
    )
    assert response.status_code == 200, response.content
    return QuizAttempt.objects.latest("created_at")


def published(factory, **kwargs):
    quiz = factory(**kwargs)
    publish_quiz(quiz)
    quiz.refresh_from_db()
    return quiz


class CompareFlowTests(TestCase):
    def setUp(self):
        cache.clear()
        self.quiz = published(make_match_quiz, title="Hangi hayvansın?")
        self.owner = Client()
        self.friend = Client()

    def result(self, client, attempt):
        return client.get(reverse("quizzes:result", args=[attempt.public_id]))

    def test_every_attempt_gets_an_invite_link(self):
        attempt = solve(self.owner, self.quiz)
        self.assertRegex(attempt.compare_code, compare.CODE_PATTERN)
        response = self.result(self.owner, attempt)
        invite = reverse("quizzes:compare", args=[attempt.compare_code])
        self.assertContains(response, f"http://localhost:8000{invite}")
        self.assertContains(response, "Arkadaşınla karşılaştır")

    def test_invite_page_shows_the_quiz_but_not_the_friends_result(self):
        attempt = solve(self.owner, self.quiz, pick=0)  # Baykuş
        response = self.friend.get(reverse("quizzes:compare", args=[attempt.compare_code]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.quiz.title)
        self.assertNotContains(response, "Baykuş")
        play = reverse("quizzes:play", args=[self.quiz.slug])
        self.assertContains(response, f"{play}?karsilastir={attempt.compare_code}")
        self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")
        self.assertIn("no-store", response["Cache-Control"])

    def test_play_page_carries_the_code(self):
        attempt = solve(self.owner, self.quiz)
        url = reverse("quizzes:play", args=[self.quiz.slug])
        response = self.friend.get(f"{url}?karsilastir={attempt.compare_code}")
        self.assertContains(
            response, f'<input type="hidden" name="compare" value="{attempt.compare_code}">'
        )
        bad = self.friend.get(f"{url}?karsilastir=%3Cscript%3E")
        self.assertNotContains(bad, 'name="compare"')

    def test_friend_and_owner_see_each_other(self):
        mine = solve(self.owner, self.quiz, pick=0)  # Baykuş
        theirs = solve(self.friend, self.quiz, pick=1, code=mine.compare_code)  # Tilki
        self.assertEqual(theirs.compared_with, mine)

        friend_page = self.result(self.friend, theirs)
        self.assertContains(friend_page, "Arkadaşınla karşılaştırma")
        self.assertContains(friend_page, "Baykuş")
        self.assertContains(friend_page, "%0")
        self.assertContains(friend_page, "Birbirinizi güzelce tamamlıyorsunuz.")

        owner_page = self.result(self.owner, mine)
        self.assertContains(owner_page, "Seninle karşılaştıranlar")
        self.assertContains(owner_page, "1. arkadaş: Tilki")

    def test_same_answers_are_a_full_match(self):
        mine = solve(self.owner, self.quiz, pick=0)
        theirs = solve(self.friend, self.quiz, pick=0, code=mine.compare_code)
        page = self.result(self.friend, theirs)
        self.assertContains(page, "%100")
        self.assertContains(page, "Neredeyse ikiz gibisiniz!")

    def test_own_code_is_ignored(self):
        mine = solve(self.owner, self.quiz)
        again = solve(self.owner, self.quiz, code=mine.compare_code)
        self.assertIsNone(again.compared_with)
        response = self.owner.get(reverse("quizzes:compare", args=[mine.compare_code]))
        self.assertContains(response, "Bu senin davet bağlantın")

    def test_members_own_code_is_ignored_on_another_device(self):
        user = get_user_model().objects.create_user("uye", password="x-Parola-123")
        self.owner.force_login(user)
        self.friend.force_login(user)
        mine = solve(self.owner, self.quiz)
        again = solve(self.friend, self.quiz, code=mine.compare_code)
        self.assertIsNone(again.compared_with)

    def test_code_of_another_quiz_or_unknown_code_is_ignored(self):
        other = published(make_match_quiz, title="Başka test")
        foreign = solve(self.owner, other)
        self.assertIsNone(solve(self.friend, self.quiz, code=foreign.compare_code).compared_with)
        self.assertIsNone(solve(self.friend, self.quiz, code="yokboylebirkod").compared_with)
        self.assertIsNone(solve(self.friend, self.quiz, code="<bad>").compared_with)

    def test_expired_invite(self):
        mine = solve(self.owner, self.quiz)
        QuizAttempt.objects.filter(pk=mine.pk).update(expires_at=timezone.now() - timedelta(1))
        response = self.friend.get(reverse("quizzes:compare", args=[mine.compare_code]))
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Bu davetin süresi dolmuş", status_code=404)
        self.assertIsNone(solve(self.friend, self.quiz, code=mine.compare_code).compared_with)

    def test_friend_sees_a_note_when_the_owner_result_is_gone(self):
        mine = solve(self.owner, self.quiz)
        theirs = solve(self.friend, self.quiz, code=mine.compare_code)
        QuizAttempt.objects.filter(pk=mine.pk).update(expires_at=timezone.now() - timedelta(1))
        page = self.result(self.friend, theirs)
        self.assertContains(page, "Arkadaşının sonucu artık saklanmıyor")
        mine.delete()
        theirs.refresh_from_db()
        self.assertIsNone(theirs.compared_with)

    def test_old_attempt_gets_a_code_when_its_owner_looks(self):
        mine = solve(self.owner, self.quiz)
        QuizAttempt.objects.filter(pk=mine.pk).update(compare_code=None)
        self.result(self.owner, mine)
        mine.refresh_from_db()
        self.assertRegex(mine.compare_code, compare.CODE_PATTERN)

    def test_result_page_never_shows_scores_of_the_friend(self):
        mine = solve(self.owner, self.quiz, pick=0)
        theirs = solve(self.friend, self.quiz, pick=1, code=mine.compare_code)
        html = self.result(self.owner, mine).content.decode()
        for word in ("outcome_scores", "score_data", "Seçenek 2", str(theirs.public_id)):
            self.assertNotIn(word, html)


class SimilarityTests(TestCase):
    def setUp(self):
        cache.clear()

    def pair(self, quiz, a, b):
        owner, friend = Client(), Client()
        mine = solve(owner, quiz, pick=a)
        theirs = solve(friend, quiz, pick=b, code=mine.compare_code)
        return compare.similarity(mine, theirs)

    def test_trait_profile(self):
        quiz = published(make_trait_quiz)
        self.assertEqual(self.pair(quiz, 0, 0), 100)
        self.assertEqual(self.pair(quiz, 0, 1), 0)

    def test_range(self):
        quiz = published(make_range_quiz)
        self.assertEqual(self.pair(quiz, 1, 1), 100)
        self.assertEqual(self.pair(quiz, 0, 1), 0)

    def test_outcome_match(self):
        quiz = published(make_match_quiz)
        self.assertEqual(self.pair(quiz, 0, 0), 100)
        self.assertEqual(self.pair(quiz, 0, 1), 0)

    def test_verdicts(self):
        self.assertEqual(compare.verdict(None, True), "Aynı sonucu aldınız!")
        self.assertEqual(compare.verdict(65, False), "Birbirinize epey benziyorsunuz.")
        self.assertEqual(compare.verdict(45, False), "Hem benzer hem farklı yanlarınız var.")
