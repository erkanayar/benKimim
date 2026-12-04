# DEVELOPMENT_PHASES.md — Geliştirme fazları

**Kural:** Her faz sonunda rapor (§ sonu) yazılır, `PROJECT_STATUS.md` güncellenir ve **kullanıcı onayı olmadan sonraki faza geçilmez.** Güvenlik, gizlilik, test ve temel SEO her fazın kendi kriterlerindedir; sona bırakılmaz.

Sıralama brief'teki örnekten şu nedenlerle farklıdır: (1) Vercel + Supabase + Tailwind uyumu en büyük teknik risk olduğu için Faz 1'de canlı bir denemeyle doğrulanır; (2) arayüz bileşenleri gerçek veriyle tasarlansın diye veri modeli ve admin, arayüzden önce gelir; (3) üyelik MVP dışında olduğu için yayından sonraya alınmıştır.

| Faz | Ad | MVP? | Bağımlı olduğu |
|---|---|---|---|
| 0 | Planlama ve teknik doğrulama | ✔ | — |
| 1 | Temel kurulum + deployment spike | ✔ | 0 |
| 2 | Veri modeli, test motoru, admin | ✔ | 1 |
| 3 | Tasarım sistemi ve genel sayfalar | ✔ | 2 |
| 4 | Test çözme, sonuç ve paylaşım | ✔ | 3 |
| 5 | OpenAI entegrasyonu | ✔ | 4 |
| 6 | Sağlamlaştırma: güvenlik, gizlilik/yasal, SEO, performans, erişilebilirlik | ✔ | 5 |
| 7 | İçerik ve canlıya çıkış (MVP yayını) | ✔ | 6 |
| 8 | Üyelik sistemi | ✗ | 7 |
| 9 | Yayın sonrası büyüme | ✗ | 8 |

---

## Faz 0 — Planlama ve teknik doğrulama
**Görevler:** Gereksinim analizi; teknoloji uyumluluğu (resmi dokümanlar); mimari, veritabanı, AI, güvenlik, SEO, deployment planları; dokümantasyon seti.
**Çıktılar:** `CLAUDE.md`, `PROJECT_PLAN.md`, `docs/*`.
**Tamamlanma:** Kullanıcı planı inceledi; açık kararlar (PROJECT_PLAN §12) yanıtlandı veya varsayımlar onaylandı.

## Faz 1 — Temel kurulum + deployment spike
**Önkoşul (kullanıcı):** Python 3.13, Node.js LTS, Git kurulu; GitHub repo; Supabase staging projesi; Vercel hesabı.
**Görevler**
1. Sanal ortam (`.venv`), `requirements.txt` (Django 6.1.x, psycopg[binary], django-environ, django-storages[s3], boto3, Pillow, whitenoise; sürümler sabit), `pyproject.toml`, `ruff`.
2. Django projesi `config/`, ayarlar `base/dev/test/prod`, env okuma, `apps/core` + `tr_slugify` (testli).
3. Tailwind v4: `package.json`, `assets/css/input.css`, `dev:css` ve `build:css` script'leri; `base.html` iskeleti; self-host font.
4. `.gitignore`, `.env.example`, `README.md` (kurulum adımları).
5. Supabase staging bağlantısı (transaction pooler) + DB ayarları; `migrate` (onayla, staging); `createcachetable`.
6. Storage: S3 backend, `public-media` bucket'ına deneme yüklemesi (lokal komutla).
7. **Deployment spike (onayla):** Vercel Preview'a "merhaba" sayfası: derlenmiş Tailwind CSS'in CDN'den gelmesi, DB'ye sorgu, Storage'dan görsel. Doğrulananlar: build sırası (Tailwind → collectstatic), Python sürümü, bölge, `SECURE_PROXY_SSL_HEADER`, prepared statement ayarı, function süresi ayarı, Data API/RLS durumu.
8. Güvenlik temeli: prod ayarlarında `check --deploy` temiz; sır taraması.
**Testler:** `tr_slugify` birim testleri; ayar yükleme testi; `manage.py check`; staging'de manuel spike kontrolü.
**Tamamlanma kriterleri:** Lokal `runserver` + `--watch` ile Tailwind çalışıyor; testler geçiyor; preview URL'de CSS'li sayfa, DB sorgusu ve Storage görseli görünüyor; tüm `[DOĞRULA]` maddeleri sonuçlarıyla `PROJECT_STATUS.md`'ye işlendi; engel varsa seçeneklerle raporlandı.

