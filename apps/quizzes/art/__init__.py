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
            "arastirmaci": m.laptop_chart,
            "lider": m.summit_flag,
            "toparlayici": m.stacked_boxes,
            "motivasyon-kaynagi": m.medal,
            "kopru-kurucu": m.bridge,
            "uygulayici": m.tools_check,
            "detay-ustasi": m.magnifier,
        },
    ),
    "hafta-sonu-ruhun-hangisi": (
        m.calendar,
        {
            "doga-kackini": m.mountains,
            "sahil-sakini": m.beach_umbrella,
            "sehir-kasifi": m.skyline,
            "kultur-meraklisi": m.museum,
            "mutfak-ustasi": m.cooking_pot,
            "ev-keyfi-uzmani": m.house,
            "sosyal-kelebek": m.butterfly,
            "sofra-kurucusu": m.tea_table,
        },
    ),
    "hangi-kahve-tursun": (
        m.cezve,
        {
            "espresso": m.espresso,
            "cappuccino": m.cappuccino,
            "turk-kahvesi": m.turkish_cup,
            "menengic": m.menengic,
            "filtre-kahve": m.filter_coffee,
            "latte": m.latte,
            "soguk-demleme": m.cold_brew,
            "frappe": m.frappe,
        },
    ),
    "iletisim-tarzin-ne": (
        m.bubbles,
        {
            "acik-sozlu": m.megaphone,
            "mantikci": m.brain_gears,
            "cesaretlendirici": m.thumbs_up,
            "arabulucu": m.balance,
            "soru-soran": m.question_bubble,
            "iyi-dinleyici": m.headphones,
            "esprili": m.laughing_face,
            "hikaye-anlaticisi": m.storybook,
        },
    ),
    "ne-kadar-meraklisin": (
        m.question_badge,
        {
            "secici-merakli": m.telescope,
            "merakli-gozlemci": m.binoculars,
            "dengeli-kasif": m.folded_map,
            "hevesli-arastirmaci": m.microscope,
            "bitmeyen-soru-isareti": m.question_cloud,
        },
    ),
    "ne-kadar-nostaljiksin": (
        m.cassette,
        {
            "bugunun-insani": m.smartphone,
            "anilara-goz-kirpan": m.vinyl_record,
            "tatli-nostaljik": m.polaroid,
            "ani-koleksiyoncusu": m.photo_album,
            "zaman-yolcusu": m.hourglass,
        },
    ),
    # Faz 9 content
    "stres-aninda-nasil-birisin": (
        m.umbrella,
        {
            "sakin-kaptan": m.ship_wheel,
            "icine-donen": m.night_notebook,
            "hizli-cozumcu": m.target,
            "hareketle-atan": m.sneaker,
            "paylasan": m.tea_glasses,
            "mizahla-hafifleten": m.wink_face,
            "liste-ustasi": m.clipboard,
            "mola-ustasi": m.mug_hourglass,
        },
    ),
    "arkadas-grubunda-hangi-rolsun": (
        m.team,
        {
            "organizator": m.calendar,
            "arabulucu": m.dove,
            "nese-kaynagi": m.smiley,
            "ani-biriktirici": m.camera,
            "koruyucu": m.shield,
            "sirdas": m.key_lock,
            "maceraci": m.compass,
            "bilgi-kutusu": m.books_glasses,
        },
    ),
    "sabah-insani-misin-gece-kusu-mu": (
        m.sun_moon,
        {
            "erken-kus": m.sunrise,
            "sabah-tarafi": m.morning_cup,
            "esnek-saatli": m.wall_clock,
            "aksam-tarafi": m.sunset_sea,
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
            "okuyarak": m.storybook,
            "yazarak": m.notebook_pencil,
            "izleyerek": m.play_screen,
            "cizerek": m.mind_map,
            "dinleyerek": m.speaker,
            "konusarak": m.bubbles,
            "adim-adim": m.stairs_star,
            "deneyerek": m.gears,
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
    # Faz 9, second content round (2026-12-09)
    "insanlar-seni-ilk-bakista-nasil-goruyor": (
        m.hand_mirror,
        {
            "sicak-ve-samimi": m.mug_heart,
            "guven-veren": m.oak_tree,
            "sira-disi": m.swirl_star,
            "gizemli": m.eye_mask,
            "kendinden-emin": m.crown,
            "zarif": m.bouquet_letter,
            "enerjik-ve-eglenceli": m.firework,
            "zeki-ve-merakli": m.telescope,
        },
    ),
    "zihinsel-yasin-kac": (
        m.birthday_cake,
        {
            "on-yaslar": m.skateboard,
            "yirmili-yaslar": m.balloons,
            "otuzlu-yaslar": m.yin_yang,
            "kirkli-yaslar": m.watering_can,
            "ellili-yaslar": m.reading_glasses,
            "altmis-arti": m.rocking_chair,
        },
    ),
    "sevgini-nasil-gosteriyorsun": (
        m.love_letter,
        {
            "guzel-sozler": m.speech_heart,
            "birlikte-zaman": m.tea_glasses,
            "kucuk-surprizler": m.gift_box,
            "yardim-eli": m.toolbox,
            "sicak-dokunus": m.hug,
        },
    ),
    "duygulari-ne-kadar-iyi-okuyorsun": (
        m.mood_faces,
        {
            "duygu-ustasi": m.rainbow,
            "ic-gozlemci": m.diary,
            "duygu-radari": m.radar,
            "akisina-birakan": m.paper_boat,
        },
    ),
    "hangi-is-alani-sana-uyar": (
        m.briefcase,
        {
            "sanat-tasarim": m.paintbrush,
            "egitim": m.chalkboard,
            "saglik": m.stethoscope,
            "teknoloji": m.laptop,
            "bilim": m.flask,
            "is-yonetim": m.rocket,
            "hukuk-iletisim": m.gavel,
            "doga-el-isi": m.potted_plant,
        },
    ),
    "parayla-aran-nasil": (
        m.wallet,
        {
            "tutumlu": m.piggy_bank,
            "sade-yasayan": m.backpack,
            "hayal-biriktiricisi": m.dream_jar,
            "ani-yasayan": m.shopping_bag,
            "planli": m.calculator,
            "firsat-avcisi": m.price_tag,
            "hediye-ustasi": m.gift_notebook,
            "comert": m.coin_heart,
        },
    ),
    "hangi-sehir-sana-gore": (
        m.map_pin,
        {
            "istanbul": m.galata_tower,
            "ankara": m.atakule,
            "izmir": m.palm_tree,
            "antalya": m.orange_branch,
            "eskisehir": m.tram,
            "bursa": m.cable_car,
            "trabzon": m.anchovy,
            "mardin": m.stone_house,
            "kapadokya": m.hot_air_balloon,
            "kas": m.sailboat,
            "bozcaada": m.windmill,
            "safranbolu": m.wooden_mansion,
        },
    ),
    "ruh-hayvanin-hangisi": (
        m.paw_print,
        {
            "kedi": m.cat_face,
            "kopek": m.dog_face,
            "baykus": m.owl,
            "tilki": m.fox_face,
            "yunus": m.dolphin,
            "kurt": m.wolf_face,
            "panda": m.panda_face,
            "kelebek": m.butterfly_violet,
            "aslan": m.lion_face,
            "kaplumbaga": m.turtle,
        },
    ),
    "hangi-renk-seni-anlatiyor": (
        m.palette,
        {
            "kirmizi": m.splash_red,
            "turuncu": m.splash_orange,
            "sari": m.splash_yellow,
            "yesil": m.splash_green,
            "mavi": m.splash_blue,
            "mor": m.splash_violet,
            "pembe": m.splash_pink,
            "siyah": m.splash_black,
        },
    ),
}


def _ring(count: int) -> tuple:
    """Orb centers on an ellipse around the hero, clockwise from the top."""
    return tuple(
        (round(640 * math.sin(math.radians(a))), round(-410 * math.cos(math.radians(a))))
        for a in (i * 360 / count for i in range(count))
    )


# Orb centers around the cover hero, relative to the image center (1920×1080 pixels).
ORB_LAYOUTS = {
    3: ((-560, -170), (-470, 230), (540, 30)),
    4: ((-560, -170), (-470, 230), (560, -170), (470, 230)),
    # Three on the left, two on the right (2026-12-09).
    5: ((-540, -250), (-780, 20), (-540, 290), (560, -170), (470, 230)),
    # Rings around the hero (smaller orbs, see ORB_RADIUS); 6, 8 and 10 from 2026-12-09.
    # Three on each side, clear of the hero (2026-12-09).
    6: ((-520, -260), (-620, 20), (-500, 290), (520, -260), (620, 20), (500, 290)),
    8: _ring(8),
    10: _ring(10),
    12: _ring(12),
}
ORB_RADIUS = {5: 112, 6: 108, 8: 100, 10: 92, 12: 84}  # pixels at 1920 wide; default 125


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
    with c.frame(half, half + size * 0.015, size * 0.3):
        c.figure(motif, outline=0.06, drop=0.09)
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
    with c.frame(cx, cy, 380 * scale):
        c.figure(lambda c: c.circle(0, 0, 0.92, "white"), outline=0.025, drop=0.04)
    with c.frame(cx, cy, 255 * scale):
        c.figure(hero, outline=0.05, drop=0)

    soft = TONES[tone][0]
    for (x, y), motif in zip(orbs, outcomes.values(), strict=True):
        with c.frame(x, y, orb_r):

            def orb(c, motif=motif):
                c.circle(0, 0, 1.0, soft)
                with c.frame(0, 0.02, 0.55):
                    motif(c)

            c.figure(orb, outline=0.07, drop=0.1)
    return c.to_image()
