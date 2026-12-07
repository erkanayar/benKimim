# DEPLOYMENT.md — Ortamlar, Vercel, Supabase, migration

> Bu dokümandaki Vercel/Supabase davranışları 2026-12 tarihli resmi dokümanlara göre yazıldı. `[DOĞRULA]` işaretliler Faz 1 "deployment spike"ında gerçek deneme ile teyit edilir.

## 1. Ortamlar
| Ortam | Uygulama | Veritabanı | Storage | AI | Amaç |
|---|---|---|---|---|---|
| **local** | `runserver` (PyCharm) | SQLite `[VARSAYIM K9]` | Lokal `media/` (FileSystemStorage) | Kapalı veya kendi anahtarın, düşük limit | Geliştirme |
| **test** | `manage.py test` | SQLite (in-memory) | In-memory storage | Mock | Otomatik testler |
| ~~**staging**~~ | ~~Vercel Preview~~ | `benkimim-staging` **duraklatıldı** (2026-12-06, kullanıcı kararı) | — | — | Kullanılmıyor (aşağıya bakın) |
| **production** | Vercel Production (`main`) | Supabase `benkimim-prod` (Free) | `public-media` bucket | Prod anahtarı, bütçe limitli | Canlı |

**Tek veritabanı (2026-12-06, kullanıcı kararı):** Supabase Free planda 2 aktif proje sınırı var ve biri kullanıcının başka projesine (`kararsizim`) ayrıldı; bu proje için yalnızca `benkimim-prod` aktif. `benkimim-staging` silinmedi, duraklatıldı (90 gün içinde geri açılabilir; veri yedeği `Documents\benkimim-backups\benkimim-staging-20261206-before-pause.json`). Sonuçları: Vercel Preview deploy'larının Preview env'i duraklatılmış staging'i gösterir → preview'lar DB'ye bağlanamaz, preview kontrolü yapılmaz. Değişiklikler lokalde (`config.settings.test` ile tüm testler + lokal önizleme) doğrulanır, sonra production'a çıkar. Production migration'ı her seferinde: kullanıcı onayı → `dumpdata` yedeği → `migrate` (session pooler) → push → smoke test; yalnızca geriye uyumlu ("genişlet/daralt") migration. Prod veritabanı asla test/deneme verisiyle doldurulmaz.

