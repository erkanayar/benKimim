# PROJECT_STATUS.md — Durum takibi

> Yeni bir Claude Code oturumu önce bu dosyayı okur. Her faz sonunda ve önemli bir karar alındığında güncellenir.

## Şu an
- **Aktif faz:** Faz 1 — Temel kurulum + deployment spike
- **Durum:** Lokal kurulum devam ediyor
- **Son güncelleme:** 2026-12-04
- **Sıradaki adım:** Lokal kurulum tamamlanınca Supabase staging bağlantısı ve Vercel spike (kullanıcı onayıyla).

## Faz durumu
| Faz | Durum | Başlangıç | Bitiş | Rapor |
|---|---|---|---|---|
| 0 Planlama | ✅ Tamamlandı | 2026-12-04 | 2026-12-04 | Bu dosya |
| 1 Kurulum + spike | 🟡 Devam ediyor | 2026-12-04 | | |
| 2 Veri modeli + motor + admin | ⚪ | | | |
| 3 Tasarım + genel sayfalar | ⚪ | | | |
| 4 Çözme + sonuç + paylaşım | ⚪ | | | |
| 5 OpenAI | ⚪ | | | |
| 6 Sağlamlaştırma | ⚪ | | | |
| 7 İçerik + yayın | ⚪ | | | |
| 8 Üyelik | ⚪ | | | |
| 9 Büyüme | ⚪ | | | |

