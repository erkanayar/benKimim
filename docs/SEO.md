# SEO.md — SEO ve organik büyüme

## 1. Strateji özeti
1. **Arama:** Test detay sayfaları ("hangi meslek sana uygun testi" gibi aramalar) ve kategori sayfaları indekslenir. Her sayfa özgün, faydalı içerik taşır.
2. **Paylaşım döngüsü:** Sonuç paylaşımı → genel sonuç tipi sayfası → "Sen de çöz" → yeni çözüm. OG görselleri ve metinleri bu döngünün motorudur.
3. **Dahili bağlantılar:** Benzer testler, kategori sayfaları, popüler testler; her test en az 3 başka teste bağlanır.

## 2. URL kuralları
- Küçük harf, Türkçe karakterler ASCII'ye çevrilmiş (`ı→i, ğ→g, ş→s, ç→c, ö→o, ü→u, İ→i`), tirelerle: `/test/hangi-meslek-sana-uygun/`.
- Sondaki `/` her zaman var (`APPEND_SLASH`).
- Slug değişirse eski slug'dan 301 yönlendirme. **Uygulama (Faz 6):** `catalog.QuizSlugHistory` (Quiz kaydedilirken slug değiştiyse eski slug yazılır; yeni slug geçmişten silinir) + `apps/catalog/middleware.py` yalnızca 404 yanıtlarında `/test/<eski>/...` → `/test/<yeni>/...` 301 (alt yol ve sorgu korunur, yalnızca yayındaki testler; canlı sayfalara ek sorgu yok). Kategori slug yönlendirmesi yok (gerekirse Faz 9).
- Parametreli sıralama/filtre sayfaları (`?siralama=`) canonical'ı parametresiz sayfaya verir.

## 3. Sayfa bazında meta
| Sayfa | Title şablonu | Robots |
|---|---|---|
| Ana sayfa | `benkimim? – Kendini keşfetmenin en eğlenceli yolu` | index |
| Kategori | `{Kategori} Testleri – benkimim?` | index |
| Test detay | `{seo_title or title} – benkimim?` (≤ 60 karakter hedef) | index |
| Tüm testler | `Tüm Testler – benkimim?` (sayfa 2+: "– Sayfa N") | index |
| Çözme ekranı | — | noindex, canonical → detay |
| Genel sonuç tipi | `{Sonuç} – {Test} sonucu` | noindex `[VARSAYIM]`, canonical → test detay |
| Kişisel sonuç | — | noindex + erişim kontrolü + `X-Robots-Tag` |
| Arama | — | noindex |
| Yasal sayfalar | ad | index |

- Description: `seo_description` boşsa `short_description`'dan üretilir (≤ 155 karakter).
- Hepsi tek `components/seo_meta.html` bileşeninden; view'lar bir `meta` nesnesi döndürür.

## 4. Open Graph / X kartları
`og:title`, `og:description`, `og:image` (1200×630, mutlak URL), `og:image:alt`, `og:url`, `og:type` (`website`), `og:site_name`, `og:locale=tr_TR`, `twitter:card=summary_large_image`. Genel sonuç sayfasında `og:title` = "{Sonuç başlığı} çıktım! Sen hangisisin?" `[VARSAYIM]`. WhatsApp önizlemesi için görsel boyutu ≤ ~300 KB hedeflenir `[DOĞRULA]`.

## 5. Structured data (JSON-LD)
- Tüm sayfalarda: `WebSite` (+ `SearchAction` ile site içi arama) ve `Organization` (logo).
- Test detayda: `BreadcrumbList` (Ana sayfa › Kategori › Test). Test içeriği için ek şema (ör. `Quiz`/`CreativeWork`) yalnızca Google'ın desteklediği ve içeriğe uyan türlerse eklenir `[DOĞRULA]`; yanıltıcı şema (sahte puan/yorum) kullanılmaz.
- JSON-LD `json_script` benzeri güvenli serileştirme ile basılır (CSP nonce).

## 6. Sitemap ve robots
- `django.contrib.sitemaps`: `StaticSitemap` (ana sayfa, testler, yasal), `CategorySitemap`, `QuizSitemap` (yalnızca `published`, `lastmod=updated_at`). Sonuç sayfaları sitemap'e girmez.
- `robots.txt` (view): `Disallow: /ara/`, `/sonuc/`, `/api/`, `/internal/`; `Sitemap:` satırı. Admin yolu **yazılmaz** (gizli kalır; zaten noindex + login).
- Uygulama (Faz 3): `SEO_NOINDEX=true` env değişkeni tüm sayfalara `noindex` ve robots.txt'ye `Disallow: /` verir. Sitemap ve canonical adresler `SITE_URL`'den üretilir (istek başlığından değil). JSON-LD `apps/seo/templatetags/seo_tags.py` → `jsonld` filtresiyle, Django `json_script` kaçışıyla basılır (data bloğu, CSP nonce gerekmez).
- Staging ortamı: tüm sayfalarda `noindex` + `robots.txt` `Disallow: /` + (mümkünse) Vercel deployment protection.
- **Karar (2026-12-06, kullanıcı):** Production `benkimim-three.vercel.app` Faz 7'ye (kendi domain + gerçek içerik) kadar `SEO_NOINDEX=true`. Lighthouse SEO puanı bu yüzden düşük çıkar (bilinçli sapma). Faz 7'de kaldırılır.
- Yasal sayfalar `StaticSitemap`'te (Faz 6).
- Search Console (Faz 7): domain olmadığı için (DNS yok) URL-prefix mülkü + "HTML etiketi" doğrulaması. `GOOGLE_SITE_VERIFICATION` env değişkenine yalnızca etiketin `content` değeri girilir; doluysa yalnızca ana sayfada `<meta name="google-site-verification">` basılır (otomatik escape). Doğrulama sonrası etiket kaldırılmamalı (Google periyodik kontrol eder).

## 7. İçerik kalitesi kuralları (her yeni test için)
- Detay açıklaması ≥ 120 kelime, testin neyi ölçtüğü/ölçmediği, kaç soru, nasıl yorumlanmalı.
- Başlık ve açıklama diğer testlerle büyük ölçüde aynı olamaz; aynı konunun varyasyonları tek testte birleştirilir.
- Kapak görselinde `alt` zorunlu; özgün veya lisanslı görsel.
- "Sırf SEO için" ince sayfa üretilmez; sonuç tipi sayfaları içerik zenginleşince indekse açılması ayrıca değerlendirilir.

## 8. Teknik SEO ve performans
Semantik HTML, tek H1, mantıklı heading hiyerarşisi, lazy-loading (ilk ekrandaki LCP görseli hariç, ona `fetchpriority="high"`), `width/height` ile CLS önleme, WebP görseller, self-host font + preload, derlenmiş/minify CSS, defer'lı küçük JS, `hreflang` Faz 9'da, Google Search Console doğrulaması (DNS TXT veya meta tag; kullanıcı yapar) ve sitemap gönderimi Faz 7'de.

## 9. Ölçüm (çerezsiz)
MVP: Search Console (arama), sunucu tarafı sayaçlar (çözülme, paylaşım butonu tıklama sayısı — anonim sayaç `[VARSAYIM]`). Vercel Web Analytics/Speed Insights çerezsiz çalıştığı belirtiliyor; kullanımı ve KVKK etkisi Faz 7'de değerlendirilir `[DOĞRULA]`.