## 2. Vercel yapılandırması
- **Algılama:** Vercel `manage.py`'yi bulur, `DJANGO_SETTINGS_MODULE` ve `WSGI_APPLICATION` üzerinden entrypoint'i belirler. Gerekirse `pyproject.toml` → `[tool.vercel] entrypoint = "config.wsgi:application"`.
- **Function:** Tüm Django tek bir Vercel Function olur (Fluid compute). `vercel.json` → `functions["config/wsgi.py"].maxDuration = 60` (AI zaman aşımı 25 s'nin üzerinde güvenli pay). Hobby'de üst sınır 300 s.
- **Bölge:** Function bölgesi Supabase'e yakın: `fra1` `[VARSAYIM K3]` (`vercel.json` `regions` veya proje ayarı `[DOĞRULA]`).
- **Python sürümü:** `pyproject.toml` `requires-python` / `.python-version` ile sabitlenir `[DOĞRULA]` desteklenen sürümler.
- **Bağımlılıklar:** `requirements.txt` (sabit sürümler). Paket boyutu sınırı 500 MB — rahat.
- **Statik dosyalar:** `STATIC_ROOT` tanımlıyken Vercel derleme sırasında `collectstatic`'i otomatik çalıştırıp dosyaları CDN'den sunar. `ManifestStaticFilesStorage` veya WhiteNoise `CompressedManifestStaticFilesStorage` destekleniyor.
- **Tailwind derlemesi (kritik):** CSS'in `collectstatic`'ten **önce** derlenmesi gerekir.
  - Plan A: Build Command (`vercel.json` `buildCommand` veya `[tool.vercel.scripts] build`) → `npm ci && npm run build:css`. Vercel'in otomatik `collectstatic`'i bundan sonra mı çalışıyor, Node build ortamında hazır mı → **Faz 1'de doğrulanacak** `[DOĞRULA]`.
  - Plan B (onayla): GitHub Actions'ta derlenip minify'lı `static/css/app.css` commit edilir; Vercel yalnızca Python build yapar. Production'da yine derlenmiş dosya kullanılır, CDN kullanılmaz.
- **Medya:** `STORAGES["default"]` → `django-storages` S3 backend, Supabase Storage S3 endpoint'i (`https://<ref>.storage.supabase.co/storage/v1/s3`), path-style adresleme, bölge = proje bölgesi. Herkese açık okuma için `AWS_S3_CUSTOM_DOMAIN`/public URL ayarı `[DOĞRULA]` (S3 imzalı URL yerine kalıcı public URL hedeflenir, aksi halde CDN önbelleği bozulur).
- **İstek gövdesi limiti** (~4.5 MB) → admin yüklemelerinde 4 MB sınırı `[DOĞRULA]`.
- **Statik önbellek (Faz 6):** Vercel statik dosyaları varsayılan `max-age=0, must-revalidate` ile sunuyor. `vercel.json` `headers` kuralı yalnızca Manifest hash'li adlara (`/static/<ad>.<12 hex>.<uzantı>`) `public, max-age=31536000, immutable` verir; hash'siz adlar varsayılanda kalır.
- **Cron:** `vercel.json` `crons` → `/internal/cron/cleanup/` günde 1 kez (03:00 TR). Hobby sıklık kısıtı `[DOĞRULA]`.
- Uygulama (Faz 4): `"schedule": "0 0 * * *"` (UTC). Endpoint `CRON_SECRET` boşsa veya `Authorization: Bearer` başlığı tutmazsa 404 döner; süresi dolan misafir sonuçlarını, oturumları ve soğuma süresi geçmiş axes kayıtlarını siler, sayıları JSON olarak döndürür. `CLIENT_KEY_SALT` boşsa `SECRET_KEY` kullanılır (lokal kolaylık); Vercel'de ayrı değer girilmeli.
- **Domain:** Kendi domain yok (K4, 2026-12-06); yayın adresi Vercel'in ücretsiz alt alanı `https://benkimim-three.vercel.app` (HTTPS Vercel'den otomatik). İleride domain alınırsa Vercel'e eklenir, DNS kullanıcı tarafından girilir.
- **Admin 2FA (Faz 7):** `ADMIN_OTP_REQUIRED` (varsayılan `false`, kullanıcı kararı 2026-12-06). Açılacaksa önce: `manage.py addstatictoken <kullanıcı>` → yedek kodla giriş → TOTP cihazı ekle ve QR'ı tara (ayrıntı: `SECURITY_PRIVACY.md` §11). Migration'lar: `otp_static` 0001–0003, `otp_totp` 0001–0003; uygulandıktan sonra yeni tablolarda anon/authenticated yetkisi olmadığı kontrol edilir.
- **HSTS (Faz 7):** `SECURE_HSTS_SECONDS` (varsayılan 3600), `SECURE_HSTS_INCLUDE_SUBDOMAINS`, `SECURE_HSTS_PRELOAD` env'den. Production'da `SECURE_HSTS_SECONDS=31536000` (2026-12-06; `.app` uzantısı tarayıcıların preload listesinde olduğundan kademeli artırım gerekmedi); `SECURE_HSTS_INCLUDE_SUBDOMAINS` ve `SECURE_HSTS_PRELOAD` kapalı kalır (üst alan bizim değil). Kendi domain alınırsa `INCLUDE_SUBDOMAINS` ayrıca değerlendirilir. `SECURE_HSTS_PRELOAD` yalnızca ayrı kararla (preload listesinden çıkmak aylar sürer). Açık olmayan seçeneğin `check --deploy` uyarısı (W005/W021) otomatik susturulur, açılınca susturma kalkar.
- **Plan:** Platform ücretsiz ve reklamsız → Hobby ile başlanır. Hobby kişisel/ticari olmayan kullanım içindir; kullanım limitleri ve ileride olası bir gelir modeli için bkz. PROJECT_PLAN R1/K1.