## Faz 2 — Veri modeli, test motoru, admin
**Görevler**
1. `catalog`: Category, Quiz (DATABASE.md'ye göre), indeksler, `search_text` güncellemesi.
2. `quizzes`: Question, Option, Outcome, Trait, OptionWeight, QuizAttempt; kısıtlar ve `clean()`.
3. `quizzes/engine`: `BaseStrategy` + `RangeStrategy`, `OutcomeMatchStrategy`, `TraitProfileStrategy`, registry, `ScoreResult`.
4. Yayın doğrulayıcı (publish validator) ve `version` artırma kuralı.
5. Admin: Category; Quiz (inline Question → Option; Outcome inline; Trait inline; ağırlıklar için ayrı düzen), list_filter/search, "Doğrula", "Yayınla/Yayından kaldır", "Ön izle" eylemleri; çözülme sayısı listede; görsel yükleme doğrulaması (tür, boyut, yeniden kodlama).
6. Admin URL'si env'den; `django-axes` (onayla) admin girişinde.
7. Örnek veri komutu: `manage.py seed_demo` (her stratejiden 1 demo test; yalnızca local/staging).
**Testler:** Motor birim testleri (tüm stratejiler, sınırlar, eşitlik); model kısıt testleri; yayın doğrulama testleri; admin eylem testleri; görsel doğrulama testleri.
**Tamamlanma:** Admin'den kod yazmadan üç stratejide test oluşturulup yayınlanabiliyor; motor kapsamı ≥ %90; hatalı içerik yayına alınamıyor.

> Not: Admin inline'ları büyük testlerde ağırlaşabilir. Ağırlık girişi için admin içinde özel bir "ağırlık matrisi" ekranı gerekirse bu fazda öneri olarak sunulur (onayla).

## Faz 3 — Tasarım sistemi ve genel sayfalar
**Görevler**
1. Renk/tipografi token'larının `@theme`'e işlenmesi, kontrast doğrulaması; SVG logo ve favicon.
2. Bileşenler (`DESIGN_SYSTEM.md` §7): navbar, footer, quiz_card, chip, button, badge, section_header, search_form, pagination, empty_state, alert, seo_meta, icon sprite.
3. Sayfalar: ana sayfa, tüm testler (sayfalı, popüler/yeni sıralama), kategori detay, arama, test detay, 404/500, statik sayfa şablonu.
4. Önbellek (DatabaseCache) ana sayfa blokları ve detay için; sinyal ile geçersiz kılma.
5. SEO temeli: `seo_meta` bileşeni, canonical, OG varsayılanları, noindex kuralları.
6. Görsel optimizasyonu: lazy-loading, `width/height`, `srcset` (Pillow ile yüklemede üretilen 2 boyut `[VARSAYIM]`).
**Testler:** View testleri + `assertNumQueries`; taslak testlerin görünmemesi; arama Türkçe normalizasyon; meta etiket testleri; Lighthouse mobil (Performans ≥ 90, Erişilebilirlik ≥ 95, SEO ≥ 95 hedef) — sonuçlar raporlanır.
**Tamamlanma:** Mobil ve masaüstünde tüm genel sayfalar tasarıma uygun; tekrar eden HTML yok; kullanıcı görsel onayı verdi.

## Faz 4 — Test çözme, sonuç ve paylaşım
**Görevler**
1. Çözme sayfası + `quiz-player.js` (ilerleme çubuğu, geri/ileri, cevap değiştirme, klavye, `localStorage` ile devam, sürüm kontrolü, noscript yedeği).
2. `tamamla` endpoint'i: doğrulama, motor, QuizAttempt (snapshot'lar, `answers_hash`, `client_key`, `expires_at`), `completion_count` atomik artış, oturuma sahiplik kaydı, rate limit.
3. Kişisel sonuç sayfası (sahiplik kontrolü, noindex, `no-store`), `result_layout`'a göre bileşenler, uyarı notları, benzer testler, "tekrar çöz".
4. Genel sonuç tipi sayfası (paylaşım hedefi) + OG.
5. Paylaşım paneli: link kopyalama, Web Share API, WhatsApp/X linkleri, canvas ile kart üretimi + indirme/paylaşma.
6. Cron temizlik endpoint'i (süresi dolan attempt'ler, oturumlar).
**Testler:** Entegrasyon akışı; manipülasyon testleri (geçersiz seçenek, eksik cevap, eski sürüm, başka testin seçeneği); IDOR; CSRF; rate limit; cron; JS'in temel akışı gerçek cihazlarda manuel (iOS Safari, Android Chrome) — sonuçlar raporlanır.
**Tamamlanma:** Misafir bir test baştan sona akıcı biçimde çözülüp paylaşılabiliyor; sayfa yenilemede ilerleme korunuyor; frontend'den sonuç manipüle edilemiyor.

