"""Compare models on a few sample answer sets (docs/AI_INTEGRATION.md §6.2 #6).

REAL OpenAI requests: run only with approval, e.g.
    manage.py ai_compare --quiz <slug> --models a,b --samples 10 \\
        --price a=0.05:0.40 --price b=0.10:0.80 --effort a=none --out compare.json --confirm
Nothing is stored in the database; replies go to the --out file for reading.
"""

import json
import random
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError

from apps.ai import prompts
from apps.ai.service import call_model
from apps.quizzes import engine, play


class Command(BaseCommand):
    help = "Sends sample answer sets to the given models and reports tokens, cost and latency."

    def add_arguments(self, parser):
        parser.add_argument("--quiz", required=True, help="published quiz slug")
        parser.add_argument("--models", required=True, help="comma separated model names")
        parser.add_argument("--samples", type=int, default=10)
        parser.add_argument("--price", action="append", default=[], help="model=in:out USD/1M")
        parser.add_argument(
            "--effort", action="append", default=[], help="model=none|low… (reasoning models)"
        )
        parser.add_argument("--out", required=True, help="JSON file for the replies")
        parser.add_argument("--seed", type=int, default=7)
        parser.add_argument("--confirm", action="store_true", help="really call OpenAI")

    def handle(self, *args, **opts):
        if not opts["confirm"]:
            raise CommandError("Gerçek API isteği atar; --confirm olmadan çalışmaz.")
        if not 1 <= opts["samples"] <= 20:
            raise CommandError("--samples 1 ile 20 arasında olmalı (maliyet sınırı).")
        quiz = play.published_quiz(opts["quiz"])
        if quiz is None:
            raise CommandError("Yayında böyle bir test yok.")
        models = [m.strip() for m in opts["models"].split(",") if m.strip()]
        prices = dict(self._price(p) for p in opts["price"])
        efforts = dict(e.split("=", 1) for e in opts["effort"] if "=" in e)

        rng = random.Random(opts["seed"])  # noqa: S311 - reproducible samples, not security
        questions = play.play_questions(quiz)
        samples = []
        for _ in range(opts["samples"]):
            answers = {q.id: rng.choice(list(q.options.all())).id for q in questions}
            result = engine.score(play._snapshot(quiz), answers)
            snapshot = play._result_snapshot(quiz, result)
            rows = play._answer_snapshot(quiz, answers)
            samples.append(prompts.prompt_data(quiz.title, snapshot, rows))

        template = prompts.active_template(quiz)
        report, replies = [], []
        for model in models:
            calls = [
                call_model(template, data, model, effort=efforts.get(model, "")) for data in samples
            ]
            ok = [c for c in calls if c.content is not None]
            price_in, price_out = prices.get(model, (Decimal(0), Decimal(0)))
            cost = sum(
                (c.input_tokens * price_in + c.output_tokens * price_out) / Decimal(1_000_000)
                for c in calls
            )
            n = len(calls)
            report.append(
                {
                    "model": model,
                    "ok": f"{len(ok)}/{n}",
                    "errors": sorted({c.status for c in calls if c.content is None}),
                    "avg_input_tokens": round(sum(c.input_tokens for c in calls) / n),
                    "avg_output_tokens": round(sum(c.output_tokens for c in calls) / n),
                    "avg_latency_ms": round(sum(c.latency_ms for c in calls) / n),
                    "cost_usd": f"{cost:.6f}",
                    "cost_per_comment_usd": f"{cost / n:.6f}",
                }
            )
            replies += [
                {
                    "model": model,
                    "outcome": d["outcome_title"],
                    "status": c.status,
                    "content": c.content,
                }
                for d, c in zip(samples, calls, strict=True)
            ]
        with open(opts["out"], "w", encoding="utf-8") as fh:
            json.dump({"report": report, "replies": replies}, fh, ensure_ascii=False, indent=2)
        self.stdout.write(json.dumps(report, ensure_ascii=False, indent=2))

    @staticmethod
    def _price(text):
        try:
            model, pair = text.split("=", 1)
            price_in, price_out = (Decimal(x) for x in pair.split(":"))
        except ValueError:
            raise CommandError(f"Geçersiz --price: {text}") from None
        return model.strip(), (price_in, price_out)