## 3. Supabase yapılandırması
- **Bağlantı:** Uygulama (Vercel) → **Shared pooler, transaction mode, port 6543** bağlantı dizesi. Django ayarları: `CONN_MAX_AGE=0`, `CONN_HEALTH_CHECKS=False`, `DISABLE_SERVER_SIDE_CURSORS=True`, `OPTIONS={"sslmode": "require", "prepare_threshold": None}` `[DOĞRULA]` (transaction mode prepared statement desteklemiyor).
- **Migration bağlantısı:** Session pooler (5432) veya direkt bağlantı (`DATABASE_URL_DIRECT`). Direkt bağlantı IPv6 olabilir; ev ağı IPv4 ise session pooler kullanılır.
- **Bölge:** `eu-central-1` (Frankfurt) `[VARSAYIM K3]`.
- **Storage:** Bucket `public-media` (public read). S3 erişim anahtarları Storage ayarlarından üretilir.
- **Data API:** Kullanılmıyor → `SECURITY_PRIVACY.md` §3.
- **Yedekleme:** Her iki proje Free planda (K2) → otomatik yedek sınırlı. Düzenli aralıklarla ve her riskli işlemden önce `pg_dump` (kullanıcının makinesinde, şifreli saklama). Hareketsizlikte duraklatma kuralı Faz 1'de doğrulanır `[DOĞRULA]`.

## 4. Environment değişkenleri (`.env.example` içeriği — yalnızca adlar)
```
DJANGO_SETTINGS_MODULE=config.settings.prod
DJANGO_SECRET_KEY=
DJANGO_ALLOWED_HOSTS=
DJANGO_CSRF_TRUSTED_ORIGINS=
SITE_URL=                      # mutlak URL üretimi (OG, sitemap); prod'da boşsa VERCEL_PROJECT_PRODUCTION_URL
SEO_NOINDEX=false              # staging/yayın öncesi true: her sayfa noindex, robots.txt "Disallow: /". Production'da Faz 7'ye kadar true (karar 2026-12-06)
ADMIN_URL=                     # ör. yonetim-xxxx/
DATABASE_URL=                  # transaction pooler (6543)
DATABASE_URL_DIRECT=           # migration için (5432) — Vercel'e KONMAZ
SUPABASE_S3_ENDPOINT=
SUPABASE_S3_REGION=
SUPABASE_S3_ACCESS_KEY_ID=
SUPABASE_S3_SECRET_ACCESS_KEY=
SUPABASE_STORAGE_BUCKET=public-media
SUPABASE_PUBLIC_MEDIA_URL=     # public okuma taban URL'si
OPENAI_API_KEY=
OPENAI_MODEL=gpt-6-luna
OPENAI_KEY_EXPIRES_AT=          # anahtarın bitiş tarihi, YYYY-MM-DD
AI_ENABLED=true
AI_TIMEOUT_SECONDS=25
AI_REASONING_EFFORT=           # yalnızca reasoning modellerinde (ör. minimal)
AI_MONTHLY_BUDGET_USD=
AI_DAILY_REQUEST_LIMIT=
AI_CLIENT_DAILY_LIMIT=
AI_SESSION_DAILY_LIMIT=
AI_USER_DAILY_LIMIT=           # üye günlük AI limiti (Faz 8, varsayılan 5)
AI_PRICE_INPUT_PER_MTOK=
AI_PRICE_OUTPUT_PER_MTOK=
CLIENT_KEY_SALT=               # IP HMAC tuzu
CRON_SECRET=
# Faz 8 (K6: Gmail SMTP; EMAIL_HOST=smtp.gmail.com, EMAIL_PORT=587, EMAIL_HOST_USER=gönderim hesabı, EMAIL_HOST_PASSWORD=o hesabın uygulama şifresi)
EMAIL_HOST= EMAIL_PORT= EMAIL_HOST_USER= EMAIL_HOST_PASSWORD (Secret)= DEFAULT_FROM_EMAIL=
ACCOUNTS_ENABLED=              # varsayılan kapalı (2026-12-07, K14 hukuk incelemesine kadar); açmak için true + EMAIL_HOST
```
Vercel'de değişkenler ortam bazlı (Production / Preview / Development) ayrı girilir. Lokal: `.env` (gitignore'da).

