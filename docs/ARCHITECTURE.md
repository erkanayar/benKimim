# ARCHITECTURE.md — Sistem mimarisi ve test motoru

İlgili: `DATABASE.md` (modeller), `AI_INTEGRATION.md` (AI katmanı), `DEPLOYMENT.md` (çalışma ortamı).

## 1. İlkeler
- **Monolit, tek repo, tek Django projesi.** Frontend ve backend aynı yerde.
- **Durumsuz uygulama:** Her istek bağımsız; kalıcı durum yalnızca Postgres ve Supabase Storage'da. Vercel dosya sistemine yazılmaz.
- **İnce view, kalın servis:** İş kuralları `services.py` ve `engine/` altında; view'lar HTTP ile servisleri bağlar.
- **Backend tek doğruluk kaynağı:** Puanlama, sonuç seçimi, kota kontrolü sunucuda.
- **Genişlemeye açık, bugünden karmaşık değil:** Çok dil ve üyelik için "dikiş yerleri" bırakılır. Ödeme/reklam/premium için hiçbir hazırlık yapılmaz (platform tamamen ücretsiz).

## 2. Klasör yapısı (hedef)

```
benkimim/                       # repo kökü
├── CLAUDE.md
├── PROJECT_PLAN.md
├── README.md                   # kurulum özeti (Faz 1)
├── docs/                       # bu dokümanlar
├── manage.py
├── pyproject.toml              # proje meta + [tool.vercel] + ruff ayarları
├── requirements.txt            # sabitlenmiş sürümler (Vercel bunu okur)
├── package.json                # yalnızca tailwind CLI + build script'leri
├── package-lock.json
├── vercel.json                 # function ayarları, cron, bölge, başlıklar
├── .env.example                # anahtar ADLARI, değer yok
├── .gitignore                  # .env*, node_modules, staticfiles, media, db.sqlite3
├── config/                     # Django proje paketi
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   ├── test.py
│   │   └── prod.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py                 # kullanılmıyorsa oluşturulmaz
├── apps/
│   ├── core/                   # ortak yardımcılar: tr_slugify, mixin'ler, context processor, middleware, cron endpoint
│   ├── catalog/                # Category, Quiz meta, listeleme, arama, detay
│   ├── quizzes/                # Question, Option, Outcome, Trait, QuizAttempt, test motoru (engine/)
│   ├── ai/                     # PromptTemplate, AIResult, AIUsage, kota, OpenAI istemcisi
│   ├── pages/                  # statik/yasal sayfalar, 404/500
│   ├── seo/                    # sitemap, robots.txt, structured data yardımcıları
│   └── accounts/               # Faz 8: profil, favoriler, hesap silme (Faz 8'e kadar oluşturulmaz)
├── templates/
│   ├── base.html
│   ├── components/             # navbar, footer, quiz_card, button, badge, alert, empty_state, pagination, seo_meta
│   ├── catalog/  quizzes/  pages/  errors/  admin/ (gerekirse override)
├── assets/
│   └── css/input.css           # Tailwind girişi (@import "tailwindcss"; @theme {...}; @source ...)
├── static/
│   ├── css/app.css             # DERLENMİŞ çıktı — .gitignore'da (bkz. DEPLOYMENT.md R3 yedek planı)
│   ├── js/quiz-player.js       # test çözme motoru (istemci)
│   ├── js/result.js            # AI yükleme + paylaşım + kart oluşturma
│   ├── fonts/                  # self-host fontlar (Google Fonts CDN kullanılmaz)
│   └── img/                    # logo, favicon, varsayılan OG görseli
├── locale/tr/LC_MESSAGES/      # i18n dosyaları
└── tests/ (veya her app içinde tests/)
```

## 3. Django app sorumlulukları

