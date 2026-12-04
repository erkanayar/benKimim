# DESIGN_SYSTEM.md — Arayüz ve tasarım sistemi

## 1. Marka referansı
Kullanıcının paylaştığı başlangıç görseli: küçük harfli **"benkimim?"** kelime logosu, canlı mor (yaklaşık `#7C3AED`), çok açık lila zemin (yaklaşık `#F5E8FF`), altında koyu mor slogan "Kendini keşfetmenin en eğlenceli yolu." Yumuşak köşeli (büyük radius) kart. Bu, tasarım sisteminin çıkış noktasıdır; kesin değerler Faz 3'te ekran üzerinde kontrast testiyle sabitlenir `[VARSAYIM]`.

**Logo kuralları:** Her zaman küçük harf ve soru işaretiyle "benkimim?". Soru işareti ileride vurgulu renkle (pembe) ayrılabilir. Logo SVG olarak üretilir (fonttan bağımsız).

**Uygulama (Faz 3):** `static/img/logo.svg` — yuvarlak uçlu tek kalınlıkta çizgilerden (stroke 9) çizilmiş özgün yazı logosu, harfler `brand-600`, "?" `pink-400`; font gerekmez. `favicon.svg` (+ `favicon-32.png`, `apple-touch-icon.png` 180 px): `brand-600` yuvarlatılmış kare üzerinde beyaz "?". `og-default.png` (1200×630, ~65 KB): lila→pembe→gök gradyan, logo, slogan. Hepsi aynı geometriden tek seferlik bir betikle üretildi; logo sonradan değiştirilebilir.

## 2. İlkeler
Mobil öncelikli · eğlenceli ama düzenli · pastel ve canlı, göz yormayan · bol boşluk · büyük dokunma alanları (≥ 44 px) · tutarlı bileşenler · animasyon ölçülü ve `prefers-reduced-motion`'a saygılı · kurumsal dashboard görünümünden uzak · her ekranda tek ana eylem.

## 3. Renk token'ları (başlangıç önerisi)
| Token | Değer | Kullanım |
|---|---|---|
| `brand-50` | `#FAF5FF` | sayfa zemini alternatifi |
| `brand-100` | `#F5E8FF` | hero/kart zemini (görseldeki lila) |
| `brand-200` | `#E9D5FF` | seçili seçenek zemini |
| `brand-500` | `#A855F7` | ikincil vurgular |
| `brand-600` | `#7C3AED` | logo, ana buton, ilerleme çubuğu |
| `brand-800` | `#5B21B6` | metin üstünde mor (slogan), hover |
| `pink-400` | `#F472B6` | vurgu, rozet, "?" |
| `sky-300` | `#7DD3FC` | kategori rengi |
| `mint-300` | `#6EE7B7` | kategori rengi, başarı |
| `peach-300` | `#FDBA74` | kategori rengi |
| `ink-900` | `#1E1B2E` | ana metin |
| `ink-600` | `#57536B` | ikincil metin |
| `surface` | `#FFFFFF` | kart |
| `danger` | `#E11D48` | hata |

- Her kategori bir pastel renk alır (kart üst şeridi, ikon zemini); renkler metin taşımaz, metin her zaman `ink-900` veya beyaz-üstünde-`brand-600`.
- Kontrast: gövde metni ≥ 4.5:1, büyük başlık ≥ 3:1. `brand-600` beyaz üzerinde ve beyaz `brand-600` üzerinde AA geçmeli `[DOĞRULA]`.
- Gradyanlar yalnızca hero ve sonuç kartında: `brand-100 → pink-100 → sky-100`.
- Koyu tema MVP dışı.

**Kontrast ölçümü (Faz 3, WCAG 2.x, `apps/core/tests/test_design.py` her test çalıştırmasında doğrular):**
| Metin / zemin | Oran | Sonuç |
|---|---|---|
| `brand-600` / beyaz | 5.70 | AA ✔ (beyaz / `brand-600` de aynı) |
| `brand-600` / `brand-100` | 4.85 | AA ✔ |
| `brand-700` (`#6D28D9`) / beyaz, `brand-50`, `brand-100` | ≥ 6 | AA ✔ — link ve ikincil buton metni |
| `brand-800` / `brand-100` | 7.64 | AA ✔ |
| `ink-600` / `brand-50` · beyaz · `brand-100` | 6.85 · 7.36 · 6.26 | AA ✔ |
| `pink-700` (`#BE185D`) / `pink-100` | ≥ 4.5 | AA ✔ — "Yeni" rozeti |
| `ink-900` / tüm pastel (100 ve 300 tonları) | ≥ 9.9 | AA ✔ |
| `pink-400` / beyaz | 2.65 | ✘ → **yalnızca dekoratif** (logodaki "?", kategori şeridi); metinde kullanılmaz |
| `brand-500` / beyaz | 3.96 | ✘ normal metin → yalnızca dekoratif |

