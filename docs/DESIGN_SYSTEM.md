# DESIGN_SYSTEM.md — Arayüz ve tasarım sistemi

## 1. Marka ve yön: "cesur bloklar" (2026-12-08)
İlk tasarım (mor `#7C3AED`, lila→pembe gradyanlar, pastel haplar, Nunito, yumuşak renkli gölgeler, parıltı ikonları) kullanıcıya göre "yapay zeka havası" veriyordu. Kullanıcı 2026-12-08'de üç yön arasından **B · cesur bloklar**'ı seçti: kalın siyah kenarlıklar, sert (bulanıksız) gölgeler, düz canlı renk blokları, gradyan ve parıltı yok.

**Logo:** küçük harfli "benkimim" + sarı, siyah kenarlıklı, sert gölgeli kare içinde "?". `static/img/logo.svg` Bricolage Grotesque ExtraBold harf konturlarından üretildi (çalışma zamanında font gerekmez). `favicon.svg` / `favicon-32.png` / `apple-touch-icon.png` (180 px, tam kare): sarı kare + siyah "?". `og-default.png` (1200×630): sarı noktalı zemin, siyah kenarlıklı beyaz kart, logo, slogan. Üretim betikleri tek seferlikti (fontTools + Pillow); logo değişirse aynı yöntemle yeniden üretilir.

## 2. İlkeler
Mobil öncelikli · eğlenceli ve cesur ama düzenli · düz renk, gradyan yok · her kutu 2 px siyah kenarlık · gölgeler sert ve kayık (`4px 4px 0`) · büyük, sıkı satır aralıklı başlıklar · büyük dokunma alanları (≥ 44 px) · hover'da hafif kalkma, basınca gölgeye "basma" · animasyon ölçülü ve `prefers-reduced-motion`'a saygılı · her ekranda tek ana eylem · "AI" parıltı ikonları ve rozetleri kullanılmaz (AI yorumu sonuç sayfasında sade bir panel).

## 3. Renk token'ları
Şablonlar değişmesin diye token adları korundu; anlamları değişti: `brand-50` kâğıt zemin, `brand-100/200/500` sarılar, `brand-600/700/800` kobalt maviler.
| Token | Değer | Kullanım |
|---|---|---|
| `brand-50` | `#FFFBF0` | sayfa zemini (krem kâğıt) |
| `brand-100` | `#FFF0BF` | aktif menü, hover zemini |
| `brand-200` | `#FFE07A` | "Bu test hakkında" kutusu, iskelet yükleyici |
| `brand-500` | `#FFD23F` | ana buton, hero bandı, seçili seçenek, "brand" kategorisi |
| `brand-600` | `#2B54E8` | odak halkası, sonuç çubukları |
| `brand-700` | `#1D3FC4` | link metni |
| `brand-800` | `#142C8C` | durum mesajları |
| `pink-100/400/700` | `#FFD9DE` / `#FF6B81` / `#B01E3A` | kategori, "Yeni" rozeti, hata |
| `sky-100/300` | `#DCE6FF` / `#7EA2FF` | kategori |
| `mint-100/300` | `#C8F1E4` / `#3BCEAC` | kategori, başarı |
| `peach-100/300` | `#FFE0C2` / `#FF9F43` | kategori |
| `ink-900` | `#111111` | metin, tüm kenarlıklar ve gölgeler |
| `ink-600` | `#4A4A4A` | ikincil metin |
| `surface` | `#FFFFFF` | kart |
| `danger` | `#D92D20` | hatalı alan kenarlığı |

- Kategori kartlarında ve çiplerde ana ton (`--tone`, 300/400/500) düz zemin olur, metin her zaman `ink-900`.
- Koyu tema MVP dışı.