## Faz 1 görevleri (aktif)
- [x] 1. `.venv` + sabit sürümlü `requirements.txt` / `requirements-dev.txt` (Django 6.1.4, psycopg 3.3.9, django-environ 0.14.0, django-storages 1.14.6, boto3 1.44.18, Pillow 13.0.0, whitenoise 6.12.0, ruff 0.17.6), `pyproject.toml`, `.python-version`
- [x] 2. `config/` + ayarlar `base/dev/test/prod`, env okuma, `apps/core` + `tr_slugify` (testli)
- [~] 3. Tailwind v4.3.5 (`package.json`, `assets/css/input.css`, `dev:css`/`build:css`), `base.html` iskeleti — **self-host font bekliyor** (font dosyası indirme onayı gerekli)
- [x] 4. `.gitignore`, `.env.example`, `README.md`
- [x] 5. Supabase staging projesi `benkimim-staging` (ref `ydpmuzvuqgacwovezqbr`, eu-central-1, Free) açıldı; pooler host `aws-0-eu-central-1.pooler.supabase.com` doğrulandı; lokal `.env` hazır. 6543 (transaction) ve 5432 (session) bağlantıları test edildi. Staging'de `migrate` (18 migration) ve `createcachetable` çalıştırıldı (2026-12-04). anon/authenticated rolleri hiçbir tabloyu okuyamıyor; `public` şemasında USAGE yetkisi PUBLIC üzerinden duruyor (tablo yetkisi olmadığı için erişim yok).
- [x] 6. Storage: `public-media` bucket'ı (public, 4 MB, JPEG/PNG/WebP). Django `default_storage` (S3 API, prod ayarları) ile `spike/faz1-test.png` yüklendi; public URL `HTTP 200 image/png` döndü (2026-12-04). Test dosyası kullanıcı onayıyla silindi.
- [x] 7. Vercel spike (2026-12-04): proje `benkimim` (Hobby), production adresi `https://benkimim-three.vercel.app` (`benkimim.vercel.app` başka bir kullanıcıya ait). Sonuçlar:
  - Plan A çalışıyor: `[tool.vercel.scripts] build` ile Tailwind derleniyor, ardından Vercel `collectstatic` çalıştırıyor → `/static/css/app.<hash>.css` (Manifest) 200, marka sınıfları içinde.
  - Function bölgesi `fra1` (`x-vercel-id: fra1::fra1`). Build bölgesi iad1 (Vercel varsayılanı, sorun değil).
  - Prod ayarları yükleniyor; HTTP → HTTPS 308; HSTS 3600, X-Frame-Options DENY, nosniff, Referrer-Policy, COOP, CSP report-only başlıkları geliyor.
  - Admin giriş sayfası (env'deki gizli yol) 200.
  - Düzeltilen sorunlar: (1) Vercel bağımlılıkları `pyproject.toml`'dan okuyor → `[project].dependencies` eklendi, `requirements.txt` ile eşitliği test ediliyor; (2) DisallowedHost 400 → `VERCEL_URL`/`VERCEL_BRANCH_URL`/`VERCEL_PROJECT_PRODUCTION_URL` otomatik izinli, env listeleri boşluktan temizleniyor.
  - Preview ve `-erkan12.vercel.app` adresleri Vercel Deployment Protection ile korunuyor (girişsiz 302 → SSO). Bilinçli olarak açık bırakıldı.
  - **Doğrulanmadı:** Vercel'den çalışma zamanında DB sorgusu (henüz DB'ye dokunan sayfa yok; Faz 2/3'te ilk sorgulu sayfada doğrulanacak). Vercel MCP ekip erişimi hâlâ yok (403) → build/runtime loglarına erişilemedi.
  - İyileştirme notu (Faz 6): `/static/` hash'li dosyalar `Cache-Control: max-age=0` ile geliyor → uzun süreli önbellek başlığı eklenecek.
- [x] 8. Güvenlik temeli: prod ayarlarıyla `check --deploy` yalnızca 2 HSTS uyarısı (W005, W021 — domain kesinleşince karar). Sır taraması (2026-12-04, git geçmişinin tamamı): `.env` hiç commit edilmemiş; anahtar kalıpları (OpenAI, JWT, AWS, GitHub, parolalı DB URL, private key) bulunmadı; `.env`'deki gerçek değerlerin hiçbiri geçmişte yok.

### Faz 1 ara notlar (2026-12-04)
- Testler: `python manage.py test --settings=config.settings.test` → 13 geçti, 0 başarısız. `ruff check` temiz, `manage.py check` temiz, `makemigrations --check` değişiklik yok.
- Lokal `runserver` ile geçici ana sayfa derlenmiş CSS ile açıldı, konsol hatası yok.
- Python sürümü: kullanıcı kararıyla 3.14 (`.python-version`, `requires-python`, ruff hedefi güncellendi). Vercel deploy'u (`a005d6b`) 3.14 ile Ready; production 200 + CSS 200.
- Test çalıştırmasında WhiteNoise "No directory at staticfiles/" uyarısı veriyor (lokal `collectstatic` yapılmadığı için, işlevsel etkisi yok).
- Lokal makinede HTTPS doğrulaması Windows deposundaki ek bir kök sertifikaya bağlı (muhtemelen antivirüs/ağ filtresi). git için repo bazlı `http.sslBackend=schannel` ayarlandı; Python/boto3 lokal testlerinde Windows sertifikaları geçici bir CA dosyasına aktarılıp `AWS_CA_BUNDLE` ile kullanıldı. Vercel'i etkilemez.
- GitHub'a push edildi (`main`, commit'ler `6ec8ee3`, `b4f08ba`). SSL sorunu repo bazlı `http.sslBackend=schannel` ile çözüldü.
- Supabase: Data API kilidi uygulandı (`public` şemasında anon/authenticated için USAGE ve varsayılan yetkiler geri alındı). Security Advisor: uyarı yok.
- Free plan limiti: organizasyonda 2 aktif proje var (`kararsizim` + `benkimim-staging`); ayrı production projesi için üçüncü ücretsiz proje açılamaz → yayın öncesi karar gerekli.

## Faz 0 görevleri
- [x] Gereksinim analizi
- [x] Resmi dokümanlardan uyumluluk kontrolü (Django 6.1, Tailwind v4 CLI, Vercel Django desteği ve limitleri, Supabase pooler ve S3, OpenAI Structured Outputs)
- [x] Mimari, veritabanı, AI, tasarım, güvenlik, SEO, deployment, test, faz planları
- [x] Kullanıcı incelemesi ve onayı (2026-12-04)
- [x] Açık kararların (K1–K12) yanıtlanması

## Kullanıcıdan beklenenler
- GitHub repo adresi (remote henüz bağlı değil).
- Supabase staging bağlantı bilgileri ve S3 anahtarları `.env`'e kullanıcı tarafından girilir.
- OpenAI panelinde proje bütçesine sert limit (K8).

