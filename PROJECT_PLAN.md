# PROJECT_PLAN.md — benkimim?

> **Slogan:** Kendini keşfetmenin en eğlenceli yolu.
> **Doküman durumu:** v1 — Faz 0 onaylandı (2026-12-04). K1–K12 kararları §12.1'de.
> **İşaretler:** `[VARSAYIM]` = kesinleşmemiş karar, onayınla değişebilir. `[DOĞRULA]` = ilgili fazda resmi dokümandan/canlı denemeyle teyit edilecek. `[HUKUK]` = hukukçu değerlendirmesi gerektirir.

Bu dosya ürünün "ne" ve "neden"ini anlatır. "Nasıl" ayrıntıları `docs/` altındadır:

| Dosya | İçerik |
|---|---|
| `CLAUDE.md` | Claude Code'un kalıcı çalışma kuralları |
| `docs/ARCHITECTURE.md` | Sistem mimarisi, klasör yapısı, Django app'leri, test motoru, puanlama |
| `docs/DATABASE.md` | Veritabanı şeması, ilişkiler, indeksler, versiyonlama, veri saklama |
| `docs/AI_INTEGRATION.md` | OpenAI servis katmanı, prompt yönetimi, maliyet kontrolü |
| `docs/DESIGN_SYSTEM.md` | Arayüz ilkeleri, renk/tipografi, Tailwind yapılandırması, bileşenler |
| `docs/SECURITY_PRIVACY.md` | Güvenlik gereksinimleri, veri gizliliği, KVKK/GDPR, yasal metinler |
| `docs/SEO.md` | SEO stratejisi, paylaşım/Open Graph |
| `docs/DEPLOYMENT.md` | Ortamlar, Vercel, Supabase, migration, yedekleme, env değişkenleri |
| `docs/TESTING.md` | Test stratejisi |
| `docs/DEVELOPMENT_PHASES.md` | Fazlar, görevler, bağımlılıklar, tamamlanma kriterleri, rapor şablonu |
| `docs/PROJECT_STATUS.md` | Aktif faz, görev durumu, karar kaydı |

---

## 1. Proje amacı

Kullanıcıların kayıt olmadan, birkaç dokunuşla eğlenceli testler çözebildiği; sonuçların bir kısmının yapay zekâ ile kişiselleştirildiği ve sonuçların sosyal medyada kolayca paylaşılabildiği, Türkçe bir web platformu kurmak. Uzun vadede organik trafikle büyüyen bir ürüne dönüşmesi hedeflenir.

**Ücretsizlik ilkesi (kesin karar, 2026-12-04):** Platform tamamen ücretsizdir. Kullanıcıdan hiçbir aşamada ücret alınmaz; ödeme, abonelik, premium içerik, reklam ve sponsorlu içerik bu planın kapsamında **yoktur** ve kodda bunlara yönelik hazırlık (alan, blok, bayrak) da yapılmaz. İleride gelir modeli istenirse ayrı bir karar ve plan güncellemesiyle eklenir. Bu nedenle tasarımın odağı, yapay zekâ maliyetini en düşük seviyede tutarak ücretsiz hizmeti sürdürülebilir kılmaktır (bkz. `docs/AI_INTEGRATION.md` §6).

## 2. Ürün vizyonu

- **Sürtünmesiz:** Siteye gelen kişi 1–2 dokunuşta test çözmeye başlar. Üyelik hiçbir zaman zorunlu değildir.
- **Paylaşılabilir:** Her sonuç, paylaşmak isteyeceğin kadar güzel bir karta dönüşür; paylaşılan her kart yeni ziyaretçi getirir (organik döngü: çöz → paylaş → arkadaş tıklar → çözer).
- **Kişisel ama güvenli:** AI, sonucu kişiye özel yorumlar; ama kişisel veri toplamaz, cevaplar varsayılan olarak gizlidir.
- **İçerik odaklı büyüme:** Yeni test eklemek kod değil, içerik işidir; yönetici panelinden yapılır.
- **Dürüst:** Eğlence amaçlı olduğu açıkça söylenir; bilimsel/klinik iddia yoktur.
- **Tamamen ücretsiz:** Ödeme duvarı, premium test, reklam yok. AI yorumları da ücretsizdir; yalnızca kötüye kullanımı ve bütçeyi korumak için adil kullanım limitleri vardır (limit dolunca kullanıcıya ücret teklif edilmez, temel sonuç gösterilir).