| App | Sorumluluk | Bağımlılık |
|---|---|---|
| `core` | Türkçe slugify, `TimeStampedModel`, güvenlik middleware'i, `SiteSettings` (tekil ayar modeli: site adı, sosyal linkler, duyuru), cron endpoint, client-key hash yardımcıları | — |
| `catalog` | Kategori; Test (Quiz) meta verisi; liste/arama/detay view'ları; öne çıkan/popüler/yeni sorguları | core |
| `quizzes` | Soru, seçenek, sonuç tipi, özellik; puanlama motoru; deneme (attempt) oluşturma; çözme ve sonuç view'ları; genel sonuç tipi sayfası | core, catalog |
| `ai` | Prompt şablonları, OpenAI istemci sarmalayıcısı, şema, kota/bütçe, kullanım kaydı, AI endpoint'i | core, quizzes |
| `pages` | Hakkımızda, iletişim, yasal sayfalar (admin'den düzenlenebilir `Page` modeli `[VARSAYIM]`), hata sayfaları | core |
| `seo` | `django.contrib.sitemaps`, robots.txt view, JSON-LD üreticileri, meta context | catalog, quizzes |
| `accounts` (Faz 8) | Django auth view'ları, `Profile`, `Favorite`, misafir sonuçlarını sahiplenme, hesap silme | core, quizzes |

> Not: `Quiz` modeli hem katalog hem motorun merkezinde. Döngüsel bağımlılığı önlemek için `Quiz` `catalog`'da, soru/seçenek/sonuç `quizzes`'de durur ve `quizzes` → `catalog`'a FK verir (tersi yok).

## 4. URL haritası (MVP)

| URL | View | Index |
|---|---|---|
| `/` | Ana sayfa | ✔ |
| `/testler/` | Tüm testler (sayfalı, `?siralama=populer|yeni`) | ✔ |
| `/kategori/<slug>/` | Kategori detay | ✔ |
| `/ara/?q=` | Arama | noindex |
| `/test/<slug>/` | Test detay | ✔ |
| `/test/<slug>/coz/` | Test çözme ekranı | noindex (canonical → detay) |
| `/test/<slug>/sonuc/<outcome-slug>/` | Genel sonuç tipi sayfası (paylaşım hedefi) | noindex `[VARSAYIM]` |
| `/sonuc/<uuid>/` | Kişisel sonuç (sahip kontrolü) | noindex + erişim kontrolü |
| `POST /test/<slug>/tamamla/` | Cevapları al, puanla, attempt oluştur | — |
| `POST /api/sonuc/<uuid>/ai/` | AI yorumunu üret/getir (idempotent) | — |
| `/s/<sayfa-slug>/` veya sabit yollar | Hakkımızda, iletişim, gizlilik, kvkk, kullanım-kosullari, cerez-politikasi | ✔ (yasal sayfalar) |
| `/sitemap.xml`, `/robots.txt` | SEO | — |
| `/<ADMIN_URL>/` | Django admin | disallow |
| `POST /internal/cron/cleanup/` | Temizlik (Bearer `CRON_SECRET`) | — |

## 5. Test motoru

### 5.1 Kavramlar
- **Quiz (Test):** Meta veri + `scoring_strategy` + `ai_mode`.
- **Question:** Sıralı; metin, isteğe bağlı görsel.
- **Option:** Sıralı; metin, isteğe bağlı görsel; `points` (aralık stratejisi için).
- **Outcome (Sonuç tipi):** Hazır sonuç içeriği (başlık, kısa/uzun açıklama, görsel, güçlü yönler, geliştirilebilir yönler, öneriler). Aralık stratejisinde `min_score`/`max_score`.
- **Trait (Özellik/boyut):** Profil stratejisinde ölçülen boyut (ör. "Dışadönüklük", "Analitik düşünce").
- **OptionWeight:** Bir seçeneğin bir Outcome'a veya Trait'e katkısı (`weight`, tam sayı).

### 5.2 Puanlama stratejileri (admin'den seçilir)
| Strateji | Kullanım | Algoritma |
|---|---|---|
| `range` (Klasik puanlama) | "Zihinsel yaşın kaç?", "Lider ruhlu musun?" | Seçilen seçeneklerin `points` toplamı → toplamı kapsayan `[min_score, max_score]` aralığındaki Outcome. Yayın doğrulaması aralıkların tüm olası toplamları boşluksuz ve çakışmasız kapsadığını kontrol eder. |
| `outcome_match` (Kategori eşleştirme) | "Hangi hayvanı temsil ediyorsun?", "Hangi burca benziyorsun?" | Her seçenek bir veya daha fazla Outcome'a ağırlık verir. Outcome skorları toplanır; en yüksek kazanır. Eşitlikte `Outcome.tie_break_order` (deterministik). Eşleşme yüzdeleri = skor / kazanan sonucun mümkün maksimum skoru (ortak payda; yüzdeler sıralamayla hiç çelişmez, ilk 3 gösterilir; motor sürümü 2). |
| `trait_profile` (Özellik profili) | "Gerçek kişiliğin nasıl?", "Hangi meslek sana uygun?" | Seçenekler Trait'lere ağırlık verir → normalize edilmiş Trait profili (0–100). Outcome'lar bir "hedef profil" (Trait → beklenen değer) taşır; en yakın Outcome (ör. Manhattan mesafesi) seçilir. Profil sonuç ekranında çubuk grafik olarak gösterilir. |

**AI modu (her stratejinin üstüne katman):** `ai_mode ∈ {off, enrich}`. Varsayılan `off`; AI yalnızca kişiselleştirmenin gerçekten değer kattığı testlerde açılır (kişilik, kariyer, güçlü yönler gibi). Burç/hayvan gibi testlerde hazır sonuç metinleri yeterlidir ve maliyet sıfırdır. `enrich` testlerde motorun hesapladığı Outcome + Trait profili + seçilen cevap metinleri AI'a verilir; AI yalnızca kişiselleştirilmiş yorum üretir, **sonucu değiştirmez**. Böylece AI çalışmasa da her zaman geçerli bir temel sonuç vardır. Brief'teki "yapay zekâ destekli sonuç sistemi" bu şekilde güvenli biçimde karşılanır.

### 5.3 Motor arayüzü (Python, sözleşme)
```
engine.score(quiz_snapshot, answers: dict[question_id, option_id]) -> ScoreResult
ScoreResult = { outcome_id, total_points | None, outcome_scores: {outcome_id: int},
                trait_scores: {trait_key: 0-100}, match_percentages: [...], engine_version }
```
- Her strateji ayrı bir sınıf (`RangeStrategy`, `OutcomeMatchStrategy`, `TraitProfileStrategy`), ortak `BaseStrategy` arayüzü; strateji kaydı (registry) üzerinden seçilir. Yeni strateji = yeni sınıf + kayıt; mevcut testler etkilenmez.
- Motor saf fonksiyondur (DB'ye dokunmaz) → birim test kolay.

### 5.4 Test çözme akışı (istemci–sunucu sözleşmesi)
1. `GET /test/<slug>/coz/`: Sunucu, testin **yalnızca görüntüleme verisini** `{{ quiz_payload|json_script }}` ile gömer: soru ID/metin/görsel, seçenek ID/metin/görsel, `quiz_version`. **Puanlar, ağırlıklar, sonuç kuralları gönderilmez.**
2. `quiz-player.js`: Tek sayfada soruları gösterir; cevaplar `localStorage["bk:quiz:<slug>:v<version>"]` içinde `{answers, currentIndex, startedAt}` olarak tutulur → sayfa yenilemede kaldığı yerden devam. `quiz_version` değişmişse eski kayıt atılır.
3. Klavye: ok tuşları/1–9 ile seçim, Enter ile ileri; ARIA `radiogroup`; ilerleme çubuğu `role="progressbar"`.
4. "Sonucu gör": `POST /test/<slug>/tamamla/` (form-encoded veya JSON, CSRF token'lı) → `{quiz_version, answers}`.
5. Sunucu doğrular: test yayında mı, sürüm güncel mi, her soru tam bir kez cevaplanmış mı, her seçenek o soruya mı ait. Hata → 400 + kullanıcı dostu mesaj (JS ilgili soruya döner).
6. Motor puanlar → `QuizAttempt` (+ cevap ve sonuç anlık görüntüsü) kaydedilir → `quiz.completion_count` atomik artırılır (`F()`), → 303 redirect `/sonuc/<uuid>/`. `localStorage` kaydı temizlenir.
7. JS kapalıysa: `<noscript>` ile tüm soruların tek formda gösterildiği yedek akış `[VARSAYIM]` (SEO ve erişilebilirlik için ucuz bir güvence).

**Uygulama (Faz 4):** `json_script` yükü yerine sorular sunucuda tek bir `<form>` içinde radyo grupları olarak basılır (`templates/quizzes/play.html`); yalnızca soru/seçenek metni, görseli ve ID'si vardır, puan/ağırlık/sonuç kuralı yoktur. `static/js/quiz-player.js` bu formu tek soruluk akışa çevirir (ilerleme, geri/ileri, dokunma ve 1–9 tuşlarıyla otomatik ilerleme — ok tuşları yalnızca seçimi değiştirir —, Enter, `localStorage` ile devam). JS yoksa aynı form tek sayfada çalışır; ayrı bir `<noscript>` kopyası gerekmez. Gönderim `fetch` + `Accept: application/json` ile `{redirect}` veya `{error, message, question_id}` alır; JS'siz gönderimde 303 veya hatalı soruyu işaretleyen 400 sayfası döner. Mantık `apps/quizzes/play.py`; soru listesi ve motor snapshot'ı `quiz:<id>:v<version>` anahtarıyla 1 saat önbellekte.

### 5.5 Sonuç sayfası ve sahiplik
- `QuizAttempt.public_id` (UUID4, tahmin edilemez). Erişim: (a) `request.session["attempts"]` içinde bu ID varsa veya (b) Faz 8'de `attempt.user == request.user`. Aksi halde 404 (IDOR koruması; UUID tek başına yetki değildir).
- Sonuç bileşenleri teste göre: `Quiz.result_layout` alanı (`card`, `profile`, `match_list` `[VARSAYIM]`) + Outcome'da dolu olan alanlar. Şablon, boş bileşeni hiç render etmez → her test kendi sonuç ekranına sahip olur, yeni şablon yazmak gerekmez.
- Sonuç ve sonuç tipi sayfalarında içerik türüne göre not (`components/disclaimer.html`, `kind=quiz.content_type_note`): eğlence → "Bu sonuç eğlence amaçlıdır; bilimsel bir ölçüm veya psikolojik değerlendirme değildir."; kendini keşif → "Kendini tanıma amaçlıdır; bilimsel veya profesyonel bir değerlendirme değildir." (`SECURITY_PRIVACY.md` §8).

### 5.6 Paylaşım mimarisi
- **Paylaşılan URL kişisel değildir:** `/test/<slug>/sonuc/<outcome-slug>/` — sonuç tipinin genel açıklaması + "Sen de çöz" CTA'sı. Kişisel AI yorumu, cevaplar, kullanıcı bilgisi içermez.
- **OG görseli:** Her Outcome için admin'den yüklenen paylaşım görseli (1200×630); yoksa testin kapağı; o da yoksa varsayılan marka görseli. Sunucu tarafında dinamik görsel üretimi MVP'de yok (Vercel'de ağır, Pillow ile font/emoji riski).
- **İndirilebilir sonuç kartı (1080×1350, Instagram dostu):** Tarayıcıda `<canvas>` ile çizilir (logo, test adı, sonuç başlığı, sonuç görseli, kısa açıklama, site adresi). `canvas.toBlob` → indir; destekleniyorsa `navigator.share({files})` (mobil paylaşım sayfası, Instagram dahil). Görseller aynı kökenden veya CORS izinli bucket'tan yüklenir (canvas "tainted" olmasın) `[DOĞRULA]`.
- **Bağlantılar:** WhatsApp `https://wa.me/?text=`, X `https://x.com/intent/post?text=&url=`, link kopyalama (Clipboard API). Instagram'ın web paylaşım URL'si olmadığı için görsel indirme/Web Share yolu kullanılır.
- Paylaşım yalnızca kullanıcının butona basmasıyla olur.

## 6. Önbellek stratejisi
- `DatabaseCache` (tablo `django_cache`), varsayılan TTL 5 dk.
- Uygulama (Faz 3): katalog blokları `catalog:<kuşak>:<ad>` anahtarlarında (`apps/catalog/services.py`). Category/Quiz kaydı-silinmesi ve soru değişikliği kuşak belirtecini yeniler → tüm katalog blokları birden geçersizleşir. "Bulunamadı" sonuçları önbelleğe yazılmaz. Genel sayfalarda `Cache-Control: public, s-maxage=60, stale-while-revalidate=300` (`apps/core/http.py`); arama sayfasında yok.
- Önbelleğe alınanlar: ana sayfa blokları (öne çıkan/popüler/yeni/kategoriler) 5 dk; test detay meta verisi; `quiz_payload` (sürüm anahtarlı → yayın/düzenlemede otomatik geçersiz).
- Admin'de kayıt değişince ilgili anahtarlar `post_save` sinyaliyle silinir.
- Kişisel sayfalar önbelleğe alınmaz; `Cache-Control: private, no-store`.
- Genel sayfalara `Cache-Control: public, s-maxage=60, stale-while-revalidate=300` ile Vercel CDN önbelleği `[DOĞRULA]` — oturum çerezi gerektirmeyen sayfalarda.

## 7. Uluslararasılaştırma hazırlığı
- `LANGUAGE_CODE="tr"`, `USE_I18N=True`, `LocaleMiddleware` eklenebilir durumda; URL'ler bugün öneksiz (`/test/...`). İngilizce geldiğinde `i18n_patterns` ile `/en/...` eklenir, Türkçe öneksiz kalır.
- Arayüz metinleri `{% translate %}`; tarih/sayı formatı `L10N`.
- İçerik çevirisi: Faz 9'da karar (ör. `django-modeltranslation` veya dil başına içerik kaydı). Modellerde metin alanları gruplanır ki geçiş kolay olsun.
- URL slug'ları içerik dili ile birlikte çevrilebilir.

## 8. Ücretsiz platform ilkesi
- Ödeme, abonelik, premium, reklam veya sponsorluk için model alanı, şablon bloğu, özellik bayrağı **eklenmez**. "Belki ileride lazım olur" diye kullanılmayan kod bırakılmaz.
- AI limitleri bir ödeme planına değil, yalnızca kötüye kullanım koruması ve bütçe tavanına bağlıdır; limit değerleri tek bir yerden (`apps/ai/quota.py`, env) okunur.
- İleride gelir modeli kararı alınırsa: önce `PROJECT_PLAN.md` güncellenir, sonra Vercel planı (K1), yasal metinler ve çerez onayı yeniden değerlendirilir. Modüler app yapısı bunu büyük bir yeniden yazım gerektirmeden mümkün kılar.

## 9. Hata yönetimi ve loglama
- Özel `404.html`, `500.html` (statik, DB'siz render edilebilir).
- Python `logging` → stdout (Vercel log'ları). Kişisel veri, IP, cevap içeriği, prompt/yanıt tam metni loglanmaz; attempt ID ve hata türü loglanır.
- Hata takibi servisi (ör. Sentry) MVP'de yok; ihtiyaç doğarsa onayla eklenir.