## Karar kaydı
| Tarih | Karar | Gerekçe | Durum |
|---|---|---|---|
| 2026-12-04 | Django 6.1.x + Python 3.14 (ilk öneri 3.13'tü) | Lokal venv 3.14; Django 6.1 ve Vercel 3.14'ü destekliyor | **Kesin** (kullanıcı kararı) |
| 2026-12-04 | Tailwind v4, `@tailwindcss/cli` (npm), CDN yok | Resmi önerilen CLI; production'da derlenmiş CSS | Kesin |
| 2026-12-04 | Supabase transaction pooler (6543), migration'lar session/direkt bağlantıyla | Serverless bağlantı yönetimi | Kesin |
| 2026-12-04 | Medya için django-storages + Supabase S3 API | Vercel FS geçici; ek SDK gerekmez | Kesin |
| 2026-12-04 | AI sonucu seçmez, kişiselleştirir (`ai_mode=enrich`) | Her zaman geçerli temel sonuç; maliyet ve güvenilirlik | Kesin |
| 2026-12-04 | Paylaşım genel sonuç tipi URL'si ile; kişisel sonuç gizli | Gizlilik + SEO | Kesin |
| 2026-12-04 | Üyelik MVP sonrası (Faz 8) | Brief'teki MVP kapsamı | Kesin |
| 2026-12-04 | **Platform tamamen ücretsiz; ödeme/reklam/premium kapsam dışı ve kodda hazırlığı yok** | Kullanıcı kararı | **Kesin** |
| 2026-12-04 | AI yorumu isteğe bağlı (buton) + paylaşılan önbellek + küçük model + kısa çıktı | Ücretsiz hizmette OpenAI maliyetini en aza indirmek | Kesin |
| 2026-12-04 | Redis/Celery yok; DatabaseCache + DB sayaçları + Vercel Cron | Teknoloji yığınını küçük tutmak | Kesin |
| 2026-12-04 | Faz 0 önerileri (yukarıdaki "Önerildi" satırları ve K3, K4, K6, K10–K12) onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-04 | K5: marka her yerde "benkimim?" | Kullanıcı kararı | **Kesin** |
| 2026-12-04 | K9: lokal DB SQLite | Kullanıcı kararı | **Kesin** |
| 2026-12-04 | K1/K2: Vercel Hobby; Supabase staging **ve production** Free (R6 riski kabul) | Kullanıcı kararı: ücretsiz servisler | **Kesin** |
| 2026-12-04 | K7/K8: toplam OpenAI kredisi 4 USD → en ucuz model, aylık 1 USD, günde 30 üretim, istemci/oturum günde 2 | Kullanıcı kararı | **Kesin** |
| 2026-12-04 | Varsayılan branch `main` | Plan ile uyum | **Kesin** |

## Doğrulanacaklar (Faz 1 spike)
- [x] Vercel'de Tailwind derleme adımı ile otomatik `collectstatic` sırası (Plan A çalışıyor)
- [x] Vercel Python sürüm desteği (3.12–3.14) ve bölge ayarı (`fra1` doğrulandı)
- [~] psycopg + Supavisor transaction mode: lokalden 6543 bağlantısı `prepare_threshold=None` ile çalıştı; Vercel'den çalışma zamanı sorgusu henüz yok
- [ ] Supabase Free planda hareketsizlik duraklatması ve yedek kapsamı
- [x] Supabase Storage public URL: `https://<ref>.supabase.co/storage/v1/object/public/public-media/...` çalışıyor (`custom_domain` ayarı doğru). Canvas için CORS Faz 4'te kontrol edilecek.
- [ ] Vercel istek gövdesi limiti ve admin yüklemeleri
- [ ] Vercel Cron Hobby sıklık sınırı ve yetkilendirme başlığı
- [x] Supabase Data API: tablolar anon/authenticated'a kapalı (varsayılan yetkiler geri alındı; Security Advisor temiz). RLS açılmadı; ek katman olarak Faz 6'da değerlendirilir.

## Bilinen sorunlar / riskler
Bkz. `PROJECT_PLAN.md` §11. Şu an aktif engel yok.