## 5. Migration süreci (kontrollü)
1. Migration dosyası lokal üretilir, kodla birlikte PR'a girer, testler geçer.
2. **Build sırasında veya istek sırasında migration çalıştırılmaz.**
3. ~~Staging: kullanıcı onayıyla, lokal makineden `DATABASE_URL_DIRECT` (staging) ile `python manage.py migrate`. Ardından preview deploy test edilir.~~ Staging duraklatıldı (2026-12-06); migration'lar lokalde denenir, sonra 4. adım.
4. Production: onay → `pg_dump` yedeği → geriye uyumlu migration (önce kolonu ekle, kodu deploy et, sonra eski kolonu kaldır — "genişlet/daralt" deseni) → `migrate` → deploy → smoke test.
5. Geri dönüş: kod için Vercel "Instant Rollback"; veri için yedekten geri yükleme veya ters migration (her migration için `migrate <app> <önceki>` denenmiş olmalı).
6. `createcachetable` ve ilk superuser oluşturma da aynı kontrollü yolla, bir kez.

## 6. Deployment akışı
```
lokal: testler (`--settings=config.settings.test`) + lint + lokal önizleme → (staging duraklatıldı, Preview kullanılmıyor)
→ onay → merge main → Vercel Production → smoke test → PROJECT_STATUS güncelle
```
- Claude Code commit/push/deploy işlemlerini yalnızca açık onayla yapar.
- CI: GitHub Actions ile `ruff`, `manage.py check`, `manage.py test`, `makemigrations --check`, `pip-audit` `[VARSAYIM]` (GitHub Actions yeni bir hosting değil, repo özelliği; onayla eklenir).

## 7. Deployment sonrası smoke test listesi
- [ ] Ana sayfa, kategori, test detay 200 ve CSS yüklü
- [ ] Bir test baştan sona çözülüyor, sonuç sayfası açılıyor
- [ ] AI destekli testte AI paneli doluyor veya düzgün yedek mesaj veriyor
- [ ] Paylaşım linki açılıyor, OG önizlemesi doğru (paylaşım hata ayıklayıcılarıyla)
- [ ] Kart indirme çalışıyor (iOS Safari + Android Chrome)
- [ ] Admin girişi çalışıyor, görsel yükleme Supabase'e gidiyor
- [ ] `sitemap.xml`, `robots.txt` doğru; staging'de noindex
- [ ] Güvenlik başlıkları (securityheaders benzeri kontrol), HTTPS yönlendirmesi
- [ ] 404 ve 500 sayfaları
- [ ] Vercel log'larında hata yok

## 8. Anahtar sızıntısı / döndürme prosedürü
1. İlgili sağlayıcıda anahtarı iptal et/yenile (OpenAI, Supabase DB parolası, S3 anahtarı, `SECRET_KEY`).
2. Vercel env'i güncelle → yeniden deploy.
3. Git geçmişinde sızıntı varsa: anahtar zaten iptal edildiği için geçmiş temizliği ikincil; yine de karar kullanıcıya.
4. OpenAI kullanımını ve faturayı kontrol et.

## 9. Kullanıcının yapacağı hesap/erişim adımları (özet; ilgili fazda ayrıntılı rehber verilir)
1. **GitHub:** Özel repo oluştur (`benkimim`), Dependabot ve secret scanning'i aç.
2. **Supabase:** İki proje oluştur (staging, prod), bölge Frankfurt, güçlü DB parolası; Connect → Transaction pooler ve Session pooler dizelerini kopyala; Storage → `public-media` bucket'ı (public); Storage ayarlarından S3 erişim anahtarı üret.
3. **OpenAI:** platform.openai.com → iki proje (staging, prod) → her biri için API anahtarı → proje bazlı bütçe/limit uyarısı ayarla. Anahtarları yalnızca `.env` ve Vercel env'e gir; sohbete yapıştırma.
4. **Vercel:** GitHub ile giriş → repoyu içe aktar → env değişkenlerini ortam bazlı gir → domain ekle (DNS kayıtlarını domain sağlayıcında gir).
5. **Google Search Console:** URL ön eki mülkü (`https://benkimim-three.vercel.app/`; DNS doğrulaması yapılamaz, HTML etiketi/dosyası ile), sitemap gönderimi (Faz 7).

