# SECURITY_PRIVACY.md — Güvenlik, veri gizliliği, yasal uyum

> Bu doküman teknik bir plandır, hukuki görüş değildir. `[HUKUK]` işaretli konular yayından önce bir KVKK/bilişim hukukçusuyla değerlendirilmelidir. Planın uygulanması yasal uyumu tek başına garanti etmez.

## 1. Django güvenlik ayarları (prod)
| Ayar | Değer |
|---|---|
| `DEBUG` | `False` (env; prod ayar dosyasında zorla) |
| `SECRET_KEY` | env; ≥ 50 karakter rastgele; ortam başına farklı |
| `ALLOWED_HOSTS` / `CSRF_TRUSTED_ORIGINS` | yalnızca gerçek domain(ler) + gerekli Vercel domain'i |
| `SECURE_PROXY_SSL_HEADER` | `("HTTP_X_FORWARDED_PROTO", "https")` `[DOĞRULA]` Vercel |
| `SECURE_SSL_REDIRECT` | `True` |
| `SECURE_HSTS_SECONDS` | Production'da 31536000 (2026-12-06; `.app` uzantısı zaten tarayıcıların preload listesinde). `*.vercel.app` üzerinde alt alanlar bizim değil → `INCLUDE_SUBDOMAINS`/`PRELOAD` kapalı; kapalı seçeneğin `security.W005/W021` uyarısı otomatik susturulur. Kendi domain alınırsa yeniden değerlendirilir. |
| `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` | `True` |
| `SESSION_COOKIE_HTTPONLY` | `True`; `SameSite=Lax` |
| `SECURE_CONTENT_TYPE_NOSNIFF` | `True` |
| `X_FRAME_OPTIONS` | `DENY` |
| `SECURE_REFERRER_POLICY` | `strict-origin-when-cross-origin` |
| `SECURE_CROSS_ORIGIN_OPENER_POLICY` | `same-origin` |
| CSP | Django 6.x yerleşik `SECURE_CSP`: `default-src 'self'`; `script-src 'self'` + nonce; `img-src 'self' <supabase-storage-host> data: blob:`; `style-src 'self'`; `connect-src 'self'`; `frame-ancestors 'none'`; `form-action 'self'`. Inline script yok (JSON verisi `json_script` ile). **Faz 6 (2026-12-06): tüm ortamlarda zorunlu** (`config/settings/base.py`, prod `img-src`'ye Storage host'unu ekler; `object-src 'none'` eklendi). Genel sayfalar, test çözme, sonuç, sonuç kartı ve tüm admin sayfaları ihlalsiz tarandı. |
| `Permissions-Policy` | `apps/core/middleware.py`: camera, microphone, geolocation, payment, usb, serial, bluetooth, browsing-topics kapalı; Web Share ve pano (sonuç sayfası kullanıyor) açık (Faz 6) |
| `manage.py check --deploy` | her deployment öncesi temiz geçmeli |

