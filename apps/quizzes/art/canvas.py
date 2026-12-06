"""A tiny supersampled drawing surface on top of Pillow.

Motifs draw in a local unit frame (roughly -1.1..1.1 on both axes, y pointing down);
``Canvas.frame`` maps that frame to output pixels. Everything is drawn at ``ss`` times
the output size and scaled down once at the end, which gives smooth edges.
"""

import math
import random
from contextlib import contextmanager

from PIL import Image, ImageDraw, ImageFilter

COLORS = {
    # docs/DESIGN_SYSTEM.md §3 tokens
    "b50": "#faf5ff",
    "b100": "#f5e8ff",
    "b200": "#e9d5ff",
    "b500": "#a855f7",
    "b600": "#7c3aed",
    "b700": "#6d28d9",
    "b800": "#5b21b6",
    "p100": "#fce7f3",
    "p400": "#f472b6",
    "p700": "#be185d",
    "s100": "#e0f2fe",
    "s300": "#7dd3fc",
    "m100": "#d1fae5",
    "m300": "#6ee7b7",
    "e100": "#ffedd5",
    "e300": "#fdba74",
    "ink": "#1e1b2e",
    "white": "#ffffff",
    # illustration-only tones (coffee, wood)
    "coffee": "#5a3826",
    "coffee2": "#8a5a3c",
}
# category color -> (soft background, main tone)
TONES = {
    "brand": ("b100", "b200"),
    "pink": ("p100", "p400"),
    "sky": ("s100", "s300"),
    "mint": ("m100", "m300"),
    "peach": ("e100", "e300"),
}
CLEAR = (0, 0, 0, 0)


def rgba(color, alpha=255):
    if isinstance(color, tuple):
        return color
    value = COLORS.get(color, color).lstrip("#")
    return (*(int(value[i : i + 2], 16) for i in (0, 2, 4)), alpha)


def steps(start, end, count):
    return [start + (end - start) * i / (count - 1) for i in range(count)]