## 10. İlk hafta izleme planı (2026-12-06 → 2026-12-13)
Amaç: yayının ilk haftasında hataları, AI maliyetini ve ücretsiz plan sınırlarını erken görmek. Her kontrol birkaç dakikalık; bulgu `PROJECT_STATUS.md` → "Açık sorunlar"a yazılır.

**Her gün (≈5 dk)**
| Ne | Nerede | Eşik / ne yapılır |
|---|---|---|
| Hata log'ları | Vercel → benkimim → Logs, filtre `Error` ve durum 5xx | Tekrarlayan 5xx veya `Traceback` → incele; yeni deploy'dan sonra başladıysa Instant Rollback (aşağıda) |
| Cron temizliği | Vercel → Logs, arama `cron cleanup` (her gün 00:00 UTC = 03:00 TR; ilki 2026-12-07) | Günde bir `cron cleanup: {...}` satırı ve 200. Yoksa / 401-404 ise `CRON_SECRET` env'ini kontrol et |
| AI kullanımı | Admin → AI kullanım özeti (`AIUsage` kayıtları) | Günlük çağrı `AI_DAILY_REQUEST_LIMIT=30`'a yaklaşıyorsa veya hata oranı > %10 ise incele; aylık tahmin `AI_MONTHLY_BUDGET_USD=1`'i aşıyorsa limiti düşür veya AI'yı kapat (`AI_ENABLED`) |

**Gün 2, 4 ve 7**
| Ne | Nerede | Eşik |
|---|---|---|
| Supabase kullanımı | Supabase → benkimim-prod → Settings → Usage | DB boyutu (bugün ≈15 MB / Free 500 MB), Storage (1 GB), egress (5 GB) — herhangi biri %50'yi geçerse not et |
| Vercel kullanımı | Vercel → Usage | Hobby sınırlarının %50'si (fonksiyon çağrısı, bant genişliği) |
| OpenAI faturası | platform.openai.com → Usage (prod projesi) | Admin özetindeki maliyetle uyumlu mu; proje bütçe uyarısı açık mı |
| Search Console | Sitemaps ve Sayfalar raporu | Sitemap "Başarılı"; dizine eklenemeyen sayfa nedenleri (ilk hafta veri az olabilir) |

**Gün 7 (2026-12-13) — haftalık**
- Yedek: `run_prod.py dumpdata` (bkz. §5; Windows'ta `PYTHONUTF8=1`) → `Documents\benkimim-backups\` altına tarihli dosya. Supabase Free planında yedek indirilemez (Supabase dokümanı, "Production Checklist"); bu yüzden kendi yedeğimiz tek kopyadır.
- Gözden geçirme: 7 günün hata sayısı, toplam AI maliyeti, kullanım yüzdeleri `PROJECT_STATUS.md`'ye kısa not; eşik aşılmadıysa izleme haftalık kontrole iner.

**Supabase Free duraklatma riski:** Free projeler 7 gün boyunca düşük veritabanı etkinliği gösterirse duraklatılır; yaklaşık bir hafta önce e-posta uyarısı gelir, 90 gün içinde dashboard'dan "Resume project" ile geri açılır (Supabase dokümanı, "Project Pausing"). Günlük cron sorgusu ve site trafiği etkinlik sayılır, ancak "yeterli" eşiği belirtilmemiştir `[doğrulanmadı]`. Uyarı e-postası gelirse dashboard'u ziyaret etmek veya siteyi kullanmak yeterlidir.

**Geri dönüş ölçütleri:** Yeni bir deploy'dan sonra (a) ana sayfa veya test çözümü 5xx veriyorsa, (b) 5 dk içinde birden fazla farklı ziyaretçide 5xx varsa ya da (c) güvenlik başlıkları kaybolduysa → Vercel → Deployments → önceki sağlam deploy → **Instant Rollback** (2026-12-06'da denendi, ≈10 sn). Veri sorunu varsa en son `dumpdata` yedeği ve §5.5.

**Bilinen sınırlar:** Vercel Hobby'de log saklama süresi kısadır; kontrol günlük yapılmazsa eski hatalar kaybolabilir. Kalıcı log/uyarı servisi (ör. Sentry) yığına eklenmedi; gerekirse onayla ayrı karar.
