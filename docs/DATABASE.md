# DATABASE.md — Veritabanı şeması

Supabase PostgreSQL, yalnızca Django ORM + migration ile yönetilir. Supabase panelinden elle tablo oluşturulmaz/değiştirilmez. Tablolar `public` şemasında; Supabase'in Data API'si (PostgREST) kullanılmayacağı için bu tablolara anon erişim kapatılır (bkz. `SECURITY_PRIVACY.md` §3).

Ortak alanlar: Tüm içerik modelleri `TimeStampedModel`'den türer (`created_at`, `updated_at`). Birincil anahtarlar `BigAutoField`. Dışa açık ID'ler ayrı `UUIDField`.

## 1. Varlık–ilişki özeti

```
Category 1───* Quiz 1───* Question 1───* Option *───* (OptionWeight) ───► Outcome / Trait
                 │                                                   
                 ├──* Outcome         ├──* Trait          ├──1 PromptTemplate (ai)
                 │
                 └──* QuizAttempt ──1 AIResult ──* AIUsage
User (django.contrib.auth) 1───1 Profile (Faz 8)  ;  User 1───* Favorite *───1 Quiz (Faz 8)
User 0..1───* QuizAttempt (Faz 8'de doldurulur)
AIQuotaCounter (bağımsız sayaç)   SiteSettings (tekil)   Page (yasal/statik)
```

## 2. Modeller

### catalog.Category
| Alan | Tip | Not |
|---|---|---|
| name | Char(80) | |
| slug | Slug(90) | unique; Türkçe slugify |
| description | Text | SEO için kısa giriş |
| icon | Char(40) | ikon adı (SVG sprite) |
| color | Char(20) | tasarım token adı (ör. `lilac`) |
| sort_order | PositiveSmallInt | index |
| is_active | Bool | |
| seo_title, seo_description | Char(70), Char(160) | boşsa otomatik üretilir |

### catalog.Quiz
| Alan | Tip | Not |
|---|---|---|
| category | FK Category, PROTECT | index |
| title | Char(120) | |
| slug | Slug(140) | unique |
| short_description | Char(200) | kart metni |
| description | Text | detay sayfası (özgün içerik) |
| cover_image | ImageField (Supabase Storage) | |
| cover_alt | Char(150) | zorunlu |
| cover_480, cover_960, cover_1440 | ImageField, düzenlenemez | Yüklemede Pillow ile üretilen WebP kopyalar (480/960/1440 px genişlik, kalite 90, büyütme yok); `srcset` için (Faz 3; 1440 kopyası 2026-12-08, `catalog.0004`). Eski kayıtta 1440 yoksa srcset 480/960 ile çalışır |
| cover_width, cover_height | PositiveSmallInt, null | 960 kopyasının boyutu (`width/height`, CLS) |
| status | Char: `draft`/`published`/`archived` | index |
| published_at | DateTime null | |
| is_featured | Bool | index |
| estimated_minutes | PositiveSmallInt | |
| question_count | PositiveSmallInt | denormalize; soru değişiminde güncellenir |
| completion_count | PositiveInt | `F()` ile atomik artış |
| scoring_strategy | Char: `range`/`outcome_match`/`trait_profile` | |
| result_layout | Char: `card`/`profile`/`match_list` | |
| ai_mode | Char: `off`/`enrich` | |
| content_type_note | Char: `entertainment`/`self_reflection` | sonuç ekranındaki uyarı metnini belirler |
| version | PositiveInt | soru/seçenek/ağırlık/sonuç tipi/özellik değişince +1 (yalnızca yayındaki testte; her değişiklik ayrı artış) |
| seo_title, seo_description, og_image | | |
| search_text | Text | başlık+açıklama, Türkçe küçük harfe normalize; arama için |

İndeksler: `(status, published_at desc)`, `(status, completion_count desc)`, `(category, status)`, `(is_featured, status)`.

### catalog.QuizSlugHistory (Faz 6)
`quiz` (FK, CASCADE), `old_slug` (unique), `created_at`. Quiz kaydedilirken slug değiştiyse eski slug eklenir; yeni slug geçmişte varsa silinir. 404 yanıtlarında 301 yönlendirme için kullanılır (`docs/SEO.md` §2). Migration: `catalog.0003_quiz_slug_history`.