Faz 3'te eklenen token'lar: `brand-700`, `pink-100`, `pink-700`, `sky-100`, `mint-100`, `peach-100` (gradyan ve kategori yumuşak zeminleri), `shadow-lift`. Pasif buton: `brand-200` zemin + `brand-800` metin (6.60), opaklık kullanılmaz.

## 4. Tipografi
- Font: **Nunito** (karar 2026-12-04). Kaynak `google/fonts` → `ofl/nunito/Nunito[wght].ttf`; lisans SIL OFL 1.1 (`static/fonts/OFL-Nunito.txt`). Değişken ağırlık 200–1000, `fontTools.subset` 4.60.1 ile Latin + Latin Extended alt kümesi (tüm Türkçe harfler ve ₺), WOFF2, 54 KB → `static/fonts/nunito-latin-tr.woff2`. `base.html`'de preload edilir; `@font-face` `assets/css/input.css` içinde. **Self-host** (`static/fonts/`, WOFF2, `font-display: swap`, yalnızca latin + latin-ext alt kümesi). Google Fonts CDN kullanılmaz (performans + 3. tarafa IP aktarımı).
- Ölçek (mobil → masaüstü): `display` 36→56, `h1` 28→40, `h2` 22→28, `h3` 18→20, `body` 16, `small` 14. Satır yüksekliği gövdede 1.6.
- Başlıklar 700–800 ağırlık, gövde 400–500.

## 5. Şekil, gölge, hareket
- Radius: kart `rounded-3xl` (24 px), buton `rounded-full`, input `rounded-2xl`.
- Gölge: yumuşak, renkli gölge (`0 8px 24px rgb(124 58 237 / 0.12)`); düz siyah gölge yok.
- Hareket: 150–250 ms ease-out; kart hover'da hafif yükselme; soru geçişinde kayma + solma; sonuç açılışında tek seferlik konfeti/parıltı (azaltılmış harekette kapalı).

## 6. Tailwind CSS v4 yapılandırması
- Paketler: `tailwindcss` + `@tailwindcss/cli` (npm, `package.json`'da sabit sürüm). v4'te `tailwind.config.js` yoktur; tema `assets/css/input.css` içinde `@theme` ile tanımlanır.
- `input.css` iskeleti:
  ```css
  @import "tailwindcss";
  @source "../../templates";
  @source "../../apps";          /* app içi şablonlar varsa */
  @source "../../static/js";
  @theme {
    --color-brand-100: #F5E8FF;
    --color-brand-600: #7C3AED;
    /* ... tüm token'lar ... */
    --font-sans: "Nunito", ui-sans-serif, system-ui, sans-serif;
    --radius-card: 1.5rem;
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
| `quiz_card.html` | quiz, size (`sm`/`lg`) | kapak (lazy), kategori rozeti, başlık, süre, soru sayısı, çözülme sayısı, AI rozeti |
| `category_chip.html` | category | renkli hap buton |
| `button.html` | variant (`primary`/`secondary`/`ghost`), href/type, icon | |
| `badge.html` | text, tone | "AI destekli", "Yeni", "Popüler" |
| `section_header.html` | title, link | "Popüler testler → Tümü" |
| `search_form.html` | size | hero ve /ara/ |
| `progress_bar.html` | — | JS ile güncellenir; ARIA |
| `answer_option.html` | option | büyük, seçilebilir kart; görselli varyant |
| `result_*` | outcome, attempt | `result_hero`, `result_traits`, `result_matches`, `result_list` (güçlü yönler vb.), `ai_panel` ("✨ Sana özel yorumu göster" butonu → iskelet yükleyici → yorum), `share_panel`, `disclaimer` |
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
1080×1350 (4:5), lila→pembe gradyan zemin, üstte logo, ortada sonuç görseli (yuvarlatılmış), sonuç başlığı (büyük), kısa açıklama (en fazla 3 satır, taşarsa kesilir), test adı, altta site adresi. Kişisel AI metni veya cevaplar yoktur. Canvas'ta self-host font yüklendikten sonra (`document.fonts.ready`) çizilir.

## 10. Erişilebilirlik kontrol listesi
Semantik HTML (header/nav/main/footer), tek H1, görsellerde anlamlı `alt` (dekoratiflerde boş), klavyeyle tüm akış, görünür odak halkası (`focus-visible`), form etiketleri, renk dışında da durum gösterimi (seçili seçenekte ikon), `lang="tr"`, dinamik içerikte `aria-live="polite"` (AI paneli), azaltılmış hareket desteği.