## 3. Hedef kitle `[VARSAYIM]`

- **Birincil:** 16–30 yaş, Türkçe konuşan, mobil ağırlıklı, sosyal medyadan (Instagram, WhatsApp, X, TikTok) gelen kullanıcılar.
- **İkincil:** Kariyer/üniversite bölümü merak eden lise ve üniversite öğrencileri; ilişki/astroloji içeriği tüketen geniş kitle.
- **Sonuç:** Mobil öncelikli tasarım, hızlı yükleme, kısa metinler, paylaşım odaklı sonuç ekranı.
- **Dikkat:** Kitlede 18 yaş altı kullanıcılar olabileceği için yaş politikası, veri minimizasyonu ve AI içerik güvenliği önemlidir (bkz. `docs/SECURITY_PRIVACY.md` §6). Gerekçesiz yaş sınırı konmaz; karar `[HUKUK]`.

## 4. MVP kapsamı

| # | Özellik | Not |
|---|---|---|
| 1 | Modern, mobil uyumlu ana sayfa | Hero, arama, öne çıkan/popüler/yeni testler, kategoriler |
| 2 | Kategoriler ve kategori detay sayfası | 6 başlangıç kategorisi |
| 3 | Tüm testler listesi + basit arama | Sayfalama ile |
| 4 | Test detay sayfası (SEO'lu, indekslenebilir) | `/test/<slug>/` |
| 5 | Üyeliksiz test çözme | Çoktan seçmeli, ilerleme çubuğu, geri/ileri, cevap değiştirme, sayfa yenilemede ilerlemeyi koruma |
| 6 | Backend'de puanlama | 3 strateji: aralık puanı, sonuç eşleştirme, özellik profili |
| 7 | Hazır sonuç içerikleri | Her test için sonuç tipleri |
| 8 | Seçili testlerde AI kişiselleştirme | Temel sonuç önce gösterilir, AI yorumu üstüne eklenir; AI çökerse temel sonuç kalır |
| 9 | Django admin üzerinden test oluşturma | Kod değişikliği olmadan; taslak/yayın; ön izleme |
| 10 | Paylaşım | Paylaşılabilir sonuç linki, mobilde Web Share, görsel kart indirme, link kopyalama, WhatsApp/X linkleri |
| 11 | Temel SEO | Meta, OG, canonical, sitemap, robots, structured data |
| 12 | Temel güvenlik ve gizlilik | CSRF, CSP, rate limit, AI kotaları, yasal sayfalar, çerez bilgilendirme |
| 13 | Supabase bağlantısı, Vercel yayını | Production + ayrı staging |
| 14 | 5–10 kaliteli başlangıç testi | Faz 7'de içerik üretimi |
| 15 | Statik sayfalar | Hakkımızda, İletişim, Gizlilik, KVKK Aydınlatma, Kullanım Koşulları, Çerez Politikası, 404/500 |

## 5. MVP dışında bırakılanlar (sonraki fazlar)

- Üyelik sistemi (kayıt, giriş, e-posta doğrulama, parola sıfırlama, profil, geçmiş sonuçlar, favoriler, hesap silme) → **Faz 8** (MVP yayınından hemen sonra). Not: modeller ve URL'ler buna hazır tasarlanır.
- Arkadaşlarla sonuç karşılaştırma → Faz 9
- İngilizce ve diğer diller (altyapı hazır, içerik yok) → Faz 9
- Analitik araçları (çerez onayı gerektirebilir) → Faz 9
- Ödeme, abonelik, premium, reklam, sponsorlu içerik → **kapsam dışı** (ileride ayrı karar ve plan güncellemesi gerekir)
- Kullanıcıların serbest metin girdiği sorular (prompt injection yüzeyini açar) → değerlendirme sonrası
- Yorum, takip, mesajlaşma, sosyal akış → kapsam dışı
- Özel yönetici paneli (Django admin yeterli), API/mobil uygulama → kapsam dışı

## 6. Fonksiyonel gereksinimler

### 6.1 Ziyaretçi (üyeliksiz)
- FR-01 Ana sayfa, kategoriler, tüm testler, popüler, yeni eklenenler, arama sayfalarını görüntüler.
- FR-02 Test detayında başlık, açıklama, kapak, kategori, soru sayısı, tahmini süre, çözülme sayısı, yayın tarihi, "AI destekli" rozeti, eğlence/bilgilendirme notu görür.
- FR-03 Testi başlatır; sorular tek tek gelir; ilerleme çubuğu, "Soru X / N", geri, ileri, cevabı değiştirme, tamamla işlevleri vardır. Sorular arası geçiş sayfa yenilenmeden yapılır.
- FR-04 Sayfa yenilense ya da sekme kapanıp açılsa da ilerleme (aynı cihaz/tarayıcı) korunur.
- FR-05 Testi tamamladığında backend cevapları doğrular, puanlar ve sonucu kaydeder; kullanıcı kişisel sonuç sayfasına yönlendirilir.
- FR-06 Sonuç sayfası teste göre farklı bileşenler gösterir: başlık, görsel, açıklama, özellikler, güçlü yönler, geliştirilebilecek yönler, eşleşme yüzdeleri (bilimsel olmadığı notuyla), öneriler, benzer testler, paylaş, tekrar çöz.
- FR-07 AI destekli testlerde AI yorumu, kullanıcı sonuç sayfasındaki butona bastığında üretilir (ücretsiz). Hata/limit durumunda yalnızca temel sonuç ve nazik bir mesaj gösterilir; ücretli seçenek sunulmaz.
- FR-08 Sonucu paylaşır: paylaşım linki (kişisel cevaplar içermez), görsel kart indirme, Web Share API, link kopyalama, WhatsApp ve X paylaşım linkleri.
- FR-09 Yasal sayfaları ve çerez bilgilendirmesini görür.

### 6.2 Yönetici (Django admin)
- FR-20 Kategori CRUD (ad, slug, açıklama, ikon/renk, sıra, SEO alanları).
- FR-21 Test CRUD: tüm meta veriler, kapak görseli, kategori, puanlama stratejisi, AI modu, prompt şablonu, durum (taslak/yayında/arşiv), öne çıkan, SEO alanları.
- FR-22 Testin içinde (inline) soru, seçenek ve sonuç tipi yönetimi; sürükle-bırak yerine sıra alanı; seçenek ağırlıkları.
- FR-23 Yayın öncesi doğrulama: yayına alınan testte en az 1 soru, her soruda ≥2 seçenek, her sonuç tipine ulaşılabilirlik, puan aralıklarında boşluk/çakışma olmaması kontrol edilir.
- FR-24 Taslak testi yalnızca staff kullanıcıların görebileceği ön izleme.
- FR-25 Çözülme sayıları, popüler testler, AI kullanım istatistikleri (istek, token, tahmini maliyet, hata oranı) admin'de görüntülenir.
- FR-26 AI promptlarını teste özel düzenleme; kullanılan prompt versiyonu sonuçla birlikte kaydedilir.

### 6.3 Üye (Faz 8)
- FR-40 Kullanıcı adı + e-posta + parola ile kayıt; e-posta doğrulama; parola sıfırlama.
- FR-41 Geçmiş sonuçlar, favoriler, profil düzenleme, testi tekrar çözme.
- FR-42 Hesap ve kişisel verileri silme (self-servis).
- FR-43 Misafirken çözülen son sonuçların kayıt sonrası hesaba aktarılması `[VARSAYIM]`.

## 7. Fonksiyonel olmayan gereksinimler

| Alan | Hedef |
|---|---|
| Performans | Mobil 4G'de test detay ve ana sayfa LCP < 2.5 s, INP < 200 ms, CLS < 0.1 (Core Web Vitals "iyi" eşiği). Sayfa başına SQL sorgu sayısı ≤ 10 (liste sayfaları dahil). |
| Test çözme | Soru geçişi < 100 ms (istemci tarafı); test sayfası JS'i sıkıştırılmış < 20 KB. |
| AI | AI yanıtı p95 < 15 s; zaman aşımı 25 s; AI hatası sayfanın geri kalanını etkilemez. |
| Erişilebilirlik | WCAG 2.2 AA hedefi: klavye ile test çözme, görünür odak, kontrast ≥ 4.5:1, `prefers-reduced-motion` desteği. |
| Güvenlik | OWASP Top 10 kontrolleri; production'da `DEBUG=False`; HTTPS zorunlu; güvenlik başlıkları + CSP. |
| Gizlilik | Veri minimizasyonu; misafir verilerinin süreli silinmesi; AI'a kişisel veri gönderilmemesi. |
| Ölçeklenebilirlik | Durumsuz (stateless) uygulama; bağlantı havuzu; önbellek; ağır iş yok. |
| Sürdürülebilirlik | Testler (birim + entegrasyon); dokümante kararlar; sabitlenmiş bağımlılıklar. |
| Uluslararasılaştırma | Arayüz metinleri gettext ile; içerik modelleri sonradan çevrilebilir yapıda. |
| Maliyet | Gelir olmadığı için sabit maliyet minimum: Vercel Hobby, Supabase staging Free; AI için günlük/aylık bütçe tavanı ve hedef "AI sonucu başına ≤ 0,001 USD" `[VARSAYIM]` (Faz 5'te ölçülür). |

## 8. Teknoloji seçimleri ve gerekçeleri

Ayrıntılı uyumluluk notları `docs/DEPLOYMENT.md` içindedir. Sürümler Faz 1'de PyPI/npm'den kontrol edilip sabitlenir `[DOĞRULA]`.

| Katman | Seçim | Gerekçe |
|---|---|---|
| Dil | Python 3.14 (karar 2026-12-04) | Django 6.1 Python 3.12–3.14'ü destekliyor; Vercel 3.12–3.14'ü destekliyor (Faz 1'de teyit edildi). Lokal ortam zaten 3.14. |
| Framework | Django 6.1.x | Ağustos 2026'da yayımlandı, en güncel kararlı seri. Yerleşik CSP desteği (6.0+) ve modern e-posta API'si var. 5.2 LTS'e kıyasla daha uzun yeni özellik ömrü; 6.2 (Nisan 2027, LTS) çıkınca yükseltme planlanır. |
| Şablon | Django Templates + `{% include %}`/`{% block %}` bileşenleri | Ayrı frontend framework yok; SEO için sunucu tarafı render. |
| CSS | Tailwind CSS v4 (`@tailwindcss/cli`, npm ile sabit sürüm) | v4 CSS-first yapılandırma (`@theme`), otomatik içerik taraması; tek komutla minify'lı çıktı. Node yalnızca geliştirme/derleme aracı; çalışma zamanında yok. |
| JS | Vanilla JS (ES modülleri, bundler yok) | Test çözme ekranı ve paylaşım kartı için yeterli; sıfır bağımlılık. |
| Veritabanı | Supabase PostgreSQL, Django ORM | Yönetilen Postgres; Supavisor bağlantı havuzu serverless için uygun. |
| DB sürücüsü | psycopg 3 (binary) | Django'nun önerdiği güncel sürücü. |
| Dosya depolama | Supabase Storage, S3 uyumlu API üzerinden `django-storages[s3]` | Vercel dosya sistemi geçici; Supabase Storage S3 protokolünü destekliyor, böylece özel SDK gerekmez. |
| Statik dosyalar | Vercel CDN (Vercel `collectstatic`'i otomatik çalıştırıyor) + WhiteNoise (lokal/yedek) | Resmi Vercel Django dokümanı ile uyumlu. |
| Kimlik doğrulama | Django Auth (+ Faz 8'de `django-allauth` **değil**, yerleşik view'lar) `[VARSAYIM]` | Tek üyelik sistemi; Supabase Auth kullanılmaz. Sosyal giriş ihtiyacı doğarsa allauth değerlendirilir. |
| Brute force koruması | `django-axes` `[VARSAYIM]` | Veritabanı tabanlı, Redis gerektirmez. |
| AI | Resmi `openai` Python SDK, Responses API + Structured Outputs (Pydantic şema) | Şemaya uygun JSON garantisi; reddetme (refusal) durumları programatik olarak yakalanabiliyor. |
| Şema doğrulama | Pydantic (openai SDK'nın bağımlılığı) | Ek bağımlılık yok. |
| Görsel işleme | Pillow | ImageField için zaten gerekli; yüklemede boyutlandırma/WebP. |
| Env yönetimi | `django-environ` `[VARSAYIM]` | `DATABASE_URL` ayrıştırma + `.env` okuma tek pakette. |
| Önbellek | Django cache, `DatabaseCache` backend | Redis yok; serverless örnekler arasında paylaşılan tek önbellek. |
| Zamanlanmış temizlik | Vercel Cron Jobs → korumalı Django endpoint | Celery yok. Hobby planda cron sıklığı kısıtlı olabilir `[DOĞRULA]`. |
| E-posta (Faz 8) | SMTP ile transactional e-posta sağlayıcısı | Vercel e-posta göndermez; sağlayıcı seçimi açık karar (§12). |
| Hosting | Vercel (Python runtime, Fluid compute) | Vercel `manage.py`'yi algılayıp WSGI entrypoint'i buluyor; Django resmi olarak destekleniyor. |
| VCS | Git + GitHub; Vercel Git entegrasyonu | Her PR için preview, `main` → production. |
| Test | Django test runner (`manage.py test`) + `unittest.mock` | Ek test framework'ü gerekmez. `pytest` istenirse onayla eklenir. |
| Kod kalitesi | `ruff` (lint + format) `[VARSAYIM]` | Tek, hızlı araç. |

**Bilinçli olarak eklenmeyenler:** Redis, Celery, Docker, LangChain, HTMX/Alpine, Supabase Auth, Supabase JS client, ayrı frontend. Gerekçe: MVP'de gerçek bir ihtiyaç yok; her biri işletim maliyeti ekler.

## 9. Sistem mimarisi (özet)

```
Tarayıcı (Django Templates + Tailwind + Vanilla JS)
        │ HTTPS
        ▼
Vercel CDN ── /static/* (derlenmiş CSS/JS, collectstatic çıktısı)
        │
        ▼
Vercel Function (Django WSGI, Fluid compute, bölge: fra1 [VARSAYIM])
   ├── core / catalog / quizzes / ai / accounts / pages / seo app'leri
   ├── Django admin (/yonetim-<gizli-yol>/)
   ├── ORM ──► Supabase Postgres (Supavisor transaction pooler, SSL)
   ├── django-storages ──► Supabase Storage (S3 API, public bucket: görseller)
   └── openai SDK ──► OpenAI Responses API (yalnızca AI destekli testlerde, test başına 1 istek)
Vercel Cron ──► /internal/cron/cleanup/ (gizli token ile korunur)
```

Ayrıntı: `docs/ARCHITECTURE.md`.

## 10. Kullanıcı akışları

### 10.1 Sosyal medyadan gelen misafir (ana akış)
1. Arkadaşının paylaştığı link → `/test/<slug>/sonuc/<sonuc-tipi>/` (genel sonuç sayfası: "Arkadaşın X çıktı. Sen hangisisin?") veya doğrudan `/test/<slug>/`.
2. "Teste başla" → `/test/<slug>/coz/`. Sorular tek sayfada JS ile gezilir; cevaplar `localStorage`'da tutulur.
3. "Sonucu gör" → cevaplar POST edilir (CSRF korumalı). Backend doğrular, puanlar, `QuizAttempt` oluşturur, sonuç sayfasına yönlendirir: `/sonuc/<uuid>/` (noindex, yalnızca sahibi görür).
4. AI destekli testse: temel sonuç hemen görünür; altında "✨ Sana özel yorumu göster" butonu vardır. Kullanıcı tıklarsa JS `/api/sonuc/<uuid>/ai/` çağırır; AI yorumu iskelet yükleyiciden sonra yerine oturur. (Yalnızca isteyen kullanıcı için üretim → gereksiz API maliyeti yok.)
5. "Paylaş" → paylaşım linki (genel sonuç sayfası) + görsel kart. Kişisel AI yorumu ve cevaplar paylaşılmaz.
6. "Benzer testler" → yeni test → döngü.

### 10.2 Ana sayfadan keşif
Ana sayfa → kategori veya arama → test detay → çöz → sonuç → paylaş/benzer test.

### 10.3 Yönetici içerik akışı
Admin'e giriş → Test ekle (taslak) → soruları, seçenekleri, sonuç tiplerini ve ağırlıkları inline gir → "Doğrula" → "Ön izle" → "Yayınla" (öne çıkar isteğe bağlı) → sitemap otomatik güncellenir.

### 10.4 Üye akışı (Faz 8)
Sonuç sayfasında "Sonuçlarını kaydet" → kayıt → e-posta doğrulama → oturumdaki misafir sonuçları hesaba aktarılır → profil/geçmiş/favoriler.

## 11. Riskler ve çözüm önerileri

| # | Risk | Etki | Önlem |
|---|---|---|---|
| R1 | **Vercel Hobby planı yalnızca kişisel, ticari olmayan kullanıma izinli.** Platform ücretsiz ve reklamsız olduğu için Hobby ile başlanabilir; ancak trafik Hobby kullanım limitlerini aşarsa veya ileride herhangi bir gelir modeli eklenirse Pro gerekir. | Kesinti / hesap kısıtı | Hobby ile başla; Vercel kullanım panelini Faz 7 izleme planına ekle; gelir modeli kararı alınırsa önce plan değişikliği (K1). |
| R2 | Serverless + Postgres bağlantı tükenmesi | 500 hataları | Supavisor transaction mode (6543), `CONN_MAX_AGE=0`, `DISABLE_SERVER_SIDE_CURSORS=True`, prepared statement kapalı. Faz 1'de yük altında deneme. |
| R3 | Tailwind derlemesi ile Vercel'in otomatik `collectstatic` sırasının çakışması | CSS'siz canlı site | Faz 1 "deployment spike": derleme sırası doğrulanır. Yedek plan: CI'da derlenmiş, minify edilmiş CSS'in repoya alınması (onayla). |
| R4 | AI maliyetinin kontrolsüz artması (bot/viral trafik); gelir olmadığı için maliyet doğrudan proje sahibine yansır | Fatura | `AI_INTEGRATION.md` §6'daki maliyet optimizasyonu: isteğe bağlı (butonla) üretim, aynı cevap setine önbellek, küçük model, kısa prompt/çıktı, IP+oturum kotası, global günlük/aylık tavan, OpenAI panelinde proje bütçe limiti, acil kapatma anahtarı. |
| R5 | AI'ın zararlı, aşağılayıcı veya "teşhis" gibi içerik üretmesi | İtibar, hukuki | Sistem promptunda kesin kurallar, yapılandırılmış çıktı + uzunluk limitleri, refusal yakalama, isteğe bağlı moderasyon kontrolü, temel sonuca geri dönüş, admin'de örnek çıktı inceleme. |
| R6 | Supabase ücretsiz projelerin hareketsizlikte duraklatılması ve sınırlı yedekleme. **Kabul edilen risk:** K2 gereği production da Free planda. | Kesinti/veri kaybı | Duraklatma kuralı ve yedek kapsamı Faz 1'de resmi dokümandan doğrulanır `[DOĞRULA]`; riskli işlemlerden önce ve düzenli aralıklarla manuel `pg_dump`; trafik/ihtiyaç artarsa Pro yeniden değerlendirilir. |
| R7 | Vercel function istek gövdesi limiti (~4.5 MB) nedeniyle admin görsel yüklemelerinin başarısız olması | Admin hatası | Yüklemede boyut sınırı (ör. 4 MB) + kullanıcıya anlaşılır hata; görseller WebP'ye dönüştürülür `[DOĞRULA]`. |
| R8 | Film karakteri/marka görsellerinde telif ve marka hakkı | Hukuki | Telifli görsel ve logo kullanılmaz; karakter testlerinde özgün illüstrasyon veya yalnızca metin. `[HUKUK]` |
| R9 | Düşük kaliteli/benzer test sayfaları nedeniyle SEO kalitesi düşüşü | Trafik | Her test için özgün açıklama, yayın öncesi içerik kontrol listesi; sonuç tipi sayfaları başlangıçta noindex. |
| R10 | Reşit olmayan kullanıcıların verileri | Hukuki | Veri minimizasyonu, misafirlerde kişisel veri yok, üyelikte yaş politikası `[HUKUK]`. |
| R11 | Türkçe karakterlerin slug ve aramada bozulması (ı → kaybolma) | SEO, UX | Özel Türkçe slugify; aramada Türkçe büyük/küçük harf normalizasyonu. |
| R12 | Misafir oturumu/sonuç verilerinin birikmesi | DB büyümesi, KVKK | Süreli saklama + günlük temizlik cron'u. |
| R13 | Tek kişinin admin hesabının ele geçirilmesi | Tüm içerik | Güçlü parola, admin yolunu gizleme, `django-axes`, staff hesap sayısı minimum; 2FA ihtiyacı Faz 6'da değerlendirilir. |

## 12. Açık kararlar ve varsayımlar

### 12.1 Onayını bekleyen kararlar
| Kod | Konu | Karar (2026-12-04) |
|---|---|---|
| K1 | Vercel planı | **Karar:** Hobby (ücretsiz). Kullanım limitleri aşılırsa yeniden değerlendirilir. |
| K2 | Supabase planı | **Karar:** Staging ve production Free. Duraklatma/yedek riski kabul edildi (R6). |
| K3 | Bölge | Supabase: `eu-central-1` (Frankfurt); Vercel function bölgesi: `fra1`. Türkiye'ye yakın, aynı bölgede düşük gecikme. |
| K4 | Domain | **Karar (2026-12-06, güncellendi):** Domain satın alınmaz; yayın Vercel'in ücretsiz adresiyle: `https://benkimim-three.vercel.app` (`benkimim.vercel.app` başkasına ait). Sonradan domain alınırsa Vercel'e eklenir, bu adres yönlendirilir. |
| K5 | Marka adı | **Karar:** Her yerde **benkimim?** kullanılır ("Testora" kullanılmaz). |
| K6 | E-posta sağlayıcısı (Faz 8) | **Karar (2026-12-07, güncellendi): Gmail SMTP** — yalnızca gönderim için ayrılmış Gmail hesabı + uygulama şifresi (2 Adımlı Doğrulama açık), Django yerleşik SMTP backend'i; yeni paket yok, ücretsiz. Brevo denendi ama kendi alan adı olmadan gönderici doğrulanamıyor (Brevo adresi değiştiriyor, spam riski yüksek; K4 alan adı yok). Alan adı alınırsa Brevo'ya dönülebilir. Google ABD şirketi ve tüketici hesabında veri işleme sözleşmesi yok → hukukçu incelemesinde (K14) bakılmalı. |
| K7 | AI modeli | **Karar:** `OPENAI_MODEL` env değişkeni; en ucuz uygun model sınıfı ("nano" öncelikli). Faz 5'te çok sınırlı sayıda istekle kalite/maliyet denemesi. |
| K8 | AI bütçesi | **Karar:** Toplam OpenAI kredisi 4 USD → modeli minimumda kullan. Aylık tavan 1 USD, günlük 30 yeni AI üretimi, istemci (IP-hash) günde 2, oturum günde 2. Önbellekten gelen yorumlar limite sayılmaz. OpenAI panelinde proje bütçesine sert limit kullanıcı tarafından konur. Faz 5 ölçümlerine göre güncellenir. |
| K9 | Yerel geliştirme veritabanı | **Karar:** SQLite; Postgres'e özgü davranışlar Supabase staging üzerinde doğrulanır. |
| K10 | Admin URL'si | Tahmin edilmesi zor bir yol (ör. `/yonetim-xxxx/`), env'den okunur. |
| K11 | Analitik | MVP'de çerez kullanmayan, sunucu taraflı basit sayaçlar (çözülme sayısı vb.). 3. taraf analitik Faz 9'da, onay mekanizmasıyla. |
| K12 | Yaş politikası | `[HUKUK]` Misafir kullanımda yaş sorulmaz. **Geçici karar (2026-12-07):** üyelikte "13 yaşından büyüğüm" beyan kutusu, doğum tarihi istenmez; hukukçu görüşüyle güncellenir. |
| K13 | Admin 2FA (öneri, Faz 6) | `django-otp` + TOTP ile admin iki adımlı doğrulama; Faz 7'de gerçek içerik yayına girmeden önce, yeni paket onayıyla. Gerekçe ve seçenekler: `docs/SECURITY_PRIVACY.md` §11. **Karar (2026-12-06): kod eklendi (`django-otp`), ancak kullanıcı kararıyla şimdilik kapalı** (`ADMIN_OTP_REQUIRED=false`); yalnızca parola + `django-axes`. Gerektiğinde env ile açılır. |
| K14 | Hukukçu incelemesi (öneri, Faz 6) | Yasal taslaklar ve `docs/SECURITY_PRIVACY.md` §9.1'deki 9 soru Faz 7 yayınından önce bir hukukçuya sorulmalı. **Karar (2026-12-06): sorulur**; mümkün olmazsa risk kabulüyle taslaklarla yayın. **Güncelleme (2026-12-07):** ücretli hukukçu yok (kullanıcı öğrenci, proje ticari değil ve ücretsiz). Kalan risk (m.9 yurt dışı aktarım; sağlayıcılar Türk standart sözleşmesini imzalamıyor) bilinerek taslaklarla devam; ücretsiz yollar: üniversite hukuk kliniği, Kurum rehberleri, sağlayıcı DPA'larının kabulü. Ticari olmamak KVKK'dan muafiyet sağlamaz (m.28 yalnızca kişisel/aile içi faaliyetler); yalnızca riski ve VERBİS yükünü azaltır. **Güncelleme (2026-12-07, ikinci):** kalan KVKK işi site tamamlanana kadar ertelendi (henüz gerçek kullanıcı yok). |

### 12.2 Varsayımlar
- V1 Geliştirme makinesi Windows + PyCharm; Python ve Node.js LTS kurulabilir.
- V2 GitHub hesabı, Vercel hesabı, Supabase hesabı ve OpenAI API hesabı kullanıcı tarafından açılacak; anahtarlar kullanıcı tarafından env'e girilecek.
- V3 İçerik (soru/sonuç metinleri) Türkçe; ilk 5–10 test Faz 7'de Claude Code ile taslaklanıp kullanıcı tarafından onaylanacak.
- V4 MVP'de serbest metin cevaplı soru yok; tüm cevaplar seçenek ID'si.
- V5 Kişisel sonuç sayfaları paylaşılmaz; paylaşım "genel sonuç tipi" sayfası üzerinden yapılır.
- V6 Misafir test denemeleri 30 gün, AI yorumları denemeyle birlikte silinir `[VARSAYIM]`.
- V7 Yasal metinler taslak olarak hazırlanır; yayından önce hukukçu incelemesi önerilir. Bu plan, yasal uyumun sağlandığını garanti etmez.

## 13. Başlık dizini (istenen bölümlerin yeri)

| Başlık | Yer |
|---|---|
| Proje amacı, vizyon, hedef kitle, MVP, MVP dışı | Bu dosya §1–5 |
| Fonksiyonel / fonksiyonel olmayan gereksinimler | Bu dosya §6–7 |
| Teknoloji seçimleri ve gerekçeleri | Bu dosya §8 |
| Sistem mimarisi | Bu dosya §9, `docs/ARCHITECTURE.md` §1, §4 |
| Klasör/dosya yapısı, Django app yapısı | `docs/ARCHITECTURE.md` §2–3 |
| Veritabanı şeması ve ilişkileri | `docs/DATABASE.md` |
| Kullanıcı akışları | Bu dosya §10 |
| Test motoru mimarisi, puanlama sistemi | `docs/ARCHITECTURE.md` §5 |
| OpenAI entegrasyonu, prompt yönetimi, maliyet kontrolü | `docs/AI_INTEGRATION.md` |
| Arayüz ilkeleri, Tailwind yapılandırması | `docs/DESIGN_SYSTEM.md` |
| Yönetici paneli | Bu dosya §6.2, `docs/DEVELOPMENT_PHASES.md` Faz 2 |
| Güvenlik, veri gizliliği | `docs/SECURITY_PRIVACY.md` |
| SEO stratejisi | `docs/SEO.md` |
| Performans gereksinimleri | Bu dosya §7, `docs/ARCHITECTURE.md` §6, `docs/SEO.md` §8 |
| Test stratejisi | `docs/TESTING.md` |
| Deployment süreçleri | `docs/DEPLOYMENT.md` |
| Geliştirme fazları ve tamamlanma kriterleri | `docs/DEVELOPMENT_PHASES.md` |
| Riskler, açık kararlar, varsayımlar | Bu dosya §11–12 |
