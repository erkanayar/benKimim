# TESTING.md — Test stratejisi

## 1. Araçlar
- Django test runner (`python manage.py test`), `django.test.TestCase`, `Client`, `override_settings`.
- `unittest.mock` — OpenAI ve S3 her zaman mock.
- `ruff` (lint/format), `manage.py check --deploy`, `makemigrations --check`, `pip-audit`, `npm audit`.
- Kapsam ölçümü: `coverage` (onayla eklenir) — hedef: `quizzes/engine` ve `ai/service` ≥ %90, genel ≥ %75 `[VARSAYIM]`.
- Manuel: gerçek cihazda mobil test (iOS Safari, Android Chrome), Lighthouse (mobil), klavye ile gezinme.

## 2. Test türleri ve kapsam
| Tür | Kapsam | Örnekler |
|---|---|---|
| Birim — motor | 3 strateji, saf fonksiyon | aralık sınırları (min/max dahil), eşitlik bozma deterministik, ağırlık toplamı, trait normalizasyonu, boş/eksik cevap hatası |
| Birim — yardımcılar | `tr_slugify`, `search_text` normalizasyonu, client_key HMAC | "Işık Ölçüsü" → `isik-olcusu`, "İSTANBUL" → `istanbul` |
| Model | Kısıtlar, `clean()` | OptionWeight outcome XOR trait; farklı teste ait outcome reddi; unique order |
| Yayın doğrulama | Admin yayın kontrolleri | aralık boşluğu/çakışması, ulaşılamayan outcome, seçeneksiz soru |
| View | Durum kodları, şablonlar, sorgu sayısı | `assertNumQueries` ile liste/detay/çözme sayfaları; taslak test 404 (staff hariç) |
| Entegrasyon | Uçtan uca çözme akışı | çöz → tamamla → sonuç sayfası; sürüm uyuşmazlığı → 400; geçersiz seçenek → 400; tekrar gönderim |
| Yetkilendirme/IDOR | Sahiplik | başka oturumun sonuç UUID'si → 404; AI endpoint'i yabancı oturum → 404 |
| Güvenlik | CSRF, başlıklar, kaçış | CSRF'siz POST → 403; AI içeriğinde `<script>` → escape'li; CSP başlığı mevcut |
| AI | `AI_INTEGRATION.md` §8 | başarı, şema hatası, refusal, timeout, 429, kota katmanları, idempotentlik, önbellek, kişisel veri sızmama |
| Rate limit | Sayaçlar | limit aşımı → 429, ertesi gün sıfırlanma |
| Cron | Temizlik | süresi dolan attempt'ler silinir, üyeninkiler kalır; yanlış token → 404 |
| SEO | Meta ve sitemap | canonical, noindex sayfaları, sitemap'te taslak yok |
| Faz 8 auth | Kayıt/giriş/doğrulama/sıfırlama/silme | e-posta doğrulanmadan kısıtlar; silme sonrası veri yok; axes kilidi |
| Smoke (deploy sonrası) | `DEPLOYMENT.md` §7 | manuel liste |

## 3. Kurallar
- Gerçek dış servis çağrısı yapan test yok. `config/settings/test.py` OpenAI anahtarını boşaltır ve storage'ı in-memory yapar.
- Her hata düzeltmesine onu yakalayan bir regresyon testi eklenir.
- Test verisi factory fonksiyonlarıyla (`tests/factories.py`, ek paket yok) üretilir.
- Faz raporunda: çalıştırılan komut, geçen/kalan test sayısı, atlanan testler ve nedenleri, manuel kontrol edilenler ve **edilmeyenler** açıkça yazılır.
