"""Original cover and result illustrations for the launch content (Faz 7, step C).

Drawn with Pillow only, in the brand colors (docs/DESIGN_SYSTEM.md §3), text-free.
``manage.py build_content_images`` writes them next to the content JSON; the files are
committed and ``load_content`` attaches them.
"""

import math
import random
import zlib

from PIL import Image

from . import motifs as m
from .canvas import TONES, Canvas

COVER_SIZE = (1920, 1080)
OUTCOME_SIZE = (800, 800)  # 640 until 2026-12-08

# quiz slug -> (cover hero motif, {outcome key: outcome motif})
ART = {
    "enerjini-nereden-topluyorsun": (
        m.energy_sun,
        {
            "sahne-isigi": m.spotlight,
            "sicak-ocak": m.campfire,
            "kesif-gezgini": m.compass,
            "sessiz-liman": m.harbor,
        },
    ),
    "calisma-tarzin-nasil": (
        m.clipboard,
        {
            "takim-oyuncusu": m.team,
            "stratejist": m.target,
            "orkestra-sefi": m.conductor,
            "ozgur-ruh": m.paper_plane,
        },
    ),
    "ekipte-hangi-rolu-ustlenirsin": (
        m.puzzle,
        {
            "fikir-kivilcimi": m.bulb,
            "toparlayici": m.stacked_boxes,
            "kopru-kurucu": m.bridge,
            "detay-ustasi": m.magnifier,
        },
    ),
    "hafta-sonu-ruhun-hangisi": (
        m.calendar,
        {
            "doga-kackini": m.mountains,
            "sehir-kasifi": m.skyline,
            "ev-keyfi-uzmani": m.house,
            "sosyal-kelebek": m.butterfly,
        },
    ),
    "hangi-kahve-tursun": (
        m.cezve,
        {
            "espresso": m.espresso,
            "turk-kahvesi": m.turkish_cup,
            "latte": m.latte,
            "soguk-demleme": m.cold_brew,
        },
    ),
    "iletisim-tarzin-ne": (
        m.bubbles,
        {
            "acik-sozlu": m.megaphone,
            "arabulucu": m.balance,
            "iyi-dinleyici": m.headphones,
            "hikaye-anlaticisi": m.storybook,
        },
    ),
    "ne-kadar-meraklisin": (
        m.question_badge,
        {
            "secici-merakli": m.telescope,
            "dengeli-kasif": m.folded_map,
            "bitmeyen-soru-isareti": m.question_cloud,
        },
    ),
    "ne-kadar-nostaljiksin": (
        m.cassette,
        {
            "bugunun-insani": m.smartphone,
            "tatli-nostaljik": m.polaroid,
            "zaman-yolcusu": m.hourglass,
        },
    ),
    # Faz 9 content
    "stres-aninda-nasil-birisin": (
        m.umbrella,
        {
            "sakin-kaptan": m.ship_wheel,
            "hizli-cozumcu": m.target,
            "paylasan": m.tea_glasses,
            "liste-ustasi": m.clipboard,
        },
    ),
    "arkadas-grubunda-hangi-rolsun": (
        m.team,
        {
            "organizator": m.calendar,
            "nese-kaynagi": m.smiley,
            "sirdas": m.key_lock,
            "maceraci": m.compass,
        },
    ),
    "sabah-insani-misin-gece-kusu-mu": (
        m.sun_moon,
        {
            "erken-kus": m.sunrise,
            "esnek-saatli": m.wall_clock,
            "gece-kusu": m.crescent,
        },
    ),
    "karar-verirken-nasil-dusunursun": (
        m.signpost,
        {
            "titiz-analist": m.magnifier,
            "pratik-karar-verici": m.target,
            "sezgisel-atak": m.paper_plane,
            "kalbinin-sesi": m.big_heart,
        },
    ),
    "hangi-mevsimsin": (
        m.season_tree,
        {
            "ilkbahar": m.flower,
            "yaz": m.smiling_sun,
            "sonbahar": m.autumn_leaf,
            "kis": m.snowflake,
        },
    ),
    "nasil-ogreniyorsun": (
        m.bulb,
        {
            "deneyerek": m.gears,
            "okuyarak": m.storybook,
            "izleyerek": m.play_screen,
            "konusarak": m.bubbles,
        },
    ),
    "karakterine-gore-hangi-elementsin": (
        m.four_elements,
        {
            "ates": m.flame,
            "toprak": m.sprout,
            "hava": m.wind,
            "su": m.water_drop,
        },
    ),
    "karakterine-gore-hangi-burcsun": (
        m.zodiac_wheel,
        {
            "koc": m.koc_stars,
            "boga": m.boga_stars,
            "ikizler": m.ikizler_stars,
            "yengec": m.yengec_stars,
            "aslan": m.aslan_stars,
            "basak": m.basak_stars,
            "terazi": m.terazi_stars,
            "akrep": m.akrep_stars,
            "yay": m.yay_stars,
            "oglak": m.oglak_stars,
            "kova": m.kova_stars,
            "balik": m.balik_stars,
        },
    ),
}