## 2. Uygulama güvenliği (OWASP odaklı)
| Tehdit | Önlem |
|---|---|
| XSS | Otomatik escape; `|safe`/`mark_safe` yasak (yasal sayfalar düz metin: `## ` başlık, `- ` madde; `apps/pages/legal.py` bloklara ayırır, şablon escape eder, e-posta/URL'ler `urlize` ile bağlanır — HTML hiç kabul edilmez); AI çıktısı düz metin; CSP. |
| CSRF | Django CSRF middleware; JS `fetch` çağrıları `X-CSRFToken` başlığıyla. |
| SQL injection | Yalnızca ORM; ham SQL yok (gerekirse parametreli). |
| IDOR | Kişisel sonuçlar oturum/kullanıcı sahipliği ile kontrol; UUID tek başına yetki değil; sahip değilse 404. Admin dışında ID tabanlı erişim yok. |
| Sonuç manipülasyonu | Puanlama sunucuda; istemciye ağırlık gönderilmez; gelen cevaplar soru/seçenek eşleşmesiyle doğrulanır; tek POST'ta tüm cevaplar. |
| Brute force | `django-axes` (admin ve Faz 8 login): 5 hatalı deneme → 30 dk kilit (IP+kullanıcı adı). |
| Rate limiting | Uygulama (Faz 4): `tamamla` için `apps/core/clients.py` → DatabaseCache'te sabit pencereli sayaç (istemci anahtarı başına dakikada `COMPLETE_RATE_LIMIT`=10, aşımda 429). Plan: DB tabanlı sayaçlarla: `tamamla` endpoint'i (istemci başına dakikada 10), AI endpoint'i (kota sistemi), arama (dakikada 30) `[VARSAYIM]`. Ek olarak Vercel Firewall kuralları değerlendirilir (plan kapsamı `[DOĞRULA]`). |
| Bot/spam | MVP'de form yok (iletişim sayfası e-posta adresi gösterir `[VARSAYIM]`). Faz 8 kayıt formunda honeypot alanı + rate limit; gerekirse CAPTCHA (onayla, gizlilik etkisiyle birlikte). |
| Dosya yükleme | Yalnızca staff (admin). Uzantı + içerik doğrulama (Pillow ile açılabilir mi), izinli türler JPEG/PNG/WebP (SVG yüklemesi yasak), ≤ 4 MB, yeniden kodlama (EXIF temizlenir), rastgele dosya adı. |
| Admin | Tahmin edilemez URL (env), güçlü parola, `django-axes`, minimum staff hesabı, `robots.txt`'de değil (gizli yol ifşa edilmez), 2FA: Faz 6 değerlendirmesi aşağıda (§11). |
| Gizli bilgiler | Yalnızca env; `.env*` `.gitignore`'da; `.env.example` sadece anahtar adları; GitHub secret scanning açık; anahtar sızarsa döndürme prosedürü (`DEPLOYMENT.md`). |
| Hata yönetimi | Prod'da stack trace gösterilmez; özel 500 sayfası; loglarda kişisel veri yok. |
| Bağımlılıklar | Sabit sürümler; `pip-audit` ve `npm audit` her fazda; GitHub Dependabot uyarıları açık. |
| Cron endpoint | Yalnızca `POST`/`GET` + `Authorization: Bearer <CRON_SECRET>` (Vercel Cron'un gönderdiği başlık `[DOĞRULA]`); aksi 404. |

## 3. Supabase'e özgü önlemler
- Uygulama yalnızca Postgres bağlantı dizesi (+ Storage S3 anahtarları) kullanır. `service_role` anahtarı ve Supabase JS client kullanılmaz.
- Supabase Data API (PostgREST) bu projede kullanılmaz: kapatılır veya `public` şemadaki tablolarda RLS etkinleştirilip anon/authenticated rollerine erişim verilmez — böylece Django tabloları `anon` anahtarıyla dışarıdan okunamaz `[DOĞRULA]` Faz 1. Supabase "Security Advisor" uyarıları her fazda kontrol edilir.
- Veritabanı parolası güçlü ve yalnızca Vercel env + lokal `.env`'de.
- Storage: `public-media` (kapak/sonuç görselleri, herkese açık okuma) ve ileride gerekirse `private` bucket. S3 erişim anahtarları tüm bucket'lara tam yetkili ve RLS'yi atlar → yalnızca sunucuda, yalnızca env'de.
- SSL zorunlu (`sslmode=require`).

## 4. Veri envanteri (MVP)
| Veri | Kimden | Amaç | Saklama | Kişisel veri mi? |
|---|---|---|---|---|
| Oturum çerezi (session ID) | Misafir | Test sonucunun sahibini tanımak, kota | 14 gün | Evet (çevrim içi tanımlayıcı) |
| CSRF çerezi | Herkes | Güvenlik | Oturum | Teknik |
| Üye işaret çerezi (`bk_member=1`) | Üye | Önbellekli sayfalarda navbar'da üye menüsünü göstermek; kimlik içermez, yetki vermez | Oturumla aynı (14 gün), çıkışta silinir | Hayır (yalnızca "1") |
| Test cevapları + sonuç | Misafir | Sonucu göstermek | 30 gün | Kişiyle ilişkilendirilebilir olduğu ölçüde evet |
| IP'nin HMAC özeti (günlük tuzlu) | Misafir | Kötüye kullanım/kota | 30 gün (attempt ile) | Takma adlı veri |
| Ham IP | — | Saklanmaz (Vercel/Supabase altyapı logları hariç) | — | — |
| AI'a giden cevap metinleri | Misafir (butona basınca) | Kişisel yorum | OpenAI'da `store=False`; OpenAI kötüye kullanım denetimi için sınırlı süre tutabilir | Kimlik yok; cevaplar kişiyle ilişkilendirilemez |
| AI yorumu (`AIResult`) | — | Sonuçta göstermek | Attempt ile (30 gün) | Attempt'e bağlı |
| AI ortak önbelleği (`AICacheEntry`) | — | Aynı cevaplara tekrar çağrı yapmamak | Son kullanımdan 90 gün | Hayır (kimlik yok) |
| AI kullanım kaydı | — | Maliyet istatistiği | 13 ay | Hayır (kişisel alan yok) |
| `localStorage` ilerleme | Misafir | Yarıda kalan testi sürdürmek | Cihazda; test bitince silinir | Sunucuya gitmez |
| Admin giriş denemeleri (`django-axes`) | Admin | Kaba kuvvet koruması | Kilit süresi (1 saat) dolduktan sonraki günlük cron'da silinir (en geç ~1 gün) | Evet (IP, kullanıcı adı, user agent, istenen yol; parola maskelenir) |

Veri envanteri Faz 6'da (2026-12-06) kodla karşılaştırılarak doğrulandı; yasal taslaklar bu tabloya göre yazıldı.
| Faz 8: kullanıcı adı, e-posta, parola hash'i, görünen ad (ops.), favoriler, sonuç geçmişi, yaş beyanı ve koşul kabul zamanı, e-posta doğrulama zamanı | Üye | Hesap hizmeti | Hesap silinene kadar (doğrulanmayan kayıt 7 gün) | Evet |
| Faz 8: e-posta adresi + e-posta içeriği (doğrulama, parola sıfırlama, e-posta değişikliği) | Üye | Hesap e-postaları | Google'da (Gmail gönderim hesabı, K6): gönderilen e-postalar hesabın "Gönderilmiş" klasöründe kalır; düzenli temizlik `[DOĞRULA]` | Evet |
| Faz 8: üye giriş denemeleri (`django-axes`) | Üye | Kaba kuvvet koruması | Kilit süresi (1 saat) dolduktan sonraki günlük cron (en geç ~1 gün) | Evet (IP, kullanıcı adı, user agent, istenen yol) |

İlkeler: veri minimizasyonu, amaçla sınırlılık, süreli saklama, varsayılan gizlilik (sonuçlar herkese açık değil), AI'a kişisel veri gönderilmemesi.

## 5. KVKK / GDPR değerlendirmesi `[HUKUK]`
- **Veri sorumlusu kimliği:** Platform sahibi (gerçek kişi veya şirket) aydınlatma metninde belirtilmeli. İşletme yapısı (şahıs/şirket) belirsiz → karar gerekli.
- **Aydınlatma yükümlülüğü (KVKK m.10):** Toplanan veriler, amaç, hukuki sebep, aktarılan taraflar, toplama yöntemi, ilgili kişi hakları. Taslak Faz 6'da platformun gerçek veri akışından üretilir (başka sitelerden kopyalanmaz).
- **Hukuki sebepler (öneri):** Hizmetin sunulması (sözleşmenin ifası / meşru menfaat), güvenlik ve kötüye kullanımı önleme (meşru menfaat). Zorunlu olmayan çerezler ve pazarlama iletileri için açık rıza.
- **Yurt dışı aktarım (KVKK m.9):** Vercel (ABD merkezli, function bölgesi AB), Supabase (AB bölgesi seçilecek, şirket ABD/Singapur kökenli), OpenAI (ABD) → kişisel veri aktarımı söz konusu olabilir. 2024 değişikliğiyle getirilen mekanizmalar (yeterlilik kararı, uygun güvenceler, standart sözleşmeler ve bunların Kurum'a bildirimi vb.) her sağlayıcı için hukukçuyla değerlendirilmeli. Sağlayıcıların DPA'ları (veri işleme sözleşmeleri) incelenmeli. AI'a kişisel veri gönderilmemesi bu riski azaltır ama oturum/IP gibi altyapı verileri yine de sağlayıcılardan geçer. Uygulamada (Faz 5) OpenAI'a yalnızca test başlığı, sonuç tipi ve kısa açıklaması, özellik puanları ve seçilen cevap metinleri gider; istek `store=False` ile yapılır, `user`/kimlik parametresi gönderilmez (otomatik testle doğrulanır).
- **VERBİS kaydı:** Muafiyet kriterleri işletme yapısına göre değerlendirilmeli.
- **İlgili kişi hakları (m.11) / GDPR hakları:** Başvuru kanalı (iletişim e-postası) yasal sayfalarda belirtilir; Faz 8'de self-servis hesap ve veri silme.
- **GDPR:** AB'den kullanıcı gelebileceği için gizlilik politikası GDPR'ı da kapsayacak şekilde yazılır; AB temsilcisi gerekliliği hukukçuyla değerlendirilir.

## 6. Reşit olmayan kullanıcılar `[HUKUK]`
- Misafir kullanımda doğum tarihi/yaş toplanmaz; kişisel veri minimum olduğundan risk düşüktür.
- Faz 8 üyeliği için yaş politikası (ör. belirli bir yaşın altı için veli onayı veya üyelik dışı kullanım) hukukçu görüşüyle belirlenir. Gerekçesiz yaş sınırı konmaz.
- İçerik tüm yaşlara uygun tutulur; aşk/ilişki testlerinde cinsel içerik yok; AI sistem promptu bunu zorunlu kılar.

## 7. Çerezler
- MVP'de yalnızca zorunlu çerezler: `sessionid`, `csrftoken`, `bk_member` (üye menüsü işareti, JS okur) (+ admin). Bunlar için çerez politikasında bilgilendirme yeterlidir; onay bannerı **zorunlu olmayan çerez eklenene kadar** gerekmeyebilir `[HUKUK]`.
- `localStorage` test ilerlemesi için kullanılır (sunucuya gitmez); çerez politikasında belirtilir.
- Faz 9'da analitik eklenirse (reklam kapsam dışı): kabul/ret eşit kolaylıkta, ön-işaretsiz kategori bazlı onay, onaydan önce script yüklenmez, tercihin değiştirilebilmesi.

## 8. İçerik ve iddia güvenliği
- Her sonuç sayfasında test türüne göre not: "Eğlence amaçlıdır" (astroloji, eğlence) / "Kendini tanıma amaçlıdır; bilimsel veya profesyonel bir değerlendirme değildir" (kişilik, kariyer).
- Pazarlama metinlerinde "bilimsel", "psikolog onaylı", "kesin" gibi ifadeler kullanılmaz.
- Psikolojik teşhis, sağlık tavsiyesi, kesin kariyer yönlendirmesi yapılmaz (AI kuralları + içerik kontrol listesi).
- Telifli görsel/karakter/logo kullanılmaz (bkz. PROJECT_PLAN R8).

## 9. Yasal sayfalar (Faz 6'da taslak)
Gizlilik Politikası, KVKK Aydınlatma Metni, Kullanım Koşulları (eğlence amaçlılık, sorumluluk sınırı, AI içeriği notu), Çerez Politikası, İletişim / başvuru yolu. Her birinde "son güncelleme" tarihi. Metinler admin'den düzenlenebilir.

**Uygulama (Faz 6):** `apps/pages` → `LegalPage` modeli (5 sabit sayfa; admin'den düzenleme, ekleme/silme yok). İlk metinler `apps/pages/legal_drafts/*.txt`'den `pages.0002` migration'ıyla yüklenir. Adresler: `/gizlilik-politikasi/`, `/kvkk-aydinlatma-metni/`, `/kullanim-kosullari/`, `/cerez-politikasi/`, `/iletisim/`; footer'da ve sitemap'te. Veri sorumlusu: Erkan Ayar (gerçek kişi); iletişim: support.erasoft@gmail.com (kullanıcı kararı 2026-12-06). **Metinler taslaktır; yayından (Faz 7) önce hukukçu incelemesi önerilir.**

### 9.1 Hukukçuya sorulacaklar
1. Misafir test cevapları + oturum çerezi + günlük HMAC'li IP kodu kişisel veri sayılır mı; seçilen hukuki sebepler (m.5/2-c ve m.5/2-f) yerinde mi?
2. Yurt dışı aktarım (m.9, 2024 değişikliği): Vercel (ABD şirketi, AB bölgesi), Supabase (AB bölgesi), OpenAI (ABD; kimliksiz cevap metinleri) için hangi mekanizma (standart sözleşme + Kurum'a bildirim, yeterlilik vb.) gerekiyor? Sağlayıcıların DPA'ları yeterli mi?
3. VERBİS kaydı: gerçek kişi veri sorumlusu, misafir kullanım ve bu veri hacmiyle muafiyet var mı?
4. Başvuru yolu: Tebliğ'e göre düz e-posta yeterli mi, KEP/posta adresi de yazılmalı mı? Gerçek kişi olarak açık adres paylaşma zorunluluğu var mı?
5. Yalnızca zorunlu çerezlerle çerez bannerı gerekmediği yorumu doğru mu (KVKK Çerez Rehberi)? Çerez Politikası ayrı sayfa olarak yeterli mi?
6. GDPR: AB'den kullanıcı için AB temsilcisi (m.27) gerekir mi?
7. 18 yaş altı kullanıcılar: misafir kullanımda ek önlem gerekiyor mu (Faz 8 üyelik için yaş politikası K12)?
8. Kullanım Koşulları'ndaki sorumluluk sınırlaması ve "uygulanacak hukuk" maddeleri tüketici mevzuatı (6502) karşısında geçerli mi?
9. AI ile üretilen yorumlar için ek bilgilendirme/etiket yükümlülüğü var mı?

### 9.2 Hukuki uyum durumu (2026-12-07, hukukçu görüşü değildir)
Kullanıcı hukuki takibi Claude'a bıraktı (2026-12-07). Aşağıdakiler resmi kaynak ve hukuk bürosu yayınlarına dayanan bir durum özetidir; kesin görüş için §9.1 soruları hukukçuya sorulmalıdır (K14).

| Konu | Durum | Not |
|---|---|---|
| Üyelik | **Açık, isteğe bağlı** (kullanıcı kararı 2026-12-07) | Testleri çözmek, sonucu görmek ve paylaşmak için üyelik/e-posta gerekmez; e-posta yalnızca üye olmayı seçenden alınır (veri minimizasyonu, KVKK m.4). Gizlilik, KVKK ve Kullanım Koşulları bunu açıkça söyler (`pages.0006`). Üyelik e-postaları Gmail (Google LLC, ABD) üzerinden gider → yurt dışı aktarım satırına bakın. Kapatmak gerekirse Vercel'de `ACCOUNTS_ENABLED=false`. |
| Aydınlatma (KVKK m.10) | Var | 5 yasal sayfa sitenin gerçek veri akışından yazıldı. |
| VERBİS (m.16) | Büyük olasılıkla **muaf** | 2018/87 sayılı Kurul kararı (2023/1154 ve 2025/1572 değişiklikleriyle): ana faaliyeti özel nitelikli veri işleme olmayan, yıllık çalışan sayısı 50'den ve mali bilançosu 100 milyon TL'den az gerçek/tüzel kişiler kayıttan muaf. Kişilik testleri özel nitelikli veri (sağlık, din, vb.) işlemez. Muafiyet aydınlatma, güvenlik ve hukuki sebep yükümlülüklerini kaldırmaz. Eşikler Kurul kararıyla değişebilir; yılda bir kontrol. |
| Çerezler | Yalnızca zorunlu çerezler | Onay bannerı gerekmiyor yorumu (KVKK Çerez Rehberi) hukukçuya teyit ettirilmeli (§9.1-5). |
| Yurt dışı aktarım (m.9, 2024) | **Açık risk** | Uygun güvence yollarından biri standart sözleşme: imzaların tamamlanmasından itibaren 5 iş günü içinde Kurum'a bildirilmeli (KVKK duyurusu). Vercel, Supabase ve OpenAI ile KVKK standart sözleşmesi imzalanmadı; bu sağlayıcıların Türk standart sözleşmesini imzalayıp imzalamadığı `[DOĞRULA]`. Riski azaltan önlemler: IP saklanmaz (günlük HMAC kodu), OpenAI'a kimlik/IP gitmez (`store=False`), Supabase ve Vercel fonksiyonu AB (Frankfurt) bölgesinde, üyelik isteğe bağlı (e-posta yalnızca üye olandan). Hangi yolun izleneceği hukukçu kararı. **2026-12-08:** kullanıcı hukukçu bütçesi olmadığını bildirdi; risk bilerek taşınıyor (WebGuard WG-LEG-001). |
| Sağlayıcı DPA'ları | **Otomatik geçerli** (2026-12-07 kontrol) | İmzalanacak ayrı belge yok; DPA'lar hesap açarken kabul edilen koşullara atıfla dahil. **Supabase:** org → Legal Documents sayfası "DPA, Terms of Service'e dahildir, tüm organizasyonlar korumalarını otomatik alır" diyor ([DPA](https://supabase.com/legal/customer-resources/data-processing-addendum)). **OpenAI:** Hizmetler Sözleşmesi m.5.3 "Kişisel veri işlenirse taraflar atıf yoluyla dahil edilen DPA'ya uyar" ([DPA](https://openai.com/policies/data-processing-addendum/)). **Vercel:** DPA Kullanım Koşullarına dahil; Hobby planına uygulanıp uygulanmadığı metinde net değil ([koşullar](https://vercel.com/terms)). **Gmail (kişisel hesap):** DPA sunulmuyor; gizlilik metninde açıklandı. DPA'lar KVKK standart sözleşmesinin yerini tutmaz → yurt dışı aktarım satırı. |
| 5651 (içerik sağlayıcı) | İletişim sayfası var | Tanıtıcı bilgiler (ad, e-posta) İletişim sayfasında. |
| Başvuru kanalı (m.13, Başvuru Tebliği m.5) | **Kısmen** — risk kabul edildi (2026-12-08) | Başvurular support.erasoft@gmail.com adresine e-postayla. Üyeler için Tebliğ'e uygun (kayıtlı e-posta); üye olmayanın düz e-postası Tebliğ'deki yollardan biri değil ve posta adresi/KEP yayımlanmıyor. Başvuru formu yazılıp kullanıcı kararıyla kaldırıldı ("e-postama yazsınlar"). Gelen e-posta başvuruları yine 30 gün içinde cevaplanır (WebGuard WG-LEG-002). |

Kaynaklar: [KVKK – Standart Sözleşmeler](https://kvkk.gov.tr/Icerik/7991/Standard-Contracts), [KVKK – Standart Sözleşme Bildirim Modülü duyurusu](https://www.kvkk.gov.tr/Icerik/8043/Standart-Sozlesme-Bildirim-Modulu-Hakkinda-Kamuoyu-Duyurusu), [KVKK – Yurt Dışına Aktarım](https://www.kvkk.gov.tr/Icerik/2053/Yurtdisina-Aktarim), [KVKK – VERBİS kamuoyu duyurusu](https://kvkk.gov.tr/Icerik/8388/KAMUOYU-DUYURUSU), [2025/1572 kararı özeti (hukukihaber.net)](https://www.hukukihaber.net/kisisel-verileri-koruma-kurulunun-04092025-tarihli-ve-20251572-sayili-karari-isiginda-verbis-kayit-yukumlulugunun-istisna-kapsaminda-degisimi).

## 10. Güvenlik kontrol listesi (her faz sonu)
Faz 6 (2026-12-06): `check --deploy` temiz (W005/W021 gerekçeli susturuldu); `npm audit` 0 bulgu; Python paketleri OSV veritabanına karşı tarandı (pip-audit'in kullandığı veri) → uygulama paketlerinde bulgu yok, yalnızca lokal `pip` aracı eski; yeni endpoint'ler (yasal sayfalar GET/HEAD) testli; `|safe` yok (tek `mark_safe` JSON-LD'nin escape edilmiş çıktısı); git geçmişinde sır deseni yok; httpx2/httpcore2/openai logları WARNING; Security Advisor temiz.
- [ ] `manage.py check --deploy` uyarısız (prod ayarlarıyla)
- [ ] `pip-audit`, `npm audit` kritik bulgu yok
- [ ] Yeni endpoint'lerde yetki/sahiplik testi var
- [ ] Yeni şablonlarda `|safe` yok
- [ ] Repoda sır yok (`git grep` ile anahtar deseni taraması)
- [ ] Loglarda kişisel veri yok
- [ ] Supabase Security Advisor temiz

## 11. Admin 2FA değerlendirmesi (Faz 6, 2026-12-06)
- **Mevcut önlemler:** tahmin edilemez admin yolu (env), `django-axes` (5 hata → kilit), güçlü parola, tek staff hesabı, HTTPS + HSTS, admin'de kişisel veri yok denecek kadar az (misafir sonuçları kimliksiz).
- **Risk:** Parola sızarsa saldırgan içerik/prompt şablonlarını değiştirebilir; AI anahtarı ve DB parolası admin'de değil (env), bu yüzden etki içerikle sınırlı.
- **Seçenek:** `django-otp` (+ TOTP; QR için `qrcode` paketi) — yeni paket, onay gerekir; Django yerleşik 2FA sunmaz.
- **Öneri:** Faz 6'da eklenmedi. Faz 7'de gerçek içerik yayına girmeden önce `django-otp` TOTP ile admin 2FA eklenmesi (paket onayı ile); o zamana kadar mevcut önlemler yeterli. Karar `PROJECT_PLAN.md` §12 Açık kararlar'da.
- **Uygulama (Faz 7, 2026-12-06, K13):** `django-otp==1.7.6` (TOTP + statik yedek kodlar), QR için `segno==1.6.6` (bağımlılıksız). `admin.site` = `apps.core.admin_site.BenkimimAdminSite` (`OTPAdminSite`): kullanıcı adı + parola + kod tek adımda; kod yalnız rakamsa doğrulama uygulaması (TOTP), değilse yedek kod cihazı denenir (yalnızca o cihaz; hata diğerini kısıtlamaz). Doğrulanmamış oturum (ör. yalnızca parola) admin'e giremez. Hatalı kodlarda django-otp'nin artan bekleme süresi (throttling) devrede; parola denemelerinde `django-axes` sürüyor. Hatalı koddan sonra parola sayfaya geri yazılmaz. Mesajlar Türkçe (`templates/admin/otp_login.html`, satır içi kod yok → CSP uyumlu). **Durum (kullanıcı kararı, 2026-12-06): kapalı** — admin şimdilik yalnızca parola + `django-axes` ile korunuyor. Açmak için Vercel'de `ADMIN_OTP_REQUIRED=true` + redeploy, ardından aşağıdaki kurulum (kurulumdan önce açılırsa cihazı olmayan kimse giremez).
- **İlk kurulum ve kurtarma:** cihazı olmayan kullanıcı giremez. İlk giriş için tek kullanımlık yedek kod: `manage.py addstatictoken <kullanıcı>` (production DB'ye karşı, kullanıcının kendi terminalinde; kod sohbete yazılmaz) → bu kodla giriş → Admin → OTP_TOTP → TOTP devices → Ekle (kullanıcı, ad, "confirmed") → listedeki "qrcode" bağlantısı → doğrulama uygulamasıyla tara → çıkış yapıp TOTP koduyla tekrar giriş. Telefon kaybında aynı komutla yeni yedek kod üretilir; birkaç yedek kodu çevrimdışı saklamak önerilir.