### quizzes.Question
`quiz` FK CASCADE · `text` Char(300) · `image` (opsiyonel) · `image_alt` · `order` PositiveSmallInt.
Kısıt: `unique(quiz, order)`.

### quizzes.Option
`question` FK CASCADE · `text` Char(200) · `image` (ops.) · `order` · `points` SmallInt (range için).
Kısıt: `unique(question, order)`.

### quizzes.Outcome (Sonuç tipi)
`quiz` FK CASCADE · `title` · `slug` (`unique(quiz, slug)`) · `short_description` Char(280) (kart/paylaşım) · `long_description` Text · `image` · `share_image` (1200×630) · `strengths` JSON(list[str]) · `improvements` JSON(list[str]) · `suggestions` JSON(list[str]) · `min_score`/`max_score` (range) · `target_profile` JSON({trait_key: 0–100}) (trait_profile) · `tie_break_order`.

### quizzes.Trait
`quiz` FK · `key` Slug(40) · `name` · `description` · `order`. Kısıt: `unique(quiz, key)`.

### quizzes.OptionWeight
`option` FK CASCADE · `outcome` FK null · `trait` FK null · `weight` SmallInt.
Kısıtlar: `CheckConstraint` (outcome XOR trait), `unique(option, outcome)`, `unique(option, trait)`. Ağırlığın bağlı olduğu outcome/trait'in aynı teste ait olması model `clean()`'de doğrulanır.

### quizzes.QuizAttempt
| Alan | Tip | Not |
|---|---|---|
| public_id | UUID | unique, index |
| quiz | FK Quiz, PROTECT | yayından kaldırılan test silinemez, arşivlenir |
| quiz_version | PositiveInt | |
| outcome | FK Outcome, SET_NULL null | |
| user | FK User null, SET_NULL | Faz 8 |
| answers | JSON | `[{q: id, o: id, q_text, o_text}]` — anlık görüntü |
| score_data | JSON | motor çıktısı (puan, trait profili, yüzdeler) |
| outcome_snapshot | JSON | sonuç başlığı/açıklaması o anki hali |
| answers_hash | Char(64) | sha256(quiz_id, version, sıralı cevaplar) → AI önbelleği |
| client_key | Char(64) | HMAC(IP + günlük tuz) — ham IP saklanmaz; kötüye kullanım tespiti |
| expires_at | DateTime null | misafirler için `created_at + 30 gün`; üye sahiplenince null |

İndeksler: `(quiz, created_at)`, `(expires_at)`, `(answers_hash)`, `(user, created_at desc)`.

**Bütünlük ve versiyonlama:** Geçmiş sonuçlar anlık görüntülerle (`answers`, `outcome_snapshot`) korunur; test sonradan düzenlense de geçmiş sonuç sayfası bozulmaz. Tam bir "test sürümleri" tablosu MVP'de yok. Yayındaki bir testte soru/seçenek/ağırlık değişince `version` artar → istemcideki eski ilerleme kaydı geçersiz olur ve AI önbelleği karışmaz. Yayında olan, deneme almış soru/seçenek silinmek yerine yeni sürümle değiştirilir; admin bunu uyarıyla gösterir.

**Yayın kuralları (Faz 2):** `status` yalnızca yayın servisiyle değişir (admin formunda salt okunur). "Yayınla" önce doğrulayıcıyı çalıştırır (`apps/quizzes/services.py`); hata varsa yayınlanmaz. "Yayından kaldır" testi `archived` yapar (silinmez; geçmiş sonuçlar çalışır). Yayındaki bir test admin'de düzenlenip geçersiz hâle gelirse otomatik olarak `draft`'a alınır ve hata mesajı gösterilir.

**Görseller:** Tüm görsel alanları JPEG/PNG/WebP, ≤ 4 MB, en uzun kenar ≤ 4000 px; admin yüklemesinde Pillow ile yeniden kodlanır (EXIF silinir) ve rastgele adla kaydedilir (`apps/core/images.py`).

### ai.PromptTemplate
`quiz` OneToOne null (null = varsayılan şablon) · `system_prompt` Text · `user_prompt_template` Text (yer tutucular: `{quiz_title}`, `{outcome_title}`, `{outcome_summary}`, `{trait_profile}`, `{answers}`) · `version` PositiveInt (her kayıtta +1) · `max_output_tokens` · `is_active`.