class Canvas:
    def __init__(self, width: int, height: int, ss: int = 2):
        self.width, self.height, self.ss = width, height, ss
        self.image = Image.new("RGBA", (width * ss, height * ss), rgba("white"))
        self.target = self.image
        self.ox = self.oy = 0.0  # frame origin in output pixels
        self.k = 1.0  # output pixels per local unit

    # --- frames and layers ---------------------------------------------------------
    @contextmanager
    def frame(self, cx: float, cy: float, unit: float):
        saved = self.ox, self.oy, self.k
        self.ox, self.oy, self.k = self.ox + cx * self.k, self.oy + cy * self.k, self.k * unit
        try:
            yield
        finally:
            self.ox, self.oy, self.k = saved

    @contextmanager
    def layer(self, tint="white"):
        """Draw into a fresh transparent layer; the caller composites ``self.target``."""
        saved = self.target
        self.target = Image.new("RGBA", self.image.size, rgba(tint, 0))
        try:
            yield
        finally:
            self.last_layer, self.target = self.target, saved

    def composite(self, layer, blur=0.0, alpha=1.0):
        """Blend ``layer`` onto the current target (blur in local units)."""
        if blur:
            layer = layer.filter(ImageFilter.GaussianBlur(self._len(blur)))
        if alpha < 1:
            layer.putalpha(layer.getchannel("A").point(lambda v: round(v * alpha)))
        self.target.alpha_composite(layer)

    def figure(self, draw, shadow=0.28, drop=0.07, blur=0.09):
        """Draw a motif on its own layer with a soft brand-colored shadow under it."""
        with self.layer():
            draw(self)
        layer = self.last_layer
        if shadow:
            mask = layer.getchannel("A").filter(ImageFilter.GaussianBlur(self._len(blur)))
            mask = mask.point(lambda v: round(v * shadow))
            shade = Image.new("RGBA", layer.size, rgba("b600", 0))
            shade.putalpha(mask)
            dy = round(self._len(drop))
            moved = Image.new("RGBA", layer.size, rgba("b600", 0))
            moved.paste(shade, (0, dy))
            self.target.alpha_composite(moved)
        self.target.alpha_composite(layer)

    def rotated(self, angle, cx, cy, draw, tint="white"):
        """Draw with ``draw`` on a layer, rotate it ``angle`` degrees (clockwise) about (cx, cy)."""
        with self.layer(tint):
            draw(self)
        center = self._xy(cx, cy)
        self.target.alpha_composite(
            self.last_layer.rotate(-angle, center=center, resample=Image.BICUBIC)
        )

    # --- coordinates -----------------------------------------------------------------
    def _xy(self, x, y):
        return ((self.ox + x * self.k) * self.ss, (self.oy + y * self.k) * self.ss)

    def _len(self, value):
        return value * self.k * self.ss

    def _draw(self):
        return ImageDraw.Draw(self.target)

    # --- primitives (local units) ----------------------------------------------------
    def ellipse(self, x0, y0, x1, y1, fill, outline=None, width=0.0):
        self._draw().ellipse(
            [*self._xy(x0, y0), *self._xy(x1, y1)],
            fill=rgba(fill) if fill else None,
            outline=rgba(outline) if outline else None,
            width=round(self._len(width)),
        )

    def circle(self, x, y, r, fill, outline=None, width=0.0):
        self.ellipse(x - r, y - r, x + r, y + r, fill, outline, width)

    def rect(self, x0, y0, x1, y1, radius, fill, outline=None, width=0.0):
        self._draw().rounded_rectangle(
            [*self._xy(x0, y0), *self._xy(x1, y1)],
            radius=self._len(radius),
            fill=rgba(fill) if fill else None,
            outline=rgba(outline) if outline else None,
            width=round(self._len(width)),
        )

    def poly(self, points, fill, outline=None, width=0.0):
        self._draw().polygon(
            [self._xy(x, y) for x, y in points],
            fill=rgba(fill) if fill else None,
            outline=rgba(outline) if outline else None,
            width=round(self._len(width)),
        )

    def line(self, points, color, width):
        self._draw().line(
            [self._xy(x, y) for x, y in points],
            fill=rgba(color),
            width=max(1, round(self._len(width))),
            joint="curve",
        )
        for x, y in (points[0], points[-1]):  # round caps
            self.circle(x, y, width / 2, color)

    def arc(self, cx, cy, r, start, end, color, width):
        count = max(3, int(abs(end - start) / 3))
        points = [
            (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
            for a in steps(start, end, count)
        ]
        self.line(points, color, width)

    def star(self, x, y, r, color, points=4, inner=0.38):
        corners = []
        for i in range(points * 2):
            angle = math.pi * i / points - math.pi / 2
            radius = r if i % 2 == 0 else r * inner
            corners.append((x + radius * math.cos(angle), y + radius * math.sin(angle)))
        self.poly(corners, color)

    def heart(self, x, y, s, color):
        self.circle(x - 0.5 * s, y - 0.2 * s, 0.55 * s, color)
        self.circle(x + 0.5 * s, y - 0.2 * s, 0.55 * s, color)
        self.poly(
            [(x - 1.0 * s, y + 0.05 * s), (x + 1.0 * s, y + 0.05 * s), (x, y + 1.0 * s)], color
        )

    def drop(self, x, y, r, top, color):
        """Teardrop: a circle at (x, y) narrowing up to the point (x, top)."""
        self.circle(x, y, r, color)
        self.poly([(x - r * 0.94, y - r * 0.34), (x + r * 0.94, y - r * 0.34), (x, top)], color)

    def wave(self, cx, y, length, amp, periods, color, width, phase=0.0):
        points = [
            (cx - length / 2 + length * t, y + amp * math.sin(2 * math.pi * periods * t + phase))
            for t in steps(0, 1, 80)
        ]
        self.line(points, color, width)

    def qmark(self, x, y, s, color, width):
        """A question mark drawn with strokes (no font needed)."""
        cy, r = y - 0.3 * s, 0.3 * s
        hook = [
            (x + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
            for a in steps(195, 430, 60)
        ]
        self.line([*hook, (x, y + 0.12 * s)], color, width)
        self.circle(x, y + 0.42 * s, width * 0.62, color)

    # --- output ----------------------------------------------------------------------
    def background(self, tone, rnd: random.Random):
        """Category-tinted backdrop with large blurred color blobs."""
        soft, main = TONES[tone]
        base = Image.new("RGB", self.image.size, rgba(soft)[:3])
        draw = ImageDraw.Draw(base, "RGBA")
        longest = max(self.width, self.height)
        for color, alpha in ((main, 150), ("p100", 200), ("b200", 140), ("s100", 160)):
            r = rnd.uniform(0.25, 0.4) * longest * self.ss
            x, y = rnd.uniform(0, self.width) * self.ss, rnd.uniform(0, self.height) * self.ss
            draw.ellipse([x - r, y - r, x + r, y + r], fill=rgba(color, alpha))
        base = base.filter(ImageFilter.GaussianBlur(longest * 0.08 * self.ss))
        self.image.paste(base)

    def confetti(self, rnd: random.Random, count, colors, keep_out=(), margin=60):
        """Scatter small stars, dots and rings, away from the ``keep_out`` circles."""
        scale = self.width / 1920 if self.width > 1000 else self.width / 640 * 0.55
        placed = tries = 0
        while placed < count and tries < count * 40:
            tries += 1
            x = rnd.uniform(margin, self.width - margin)
            y = rnd.uniform(margin, self.height - margin)
            if any((x - kx) ** 2 + (y - ky) ** 2 < kr**2 for kx, ky, kr in keep_out):
                continue
            color, kind, size = rnd.choice(colors), rnd.random(), rnd.uniform(0.6, 1.4) * scale
            if kind < 0.4:
                self.star(x, y, 22 * size, color)
            elif kind < 0.75:
                self.circle(x, y, 9 * size, color)
            else:
                self.circle(x, y, 14 * size, None, outline=color, width=5 * scale)
            placed += 1

    def to_image(self) -> Image.Image:
        return self.image.convert("RGB").resize((self.width, self.height), Image.LANCZOS)
