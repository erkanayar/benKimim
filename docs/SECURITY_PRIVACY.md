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
| `SECURE_HSTS_SECONDS` | önce 3600, domain kesinleşince 31536000 (+ `INCLUDE_SUBDOMAINS`; preload ayrıca karar) |
| `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` | `True` |
| `SESSION_COOKIE_HTTPONLY` | `True`; `SameSite=Lax` |
| `SECURE_CONTENT_TYPE_NOSNIFF` | `True` |
| `X_FRAME_OPTIONS` | `DENY` |
| `SECURE_REFERRER_POLICY` | `strict-origin-when-cross-origin` |
| `SECURE_CROSS_ORIGIN_OPENER_POLICY` | `same-origin` |
| CSP | Django 6.x yerleşik `SECURE_CSP`: `default-src 'self'`; `script-src 'self'` + nonce; `img-src 'self' <supabase-storage-host> data: blob:`; `style-src 'self'`; `connect-src 'self'`; `frame-ancestors 'none'`; `form-action 'self'`. Inline script yok (JSON verisi `json_script` ile). Önce `SECURE_CSP_REPORT_ONLY` ile denenir. |
| `Permissions-Policy` | kamera/mikrofon/konum kapalı (middleware veya `vercel.json` başlığı) |
| `manage.py check --deploy` | her deployment öncesi temiz geçmeli |

## 2. Uygulama güvenliği (OWASP odaklı)
| Tehdit | Önlem |
|---|---|
| XSS | Otomatik escape; `|safe`/`mark_safe` yasak (yasal sayfa Markdown'ı sabit bir izinli-etiket temizleyicisinden geçer `[VARSAYIM]`); AI çıktısı düz metin; CSP. |
| CSRF | Django CSRF middleware; JS `fetch` çağrıları `X-CSRFToken` başlığıyla. |
| SQL injection | Yalnızca ORM; ham SQL yok (gerekirse parametreli). |
| IDOR | Kişisel sonuçlar oturum/kullanıcı sahipliği ile kontrol; UUID tek başına yetki değil; sahip değilse 404. Admin dışında ID tabanlı erişim yok. |
| Sonuç manipülasyonu | Puanlama sunucuda; istemciye ağırlık gönderilmez; gelen cevaplar soru/seçenek eşleşmesiyle doğrulanır; tek POST'ta tüm cevaplar. |
| Brute force | `django-axes` (admin ve Faz 8 login): 5 hatalı deneme → 30 dk kilit (IP+kullanıcı adı). |
| Rate limiting | Uygulama (Faz 4): `tamamla` için `apps/core/clients.py` → DatabaseCache'te sabit pencereli sayaç (istemci anahtarı başına dakikada `COMPLETE_RATE_LIMIT`=10, aşımda 429). Plan: DB tabanlı sayaçlarla: `tamamla` endpoint'i (istemci başına dakikada 10), AI endpoint'i (kota sistemi), arama (dakikada 30) `[VARSAYIM]`. Ek olarak Vercel Firewall kuralları değerlendirilir (plan kapsamı `[DOĞRULA]`). |
| Bot/spam | MVP'de form yok (iletişim sayfası e-posta adresi gösterir `[VARSAYIM]`). Faz 8 kayıt formunda honeypot alanı + rate limit; gerekirse CAPTCHA (onayla, gizlilik etkisiyle birlikte). |
| Dosya yükleme | Yalnızca staff (admin). Uzantı + içerik doğrulama (Pillow ile açılabilir mi), izinli türler JPEG/PNG/WebP (SVG yüklemesi yasak), ≤ 4 MB, yeniden kodlama (EXIF temizlenir), rastgele dosya adı. |
| Admin | Tahmin edilemez URL (env), güçlü parola, `django-axes`, minimum staff hesabı, `robots.txt`'de değil (gizli yol ifşa edilmez), 2FA Faz 6'da değerlendirilir. |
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
| Test cevapları + sonuç | Misafir | Sonucu göstermek | 30 gün | Kişiyle ilişkilendirilebilir olduğu ölçüde evet |
| IP'nin HMAC özeti (günlük tuzlu) | Misafir | Kötüye kullanım/kota | 30 gün (attempt ile) | Takma adlı veri |
| Ham IP | — | Saklanmaz (Vercel/Supabase altyapı logları hariç) | — | — |
| AI kullanım kaydı | — | Maliyet istatistiği | 13 ay | Hayır (kişisel alan yok) |
| Faz 8: kullanıcı adı, e-posta, parola hash'i, favoriler, geçmiş | Üye | Hesap hizmeti | Hesap silinene kadar | Evet |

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
- MVP'de yalnızca zorunlu çerezler: `sessionid`, `csrftoken` (+ admin). Bunlar için çerez politikasında bilgilendirme yeterlidir; onay bannerı **zorunlu olmayan çerez eklenene kadar** gerekmeyebilir `[HUKUK]`.
- `localStorage` test ilerlemesi için kullanılır (sunucuya gitmez); çerez politikasında belirtilir.
- Faz 9'da analitik eklenirse (reklam kapsam dışı): kabul/ret eşit kolaylıkta, ön-işaretsiz kategori bazlı onay, onaydan önce script yüklenmez, tercihin değiştirilebilmesi.

## 8. İçerik ve iddia güvenliği
- Her sonuç sayfasında test türüne göre not: "Eğlence amaçlıdır" (astroloji, eğlence) / "Kendini tanıma amaçlıdır; bilimsel veya profesyonel bir değerlendirme değildir" (kişilik, kariyer).
- Pazarlama metinlerinde "bilimsel", "psikolog onaylı", "kesin" gibi ifadeler kullanılmaz.
- Psikolojik teşhis, sağlık tavsiyesi, kesin kariyer yönlendirmesi yapılmaz (AI kuralları + içerik kontrol listesi).
- Telifli görsel/karakter/logo kullanılmaz (bkz. PROJECT_PLAN R8).

## 9. Yasal sayfalar (Faz 6'da taslak)
Gizlilik Politikası, KVKK Aydınlatma Metni, Kullanım Koşulları (eğlence amaçlılık, sorumluluk sınırı, AI içeriği notu), Çerez Politikası, İletişim / başvuru yolu. Her birinde "son güncelleme" tarihi. Metinler admin'den düzenlenebilir.

## 10. Güvenlik kontrol listesi (her faz sonu)
- [ ] `manage.py check --deploy` uyarısız (prod ayarlarıyla)
- [ ] `pip-audit`, `npm audit` kritik bulgu yok
- [ ] Yeni endpoint'lerde yetki/sahiplik testi var
- [ ] Yeni şablonlarda `|safe` yok
- [ ] Repoda sır yok (`git grep` ile anahtar deseni taraması)
- [ ] Loglarda kişisel veri yok
- [ ] Supabase Security Advisor temiz