**Kontrast (WCAG 2.x, `apps/core/tests/test_design.py` her test çalıştırmasında doğrular):** `ink-900` sarı/pastel/ana tonlar üzerinde ≥ 6.9; `ink-600` kâğıt/beyaz/`brand-100`/`brand-200` üzerinde ≥ 6.8; `brand-700` beyaz/kâğıt/`brand-100` üzerinde ≥ 7.2; beyaz `brand-600` üzerinde 5.94; `pink-700` / `pink-100` 5.25. `pink-400` beyaz üzerinde 2.74 → **yalnızca zemin** (üstünde `ink-900` metin, 6.9).

## 4. Tipografi
- Font: **Bricolage Grotesque** (karar 2026-12-08; Nunito'nun yerine). Kaynak `google/fonts` → `ofl/bricolagegrotesque/BricolageGrotesque[opsz,wdth,wght].ttf`; lisans SIL OFL 1.1 (`static/fonts/OFL-BricolageGrotesque.txt`). fontTools 4.60.1 ile genişlik ekseni 100'e sabitlendi, ağırlık 400–800 ve optik boyut ekseni korundu (büyük başlıklar otomatik daha sıkı çizilir); Latin + Latin Extended alt kümesi (tüm Türkçe harfler, ₺, €), WOFF2, 72 KB → `static/fonts/bricolage-latin-tr.woff2`. `base.html`'de preload; `@font-face` `assets/css/input.css`'te; `font-display: swap`. Self-host; Google Fonts CDN kullanılmaz.
- Ölçek: ana sayfa başlığı `display` 40→72 px (satır yüksekliği ~1), `h1` 32→48, `h2` 22→28, `h3` 18→20, gövde 16. Başlıklar 800 ağırlık, `letter-spacing: -0.025em`.

## 5. Şekil, gölge, hareket
- Kenarlık: kart, buton, giriş alanı, çip, rozet, seçenek: `border-2 border-ink-900`.
- Radius: kart `rounded-card` (16 px), buton/çip/arama `rounded-full`, giriş alanı ve seçenek `rounded-xl`.
- Gölge: `shadow-soft` = `4px 4px 0 #111`, `shadow-lift` = `7px 7px 0`, `shadow-press` = `2px 2px 0`. Bulanık veya renkli gölge yok.
- Hareket: 150 ms ease-out; hover'da kart/buton sola-yukarı 2 px kalkar ve gölge büyür; basınca gölge küçülür. Seçili seçenek sarı zemin + gölge.
- Çizimler (`apps/quizzes/art/`): düz kategori renginde zemin + seyrek siyah nokta ızgarası; motifler "çıkartma" gibi: siyah dış çizgi + sert siyah gölge; kapakta ortada beyaz daire, çevresinde sonuç motifli daireler. Parıltı, konfeti, bulanık ışık yok.

## 6. Tailwind CSS v4 yapılandırması
- Paketler: `tailwindcss` + `@tailwindcss/cli` (npm, `package.json`'da sabit sürüm). v4'te `tailwind.config.js` yoktur; tema `assets/css/input.css` içinde `@theme` ile tanımlanır.
- `input.css` iskeleti:
  ```css
  @import "tailwindcss";
  @source "../../templates";
  @source "../../apps";          /* app içi şablonlar varsa */
  @source "../../static/js";
  @theme {
    --color-brand-100: #FFF0BF;
    --color-brand-600: #2B54E8;
    /* ... tüm token'lar ... */
    --font-sans: "Bricolage Grotesque", ui-sans-serif, system-ui, sans-serif;
    --radius-card: 1rem;
  }
  @layer components { /* .btn, .card gibi sınırlı sayıda ortak sınıf */ }
  ```
- Script'ler: `npm run dev:css` → `--watch`; `npm run build:css` → `--minify`, çıktı `static/css/app.css`.
- Dinamik oluşturulan sınıf adları (ör. `bg-{{ category.color }}-300`) taranamaz → kategori renkleri için sabit bir eşleme (`{% if %}`/sözlük) veya CSS değişkeni kullanılır.
- Production'da CDN yok; derlenmiş dosya Django `{% static %}` ile, hash'li ad (Manifest storage) ve uzun süreli önbellekle sunulur.
- Özel CSS gerekirse `input.css` içinde `@layer` altında; ayrı CSS dosyası çoğaltılmaz.

## 7. Bileşen kataloğu (`templates/components/`)
| Bileşen | Parametreler | Not |
|---|---|---|
| `navbar.html` | aktif menü | Logo, Kategoriler, Testler, arama ikonu; mobilde sade |
| `footer.html` | — | yasal linkler, "eğlence amaçlıdır" notu, sosyal |
| `quiz_card.html` | quiz, size (`sm`/`lg`) | kapak (lazy), kategori rozeti, başlık, süre, soru sayısı, çözülme sayısı (AI rozeti 2026-12-08'de kaldırıldı: artık her testte var) |
| `category_chip.html` | category | renkli hap buton |
| `button.html` | variant (`primary`/`secondary`/`ghost`), href/type, icon | |
| `badge.html` | text, tone | "Yeni", "Popüler" |
| `section_header.html` | title, link | "Popüler testler → Tümü" |
| `search_form.html` | size | hero ve /ara/ |
| `progress_bar.html` | — | JS ile güncellenir; ARIA |
| `answer_option.html` | option | büyük, seçilebilir kart; görselli varyant |
| `result_*` | outcome, attempt | `result_hero`, `result_traits`, `result_matches`, `result_list` (güçlü yönler vb.), `ai_panel` ("Sana özel yorumu göster" butonu → iskelet yükleyici → yorum), `share_panel`, `disclaimer` |
| `alert.html` / `toast` | level, text | Django messages ile |
| `pagination.html` | page_obj | |
| `empty_state.html` | text, cta | |
| `seo_meta.html` | meta nesnesi | title, description, canonical, OG, Twitter, robots |
| `icon.html` | name | SVG sprite (`static/img/icons.svg`); ikon kütüphanesi bağımlılığı yok, ihtiyaç kadar ikon (ör. Lucide'den ISC lisanslı SVG'ler kopyalanır, lisans notu eklenir) |

Faz 3'te eklenen yardımcı bileşenler: `quiz_cover.html` (srcset/lazy/LCP), `quiz_meta.html` (süre · soru · çözülme), `quiz_grid.html`, `category_chips.html`, `sort_tabs.html`. İkonlar Lucide'den (ISC lisansı, `static/img/LICENSE-lucide.txt`).

Kural: Bir HTML parçası ikinci kez yazılacaksa bileşene dönüştürülür.

## 8. Sayfa düzenleri
- **Ana sayfa:** Navbar → hero (logo/slogan, tek cümle açıklama, büyük arama, "Rastgele bir test çöz" butonu) → kategori çipleri (yatay kaydırma) → Öne çıkanlar (büyük kartlar) → Popüler → Yeni eklenenler → Footer. "Sana önerilenler" MVP'de: son çözülen testin kategorisinden, oturum bazlı `[VARSAYIM]`.
- **Test detay:** Kapak, başlık (H1), meta satırı, "Teste başla" (ekranın üst yarısında, mobilde yapışkan alt buton), açıklama, "Bu test hakkında" (eğlence notu, AI notu), benzer testler.
- **Test çözme:** Tam odak modu: üstte ilerleme çubuğu + "3 / 10" + çıkış; ortada soru; seçenekler büyük kartlar; altta Geri / İleri. Seçim yapılınca kısa gecikmeyle otomatik ileri `[VARSAYIM]` (geri dönülebilir). Son soruda "Sonucumu göster".
- **Sonuç:** Hero (sonuç görseli + başlık + kısa açıklama) → paylaş butonları (ekranın üstünde) → AI paneli/uzun açıklama → özellikler/eşleşmeler → güçlü/geliştirilebilir yönler → öneriler → uyarı notu → "Tekrar çöz" + benzer testler.

## 9. Paylaşım kartı tasarımı
1080×1350 (4:5), düz sarı zemin, siyah kenarlıklı ve sert gölgeli beyaz kart, üstte logo, ortada sonuç görseli (yuvarlatılmış kare, kenarlıklı), sonuç başlığı (büyük), kısa açıklama (en fazla 3 satır, taşarsa kesilir), test adı, altta site adresi. Kişisel AI metni veya cevaplar yoktur. Canvas'ta self-host font yüklendikten sonra (`document.fonts.ready`) çizilir.

## 10. Erişilebilirlik kontrol listesi
Semantik HTML (header/nav/main/footer), tek H1, görsellerde anlamlı `alt` (dekoratiflerde boş), klavyeyle tüm akış, görünür odak halkası (`focus-visible`), form etiketleri, renk dışında da durum gösterimi (seçili seçenekte ikon), `lang="tr"`, dinamik içerikte `aria-live="polite"` (AI paneli), azaltılmış hareket desteği.

## 11. Yönetim paneli (admin) görünümü (2026-12-08)
Kullanıcı admin'i "çok düz" buldu; üç yön önizlemesi arasından **A · cesur bloklar** seçildi (B sade panel, C koyu kenar çubuğu reddedildi). Yeni paket yok (jazzmin/unfold/grappelli kullanılmadı); Django'nun kendi admin'i stillendirildi.
- **CSS:** `static/css/admin.css`, düz CSS, elle yazılır, git'te tutulur (derleme adımı yok). Tailwind yerine düz CSS seçildi çünkü admin HTML'ini Django üretir; utility sınıfları o işaretlemeye konamaz. Dosya Django'nun CSS değişkenlerini (`--primary`, `--body-bg`, `--button-bg` …) site token'larına bağlar, seçicileri yeniden çizer ve sayfadaki **son** stil dosyası olarak yüklenir (`base_site.html` → `{% block responsive %}`), böylece `dashboard.css`/`forms.css`/`responsive.css`'i ezer. Django bazı bağlantılara ID'li seçiciyle alt çizgi verdiği için blok bağlantılarda `#content #content-main a.bk-…` kullanılır.
- **Tema:** yalnızca açık tema (`dark-mode-vars` bloğu boş, `admin/color_theme_toggle.html` boş). Font Bricolage Grotesque (sitenin dosyası), logo `img/logo.svg`, sarı üst bant, kartlar `2px` siyah kenarlık + `4px 4px 0` gölge, hap butonlar, başlık çubukları siyah.
- **Ana sayfa (`templates/admin/index.html`):** 4 renkli sayaç (yayındaki/taslak/arşiv test, bugünkü ve 7 günlük sonuç, bu ayki AI maliyeti, genel "uydu mu?" oranı), hızlı işler, son 8 sonuç, AI durumu (açık/kapalı, bu ayki yorum ve hata sayısı, anahtarın kalan günü, aylık bütçe çubuğu), en çok çözülen 6 test (uydu oranıyla), en az uyan 5 sonuç tipi (en az 3 cevap), taslaktaki testler (düzenle / ön izle bağlantısı) ve alttaki tüm bölümler. Veriler `apps/core/admin_dashboard.py`'de sabit sayıda toplu sorguyla hesaplanır (sayfa 11 sorgu); kişisel veri yok. Oranlar CSP'ye uygun olsun diye satır içi stil yerine `<meter>` ile çizilir.
- **Test düzenleme:** numaralı bölümler (1 Temel bilgiler · 2 Görseller · 3 Puanlama ve sonuç · 4 Yayın ve görünürlük · 5 Arama motorları), her bölümde kısa açıklama, alanlarda yardım metinleri (`QuizAdminForm.Meta.help_texts`, model değişmediği için migration yok), açıklayıcı inline başlıkları, alttaki "Kaydet" çubuğu masaüstünde yapışkan. Test listesinde renkli durum rozeti ve "Ön izle" bağlantısı. Bölüm sırası günlük kullanıma göre (`APP_ORDER`: katalog, test içerikleri, yapay zekâ, sayfalar, üyelik, yetkiler).