### ai.AIResult
`attempt` OneToOne QuizAttempt CASCADE · `status` (`pending`/`done`/`failed`/`skipped_quota`) · `content` JSON (doğrulanmış şema çıktısı) · `prompt_version` · `model` · `source` (`generated`/`cache`) · `error_code` Char null.

### ai.AICacheEntry (paylaşılan AI yorumu önbelleği)
`cache_key` Char(64) unique (= sha256(quiz_id, quiz_version, şablon id, prompt_version, model, answers_hash)) · `quiz` FK CASCADE · `content` JSON · `hit_count` PositiveInt · `last_used_at`. Aynı cevap setini veren her kullanıcıya yeni API çağrısı yapmadan aynı yorum verilir. Kişisel veri içermez; test sürümü veya prompt değişince anahtar değiştiği için kendiliğinden geçersizleşir. 90 gün kullanılmayan kayıtlar cron ile silinir `[VARSAYIM]`.

### ai.AIUsage (kullanım ve maliyet kaydı)
`ai_result` FK null · `quiz` FK · `model` · `input_tokens` · `output_tokens` · `cost_usd` Decimal(10,6) (tahmini, env'deki birim fiyatlardan) · `latency_ms` · `status` · `created_at`. İndeks: `(created_at)`, `(quiz, created_at)`. **Prompt/yanıt metni saklanmaz.**

### ai.AIQuotaCounter
`scope` Char(120) (ör. `global:day:2026-12-04`, `client:<hash>:day:2026-12-04`, `global:month:2026-12`) · `count` PositiveInt · `cost_usd` Decimal · `updated_at`. `unique(scope)`. Artış `get_or_create` + `F()` ile atomik; 62 gün güncellenmeyen satırlar cron ile silinir. Oturum kapsamı session ID'nin SHA-256 özetiyle tutulur.

### core.SiteSettings (tekil)
Site adı, slogan, iletişim e-postası, sosyal hesaplar, duyuru şeridi, bakım modu bayrağı.

### pages.LegalPage (Faz 6)
`kind` (unique: privacy, kvkk, terms, cookies, contact), `title`, `description` (meta, ≤ 160), `body` (düz metin; `## ` başlık, `- ` madde; HTML kabul edilmez), `last_updated` (Date, "son güncelleme"), `created_at`, `updated_at`. Beş satır `pages.0002_seed_legal_pages` veri migration'ıyla `apps/pages/legal_drafts/*.txt`'den oluşturulur; admin'de yalnızca düzenleme. (Plandaki genel `pages.Page` yerine; Hakkımızda şablonda kalır.)

### django-otp: otp_totp.TOTPDevice, otp_static.StaticDevice / StaticToken (Faz 7)
Admin 2FA cihazları (paket tabloları; migration'lar paketle gelir). Yalnızca staff kullanıcılar için; gizli anahtar ve yedek kodlar DB'de düz saklanır (paketin tasarımı) → DB erişimi olan bu anahtarlara erişir; Data API kapalı olduğundan dışarıya açık değil. Kullanıcı silinince cihazları da silinir.

### Faz 8: accounts.Profile, accounts.Favorite
- `Profile` (kayıtta oluşur; `createsuperuser` ile açılanlarda yok): `user` OneToOne CASCADE, `display_name` (≤ 40, ops.), `age_confirmed_at` ("13 yaşından büyüğüm" beyanı, K12 geçici; doğum tarihi tutulmaz), `terms_accepted_at`, `terms_version` (kabul edilen Kullanım Koşulları'nın "son güncelleme" tarihi; 2026-12-08 öncesi kayıtlarda boş, `accounts.0003`), `email_verified_at` (null = doğrulanmamış), `pending_email` (onay bekleyen yeni e-posta; onay bağlantısı adres taşımaz, yalnızca imzalı kullanıcı no + anahtarlı özet, `accounts.0003`). Plandaki `avatar` ve `marketing_consent` eklenmedi (kullanılmayacak veri; pazarlama e-postası yok).
- `Favorite`: `user` FK CASCADE, `quiz` FK CASCADE, `created_at`, `unique(user, quiz)`.
- `auth_user` için `LOWER(email)` üzerinde kısmi unique index (`email <> ''`), `accounts.0002` RunSQL ile (User modeli Django'nun; SQLite + Postgres).
- `QuizAttempt.user`: `SET_NULL` → **`CASCADE`** (`quizzes.0002`; DB'de değişiklik yok, Django tarafında): üye silinince sonuçları ve AI yorumları da silinir. Üye sonuçlarında `expires_at = NULL` (süresiz); misafir sonucu girişte/doğrulamada üyeye geçince de `NULL` olur.

### Faz 9: arkadaşla karşılaştırma (`quizzes.0003`)
- `QuizAttempt.compare_code` Char(16) unique null: davet kodu (`secrets.token_urlsafe(9)`, 12 karakter). Yeni sonuçlarda oluşturulur; eski sonuçlarda sahibi sonuç sayfasını ilk açtığında.
- `QuizAttempt.compared_with` FK self `SET_NULL` null (`related_name="comparisons"`): davetle çözülen sonucun bağlı olduğu sonuç. Sonuçlardan biri silinince (süre dolumu, hesap silme, tek sonuç silme) bağ kendiliğinden kalkar; süresi dolmuş ama henüz silinmemiş sonuçlar gösterilmez.
- Karşı tarafa yalnızca sonuç tipi (başlık, görsel) ve backend'de `score_data`'dan hesaplanan benzerlik yüzdesi gösterilir; cevaplar ve puanlar gösterilmez (`apps/quizzes/compare.py`).

### Faz 9: "Bu sonuç sana uydu mu?" (`quizzes.0004`)
- `QuizAttempt.fit` Boolean null: sonucun sahibinin cevabı (boş = cevaplanmadı). Sahibi değiştirebilir; sonuçla birlikte silinir.
- `Outcome.fit_yes`, `Outcome.fit_no` PositiveInteger (admin'de düzenlenemez): anonim toplamlar. Yalnızca `UPDATE ... F()` ile değişir (sinyal çalışmaz, test sürümü artmaz); cevap değişince eski taraf bir azalır (0'ın altına inmez). Sonuçlar silinse de kalır. Admin: test listesinde "uydu mu?" sütunu, sonuç tiplerinde ayrıntı (`apps/quizzes/feedback.py`).

## 3. Veri saklama ve silme
| Veri | Saklama | Mekanizma |
|---|---|---|
| Misafir QuizAttempt + AIResult | 30 gün `[VARSAYIM]` | `expires_at` + günlük cron |
| Django session (misafir) | 14 gün | `SESSION_COOKIE_AGE`, cron'da `clearsessions` |
| AIUsage | 13 ay (istatistik), kişisel veri içermez | cron |
| AIQuotaCounter | 2 ay | cron |
| AICacheEntry | Son kullanımdan 90 gün | cron |
| Üye verileri | Hesap silinene kadar | Self-servis hesap silme (`/hesap/sil/`, parola ile) → attempt'ler + AI yorumları + favoriler + profil + User; tek sonuç da silinebilir |
| Sonuç tipi “uydu / uymadı” toplamları | Süresiz, kişisel veri içermez | Yalnızca sayaç |
| Doğrulanmamış kayıt | 7 gün | Günlük cron (`UNVERIFIED_ACCOUNT_DAYS`; yalnızca profili olan, staff olmayan, hiç giriş yapmamış hesaplar) |
| Cache tablosu | TTL | Django |

## 4. Bağlantı ve performans notları
- Supavisor transaction mode (6543) → `CONN_MAX_AGE=0`, `DISABLE_SERVER_SIDE_CURSORS=True`, psycopg prepared statement kapalı (`OPTIONS: {"prepare_threshold": None}`) `[DOĞRULA]` Faz 1.
- Migration'lar session mode (5432) veya direkt bağlantı ile, yalnızca onayla çalıştırılır (bkz. `DEPLOYMENT.md`).
- Liste sorguları `select_related("category")`, çözme sayfası `prefetch_related("questions__options")`; motor için `options__weights` tek sorguda.
- `completion_count`, `question_count` gibi sayaçlar denormalize edilir; `COUNT(*)` liste sayfalarında yapılmaz.
- Arama MVP'de `search_text__icontains` (Türkçe normalizasyonlu, SQLite/Postgres uyumlu). Test sayısı yüzleri aşınca Postgres full-text (`turkish` konfigürasyonu) + GIN indeksi değerlendirilir.