# Orb centers around the cover hero, relative to the image center (1920×1080 pixels).
ORB_LAYOUTS = {
    3: ((-560, -170), (-470, 230), (540, 30)),
    4: ((-560, -170), (-470, 230), (560, -170), (470, 230)),
    # A ring around the hero, clockwise from the top (smaller orbs, see ORB_RADIUS).
    12: tuple(
        (round(640 * math.sin(math.radians(a))), round(-410 * math.cos(math.radians(a))))
        for a in range(0, 360, 30)
    ),
}
ORB_RADIUS = {12: 84}  # pixels at 1920 wide; default 125
CONFETTI = ["b500", "p400", "white", "s300", "b200"]


def _random(*parts: str) -> random.Random:
    # Deterministic per image, so re-running the generator gives identical files.
    return random.Random(zlib.crc32("/".join(parts).encode()))  # noqa: S311


def render_outcome(
    quiz_slug: str, outcome_key: str, tone: str, size: int = OUTCOME_SIZE[0]
) -> Image.Image:
    motif = ART[quiz_slug][1][outcome_key]
    c = Canvas(size, size, ss=3)
    rnd = _random(quiz_slug, outcome_key)
    c.background(tone, rnd)
    half = size / 2
    c.confetti(rnd, 9, CONFETTI[:3], keep_out=[(half, half, size * 0.37)], margin=size * 0.1)
    with c.frame(half, half + size * 0.015, size * 0.3):
        c.figure(motif)
    return c.to_image()


def render_cover(quiz_slug: str, tone: str, width: int = 1920) -> Image.Image:
    hero, outcomes = ART[quiz_slug]
    scale = width / COVER_SIZE[0]
    height = round(COVER_SIZE[1] * scale)
    c = Canvas(width, height, ss=2)
    rnd = _random(quiz_slug, "cover")
    c.background(tone, rnd)
    cx, cy = width / 2, height / 2
    orbs = [(cx + dx * scale, cy + dy * scale) for dx, dy in ORB_LAYOUTS[len(outcomes)]]
    orb_r = ORB_RADIUS.get(len(outcomes), 125) * scale
    keep_out = [(cx, cy, 380 * scale), *((x, y, orb_r * 1.3) for x, y in orbs)]
    c.confetti(rnd, 26, CONFETTI, keep_out=keep_out)

    for x, y in orbs:
        c.line([(cx, cy), (x, y)], "white", 10 * scale)
    with c.layer():
        c.circle(cx, cy, 350 * scale, "white")
    c.composite(c.last_layer, blur=12 * scale, alpha=0.6)
    with c.frame(cx, cy, 255 * scale):
        c.figure(hero)

    soft = TONES[tone][0]
    for (x, y), motif in zip(orbs, outcomes.values(), strict=True):
        with c.frame(x, y, orb_r):

            def orb(c, motif=motif):
                c.circle(0, 0, 1.0, "white")
                c.circle(0, 0, 0.88, soft)
                with c.frame(0, 0.02, 0.55):
                    motif(c)

            c.figure(orb, shadow=0.22, drop=0.08, blur=0.12)
    return c.to_image()
