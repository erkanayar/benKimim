"""Design-token contrast checks (WCAG 2.x) and small template helpers."""

import re

from django.conf import settings
from django.test import SimpleTestCase

from apps.core.templatetags.humanize_tr import compact_number


def tokens():
    css = (settings.BASE_DIR / "assets" / "css" / "input.css").read_text(encoding="utf-8")
    return dict(re.findall(r"--color-([a-z0-9-]+):\s*(#[0-9a-fA-F]{6});", css))


def luminance(hex_color):
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class ContrastTests(SimpleTestCase):
    # (text, background) pairs used for normal-size text in the templates.
    TEXT_PAIRS = [
        ("ink-900", "brand-50"),
        ("ink-600", "brand-50"),
        ("ink-600", "surface"),
        ("ink-600", "brand-100"),
        ("brand-700", "surface"),
        ("brand-700", "brand-50"),
        ("brand-700", "brand-100"),
        ("brand-800", "brand-100"),
        ("brand-800", "brand-200"),
        ("pink-700", "pink-100"),
        ("ink-900", "brand-200"),
        ("ink-900", "pink-100"),
        ("ink-900", "sky-100"),
        ("ink-900", "mint-100"),
        ("ink-900", "peach-100"),
        ("ink-900", "pink-400"),
        ("ink-900", "sky-300"),
        ("ink-900", "mint-300"),
        ("ink-900", "peach-300"),
        ("surface", "brand-600"),
        ("surface", "brand-700"),
        ("surface", "ink-900"),
    ]

    def test_text_pairs_meet_aa(self):
        colors = tokens() | {"surface": "#ffffff"}
        for text, background in self.TEXT_PAIRS:
            with self.subTest(text=text, background=background):
                self.assertGreaterEqual(contrast(colors[text], colors[background]), 4.5)

    def test_pink_400_is_decorative_only(self):
        colors = tokens()
        self.assertLess(contrast(colors["pink-400"], "#ffffff"), 3)  # never used for text


class CompactNumberTests(SimpleTestCase):
    def test_values(self):
        cases = {0: "0", 950: "950", 1000: "1 B", 1250: "1,2 B", 2_400_000: "2,4 Mn", "x": "x"}
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(compact_number(value), expected)