## Faz 5 — OpenAI entegrasyonu
**Önkoşul (kullanıcı):** OpenAI staging projesi + anahtar + bütçe limiti; K7/K8 kararları.
**Görevler:** `apps/ai` (client, schemas, prompts, quota, service, views, admin); PromptTemplate admin'i + doğrulama; AIResult/AIUsage/AIQuotaCounter; `AICacheEntry` paylaşılan önbellek; sonuç sayfasında "Sana özel yorumu göster" butonu + AI paneli (iskelet, `aria-live`, yedek mesaj); `AI_ENABLED` acil kapatma; istatistik görünümü; model karşılaştırma denemesi (staging, onaylı, sınırlı sayıda istek) ve rapor.
**Testler:** `AI_INTEGRATION.md` §8 tamamı (mock); prompt'ta kişisel veri olmadığını doğrulayan test.
**Tamamlanma:** AI destekli testlerde kişiselleştirilmiş yorum geliyor; her hata ve kota senaryosunda temel sonuç gösteriliyor; maliyet ve kullanım admin'den izlenebiliyor; model kararı kayıtlı; ölçülen ortalama girdi/çıktı token ve yorum başına tahmini maliyet raporlandı ve hedefle (§6) karşılaştırıldı.

## Faz 6 — Sağlamlaştırma
**Görevler**
1. Güvenlik: CSP (report-only → enforce), tüm başlıklar, `check --deploy`, `pip-audit`/`npm audit`, Supabase Security Advisor, admin 2FA değerlendirmesi, `SECURITY_PRIVACY.md` §10 listesi.
2. Gizlilik/yasal: veri envanteri son hali; Gizlilik Politikası, KVKK Aydınlatma Metni, Kullanım Koşulları, Çerez Politikası taslakları (platformun gerçek veri akışına göre); footer linkleri; sonuç sayfası uyarıları; hukukçu incelemesi için soru listesi.
3. SEO: sitemap, robots, JSON-LD, slug yönlendirmeleri, staging noindex.
4. Performans: sorgu sayıları, CDN önbellek başlıkları, görsel boyutları, font preload, JS boyutu; Lighthouse.
5. Erişilebilirlik: `DESIGN_SYSTEM.md` §10 listesi, klavye ve ekran okuyucu (NVDA/VoiceOver) kontrolü.
**Tamamlanma:** Kontrol listeleri tamam; Lighthouse hedefleri (veya sapma gerekçeleri) raporlandı; yasal taslaklar kullanıcıya teslim edildi.

## Faz 7 — İçerik ve canlıya çıkış (MVP yayını)
**Görevler:** 6 kategori; 5–10 test (her stratejiden en az biri, en az 2'si AI destekli) — Claude Code taslaklar, kullanıcı onaylar; içerik kontrol listesi (`SEO.md` §7, `SECURITY_PRIVACY.md` §8); kapak ve sonuç görselleri (özgün/lisanslı); kullanıcı deneyimi testi (3–5 kişi, mobil); production Supabase + Vercel env + domain + cron (onaylı); production migration (yedekli); smoke test; Search Console + sitemap gönderimi.
**Tamamlanma:** Canlı sitede tüm smoke testler geçti; geri dönüş yolu denendi (Vercel rollback); ilk hafta izleme planı (log, AI maliyeti) hazır.

## Faz 8 — Üyelik sistemi
Kayıt (kullanıcı adı, e-posta, parola; Django parola doğrulayıcıları), e-posta doğrulama, giriş/çıkış, parola sıfırlama (Django yerleşik view'ları), e-posta sağlayıcısı (K6), profil, geçmiş sonuçlar, favoriler, misafir sonuçlarını sahiplenme, hesap + veri silme, `django-axes`, honeypot/rate limit, yaş politikası (K12), yasal metin güncellemeleri. Testler: `TESTING.md` "Faz 8 auth".

## Faz 9 — Yayın sonrası büyüme (öneri havuzu, her biri ayrı onay)
Kullanıcı geri bildirimleri; yeni test/kategori; İngilizce (i18n_patterns + içerik çevirisi); arkadaşla sonuç karşılaştırma (davet linki → aynı test → yan yana karşılaştırma, kişisel cevaplar gizli); analitik (onay mekanizmasıyla); popüler AI kombinasyonlarının önceden üretimi (maliyet düşürme); Postgres full-text arama. Ödeme/reklam/premium bu planın kapsamında değildir; istenirse ayrı karar ve plan güncellemesi gerekir.

---

## Faz raporu şablonu
```
## Faz N raporu — <tarih>
### Yapılanlar
### Oluşturulan dosyalar
### Değiştirilen dosyalar
### Çalıştırılan testler (komut + sonuç: X geçti / Y başarısız / Z atlandı)
### Manuel kontroller (yapılanlar / YAPILMAYANLAR)
### Karşılaşılan sorunlar ve çözümleri
### Doğrulanan / doğrulanamayan varsayımlar
### Eksik kalanlar ve bilinen sorunlar
### Kullanıcıdan beklenenler (hesap, anahtar, onay, karar)
### Sonraki faz için öneri
```
