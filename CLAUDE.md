# CLAUDE.md — benkimim? (Claude Code kalıcı kuralları)

> "Kendini keşfetmenin en eğlenceli yolu."
> Django + Django Templates + Tailwind CSS + Vanilla JS + Supabase PostgreSQL/Storage + OpenAI API, Vercel'de yayında.

## Her oturumun başında
1. `docs/PROJECT_STATUS.md` dosyasını oku: aktif faz, açık görevler, alınan kararlar.
2. Aktif fazın görevlerini `docs/DEVELOPMENT_PHASES.md` içinden oku.
3. Değişiklik yapmadan önce ilgili kodu ve dokümanı incele. Mevcut yapıyı anlamadan dosya oluşturma.

## Doküman haritası (ayrıntı burada değil, orada)
| Konu | Dosya |
|---|---|
| Ürün, kapsam, gereksinimler, riskler, açık kararlar | `PROJECT_PLAN.md` |
| Mimari, klasör yapısı, Django app'leri, test motoru | `docs/ARCHITECTURE.md` |
| Veritabanı şeması, ilişkiler, indeksler, veri saklama | `docs/DATABASE.md` |
| OpenAI entegrasyonu, promptlar, maliyet kontrolü | `docs/AI_INTEGRATION.md` |
| Tasarım sistemi, Tailwind, bileşenler | `docs/DESIGN_SYSTEM.md` |
| Güvenlik, KVKK/GDPR, yasal metinler | `docs/SECURITY_PRIVACY.md` |
| SEO ve paylaşılabilirlik | `docs/SEO.md` |
| Ortamlar, Vercel, Supabase, migration, yedekleme | `docs/DEPLOYMENT.md` |
| Test stratejisi | `docs/TESTING.md` |
| Fazlar, görevler, tamamlanma kriterleri | `docs/DEVELOPMENT_PHASES.md` |
| Durum takibi ve karar kaydı | `docs/PROJECT_STATUS.md` |

## Onay gerektiren işlemler (açık onay olmadan YAPMA)
- `git commit`, `git push`, branch silme, geçmişi yeniden yazma
- Vercel'e deployment (preview dahil), Vercel/Supabase ayarlarını değiştirme
- Canlı (production) veya staging veritabanında migration, veri değiştirme ya da silme
- Herhangi bir veri silme işlemi (lokal dosyalar dahil, toplu silme)
- Ücretli servis/plan etkinleştirme, API anahtarı oluşturma/değiştirme
- Teknoloji yığınına yeni bir servis/framework ekleme veya mevcut seçimi değiştirme
- Bir fazı bitirip sonraki faza geçme

## Teknoloji sınırları
- Kullan: Python, Django, Django Templates, Tailwind CSS (derlenmiş), Vanilla JS, Django ORM, Django Auth, Supabase PostgreSQL + Storage (S3 uyumlu API), resmi OpenAI Python SDK, Git/GitHub, Vercel.
- Kullanma: React/Vue/Next/Angular, HTMX/Alpine (onaysız), Redis, Celery, Docker, Kubernetes, LangChain, Supabase Auth, Supabase JS client, mikroservis.
- Production'da Tailwind CDN kullanılmaz. CSS `@tailwindcss/cli` ile derlenir.
- Yeni bir Python/npm paketi eklemeden önce: neden gerekli, Django'nun yerleşik karşılığı var mı, bakım durumu ne — açıkla ve onay al. Sürümleri sabitle.

## Ürün ilkesi
- Platform tamamen ücretsiz. Ödeme, abonelik, premium, reklam veya sponsorluk için kod, model alanı, şablon bloğu ya da bayrak ekleme.
- OpenAI maliyetini en aza indir: AI yalnızca `ai_mode=enrich` testlerde ve kullanıcı istediğinde; önce önbellek; küçük model; kısa prompt ve çıktı (bkz. `docs/AI_INTEGRATION.md` §6).

## Kodlama kuralları
- Önce Django'nun yerleşik özellikleri (auth, admin, forms, messages, sitemaps, cache, i18n, CSRF, CSP).
- İş mantığı view'larda değil `services.py` / `engine/` modüllerinde. View'lar ince kalır.
- Puanlama ve sonuç hesaplama **yalnızca backend'de**. Frontend'e puan, ağırlık veya sonuç eşleme kuralı gönderilmez.
- Kullanıcıya görünen tüm arayüz metinleri `{% translate %}` / `gettext` ile yazılır (dil Türkçe, altyapı çok dilli).
- AI çıktısı ve kullanıcı içeriği şablonda otomatik escape ile gösterilir; `|safe` / `mark_safe` kullanılmaz.
- Sorgularda `select_related` / `prefetch_related`; listelerde sayfalama. N+1 sorgusu bırakma.
- Gizli bilgiler yalnızca environment variable'dan okunur. `.env` dosyaları asla commit edilmez. Loglara kişisel veri, token veya anahtar yazılmaz.
- Kullanılmayan kod, dosya, bağımlılık bırakma. Tekrar eden HTML'i `templates/components/` altına al.
- Türkçe slug için proje içindeki Türkçe slugify yardımcı fonksiyonunu kullan (ı/İ/ğ/ş/ç/ö/ü dönüşümü).

## Test ve raporlama
- Bir özellik testleri çalıştırılmadan "tamamlandı" sayılmaz. Çalıştırılmayan test çalıştırılmış gibi raporlanmaz.
- OpenAI çağrıları testlerde her zaman mock'lanır; testler gerçek API'ye istek atmaz.
- Her faz sonunda `docs/DEVELOPMENT_PHASES.md` içindeki rapor şablonunu doldur ve `docs/PROJECT_STATUS.md`'yi güncelle.
- Hata, uyarı ve eksikleri gizleme; açıkça yaz.

## Belirsizlik
- Resmi dokümantasyonu kontrol et; eski yöntem kullanma. Kontrol edemediğin bilgiyi "doğrulanmadı" diye işaretle.
- Vercel'de teknik bir engel çıkarsa sorunu ve seçenekleri açıkla; onay olmadan başka hosting'e geçme.
- Kapsamı onaysız genişletme. Yeni fikirleri `PROJECT_PLAN.md` → "Açık kararlar" bölümüne öneri olarak ekle.
