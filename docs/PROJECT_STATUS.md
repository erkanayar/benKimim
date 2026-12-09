# PROJECT_STATUS.md — Durum takibi

> Yeni bir Claude Code oturumu önce bu dosyayı okur. Her faz sonunda ve önemli bir karar alındığında güncellenir.

## Şu an
- **Aktif faz:** Faz 9 — Büyüme (başladı 2026-12-07; öneri havuzu, her iş ayrı onay)
- **Durum:** Faz 8 görevleri A–F tamamlandı, üyelik canlıda açık (Gmail SMTP); Faz 8 kullanıcı tarafından onaylandı (2026-12-07). Faz 7 görevleri A–H tamamlandı; site `https://benkimim-three.vercel.app` adresinde yayında (`benkimim-prod`, HSTS 1 yıl, noindex kapalı, Search Console doğrulandı). Faz 7 kullanıcı tarafından onaylandı (2026-12-07; ilk hafta bekleme yapılmadı, trafik düşük). Admin 2FA kodu var ama kullanıcı kararıyla kapalı (yalnızca parola).
- **Son güncelleme:** 2026-12-09
- **Üyelik:** açık ve isteğe bağlı (Gmail SMTP); hukuki durum `docs/SECURITY_PRIVACY.md` §9.2 (açık risk: yurt dışı aktarım, K14).
- **Sıradaki adım:** Canlıda 25 test (soruların çoğu 5 şıklı, hepsinde isteğe bağlı AI yorumu; şehir, ruh hayvanı, renk ve iş alanı testleri 8–12 sonuçlu), arkadaşla karşılaştırma ve “Bu sonuç sana uydu mu?” geri bildirimi var. Faz 9 havuzunda sıradaki adaylar: site içi arama (Postgres full-text), yeni testler. AI yorumlarını önceden üretme ertelendi (aşağıdaki karar kaydı). Sağlayıcı DPA'ları koşullara dahil ve otomatik geçerli; imzalanacak bir şey yok (`docs/SECURITY_PRIVACY.md` §9.2). KVKK'da kalan iş (standart sözleşme, K14) site tamamlanana kadar ertelendi (kullanıcı kararı 2026-12-07); yasal sayfalar yayında kalır. İzleme planı (`docs/DEPLOYMENT.md` §10) arka planda sürer.

## Faz durumu
| Faz | Durum | Başlangıç | Bitiş | Rapor |
|---|---|---|---|---|
| 0 Planlama | ✅ Tamamlandı | 2026-12-04 | 2026-12-04 | Bu dosya |
| 1 Kurulum + spike | ✅ Tamamlandı (onay 2026-12-04) | 2026-12-04 | 2026-12-04 | Aşağıda "Faz 1 raporu" |
| 2 Veri modeli + motor + admin | ✅ Tamamlandı (onay 2026-12-04) | 2026-12-04 | 2026-12-04 | Aşağıda "Faz 2 raporu" |
| 3 Tasarım + genel sayfalar | ✅ Tamamlandı (onay 2026-12-04) | 2026-12-04 | 2026-12-04 | Aşağıda "Faz 3 raporu" |
| 4 Çözme + sonuç + paylaşım | ✅ Tamamlandı (onay 2026-12-05) | 2026-12-04 | 2026-12-05 | Aşağıda "Faz 4 raporu" |
| 5 OpenAI | ✅ Tamamlandı (onay 2026-12-06) | 2026-12-05 | 2026-12-06 | Aşağıda "Faz 5 raporu" |
| 6 Sağlamlaştırma | ✅ Tamamlandı (onay 2026-12-06) | 2026-12-06 | 2026-12-06 | Aşağıda "Faz 6 raporu" |
| 7 İçerik + yayın | ✅ Tamamlandı (onay 2026-12-07) | 2026-12-06 | 2026-12-06 | Aşağıda "Faz 7 raporu" |
| 8 Üyelik | ✅ Tamamlandı (onay 2026-12-07) | 2026-12-07 | 2026-12-07 | Aşağıda "Faz 8 raporu" |
| 9 Büyüme | 🟡 Başladı (öneri havuzu) | 2026-12-07 | | |

## Faz 9 görevleri
Öneri havuzu (`docs/DEVELOPMENT_PHASES.md` Faz 9); kullanıcının kalıcı onayıyla (2026-12-07) ilerleniyor, her iş sonrası rapor.
- [x] Faz 7–8 artıkları (2026-12-07): `.env.prod`'dan `DJANGO_SUPERUSER_PASSWORD` satırı kaldırıldı; sitemap Search Console'a gönderildi (Başarılı, 22 adres).
- [x] Yeni içerik turu: 6 test (2026-12-07, commit `f6e153a`). Stres anında nasıl birisin? (Kişilik, kategori eşleştirme, AI enrich), Arkadaş grubunda hangi rolsün? (İlişkiler, eşleştirme), Sabah insanı mısın, gece kuşu mu? (Yaşam Tarzı, klasik puanlama), Karar verirken nasıl düşünürsün? (Zihin, özellik profili, AI enrich), Hangi mevsimsin? (Eğlence, eşleştirme), Nasıl öğreniyorsun? (Kariyer, eşleştirme). Taslaklar `docs/content/ICERIK_TASLAKLARI.md` (Test 9–14).
  - 6 kapak + 23 sonuç görseli (yeni motifler `apps/quizzes/art/motifs.py`; hilal çizimi kesişim noktalarından hesaplanacak şekilde düzeltildi), alt metinler çizimlerle tek tek karşılaştırıldı.
  - Rastgele 3000 cevapla her testte tüm sonuçlara ulaşılabildiği doğrulandı (geçici test, commit edilmedi). Klasik puanlamalı "Sabah" testinde rastgele cevaplarda orta sonuç (%71) baskın; gerçek kullanıcılarda dağılım izlenecek. "Pratik karar verici" sonucu rastgele cevaplarda %9.
  - Testler **358 geçti / 0 başarısız**; içerik testleri 14 test / 67 görsel sayıyor. `ruff` temiz.
  - Prod: yedek `prod-2026-12-07-before-faz9-quizzes.json` (584 nesne) → `load_content` (6 test oluşturuldu, 29 görsel yüklendi). Canlıda 6 testin hepsi baştan sona çözüldü (Sakin kaptan, Neşe kaynağı, Gece kuşu, Titiz analist, Kış, İzleyerek öğrenen), görseller yükleniyor, sitemap 14 test adresi içeriyor; "Karar verirken" sonucunda AI yorumu canlıda üretildi.
  - Kullanıcı içerik incelemesi yapmadı (kalıcı onayla yayınlandı); düzeltme istenirse admin'den ya da JSON + yeniden yükleme ile yapılır.
- [x] Burç testleri (2026-12-07, kullanıcı isteği, commit `cdce558`): "Karakterine göre hangi elementsin?" (4 sonuç, 8 soru) ve "Karakterine göre hangi burçsun?" (12 burç, 10 soru; element × tutum eksenleri, her birleşim tek burç). İkisi de Eğlence, AI kapalı, doğum tarihi sorulmaz. Beraberlikler sonuç sırasına gitmesin diye dönüşümlü +1 ağırlık: rastgele cevaplarda burçlar %6–11, elementler %22–29. 12 sonuçlu kapak için halka düzeni (`ORB_LAYOUTS[12]`, küçük simgeler). Testler 358 geçti (16 test / 85 görsel sayılıyor). Prod yedeği `prod-2026-12-07-before-zodiac-quizzes.json` (1040 nesne) → yükleme (18 görsel). Canlıda çözüldü: İkizler, Su.
- [x] Yeni içerik turu: 9 test (2026-12-09, kullanıcı: "insanların en çok kendisini merak ettiği konularda 9 test", commit `b5e9f50`). İnsanlar seni ilk bakışta nasıl görüyor? (Kişilik), Zihinsel yaşın kaç? (Eğlence, klasik puan), Sevgini nasıl gösteriyorsun? (İlişkiler, 5 sonuç), Duyguları ne kadar iyi okuyorsun? (Zihin, özellik profili), Hangi iş alanı sana daha çok uyar? (Kariyer), Parayla aran nasıl? (Yaşam Tarzı), Hangi şehir sana göre? (Yaşam Tarzı), Ruh hayvanın hangisi? (Eğlence), Hangi renk seni anlatıyor? (Eğlence, 5 sonuç). Hepsi 8 soru, 5 şık, AI `enrich`. Özet ve denge notları `docs/content/ICERIK_TASLAKLARI.md` (Test 17–25).
  - 9 kapak + 37 sonuç görseli (yeni motifler, `ORB_LAYOUTS[5]`, çizim renkleri `red`/`violet`/`violet2`); alt metinler çizimlerle karşılaştırıldı.
  - Rastgele 20.000 cevapla her sonuç %18–31 (zihinsel yaş %30/%46/%24).
  - Testler: tam paket 456 testte tek hata (yasaklı kelime "garanti") → düzeltildi, `apps.quizzes` yeniden 197 geçti / 0 başarısız. Tam paket düzeltmeden sonra yeniden çalıştırılmadı (değişiklik yalnızca bir JSON metniydi). `ruff` temiz.
  - Prod: yedek `prod-2026-12-09-before-nine-quizzes.json` (1774 nesne) → `load_content --dry-run` → gerçek (9 test, 46 görsel) → push. Canlıda 9 sayfa 200, sitemap 25 test; "Zihinsel yaşın kaç?" canlıda çözüldü (Tam kıvamında). 1 misafir sonucu kaldı (30 günde silinir). Kullanıcı içerik incelemesi yapmadı.
- [x] Dört testin sonuç yelpazesi genişletildi (2026-12-09, kullanıcı: "çıkabilecek sonuç dar olmasın, gerekirse soru sayısını artıralım"; commit `fd90c7c`, `a58d8ce`). Hangi şehir sana göre? 4 → 12 şehir, 8 → 12 soru; Ruh hayvanın hangisi? 4 → 10 hayvan, 8 → 10 soru; Hangi renk seni anlatıyor? 5 → 8 renk, 8 → 10 soru; Hangi iş alanı sana daha çok uyar? 4 → 8 alan, 8 → 10 soru. Sonuç yine backend'de kurallı (AI sonucu belirlemez). Ayrıntı `docs/content/ICERIK_TASLAKLARI.md` → "Sonuç yelpazesi genişletildi".
  - Burç testindeki gibi iki eksenli tasarım (ör. şehir: ortam × tempo), dönüşümlü +3 ile beraberlik sonuç sırasına gitmiyor. Rastgele 20.000 cevapta her sonuç: şehir %6,6–10,0 (eşit %8,3), hayvan %7,9–11,3 (%10), renk %11,4–13,4 (%12,5), iş alanı %10,8–13,5 (%12,5).
  - 21 yeni sonuç görseli + 4 yeni kapak; 8 ve 10 sonuçlu halka düzeni (`ORB_LAYOUTS`); alt metinler çizimlerle karşılaştırıldı. Kullanılmayan `life_buoy` ve beş renkli palet kaldırıldı.
  - `load_content --rebuild <slug>` (yeni): yayındaki testin alanlarını, sonuçlarını (anahtarla eşlenir; JSON'da olmayan silinir, geçmiş sonucun bağlantısı boşalır ama anlık görüntüsü kalır), sorularını ve görsellerini JSON'a göre yeniden kurar, sürümü artırır. 6 yeni test.
  - Testler: tam paket **462 geçti / 0 başarısız** (`--settings=config.settings.test`); `ruff check`, `ruff format --check` temiz. Yerel (dev SQLite, 8010): dördü baştan sona çözüldü (Mardin, Kaplumbağa, Siyah, Doğa ve el işi), konsol hatası yok.
  - Prod: canlıda bu dört testin gerçek ziyaretçi sonucu yoktu (0 çözüm, tüm "uydu mu?" sayaçları 0). Şehir: yedek `prod-2026-12-09-before-city-rebuild.json` (2623 nesne) → `--rebuild --dry-run` → gerçek (13 görsel) → push `fd90c7c`. Diğer üçü: yedek `prod-2026-12-09-before-three-quiz-rebuild.json` (2830 nesne) → dry-run → gerçek (29 görsel) → push `a58d8ce` (Vercel deploy başarılı). İş alanı testinin 4 eski sonuç tipi silindi (boştu). Canlıda dördü çözüldü: Bozcaada, Köpek, Sarı, Hukuk ve iletişim. Canlı denemelerden 4 misafir sonucu kaldı (30 günde silinir). Kullanıcı yeni metinleri incelemedi (kalıcı onayla yayınlandı).
- [x] Sonuç yelpazesi genişletme 2. tur: 13 test (2026-12-09, kullanıcı: "bütün testler için bu şekilde çoğalt, tüm mümkünler için olabilecek sonuç sayısını artır"; commit `aba5d80`, `fe584ac`). Gruplar halinde canlıya alındı; her grup öncesi prod yedeği.
  - A: Zihinsel yaşın kaç? 3 → 6 sonuç (10'lar … 60+), 8 → 12 soru. Eski 3 sonuç tipi (genc-ruh, tam-kivaminda, bilge-ruh) silindi (kullanıcı onayı: "eski verileri silebilirsin"); 1 misafir sonucunun bağlantısı boşaldı, anlık görüntüsü duruyor. Eski sonuç adresleri 404.
  - B (9 test, 4 → 8 sonuç, 8 → 10 soru; tüm eski sonuç anahtarları korundu, gerçek veri silinmedi): kahve, hafta sonu, para, arkadaş grubu, ekip rolü, iletişim, ilk izlenim, öğrenme, stres. Tasarım: 4 grup × 2 eş; 6 grup sorusu + 4 eksen sorusu. Tam (DP) dağılım: her sonuç %10,8–14,2 (eşit %12,5); zihinsel yaş %15,7–17,3 (eşit %16,7).
  - C: Ne kadar meraklısın?, Ne kadar nostaljiksin?, Sabah insanı mısın? 3 → 5 seviye (bantlar 0–6 / 7 / 8 / 9 / 10–16; sorular aynı). Uç ve orta anahtarlar korundu. Tam dağılım: merak 24,1/16,7/18,5/16,7/24,1; nostalji 21,9/15,6/17,9/16,9/27,8; sabah 23,6/16,9/18,8/16,9/23,6.
  - Genişletilmedi: hangi-mevsimsin, element, burç, sevgi dili (kullanıcı istemedi); 4 özellik profili testi (çalışma, duygu, enerji, karar): iki eksenli profilde cevaplar merkezde toplandığı için eklenecek "dengeli" bir tip simülasyonda sonuçların %50–65'ini alıyor, kenar tipleri de köşe tiplere fazla benziyor.
  - Bilinen: "Karar verirken nasıl düşünürsün?"te Pratik karar verici yalnızca %8,2 çıkıyor (bu turda değiştirilmedi).
  - 48 yeni sonuç görseli (toplam 197), 6 sonuçlu kapak düzeni; testler: quizzes 203 + diğer uygulamalar 259 geçti (tam paket seri, `--settings=config.settings.test`); `ruff` temiz. Prod yedekleri: `prod-2026-12-09-before-mental-age-rebuild.json`, `-before-b1-rebuild.json` (3294), `-before-b2-rebuild.json` (3594), `-before-b3-rebuild.json` (3930), `-before-c-rebuild.json` (4228). Canlıda çözüldü: Ruhun 10'larda, Frappe, Dinleyerek öğrenen, Akşama yakın; yeni sonuç sayfaları 200. Kullanıcı yeni metinleri incelemedi.
- [x] Arkadaşla sonuç karşılaştırma (2026-12-07, commit `4a09a6a`): her sonucun davet bağlantısı (`/karsilastir/<kod>/`); arkadaş bu bağlantıyla aynı testi çözünce iki sonuç bağlanır, iki taraf da karşı tarafın sonuç tipini ve backend'de `score_data`'dan hesaplanan benzerlik yüzdesini görür (eşleştirme: puan dağılımı farkı, profil: eksen farkı, klasik: toplam puan farkı). Cevaplar ve puanlar gösterilmez; kendi kodu, başka testin kodu, süresi dolmuş davet yok sayılır; davet sayfası sahibin sonucunu göstermez, `noindex` ve önbelleksiz.
  - Kod: `apps/quizzes/compare.py`, `quizzes.0003` (`compare_code`, `compared_with` SET_NULL), şablonlar `components/compare_panel.html`, `components/compare_result.html`, `quizzes/compare_invite.html`, `result.js`'e davet paylaşımı. Gizlilik politikasına madde + `pages.0007` (yalnızca önceki taslağı birebir taşıyan sayfayı değiştirir).
  - Testler **376 geçti / 0 başarısız** (18 yeni); `ruff`, `makemigrations --check` temiz. Yerel tarayıcı (geçici SQLite): iki ayrı oturumla uçtan uca, mobilde taşma yok, konsol hatası yok.
  - Prod: yedek `prod-2026-12-07-before-compare.json` (1298 nesne; yeni sütunlar olmadığı için eski kodla alındı) → `pages.0007` + `quizzes.0003` uygulandı → push → canlıda sahip (tarayıcı) ve arkadaş (ayrı oturum, curl) ile denendi: arkadaş "Sen Su / Arkadaşın Ateş %0", sahip "1. arkadaş: Su"; geçersiz davet 404; gizlilik metni canlıda. Canlı denemeden 2 misafir sonucu kaldı (30 günde silinir).
- [x] “Bu sonuç sana uydu mu?” geri bildirimi (2026-12-08, commit `ffd1457`): sonuç sayfasında iki düğme (Evet, uydu / Pek uymadı). Cevap sonuçta saklanır (`QuizAttempt.fit`), değiştirilebilir; her sonuç tipinde anonim toplamlar (`Outcome.fit_yes/fit_no`) sonuç silinse de kalır. Yalnızca sonucun sahibi cevaplar (oturum veya üye), CSRF, dakikada 20 cevap sınırı; JS olmadan da çalışır (form → 303 → `#geri-bildirim`). Admin: test listesinde "uydu mu?" sütunu (ör. "%75 uydu (4 cevap)"), sonuç tiplerinde ayrıntı.
  - Kod: `apps/quizzes/feedback.py`, `quizzes.0004`, `components/result_feedback.html`, `result.js`'e gönderme. Gizlilik politikasına madde + `pages.0008` (önceki taslağı taşıyan sayfayı değiştirir, tarihi 8 Aralık yapar).
  - Testler **394 geçti / 0 başarısız** (18 yeni); `ruff`, `makemigrations --check` temiz. Yerel tarayıcı (geçici SQLite): kaydetme, cevap değiştirme, sayfa yenilenince seçili durum, mobilde taşma yok, konsol hatası yok; sabit menü başlığı örtmesin diye `scroll-mt-24`.
  - Prod: yedek `prod-2026-12-08-before-feedback.json` (1305 nesne; eski kodla alındı) → `pages.0008` + `quizzes.0004` → push → canlıda “Evet, uydu” seçildi, DB'de `fit=True`, İlkbahar 1/0; gizlilik sayfası "Son güncelleme: 8 Aralık 2026". Deneme cevabı sonra geri alındı (sayaçlar 0); 1 misafir sonucu kaldı (30 günde silinir).
- [x] Daha kapsayıcı şıklar + tüm testlerde AI yorumu (2026-12-08, kullanıcı isteği: "şıklar çoğu zaman benim cevabımı içermiyor", commit `51a3063`): her soruya gerçekçi bir ara/karma şık eklendi (5 şık; klasik puanlamalı 3 testte 3 → 5; burç testinin kip soruları 3 → 4, "duruma göre" şıkkı tüm burçlara eşit puan verir). Yeni şıklar iki sonuca 1'er puan (ya da ölçekte uygun puan) verir; rastgele cevap dağılımları eskisine yakın kaldı (ör. "Pratik karar verici" %10 → %7, "Erken kuş/Gece kuşu" %14 → %11; diğerleri ±3 puan içinde).
  - `load_content --sync-questions`: mevcut testlerin soru/şık metinlerini, puanlarını, ağırlıklarını ve `ai_mode`'unu JSON'a göre sıraya göre günceller; şık ekler/siler, soru sayısı değişemez; yalnızca farkı kaydeder (değişmeyen testin sürümü artmaz); geçersiz sonuç çıkarsa hepsi geri alınır. Geçmiş sonuçlar kendi anlık görüntüleriyle aynen kalır.
  - AI: 16 testin hepsi `enrich` (yorum yine yalnızca butonla); prompt cevap odaklı hâle getirildi (sürüm 1); günlük limitler 60 / istemci 4 / oturum 4 / üye 8 (`docs/AI_INTEGRATION.md` §6.3, §10).
  - Testler **402 geçti / 0 başarısız** (8 yeni: senkron modu, 5 şık kontrolü); `ruff` temiz. Yerel: mobilde 5 şık taşmıyor, 1–5 tuşları çalışıyor.
  - Prod: yedek `prod-2026-12-08-before-option-sync.json` (1307 nesne, 492 şık) → `--sync-questions --dry-run` → gerçek (16 test güncellendi, 646 şık, hepsi geçerli ve yayında) → push. Canlıda "Hangi mevsimsin?" çözüldü, AI yorumu üretildi ve cevaplara tek tek değindi (0,000237 USD). Canlı denemeden 1 misafir sonucu kaldı (30 günde silinir).
  - **Doğrulanmadı:** Vercel ortam değişkenlerinde AI limitlerini ezen bir değer olmadığı (Vercel API erişimi yetki istedi; `.env.prod`'da AI_ değişkeni yok). Kullanıcı şıkları incelemedi (kalıcı onayla yayınlandı).
- [x] Test görselleri daha net (2026-12-08, kullanıcı: "görseller biraz kalitesiz gözüküyor"). Ölçülen sebep: kartların `sizes` değeri gerçek genişlikten küçüktü (360px yazıyordu, kart 470px), tarayıcı 480'lik kopyayı seçip büyütüyordu; ayrıca kopyalar kalite 80, sonuç görselleri 640px idi.
  - Kart `sizes` değerleri ızgaraya göre düzeltildi (büyük kart 542px, normal 355px üst sınır); kapak kopyalarına 1440 px eklendi (`cover_1440`, `catalog.0004`), kopya kalitesi 80 → 90; kaynak WebP'ler kalite 94, sonuç görselleri 640 → 800 px (85 dosya yeniden üretildi; en büyük kapak 107 KB).
  - `load_content --replace-images`: kapakları ve sonuç görsellerini yeni dosyalarla değiştirir; sürüm artmaz, eski dosyalar depoda kalır (eski sonuç sayfaları onları gösterir).
  - Testler **406 geçti / 0 başarısız**; `ruff` temiz. Yerel ölçüm (DPR 1,25): büyük kart 588 px gerekiyor → 960 kopyası seçiliyor; küçük kart 384 px → 480 kopyası.
  - Prod: yedek `prod-2026-12-08-before-image-fix.json` → `catalog.0004` → `--replace-images --dry-run` → gerçek (85 görsel) → push (`88acbde`). Vercel bu push için deploy başlatmadı (GitHub'da durum kaydı hiç oluşmadı); boş commit `f71a5b6` ile tetiklendi. Canlı ölçüm: yeni `sizes` değerleri yayında, srcset'te 1440w var, büyük kartlar 960 kopyasını, küçükler 480'i seçiyor (DPR 1,25), kırık görsel yok; sonuç görseli 800×800.
- [x] Yeni arayüz tasarımı: "cesur bloklar" (2026-12-08, kullanıcı: "çok yapay zeka havası var, daha modern bir tasarım"). Üç yön önizlemesi gösterildi (dergi / cesur bloklar / sade-sıcak), kullanıcı B'yi seçti. Ayrıntı `docs/DESIGN_SYSTEM.md` §1–5.
  - Renkler: mor-pembe gradyanlar yerine krem kâğıt zemin, sarı `#FFD23F` ana renk, siyah 2 px kenarlıklar ve sert gölgeler, düz kategori renkleri; kontrast testleri yeni değerlerle geçiyor. Font Nunito → Bricolage Grotesque (OFL, self-host, 72 KB). Logo, favicon, apple-touch-icon ve `og-default.png` yeniden çizildi.
  - Bileşenler: buton, kart, çip, rozet, arama, seçenek kartları, ilerleme çubuğu, sonuç kahramanı, AI paneli, uyarı ve paylaşım kartı (canvas) yeni stilde. "AI destekli" rozeti ve parıltı ikonu kaldırıldı (artık her testte AI var; ikon kullanılmıyor). Ana sayfa hero'su sola hizalı büyük başlık + test sayısı + öne çıkan testlerden eğik kart yığını (yalnızca masaüstü, dekoratif); test sayısı kategori sayımlarından gelir, ek sorgu yok.
  - Çizimler: düz kategori rengi zemin + seyrek nokta ızgarası, motifler siyah dış çizgili "çıkartma" ve sert gölgeli; konfeti, bulanık ışık ve parıltı yok. 85 görsel yeniden üretildi (kaynak klasör 2,6 → 4,6 MB; en büyük kapak 164 KB, bütçe 200 KB).
  - Testler **407 geçti / 0 başarısız** (1 yeni: hero test sayısı); `ruff` temiz. Yerel tarayıcı: ana sayfa, liste, test detay, soru, sonuç, giriş, paylaşım kartı; 375 px'te yatay taşma yok.
- [x] Güvenlik ve doğruluk incelemesi (2026-12-08; npm audit, pip-audit, bandit, ruff + elle inceleme). Düzeltilenler (henüz commit yok):
  - Yeniden yayınlanan test eski önbellekle puanlanıyordu (arşivle → düzenle → yayınla; sürüm artmıyordu, ziyaretçi yanlış sonuç alabiliyordu). `publish_quiz` artık yayında olmayan testi yayına alırken `version`'ı artırıyor.
  - Hesabın önceden ele geçirilmesi: aynı e-postayla hiç doğrulanmamış bir kayıt, yeni kayıtta silinip yerine yenisi açılıyor (`register`).
  - AI kota kontrolü ve ayırma tek işlemde, satır kilidiyle (`quota.reserve` limit adını döner); paralel istekler limiti aşamaz.
  - `q²` gibi alan adları 500 yerine yok sayılıyor (`parse_answers`).
  - Admin: AI açık ama `AI_PRICE_*` boşsa uyarı (maliyet 0 sayılır, aylık bütçe sınırı çalışmaz).
- [x] Admin paneli yeni görünüm (2026-12-08, kullanıcı: "admin panelinin tasarımını beğenmedim çok düz duruyor"). Üç yön önizlemesi (A cesur bloklar / B sade panel / C koyu kenar çubuğu), kullanıcı **A**'yı seçti. Ayrıntı `docs/DESIGN_SYSTEM.md` §11. Commit `e6dbe36`, canlıda (Vercel deploy başarılı; canlı giriş sayfası yeni görünümle açılıyor, `admin.css` hash'li adla yükleniyor, konsol hatası yok). Giriş butonundaki büyük harf ayrı commit'le düzeltildi.
  - Yeni paket yok; Django admin'i düz CSS ile stillendirildi (`static/css/admin.css`, git'te, derleme adımı yok). Yalnızca açık tema; satır içi stil/script yok (CSP aynen).
  - Yeni ana sayfa (`templates/admin/index.html` + `apps/core/admin_dashboard.py`): yayındaki/taslak test sayısı, bugünkü/7 günlük sonuç, bu ayki AI maliyeti ve bütçe çubuğu, AI anahtarının kalan günü, genel ve test başına "uydu mu?" oranı, en az uyan sonuç tipleri, son sonuçlar, taslaklar, hızlı işler. Sayfa sabit 11 sorgu.
  - Test düzenleme ekranı numaralı bölümlere ayrıldı, bölüm açıklamaları ve alan yardım metinleri eklendi (admin formunda; migration yok); test listesinde durum rozeti ve "Ön izle" bağlantısı; ön izleme sayfası kartlara bölündü. AI anahtar/fiyat uyarısı ve test ön izlemesi korundu.
  - Testler **418 geçti / 0 başarısız** (4 yeni: `apps/core/tests/test_admin_dashboard.py`); `ruff check`, `ruff format --check`, `makemigrations --check` temiz.
  - Yerel tarayıcı (8010, yerel SQLite, `localadmin`): giriş, ana sayfa, test listesi, test düzenleme, soru/şık puanları, ön izleme + deneme puanlama, AI kullanımı; 375 px'te yatay taşma yok. Düzeltilenler: Django'nun ID'li alt çizgi kuralı, `dashboard.css`'in 600 px genişliği, sıralı satırlarda başlık kayması, mobilde başlığın içeriğe binmesi.
  - **Doğrulanmadı:** canlıda giriş sonrası ekranlar (canlı parolayı kullanıcı girer); 2FA açıkken giriş sayfası yalnızca testlerle denendi (2FA şu an kapalı).
- [x] Eşleşme yüzdesi tutarlılığı (2026-12-08, kullanıcı: "sence tutarlı bir sistem mi"). Canlıdaki 16 test salt-okunur tarandı (her testte 20.000 rastgele cevap + 32 gerçek çözüm).
  - Sorun: `outcome_match`'te her sonucun yüzdesi kendi maksimumuna bölünüyordu; kazanan, altındaki sonuçtan düşük yüzde gösterebiliyordu ("Arkadaş grubunda hangi rolsün?" %6,3, "Stres anında nasıl birisin?" %2,8 kombinasyonda; gerçek çözümlerde görülmedi).
  - Düzeltme: üç yüzde de kazananın mümkün maksimum skoruna bölünüyor (ortak payda). Kazananın yüzdesi değişmedi, yalnızca alttakiler; sıralamayla çelişki imkânsız. `ENGINE_VERSION` 1 → 2 (eski sonuçların `score_data`'sı yeniden hesaplanmaz). Karşılaştırma (`compare.py`) `outcome_scores` kullandığı için etkilenmedi.
  - Testler **431 geçti / 0 başarısız** (1 yeni: yüzde sıralamayı izler); `ruff` temiz. Yeni kodla yeniden tarama: 16 testin hepsinde ters yüzde %0.
  - Açık gözlemler (değiştirilmedi): `outcome_match`'te kazanan yüzdesi ortalama %43–50 (düşük görünebilir); `trait_profile`'da kazanan ortalama %86–88 ve 1.–2. fark ortalama 6–7 puan (yüzdeler sıkışık); "Sabah" testinde "Esnek saatli" rastgele cevapların %77'si, "Pratik karar verici" %8. "Uydu mu?" verisi henüz 1 cevap; gerçek dağılım izlenecek.
- [x] Navbar hesap menüsü misafir/üye ayrımı (2026-12-08, kullanıcı: giriş yapmayana "Çıkış yap" görünmesi mantıklı mı). Sayfalar CDN'de herkes için aynı kaldığından iki menü de HTML'de; misafir menüsü (Giriş yap / Üye ol) varsayılan, üye menüsü `hidden`. `MemberHintCookieMiddleware` önbelleğe alınmayan yanıtlarda `bk_member=1` işaret çerezini oturumla eşitler (girişte yazar, çıkışta/oturum bitince siler; `public` önbellekli yanıtlara asla Set-Cookie eklemez); `nav.js` çerez varsa üye menüsünü açar. Çerez kimlik içermez, yetki vermez.
  - Testler **437 geçti / 0 başarısız** (6 yeni; sonuç sayfası üyelik testi, navbar'da artık herkese `/kayit/` linki olduğu için "Sonucunu sakla" kutusuna bakacak şekilde güncellendi); `ruff` temiz. Yerel tarayıcı (8012): misafir menüsü görünüyor; üye menüsü çerez sayfada taklit edilerek doğrulandı.
  - **Doğrulanmadı:** gerçek üye girişiyle tarayıcıda uçtan uca (yerel test hesabı oluşturma izni verilmedi; giriş/çıkışta çerez testlerle doğrulandı).
  - Çerez Politikası'na `bk_member` maddesi eklendi (`pages.0010`, yalnızca önceki taslağı birebir taşıyan sayfayı değiştirir; tarih 8 Aralık). Prod: yedek `prod-2026-12-08-before-cookie-notice.json` (1740 nesne) → `pages.0010` uygulandı. Testler **439 geçti / 0 başarısız**.
- [x] `.env.example` koruma testi (2026-12-08, kullanıcı: "yanlışlıkla buraya veri girilmesi gibi bir şey söz konusu olur mu"). `apps/core/tests/test_env_example.py`: dosyada yalnızca `NAME=değer` satırları olabilir; değeri olabilecek ayarlar ve beklenen değerleri listede sabit (ör. `EMAIL_PORT=587`), diğer her ayar boş olmalı. Hata mesajı değeri değil yalnızca satır numarasını ve ayar adını yazar. Sahte anahtar eklenerek testin başarısız olduğu doğrulandı, sonra dosya geri yüklendi. Yeni bir zararsız varsayılan eklenirse listeye bilerek eklenmeli. Testler **441 geçti / 0 başarısız**; `ruff` temiz.
- [x] Test çözme ekranı renklendi (2026-12-08, kullanıcı: "4'ü yapalım ancak beğenmezsem eski haline getirirsin", commit `2097ee4`). Soru ekranı testin kategori rengi + kapaktaki nokta deseniyle, başlıkta küçük kapak görseli; ilerleme çubuğu dolgusu koyu (sarı-beyaz zor seçiliyordu); seçilen şık test renginde kısa bir "pop" ile vurgulanır, dokununca 600 ms sonra geçilir (önce 350 ms); yeni soru kayarak gelir; "hareketi azalt" açıkken animasyon yok. Değişen: `templates/quizzes/play.html`, `assets/css/input.css`, `static/js/quiz-player.js`. Testler: `apps.quizzes` **197 geçti / 0 başarısız**. Yerel tarayıcı (8012): sarı/mavi/pembe testlerde masaüstü ve mobil, taşma yok, konsol hatası yok. Geri almak gerekirse: `git revert 2097ee4`.
  - Kullanıcı: masaüstünde İleri için aşağı kaydırmak gerekiyordu. Ekran sıkılaştırıldı (küçük kapak, sayaç ilerleme çubuğuyla aynı satırda, şık aralıkları ve kart dolgusu azaldı, boş hata kutusu yer kaplamıyor) ve Geri/İleri çubuğu ekranın altına sabitlendi (`sticky`). Ölçüm: 1920×870'te İleri alt kenarı 671 px (kaydırma yok); 375×812'de en uzun soruda çubuk ekranın altında görünür. `apps.quizzes` **197 geçti / 0 başarısız**.
  - Kullanıcı: son soru işaretlenmeden "Sonucumu göster" aktif olmasın. Düğme son soru cevaplanana kadar (ve gönderim sürerken) `disabled` + `aria-disabled="true"` (mevcut soluk `.btn` stili); JS'siz formda değişiklik yok, sunucu tüm cevapları yine kontrol eder. Yerelde: 7 cevapla pasif ve tıklama sonuç vermiyor, son şık seçilince aktif; konsol hatası yok. `apps.quizzes` **197 geçti / 0 başarısız**.
- [x] "Hesabım" sayfası kaldırıldı, çıkış açılır pencereyle (2026-12-09, kullanıcı: Hesabım'daki her şey diğer menülerde var; Çıkış yap kırmızı, çizgisiz; onay ayrı sayfa değil bildirim gibi). Commit `b2ee987`.
  - Giriş ve e-posta doğrulaması artık Sonuçlarım'a gider; "üye olmadan çözdüğün N sonuç eklendi" bildirimi orada. `/hesap/` Sonuçlarım'a yönlendirir (eski bağlantılar bozulmaz). Alt sayfalardaki "Hesabım" bağlantıları kaldırıldı; çıkış sayfasında "Sonuçlarıma dön".
  - Menüde Çıkış yap kırmızı (`text-danger`), üstündeki çizgi yok. Tıklayınca `<dialog>` açılır ("Çıkış yapmak istiyor musun?" / Vazgeç / kırmızı Çıkış yap). Menü CDN'de önbellekli olduğundan sayfada CSRF token yok: pencere `csrftoken` çerezini kullanarak POST eder; çerez, `<dialog>` desteği veya JS yoksa eski `/cikis/` onay sayfası açılır.
  - Yasal metinler: "Hesabım sayfasından silebilirsin" → "Hesap ayarları" (Gizlilik, KVKK, Koşullar, İletişim; `pages.0011`, tarih 9 Aralık; yalnızca önceki taslağı birebir taşıyan sayfayı değiştirir). Eski migration testleri 0011 değişikliğini geri alarak çalışacak şekilde güncellendi.
  - Testler **443 geçti / 0 başarısız** (başka oturumun commit edilmemiş arama önerisi değişiklikleri çalışma alanındayken); `ruff` temiz; `makemigrations --check` temiz. Yerel tarayıcı: üye menüsü (çerez taklidi), pencere açılıyor, Vazgeç kapatıyor, Çıkış yap → `POST /cikis/ 302`; konsol hatası yok.
  - Prod (kullanıcı onayıyla): yedek `prod-2026-12-09-before-account-page-names.json` (pages, 5 nesne) → `pages.0011` uygulandı (contact, kvkk, privacy, terms 9 Aralık; cookies değişmedi) → push `ae02a45`. Canlıda: `/hesap/` → `/hesap/sonuclarim/` (302); 4 yasal sayfada "Hesap ayarları" ve "Son güncelleme: 9 Aralık"; menüde Sonuçlarım / Favorilerim / Hesap ayarları / kırmızı Çıkış yap; pencere açılıp Vazgeç ile kapanıyor; konsol hatası yok. Gerçek üye hesabıyla çıkış canlıda denenmedi (üye çerezi taklit edildi).
- [x] Yazdıkça arama önerileri (2026-12-09): hero, arama sayfası ve 404'teki arama kutusu (`components/search_form.html`) 2+ karakterde 250 ms sonra kutunun altında en fazla 6 yayındaki testi gösterir (kapak küçüğü, başlık, kategori rozeti, "Tüm sonuçları gör"). Endpoint `ara/oneriler/?q=` (`catalog:search_suggestions`, `services.search_suggestions`; arama sayfasıyla aynı Türkçe normalize eşleşme, tek sorgu, yalnızca görüntü verisi, `Cache-Control: public, max-age=60, s-maxage=60`). `static/js/search-suggest.js`: AbortController, ARIA combobox/listbox, ↑/↓/Enter/Esc, dışarı tıklayınca kapanır, `aria-live` ile "N test bulundu"/"Sonuç yok"; JS kapalıyken form eskisi gibi. Hero'da panel kesilmesin diye `overflow-hidden` → `overflow-x-clip`. Navbar'da kutu yok (yalnızca arama sayfasına giden ikon), değiştirilmedi.
  - Testler **454 geçti / 0 başarısız** (11 yeni: `apps/catalog/tests/test_suggestions.py`; başka oturumun commit edilmemiş değişiklikleri çalışma alanındayken); `ruff` temiz. Yerel tarayıcı: masaüstü ve 375 px'te liste, klavye ile seçim + Enter test sayfasını açtı, Esc kapattı, yatay taşma yok.
- [x] Kayıtta tek onay kutusu (2026-12-09, kullanıcı: "13 yaşından büyüğüm kutusuna gerek var mı, koşullar işaretlenmeden Üye ol aktif olmasın, Kullanım Koşulları tıklanabilsin"). Ayrı yaş kutusu kaldırıldı; K12 beyanı tek kutunun metninde kalır: "13 yaşından büyüğüm. Kullanım Koşulları'nı okudum, kabul ediyorum; Gizlilik Politikası'nı ve KVKK Aydınlatma Metni'ni okudum." Üç metin kutu etiketinde bağlantı (yeni sekmede, form kaybolmasın); alttaki ayrı bağlantı satırı kaldırıldı. `age_confirmed_at` ve `terms_accepted_at` yine aynı kutudan yazılır (model/migration değişmedi; yasal metinlerdeki "13 yaşından büyüğüm beyanı" ifadesi doğru kalır). `static/js/signup.js`: kutu işaretlenene kadar "Üye ol" `disabled` + `aria-disabled` (mevcut soluk stil); JS'siz form eskisi gibi, sunucu kutuyu yine zorunlu tutar.
  - Testler: `apps.accounts` + `apps.pages` **90 geçti / 0 başarısız** (1 yeni). Tüm paket 455 testte 38 hata — hepsi `apps.quizzes` içerik yükleyici/görsel testleri; başka oturumun takip edilmeyen 8 yeni quiz JSON'u `content/quizzes/` altında duruyor, bu değişiklikle ilgisiz (ayrıca doğrulanmadı). Yerel tarayıcı (8012): kutu boşken düğme pasif ve soluk, işaretlenince aktif, kaldırınca tekrar pasif; 3 bağlantı `_blank`; konsol hatası yok.
  - Aynı gün ikinci tur (kullanıcı: "13 yaşından büyüğüm burada belirtmeye gerek yok; gizlilik ve KVKK'yı okumak zorunda mı"). Kutu artık yalnızca "Kullanım Koşulları'nı okudum ve kabul ediyorum." Gizlilik Politikası ve KVKK Aydınlatma Metni onaylatılmaz, kutunun altında bilgi satırında bağlantı olarak verilir: aydınlatma bir bilgilendirme yükümlülüğüdür, kabul/onay konusu değildir (açık rızayla karıştırılmaması için ayrı tutuldu). 13+ beyanı Koşulların kabulüyle yapılır: `terms.txt` "kayıt sırasında bu koşulları kabul ederek bunu beyan etmiş olursun" eklendi; `privacy.txt`/`kvkk.txt`'teki '"13 yaşından büyüğüm" beyanı' ifadeleri "Kullanım Koşulları'nın (13 yaş şartı dahil) kabulü" oldu. `pages.0012_age_statement_in_terms` (önceki taslağı birebir taşıyan sayfayı değiştirir, tarih 9 Aralık) + testi; eski migration testleri 0012'yi geri alacak şekilde zincirlendi.
  - Testler: `apps.accounts` + `apps.pages` **91 geçti / 0 başarısız**; `ruff` temiz; `makemigrations --check` temiz. Yerel tarayıcı: tek kutu, bilgi satırı, düğme pasif→aktif→pasif. Yerel `migrate` çalıştırılmadı (izin verilmedi); migration testlerde doğrulandı.
  - Prod (kullanıcı onayıyla, "bu haliyle kalsın pushla"): yedek `prod-2026-12-09-before-age-statement.json` (pages, 5 nesne) → `pages.0012` uygulandı (kvkk, privacy, terms yeni metinde, 9 Aralık; contact/cookies değişmedi) → push.
  - Kalan risk (hukukçu incelemesi yok): ayrı yaş kutusu yerine Koşulların kabulü ile dolaylı beyan, ayrı kutuya göre daha zayıf bir kanıttır.

## Faz 8 görevleri
Plan (kullanıcı onayı 2026-12-07, tam kapsam; K6 Brevo, K12 13+ beyanı):
- [x] A. E-posta gönderimi (2026-12-07): K6 **Brevo → Gmail SMTP** olarak değişti (kullanıcı kararı). Brevo hesabı açıldı ama kendi alan adı olmadan gönderici doğrulanamıyor (Brevo dokümanı: ücretsiz e-posta adresleri değiştirilir, spam riski yüksek). Gönderim yalnızca bu iş için ayrılmış Gmail hesabından, uygulama şifresiyle (2 Adımlı Doğrulama açık); şifreyi kullanıcı girdi. Lokal `.env`: `EMAIL_HOST=smtp.gmail.com`, 587/TLS. Lokal doğrulama: test e-postası gönderildi (SMTP kabul etti), kayıt → doğrulama e-postası gönderildi → doğrulama bağlantısı → hesap açıldı ve giriş yapıldı, sunucu log'unda hata yok. Yasal metinler (gizlilik, KVKK) Gmail'e göre güncellendi + `pages.0004` (yalnızca Brevo taslağını birebir taşıyan sayfayı değiştirir). Testler **355 geçti / 0 başarısız**; `ruff`, `makemigrations --check` temiz.
  - **Doğrulanmadı:** Google'ın tüketici hesabında veri işleme sözleşmesi olmaması → K14 hukukçu incelemesi.
- [x] B. `accounts` app: kayıt (kullanıcı adı, e-posta, parola, 13+ beyanı, yasal metin onayı, honeypot + rate limit), e-posta doğrulama, giriş/çıkış (`django-axes`), parola sıfırlama (Django yerleşik view'ları).
- [x] C. Profil, geçmiş sonuçlar (`QuizAttempt.user`), favoriler, misafir sonuçlarını sahiplenme, üye AI limiti (`AI_USER_DAILY_LIMIT`).
- [x] D. Hesap + veri silme (self-servis), veri saklama ve cron'a etkisi.
- **B–D notları (2026-12-07, lokal, commit edilmedi):**
  - Kod: `apps/accounts/` (models, forms, services, views, urls, admin, tokens), 2 migration (`accounts.0001`, `accounts.0002` LOWER(email) unique index), `quizzes.0002` (`QuizAttempt.user` → CASCADE). Şablonlar `templates/accounts/` + 5 düz metin e-posta, `components/form_field.html`.
  - Akış: kayıt → doğrulanmamış (inactive) hesap + doğrulama bağlantısı (30 dakika, tek kullanımlık; GET yalnızca düğme gösterir, POST açar — e-posta tarayıcıları bağlantıya tıklasa da hesap açılmaz) → doğrulayınca otomatik giriş. Aynı e-postayla tekrar kayıtta yeni hesap açılmaz, sahibine bilgi e-postası gider; ekran aynı (hesap varlığı sızmaz). Honeypot + saatte 5 kayıt/yeniden gönderme/sıfırlama/e-posta değişikliği (istemci başına). Giriş kullanıcı adı veya e-postayla; doğrulanmamış hesaba ayrı mesaj + yeniden gönder bağlantısı (`AllowAllUsersModelBackend`, axes kilidine sayılmaz); 5 hatalı denemede 1 saat kilit (Türkçe sayfa).
  - Misafir sonuçları giriş/doğrulamada hesaba geçer ve süresiz olur; üyenin sonucu başka cihazdan açılabilir, başkasınınki 404. Geçmiş (sayfalı, tek tek silme), favoriler (test sayfası CDN önbellekli olduğu için yalnızca `/hesap/favori/<slug>/` sayfasına bağlantı verir; menüdeki "Hesabım" bağlantısı herkese aynı), görünen ad, e-posta değişikliği (yeni adrese imzalı bağlantı), parola değişikliği/sıfırlama (Django yerleşik), hesap silme (parola + onay; staff hariç). Üye AI limiti `AI_USER_DAILY_LIMIT=5` (misafir istemci/oturum limitlerinin yerine). Cron 7 günde doğrulanmayan kayıtları siler (`unverified_users`).
  - `ACCOUNTS_ENABLED`: `EMAIL_HOST` yoksa üyelik sayfaları "yakında" (503) gösterir, menüde bağlantı çıkmaz → kod Brevo ayarlanmadan da canlıya çıkabilir.
  - Testler: 43 yeni (`apps/accounts/tests/`) + cron testi genişletildi → **352 geçti / 0 başarısız**; `ruff check`, `ruff format --check`, `check`, `makemigrations --check` temiz; `accounts.0002` geri alınıp yeniden uygulandı (lokal SQLite).
  - Lokal tarayıcı (8010, konsol e-posta): misafir test çöz → sonuç sayfasında "üye ol/giriş yap" kutusu → kayıt → konsoldaki bağlantı → doğrula → "1 sonuç hesabına eklendi"; favori ekleme; 375 px'te taşma yok; konsol hatası yok; giriş yapmışken genel test sayfası `public, s-maxage=60` ve kişisel veri içermiyor; hesap silme → kullanıcı ve sonuçları DB'den silindi.
  - Bulunan ve düzeltilen hata: doğrulanmamış hesap temizliği profili olmayan kullanıcıları (ör. `createsuperuser`) da silebiliyordu → `profile__isnull=False` + test.
  - **Doğrulanmadı:** gerçek SMTP (Brevo) ile gönderim ve spam durumu; Postgres'te `accounts.0002` (yalnızca SQLite'ta denendi); e-posta şablonlarında `autoescape off` (düz metin e-posta, HTML değil).
- [x] E. Yasal metin güncellemeleri (2026-12-07, lokal, commit edilmedi): Gizlilik (üyelik verileri, hesap e-postaları/pazarlama yok, giriş denemesi kaydı, saklama: hesap silinene kadar / doğrulanmayan 7 gün / denemeler 1 saat, Brevo alt işleyen, 13+ beyanı, self-servis silme), KVKK (veri kategorileri, amaç, Brevo aktarımı, saklama, başvuru), Kullanım Koşulları (yeni "Üyelik" bölümü), Çerez (csrftoken/sessionid girişte, `messages` çerezi), İletişim (self-servis silme). `pages.0003`: sayfa yalnızca 2026-12-06 taslağıyla birebir aynıysa (SHA-256) güncellenir, admin'de düzenlenmiş sayfaya dokunmaz; prod'daki 5 sayfa taslakla aynı (md5 karşılaştırması, 2026-12-07). Son güncelleme tarihi 7 Aralık 2026. Testler: **354 geçti**. **Hukukçu incelemesi (K14) hâlâ öneriliyor**; Brevo'nun tüzel kişi adı (Sendinblue SAS) ve saklama süresi `[DOĞRULA]`.
- [x] F. Lokal doğrulama → onayla prod migrate (`dumpdata` yedeği) → canlı smoke test → Faz 8 raporu.
  - Prod migrate (2026-12-07, kullanıcı onayıyla): yedek `dumpdata` → `Documents\benkimim-backups\benkimim-prod-20261207-before-phase8.json` (576 nesne; `accounts` tabloları henüz olmadığı için hariç tutuldu). `accounts.0001`, `accounts.0002`, `pages.0003`, `quizzes.0002` uygulandı, `migrate --check` temiz. `accounts_profile`/`accounts_favorite` oluştu, anon/authenticated yetkisi yok; `accounts_user_email_ci_uniq` (LOWER(email), boş e-posta hariç) Postgres'te oluştu; Security Advisor temiz. 5 yasal sayfa DB'de ve canlıda 7 Aralık 2026 metniyle (Brevo: gizlilik + KVKK). Cron temizlik sorgusu prod'da salt okunur denendi (0 aday). Canlı: `/kayit/` 503 (e-posta ayarı yok → üyelik kapalı, beklenen), `/hesap/` 302, robots `Disallow: /hesap/`.
  - `pages.0004` (Gmail metni) prod'a uygulandı (2026-12-07, yedek 576 nesne `...-before-pages0004.json`); canlı gizlilik/KVKK "Google LLC" gösteriyor.
  - Vercel Production env (kullanıcı girdi): `EMAIL_HOST=smtp.gmail.com`, `EMAIL_PORT=587`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` (Sensitive), `DEFAULT_FROM_EMAIL`; redeploy → üyelik canlıda açık (`/kayit/` 200).
  - **Canlı smoke test (2026-12-07):** kayıt/giriş/sıfırlama/yeniden gönder sayfaları 200, `/hesap/` → giriş (302), `no-store`, CSP yerinde. Prod'da test üyesi (`canlitest`, doğrulanmamış, kod üzerinden) → canlıda "yeniden gönder" formu (Vercel'den gönderim) → doğrulama bağlantısı → hesap açıldı + otomatik giriş; misafir sonucu hesaba aktarıldı (kalıcı); favori ekleme; çıkış; "parolamı unuttum" formu → gönderildi sayfası. Test üyesi `delete_account` ile silindi. Kullanıcının kendi kaydı (`erkanayar`) prod'da doğrulanmamış duruyor (7 gün sonra cron siler).
  - E-posta teslimi: kullanıcı Vercel'den giden e-postaların gelen kutusuna düştüğünü, spam'e düşmediğini doğruladı (2026-12-07).
  - **Doğrulanmadı:** hesap silme ve parola değiştirme canlıda (parola girmeyi gerektiriyor, Claude canlıda parola girmez — lokal testlerde kapsanıyor).
  - Faz 8 raporu yazıldı (aşağıda).

## Faz 7 görevleri
Plan (kullanıcı onayı 2026-12-06): A içerik taslağı → B kod → C görseller → D production kurulumu → E domain + yayın → F smoke test + rollback denemesi → G SEO (noindex kaldırma, Search Console) → H izleme planı + rapor.
- [x] A. 6 kategori, 8 test taslağı (`apps/quizzes/content/`, `docs/content/ICERIK_TASLAKLARI.md`); kullanıcı onayı 2026-12-06.
- [x] B. `load_content` komutu + testleri ✓; HSTS env ile (`SECURE_HSTS_INCLUDE_SUBDOMAINS`/`SECURE_HSTS_PRELOAD`, kapalıyken W005/W021 otomatik susturulur) ✓; sonuç notu içerik türüne göre (SECURITY_PRIVACY §8 eksiği) ✓. Admin 2FA kodu ✓ (`django-otp==1.7.6`, `segno==1.6.6`; staging migrate ✓), kullanıcı kararıyla kapalı (`ADMIN_OTP_REQUIRED=false`). `SITE_URL` = `https://benkimim-three.vercel.app` (K4 değişikliği, domain yok).
- [x] C. Kapak ve sonuç görselleri (Pillow ile özgün), alt metinler; lokal deneme (2026-12-06, `0ea725f` canlıda).
- [x] D. Supabase `benkimim-prod` (kararsizim duraklatılarak), bucket, Vercel Production env, prod migrate (onay), superuser, içerik yükleme (onay), yedek. Ayrıntı: aşağıda "Adım D".
- [x] E. Yayın adresi `benkimim-three.vercel.app` (domain yok, K4 2026-12-06): `SITE_URL` zaten bu adres. HSTS: `.app` uzantısının tamamı tarayıcıların preload listesinde (hstspreload.org API, 2026-12-06: `benkimim-three.vercel.app` → `preloaded`, `preloadedDomain: app`) ve Vercel statik yanıtlarda zaten `max-age=63072000; includeSubDomains; preload` gönderiyor → kademeli artırımın koruduğu risk yok; kullanıcı kararıyla doğrudan `SECURE_HSTS_SECONDS=31536000` (Vercel Production, Config). `INCLUDE_SUBDOMAINS`/`PRELOAD` kapalı kalır (`vercel.app` bizim değil). Demo testler prod'da yok → arşivleme gereksiz.
- [x] F. Smoke test (DEPLOYMENT §7), Vercel Instant Rollback denemesi, paylaşım kartı CORS (2026-12-06). Ayrıntı: aşağıda "Adım F". Açık: admin girişi + görsel yükleme (kullanıcı), gerçek iOS Safari/Android Chrome'da kart indirme.
- [x] G. ✓ `SEO_NOINDEX=false` canlıda (`42b91f3`, 2026-12-06): robots.txt `Disallow: /ara/ /sonuc/ /api/ /internal/` + `Sitemap:`; test/liste/ana sayfa `index, follow`, sonuç ve arama sayfaları `noindex, follow`; sitemap 22 adres. ✓ Search Console HTML etiketi desteği (`GOOGLE_SITE_VERIFICATION`, yalnızca ana sayfa; 2 yeni test, **309 geçti**). ✓ PageSpeed (Lighthouse 13.6, mobil, Moto G Power + yavaş 4G): ana sayfa ve `/test/hangi-kahve-tursun/` Performans/Erişilebilirlik/En İyi Uygulamalar/SEO **100/100/100/100**, LCP 1,5 sn, CLS 0, TBT 0 ms (anahtarsız PSI API'nin günlük kotası dolu → pagespeed.web.dev). ✓ Search Console (2026-12-06): URL ön eki mülkü `https://benkimim-three.vercel.app/` (ilk denemede deploy'a özel `benkimim-1iwed5l0q-erkan12.vercel.app` adresiyle eklenmişti, kaldırılıp düzeltildi), HTML etiketi yöntemiyle **doğrulandı** (Vercel `GOOGLE_SITE_VERIFICATION`, Config; `de2fe8f` ile canlıda, yalnızca ana sayfada; değişken silinmemeli). Sitemap gönderimi (`sitemap.xml`) kullanıcıda; durumu ilk hafta izlenecek. Bekleyen: paylaşım hata ayıklayıcıları (WebP `og:image`).
- [x] H. İlk hafta izleme planı (`docs/DEPLOYMENT.md` §10), Faz 7 raporu (aşağıda). Canlı ön kontroller (2026-12-06): cron ucu yetkisiz GET/POST → 404; prod DB 15 MB, 1 deneme, 1 AI çağrısı (0,000233 USD, en uzun 5,1 sn), 10 önbellek satırı; AI sınırları `AI_MONTHLY_BUDGET_USD=1`, `AI_DAILY_REQUEST_LIMIT=30`; OpenAI anahtarı 2027-01-04'te doluyor (admin 7 gün önce uyarıyor).
- [ ] Kullanıcıda: hukukçu incelemesi (K14), 3–5 kişilik mobil kullanıcı testi.

### Faz 7 ara notlar (2026-12-06)
- **Supabase (doğrulandı, supabase.com/docs/guides/platform/billing-faq):** Free planda 2 *aktif* proje; duraklatılmış projeler kotaya sayılmaz → `kararsizim` duraklatılınca `benkimim-prod` açılabilir. Duraklatılan proje 90 gün içinde geri açılabilir.
- **Domain (RDAP, 2026-12-06):** `benkimim.com` (2002'den beri kayıtlı) ve `benkimim.app` (2026-05'te kayıtlı) **dolu**; `benkimim.org` dolu. RDAP'ta kaydı görünmeyen (muhtemelen boş, kayıt firmasında doğrulanmalı): `benkimim.net`, `benkimim.co`, `benkimim.io`, `benkimimtest.com`, `benkimim-app.com`. `.com.tr` RDAP ile kontrol edilemedi. Marka tescili kontrol edilmedi.
- **2FA paketleri (PyPI, 2026-12-06):** `django-otp==1.7.6` (2026-12-04, Django ≥ 4.2); QR için `segno==1.6.6` (bağımlılıksız, `django-otp[segno]`) önerilir (`qrcode` 8.2 Windows'ta `colorama` da çeker). Ekleme öncesi onay.
- **Adım B (2026-12-06):** `apps/quizzes/content_loader.py` + `manage.py load_content [--dry-run] [--draft]`: kategoriler slug ile oluşturulur/güncellenir; yeni testler oluşturulup yayın doğrulamasından geçirilerek yayınlanır; var olan test slug'ı atlanır (canlı içerik admin'den düzenlenir); tek transaction, hata olursa hiçbir şey yazılmaz. Lokal DB'ye yüklendi, "Enerjini nereden topluyorsun?" tarayıcıda baştan sona çözüldü → Sahne ışığı (profil %84/%89), konsol hatası yok, 375 px'te taşma yok. Bulunan eksik: sonuç notu her testte "eğlence amaçlıdır" diyordu → `content_type_note`'a göre; AI notu da tarafsızlaştırıldı. Testler: **271 geçti / 0 başarısız** (Faz 6: 253). `ruff`, `check`, `makemigrations --check`, `check --deploy` (iki HSTS modu) temiz.
- **Admin 2FA (2026-12-06, K13):** `apps/core/admin_site.py` (`BenkimimAdminSite`, Türkçe tek adımlı giriş, kod biçimine göre cihaz seçimi), `apps/core/admin_apps.py`, `templates/admin/otp_login.html`; `ADMIN_OTP_REQUIRED` (prod'da sabit `True`). 14 yeni test (kodsuz/yanlış kod/yanlış parola reddedilir, doğru kod girer, yedek kod tek kullanımlık ve TOTP'yi etkilemez, kısıtlama, cihazsız kullanıcı, doğrulanmamış oturum, `addstatictoken`, QR sayfası, prod'da kapatılamaz). Lokal: migrate + test cihazı → tarayıcıda kullanıcı adı + parola + kodla admin'e girildi, QR sayfası CSP altında çalıştı, konsol hatası yok. Testler: **285 geçti / 0 başarısız**; `ruff`, `check`, `makemigrations --check`, `check --deploy` temiz. Staging migrate (kullanıcı onayıyla, 2026-12-06): `otp_static` 0001–0003, `otp_totp` 0001–0003 uygulandı, `migrate --check` temiz; yeni 3 tabloda anon/authenticated yetkisi yok, Security Advisor temiz. `ab0e2b3` ile canlıya çıktı (2FA zorunlu). Kullanıcı kararıyla (2026-12-06) 2FA şimdilik kapatıldı: `ADMIN_OTP_REQUIRED` varsayılanı `false`, prod'da env ile açılabilir; kod, tablolar ve testler duruyor.
- **Adım C — görseller (2026-12-06, plan ve öneriler kullanıcı onaylı):** 8 kapak (1920×1080) + 30 sonuç görseli (640×640), WebP, toplam 672 KB, `apps/quizzes/content/images/<test>/` (`cover.webp`, `<sonuç>.webp`). Özgün, yazısız düz çizimler; yalnızca Pillow (yeni paket yok), marka token'ları + çizim için tek kahverengi ton; kapak zemini kategori renginde; aynı girdiyle her seferinde aynı dosya (deterministik). Üretici: `apps/quizzes/art/` (`canvas.py` çizim yüzeyi, `motifs.py` 38 motif, `__init__.py` eşleme + kompozisyon) ve `manage.py build_content_images [--quiz] [--output]` (~1 dk). Alt metinler JSON'da `cover_alt` / `image_alt` (≤ 150, hepsi farklı), okunabilir hâli `docs/content/ICERIK_TASLAKLARI.md` sonunda. `load_content` genişletildi: dosya↔alt metin eşleşmesi, biçim (JPEG/PNG/WebP), ≤ 4 MB, bilinmeyen dosya ve uzun alt metin **hiçbir şey yazılmadan önce** denetlenir; yeni testlere kapak (+ 480/960 WebP kopyaları) ve sonuç görselleri eklenir; dosya adları `<slug>-<rastgele>.webp`; `--dry-run` hiçbir dosya yüklemez; `--fill-images` var olan testlerde yalnızca boş görsel alanlarını doldurur (admin'den yüklenen görsel asla ezilmez; yayındaki testte sonuç görseli eklemek `version`'ı artırır → yarım çözümler/AI önbelleği sıfırlanır; prod'da içerik görselleriyle ilk kez yükleneceği için etkisiz). Bilinen sınır: depolama yüklemeleri transaction dışında; denetim sonrası bir hata olursa bucket'ta kullanılmayan dosya kalabilir (DB satırı kalmaz). Testler: 22 yeni → **307 geçti / 0 başarısız**; `ruff check`, `ruff format --check`, `check`, `makemigrations --check` temiz. Lokal: `load_content --fill-images` (38 görsel) → tarayıcıda ana sayfa ve kategori kartları, sonuç tipi sayfası, Hangi kahve türüsün? baştan sona çözüldü (sonuç: Türk kahvesi); 375 px'te taşma yok, tüm görseller yüklendi ve alt metinler doğru, paylaşım kartı (canvas) sonuç görseliyle çizildi, konsol hatası yok. **Doğrulanmadı:** canlıda paylaşım kartının Supabase'deki görseli canvas'a çekebilmesi (CORS) → F'de kontrol edilecek. Not: görseller ve çizim kodu Vercel paketine de giriyor (~0,7 MB), çalışma zamanında kullanılmıyor.
- **Adım D — production (2026-12-06, migrate ve içerik yükleme kullanıcı onaylı):** `kararsizim` duraklatıldı; `benkimim-prod` (ref `syhhzgniavjcbtnjyabl`, eu-central-1, Free, $0) açıldı. Data API kilidi: `postgres` rolünün tablo/sequence/fonksiyon varsayılan yetkileri anon/authenticated'dan alındı. Bucket `public-media` (public, 4 MB, yalnızca jpeg/png/webp). Migrate session pooler (5432) ile: 41 migration, `migrate --check` temiz, 33 tablo, `createcachetable`, anon/authenticated yetkisi 0, Security Advisor temiz. `load_content`: 6 kategori, 8 test yayında, 38 görsel (bucket'ta 54 nesne: 8 kapak + 16 boyut kopyası + 30 sonuç). Superuser oluşturuldu (parola `validate_password` ile denetlendi). Yedek: `dumpdata` (567 nesne, UTF-8) → kullanıcının `Documents\benkimim-backups\` klasörü. Vercel Production env: `DATABASE_URL` (transaction pooler 6543), S3 anahtarları, `SUPABASE_S3_ENDPOINT`, `SUPABASE_PUBLIC_MEDIA_URL` prod'a çevrildi + redeploy. İlk denemede değerler kaydedilmemişti (site staging'de kaldı), ikincisinde `DATABASE_URL`'ye parolasız 5432 satırı girildi → canlı 500 (`fe_sendauth: no password supplied`, Vercel logları); düzeltildi. **Canlı doğrulama (2026-12-06):** `/testler/` 8 test + 6 kategori, demo test yok (demo slug'ları 404); görseller `syhhzgniavjcbtnjyabl` üzerinden (sonuç görseli 640 px yüklendi); "Çalışma tarzın nasıl?" tarayıcıda baştan sona çözüldü → Stratejist; AI yorumu üretildi; prod DB'de 1 deneme + 1 AI sonucu + 1 kullanım kaydı; ana sayfa, kategori, arama, sitemap, robots ve 5 yasal sayfa 200; sonuç sayfası başka oturumdan 404 (tasarım gereği). **Doğrulanmadı:** admin girişi (parola kullanıcıda) ve S3'e yazma (admin'den görsel yükleme) — kullanıcı admin'e girince denenecek. Not: Storage nesneleri `Cache-Control: no-cache` ile sunuluyor; ileride yüklemede `CacheControl` parametresi eklenebilir. Not: E'deki "demo testlerin arşivlenmesi" prod'da gereksiz (prod'da demo yok); staging'de duruyor.
- **Adım F — smoke test (2026-12-06, canlı `3f15f14`):** DEPLOYMENT §7'ye göre. ✓ ana sayfa, testler, kategori, test detayı 200 (0,2–0,4 sn), CSS 200 `text/css`; ✓ "Çalışma tarzın nasıl?" baştan sona çözüldü, sonuç sayfası açıldı; ✓ AI paneli doldu; ✓ paylaşım bağlantısı (`/test/<slug>/sonuc/<sonuç>/`) 200, OG başlık/açıklama sonuca özel, `og:image` test kapağı (Supabase, 960 px WebP, 200), canonical test sayfası; ✓ kart indirme: canlıda gerçek düğmeyle PNG üretildi (`benkimim-calisma-tarzin-nasil.png`), Supabase görseli `crossOrigin=anonymous` ile 640×640 yüklendi, canvas kirlenmedi (CORS ✓ — C'deki açık madde kapandı); ✓ `sitemap.xml` 22 adres (sonuç sayfaları yok, SEO.md §6'ya uygun), `robots.txt` `Disallow: /` + sayfalarda `noindex, follow` (`SEO_NOINDEX=true`, G'de kalkacak); ✓ güvenlik başlıkları (CSP, HSTS 31536000, XFO DENY, nosniff, Referrer-Policy, Permissions-Policy, COOP); ✓ `http://` → 308 `https://`; ✓ 404 sayfası (bilinmeyen adres, demo slug'ları, başka oturumun sonucu); ✓ 375 px'te ana sayfa ve sonuç sayfasında yatay taşma yok, kırık görsel yok; ✓ Vercel loglarında yalnızca 17:18–17:27 arasındaki yanlış `DATABASE_URL` hataları (D), sonrasında hata yok. **Instant Rollback:** `3f15f14` → `0b25bcb` geri alındı (canlı HSTS başlığı ~10 sn içinde 3600'e döndü, site 200), ardından `3f15f14` "Promote" ile geri getirildi (~10 sn; rollback kilidi kalktı, otomatik Production ataması açık). Hobby planda yalnızca bir önceki Production deploy'a dönülebiliyor. **Doğrulanmadı:** admin girişi ve S3'e yazma (parola kullanıcıda); 500 sayfası canlıda kasıtlı tetiklenmedi (D'deki gerçek hata sırasında markalı "Bir hata oluştu" sayfası görüldü); kart indirme gerçek iOS Safari/Android Chrome'da (yalnızca masaüstü motoru + mobil görünüm); paylaşım hata ayıklayıcıları (Facebook/X) — `noindex` kalkınca G'de. **Not:** `og:image` WebP; WhatsApp/X/Facebook destekliyor, LinkedIn gibi bazı platformlar WebP önizleme göstermeyebilir (G'de hata ayıklayıcıyla bakılacak). Panelden "Redeploy" 403 veriyor (Rollback/Promote çalışıyor); deploy'lar commit push ile başlatılıyor.
- **İçerik taslakları:** 6 kategori + 8 test `apps/quizzes/content/` (JSON) ve okunabilir hâli `docs/content/ICERIK_TASLAKLARI.md`. Hepsi motorun yayın doğrulamasından geçti; tüm cevap kombinasyonlarıyla sonuç dağılımı dengelendi (her sonuç ≥ %19, klasik puanlamada orta sonuç %48); açıklamalar 130–160 kelime; yasaklı ifade taraması temiz.

## Faz 8 raporu — 2026-12-07
### Yapılanlar
- **Üyelik (`apps/accounts/`):** kullanıcı adı + e-posta + parola ile kayıt (Django parola doğrulayıcıları, 13+ beyanı, yasal metin onayı, honeypot, istemci başına saatte 5 deneme sınırı); e-posta doğrulama (30 dakika, tek kullanımlık; GET düğme, POST açar); giriş (kullanıcı adı veya e-posta) / çıkış; `django-axes` ile 5 hatalı denemede 1 saat kilit; parola sıfırlama ve değiştirme (Django yerleşik view'ları); e-posta değişikliği (yeni adrese imzalı bağlantı); görünen ad.
- **Üye alanı:** Hesabım, Sonuçlarım (sayfalı, tek tek silme), Favorilerim; misafir sonuçları giriş/doğrulamada hesaba geçer ve süresiz saklanır; üye AI limiti (`AI_USER_DAILY_LIMIT=5`).
- **Silme ve saklama:** self-servis hesap + veri silme (parola + onay, staff hariç); doğrulanmayan kayıtlar 7 gün sonra cron ile silinir; `QuizAttempt.user` CASCADE.
- **Güvenli açılış:** `ACCOUNTS_ENABLED` (`EMAIL_HOST` yoksa üyelik sayfaları 503 "yakında", menüde bağlantı yok) → kod e-posta ayarlanmadan canlıya çıkabildi.
- **E-posta (K6):** önce Brevo seçildi; kendi alan adı olmadan gönderici doğrulanamadığı için (Brevo adresi değiştiriyor, spam riski) aynı gün **Gmail SMTP**'ye geçildi: yalnızca gönderim için ayrılmış Gmail hesabı + uygulama şifresi, Django yerleşik SMTP backend'i, yeni paket yok.
- **Yasal metinler:** Gizlilik, KVKK, Kullanım Koşulları, Çerez ve İletişim üyeliği kapsıyor (veri kategorileri, saklama süreleri, Google/Gmail alt işleyen ve yurt dışı aktarım, 13+, self-servis silme); son güncelleme 7 Aralık 2026. `pages.0003` + `pages.0004` yalnızca taslağı birebir taşıyan sayfaları günceller.
- **Prod:** iki kez `dumpdata` yedeği (576 nesne) sonrası `accounts.0001`, `accounts.0002` (LOWER(email) tekil index), `quizzes.0002`, `pages.0003`, `pages.0004` uygulandı; Vercel Production `EMAIL_*` env (kullanıcı girdi) + redeploy → üyelik canlıda açık.
- Commit'ler: `fdd977d` (Faz 8 kodu), `06910c2`, `d44d49c` (Gmail geçişi), `f608f10` ve bu rapor.

### Oluşturulan dosyalar
`apps/accounts/` (models, forms, services, views, urls, admin, tokens, apps, migrations `0001`/`0002`, tests), `apps/core/context_processors.py`, `apps/quizzes/migrations/0002_alter_quizattempt_user.py`, `apps/pages/migrations/{0003_membership_legal_texts,0004_gmail_email_provider}.py`, `templates/accounts/*` (sayfalar + 5 düz metin e-posta), `templates/components/form_field.html`.

### Değiştirilen dosyalar
`config/settings/{base,dev,test}.py`, `apps/quizzes/{models,play,views}.py`, `apps/ai/{views,service,quota}.py`, `apps/core/cron.py` (+ testi), `apps/seo/views.py` (robots `/hesap/`), `apps/pages/legal_drafts/*.txt` (+ testleri), navbar ve `only` kullanan include'lar, `quizzes/{quiz_detail,result}.html`, `static/img/icons.svg`, `assets/css/input.css`, `requirements.txt` (`django-axes==9.1.0`), `.env.example`, `PROJECT_PLAN.md` (K6, K12), `docs/{DATABASE,DEPLOYMENT,SECURITY_PRIVACY,PROJECT_STATUS}.md`.

### Silinen dosyalar
Yok.

### Çalıştırılan testler
- `manage.py test --settings=config.settings.test`: **355 geçti / 0 başarısız** (Faz 7: 307; 43 yeni üyelik testi + cron, yasal metin ve migration testleri).
- `ruff check`, `ruff format --check`, `makemigrations --check` temiz; prod `migrate --check` temiz.

### Manuel kontroller
- **Lokal (8010):** misafir test → sonuçta üye ol kutusu → kayıt → doğrulama → "1 sonuç hesabına eklendi"; favori; hesap silme (kullanıcı + sonuçlar DB'den silindi); 375 px taşma yok; konsol hatası yok; giriş yapmışken genel sayfalar kişisel veri içermiyor ve CDN önbellekli. Gmail SMTP ile gerçek test e-postası ve doğrulama e-postası gönderildi.
- **Prod DB:** yeni tablolar, tekil e-posta index'i, anon/authenticated yetkisi yok, Security Advisor temiz; cron temizlik sorgusu salt okunur denendi.
- **Canlı:** kayıt/giriş/sıfırlama/yeniden gönder sayfaları 200, `/hesap/` → giriş, `no-store`, CSP yerinde; test üyesiyle Vercel üzerinden doğrulama e-postası → doğrulama + otomatik giriş → misafir sonucu hesaba geçti → favori → çıkış → parola sıfırlama e-postası; test üyesi silindi. Kullanıcı e-postaların **gelen kutusuna düştüğünü, spam'e düşmediğini** doğruladı. Gizlilik/KVKK canlıda Google LLC metniyle.

### Karşılaşılan sorunlar ve çözümleri
- Doğrulanmamış hesap temizliği profili olmayan kullanıcıları da silebiliyordu → `profile__isnull=False` + test.
- `only` ile çağrılan include'larda menüdeki hesap bağlantısı çıkmıyordu → `accounts_enabled` açıkça geçirildi.
- Brevo ücretsiz adresle gönderici doğrulayamıyor → K6 Gmail SMTP'ye değişti, yasal metinler `pages.0004` ile güncellendi.
- Prod yedeği `accounts` tabloları oluşmadan alınamadı → yedekte `accounts` hariç tutuldu (o an verisi yoktu).
- Prod'a test üyesi yazma ilk denemede Claude Code güvenlik kontrolüne takıldı → kullanıcı açık onay verdi, sonra yapıldı.

### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulandı: Gmail SMTP Vercel'den çalışıyor ve e-postalar gelen kutusuna düşüyor; `accounts.0002` Postgres'te çalışıyor; misafir sonucu sahiplenme ve favoriler canlıda çalışıyor.
- Doğrulanmadı: canlıda hesap silme ve parola değiştirme (parola girmeyi gerektiriyor; lokal testlerde ve otomatik testlerde kapsanıyor); Gmail'in kişisel hesap günlük gönderim sınırı (~500/gün, resmi kaynaktan kontrol edilmedi); Google tüketici hesabında veri işleme sözleşmesi olmaması (K14).

### Eksik kalanlar ve bilinen sorunlar
- Hukukçu incelemesi (K14) hâlâ öneriliyor; özellikle Gmail üzerinden yurt dışına aktarım ve 13+ beyanı.
- Gmail kişisel hesap; trafik artarsa veya alan adı alınırsa Brevo gibi bir işlem e-postası servisine geçilmeli.
- Kullanıcının canlıdaki doğrulanmamış `erkanayar` kaydı 7 gün içinde doğrulanmazsa cron siler.
- Faz 7'den açık: admin girişi ve görsel yükleme testi, Search Console sitemap gönderimi, `.env.prod`'daki `DJANGO_SUPERUSER_PASSWORD` satırının kaldırılması, gerçek telefonda kart indirme.

### Kullanıcıdan beklenenler
- Faz 8 onayı ve Faz 9'a (büyüme, her öneri ayrı onay) geçiş kararı.

### Sonraki faz için öneri
Faz 9 bir öneri havuzu; birkaç hafta kullanım ve geri bildirim toplayıp önceliklendirmek mantıklı. İlk adaylar: hukukçu incelemesi (K14), yeni test içerikleri, arkadaşla sonuç karşılaştırma.

## Faz 7 raporu — 2026-12-06
### Yapılanlar
- **İçerik (A, C):** 6 kategori, 8 test (3'ü AI `enrich`: çalışma tarzı, iletişim tarzı, enerji kaynağı); sonuç dağılımı tüm cevap kombinasyonlarıyla dengelendi. 8 kapak + 30 sonuç görseli (Pillow ile özgün, WebP, 672 KB), tümünde alt metin.
- **Kod (B):** `load_content` (tek transaction, ön denetim, `--dry-run`, `--fill-images`), `build_content_images`; HSTS env ile; içerik türüne göre sonuç notu; admin 2FA (`django-otp`, `segno`; kullanıcı kararıyla kapalı, `ADMIN_OTP_REQUIRED` ile açılır); Search Console HTML etiketi (`GOOGLE_SITE_VERIFICATION`, yalnızca ana sayfa).
- **Production (D):** Supabase `benkimim-prod` (eu-central-1, Free), Data API kilidi, `public-media` bucket, 41 migration, içerik yükleme, superuser, `dumpdata` yedeği; Vercel Production env'i prod'a çevrildi.
- **Yayın (E):** Domain alınmadı (K4): `https://benkimim-three.vercel.app`. HSTS doğrudan 1 yıl (`.app` preload listesinde).
- **Smoke test + rollback (F):** DEPLOYMENT §7 listesi canlıda; Instant Rollback ve Promote denendi (~10 sn).
- **SEO (G):** `SEO_NOINDEX=false`; sitemap 22 adres; PageSpeed mobil 100/100/100/100; Search Console doğrulandı.
- **İzleme (H):** İlk hafta izleme planı `docs/DEPLOYMENT.md` §10 (günlük log/cron/AI, gün 2-4-7 kullanım, haftalık yedek, Supabase duraklatma riski, geri dönüş ölçütleri).
- **Tek veritabanı (kullanıcı kararı):** `benkimim-staging` duraklatıldı (silinmedi; öncesinde `dumpdata`, 95 nesne). Değişiklikler lokalde doğrulanıp onayla prod'a uygulanır.
- Commit'ler: `ab0e2b3`, `e683789`, `0ea725f`, `d36ec25`, `0b25bcb`, `3f15f14`, `42b91f3`, `de2fe8f` + bu rapor.
### Oluşturulan dosyalar
`apps/core/{admin_site,admin_apps}.py`, `apps/core/tests/test_admin_2fa.py`, `apps/quizzes/content_loader.py`, `apps/quizzes/art/{__init__,canvas,motifs}.py`, `apps/quizzes/management/commands/{load_content,build_content_images}.py`, `apps/quizzes/tests/{test_content_loader,test_content_images}.py`, `apps/quizzes/content/` (categories.json, 8 test JSON, 38 WebP), `templates/admin/otp_login.html`, `docs/content/ICERIK_TASLAKLARI.md`.
### Değiştirilen dosyalar
`config/settings/{base,prod}.py`, `.env.example`, `pyproject.toml`, `requirements.txt`, `apps/seo/context_processors.py`, `apps/seo/tests/test_seo.py`, `apps/core/tests/test_settings.py`, `apps/quizzes/tests/test_play.py`, `templates/base.html`, `templates/components/{ai_panel,disclaimer}.html`, `templates/quizzes/{outcome,result}.html`, `docs/{ARCHITECTURE,DATABASE,DEPLOYMENT,SECURITY_PRIVACY,SEO}.md`, `PROJECT_PLAN.md`, bu dosya.
### Silinen dosyalar
Yok. (Supabase'de hiçbir proje silinmedi; `kararsizim` ve `benkimim-staging` duraklatıldı, sonradan `kararsizim` kullanıcı tarafından yeniden açıldı.)
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **309 geçti / 0 başarısız** (Faz 6: 253). OpenAI her testte mock'lu.
- `ruff check`, `ruff format --check`, `manage.py check`, `makemigrations --check` temiz; `check --deploy` (iki HSTS modu) temiz; prod `migrate --check` temiz.
### Manuel kontroller
- **Yapılanlar (Claude, canlı):** sayfalar/CSS 200; test baştan sona çözüldü; AI paneli doldu; paylaşım linki ve OG etiketleri; kart indirme (CORS ✓, masaüstü motoru + mobil görünüm); sitemap/robots; güvenlik başlıkları; http→https 308; 404; 375 px taşma yok; Vercel logları temiz (D'deki yanlış env dönemi hariç); Instant Rollback + Promote; PageSpeed; cron ucu yetkisiz 404; prod DB/AI istatistikleri; Security Advisor temiz.
- **YAPILMAYANLAR:** admin girişi ve admin'den görsel yükleme (S3 yazma) — parola kullanıcıda; gerçek iOS Safari/Android Chrome'da kart indirme; 500 sayfası canlıda kasıtlı tetiklenmedi (D'deki gerçek hatada markalı sayfa görüldü); paylaşım hata ayıklayıcıları (Facebook/X/LinkedIn, WebP `og:image`); ilk prod cron çalışması (2026-12-07 00:00 UTC, henüz olmadı); sitemap'in Search Console'a gönderimi (kullanıcıda); gerçek ekran okuyucu.
### Karşılaşılan sorunlar ve çözümleri
- Vercel env değerleri ilk denemede kaydedilmemişti → panelde yeniden kaydedildi.
- `DATABASE_URL`'ye parolasız 5432 satırı girildi → canlı 500 (`fe_sendauth`) → 6543 pooler değeri (parolalı) ile düzeltildi; loglardan teşhis edildi.
- Panelden "Redeploy" 403 → deploy'lar commit push ile başlatıldı (onaylı).
- Search Console mülkü ilk önce deploy'a özel adresle eklendi → kaldırılıp `https://benkimim-three.vercel.app/` eklendi.
- Dev ayarlarıyla test çalıştırmak yanlış hatalar veriyor → testler her zaman `config.settings.test` ile.
- Supabase Free 2 aktif proje sınırı → staging duraklatıldı, tek veritabanı.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: duraklatılmış projeler Free kotasına sayılmaz ve 90 gün içinde geri açılır; Free projeler 7 gün düşük etkinlikte duraklatılabilir ve Free planda yedek indirilemez (Supabase dokümanı); `.app` preload listesinde; Supabase görselleri canvas'a CORS ile çekilebiliyor; Hobby'de yalnızca bir önceki Production deploy'a rollback.
- Doğrulanamayan: Supabase'in "yeterli etkinlik" eşiği; Vercel Cron'un prod'da ilk çalışması; S3 yazma (admin yüklemesi); yasal metinlerin hukuki yeterliliği (K14).
### Eksik kalanlar ve bilinen sorunlar
- Staging yok: migration'lar yalnızca lokalde denenebiliyor, prod migrate öncesi `dumpdata` şart.
- Supabase Free'de otomatik yedek indirilemiyor → haftalık `dumpdata` elle (DEPLOYMENT §10).
- Kalıcı log/uyarı servisi yok; Vercel Hobby log saklama kısa.
- Storage nesneleri `Cache-Control: no-cache` ile sunuluyor (ileride yüklemede `CacheControl`).
- `og:image` WebP: bazı platformlarda önizleme görünmeyebilir.
- Görseller ve çizim kodu Vercel paketine giriyor (~0,7 MB, çalışma zamanında kullanılmıyor).
### Kullanıcıdan beklenenler
- Admin'e giriş + bir görsel yükleme denemesi; sitemap gönderimi (Search Console → Sitemaps → `sitemap.xml`).
- `.env.prod`'dan `DJANGO_SUPERUSER_PASSWORD` satırını silmek (artık gerekmiyor).
- Gerçek telefonda kart indirme; 3–5 kişilik mobil kullanıcı testi; hukukçu incelemesi (K14).
- Bu raporun commit'i için onay; Faz 7 onayı ve Faz 8'e geçiş onayı.
### Sonraki faz için öneri
Faz 8'e geçmeden önce bir hafta izleme (DEPLOYMENT §10) ve kullanıcı testi geri bildirimleri. Faz 8 (Üyelik) için önce açık kararlar: e-posta sağlayıcısı (K6, ücretsiz katman), yaş politikası (K12), `django-axes` paket onayı; üyelik kişisel veri getirdiği için yasal metinler güncellenmeli (hukukçu incelemesiyle birlikte). Tek veritabanı nedeniyle Faz 8 migration'ları lokalde dikkatle denenmeli.

## Faz 6 raporu — 2026-12-06
### Yapılanlar
- **Güvenlik:** CSP tüm ortamlarda zorunlu (`SECURE_CSP` → `config/settings/base.py`; prod `img-src`'ye Storage host'u; `object-src 'none'`). `Permissions-Policy` başlığı (dokümanda vardı, canlıda yoktu): camera/microphone/geolocation/payment/usb/serial/bluetooth/browsing-topics kapalı, Web Share ve pano açık. `check --deploy` temiz (HSTS W005/W021 `*.vercel.app` nedeniyle Faz 7'ye kadar gerekçeli susturuldu). `npm audit` 0 bulgu. Python paketleri OSV veritabanına (pip-audit'in kullandığı veri) karşı tarandı: uygulama paketlerinde bulgu yok; yalnızca lokal sanal ortamdaki `pip 25.1.1` eski (deploy'a girmez). Security Advisor temiz (migrate öncesi ve sonrası). Sır taraması (tüm git geçmişi) temiz. `|safe` yok.
- **Admin 2FA:** değerlendirildi, eklenmedi; Faz 7 öncesi `django-otp` TOTP önerisi (`SECURITY_PRIVACY.md` §11, `PROJECT_PLAN.md` K13).
- **Faz 5 ekleri:** `httpx2`, `httpcore2`, `openai` logları WARNING (SDK'nın HTTP istemcisi `httpx2`). OpenAI 401 (süresi dolmuş/iptal anahtar) → durum `auth`, 10 dk boyunca OpenAI çağrılmaz (`auth_paused`, kullanım kaydı yok), kullanıcı temel sonucu görür, admin'de son 24 saatte 401 varsa "anahtar reddedildi" uyarısı.
- **Yasal:** `pages.LegalPage` (5 sabit sayfa, admin'den düzenlenir, ekleme/silme yok; düz metin → escape edilen bloklar). Taslaklar (`apps/pages/legal_drafts/`) gerçek veri akışına göre: Gizlilik, KVKK Aydınlatma, Kullanım Koşulları, Çerez, İletişim. Veri sorumlusu Erkan Ayar, iletişim support.erasoft@gmail.com (kullanıcı kararı). Footer'da "Yasal" menüsü + İletişim; sitemap'te. Veri envanteri kodla karşılaştırılıp güncellendi; hukukçuya 9 soru (`SECURITY_PRIVACY.md` §9.1).
- **SEO:** `catalog.QuizSlugHistory` + yalnızca 404'te çalışan middleware → eski `/test/<slug>/...` adresleri 301 (alt yol + sorgu korunur; yalnızca yayındaki testler; canlı sayfalara ek sorgu yok). Yasal sayfalar sitemap'te. `SEO_NOINDEX=true` kararı (Faz 7'ye kadar).
- **Performans:** Hash'li statik dosyalara `vercel.json` ile `max-age=31536000, immutable` (önce `max-age=0, must-revalidate` idi). Sorgu sayıları ölçüldü (ısınmış önbellekte sayfa başına 0–5, N+1 yok). Varlık boyutları (gzip): CSS 6,5 KB, JS toplam ≈ 6,3 KB, font 53 KB.
- **Erişilebilirlik:** Liste/kategori/arama sayfalarında H1→H3 atlaması düzeltildi (sayaç satırı H2). Otomatik tarama (lang, tek H1, alt, buton/bağlantı/form etiketleri, başlık sırası, landmark, yinelenen id) 12 sayfada temiz. Klavye ile tüm akış (atlama bağlantısı → seçenekler → İleri → sonuç → paylaşım) görünür odakla çalışıyor; soru değişince odak yeni `fieldset`'e gidiyor, `aria-live` "Soru N / 3" duyuruyor.
- Migration'lar (kullanıcı onayıyla staging'e uygulandı): `catalog.0003_quiz_slug_history`, `pages.0001_initial`, `pages.0002_seed_legal_pages` (5 satır veri).
- Commit: `afc65cb`.
### Oluşturulan dosyalar
`apps/core/middleware.py`, `apps/catalog/middleware.py`, `apps/catalog/migrations/0003_quiz_slug_history.py`, `apps/catalog/tests/test_slug_redirects.py`, `apps/pages/{models,admin,legal}.py`, `apps/pages/migrations/{__init__,0001_initial,0002_seed_legal_pages}.py`, `apps/pages/legal_drafts/{privacy,kvkk,terms,cookies,contact}.txt`, `apps/pages/tests/test_legal.py`, `templates/pages/legal_page.html`.
### Değiştirilen dosyalar
`config/settings/{base,dev,prod}.py`, `vercel.json`, `apps/ai/{client,service}.py`, `apps/ai/templatetags/ai_admin.py`, `templates/admin/ai/key_warning.html`, `apps/ai/tests/test_ai.py`, `apps/catalog/{models,admin}.py`, `apps/catalog/tests/test_views.py`, `apps/core/tests/test_settings.py`, `apps/pages/{urls,views}.py`, `apps/seo/sitemaps.py`, `assets/css/input.css`, `templates/components/footer.html`, `templates/catalog/{_list_layout,search}.html`, `docs/{SECURITY_PRIVACY,SEO,DEPLOYMENT,DATABASE}.md`, `PROJECT_PLAN.md` (K13, K14), bu dosya.
### Silinen dosyalar
Yok.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **253 geçti / 0 başarısız / 0 atlandı** (Faz 5: 232). OpenAI her testte mock'lu.
- `ruff format --check`, `ruff check`, `manage.py check`, `makemigrations --check` temiz; `check --deploy --settings=config.settings.prod` → "no issues (2 silenced)"; staging `migrate` sonrası plan boş.
- Yeni testler: CSP/Permissions-Policy başlıkları, log seviyeleri, 401 → duraklatma → tekrar deneme, admin "anahtar reddedildi" uyarısı (24 saat), yasal sayfalar (5 sayfa, başlık, tek H1, son güncelleme, mailto, çerezsiz + public cache, POST 405, HTML escape, 404, footer, sitemap, admin düzenle/ekleme-silme yok), ayrıştırıcı, slug 301 (alt yol + sorgu, zincir, geri dönüş, update_fields, POST, canlı sayfada ek sorgu yok, yayında olmayan test gizli), başlık sırası.
### Manuel kontroller
- Lokal (zorunlu CSP): genel sayfalar, test çözme, sonuç, sonuç kartı indirme → ihlal yok; 38 admin sayfası (liste/ekle/değiştir) satır içi script/stil/olay niteliği yok; admin giriş sayfası temiz.
- **Production (2026-12-06, Claude):** CSP (zorunlu) ve `Permissions-Policy` başlıkları geldi; 5 yasal sayfa 200, footer'da 5 bağlantı; hash'li CSS/font `max-age=31536000, immutable`, hash'siz dosya varsayılanda; test klavyeyle çözüldü → sonuç → "Sana özel yorum" CSP altında çalıştı (yeni üretim: 530/266 token, 0,000186 USD, 3,8 sn), konsol ve CSP ihlali yok. Yeni tablolarda anon/authenticated yetkisi yok, RLS gerekmedi (Data API erişimi yok), Security Advisor temiz.
- **PageSpeed Insights mobil (Lighthouse 13.6.0, 2026-12-06 00:30–00:31):** `/`, `/testler/`, `/kvkk-aydinlatma-metni/` → hepsi **Performans 100, Erişilebilirlik 100, En İyi Uygulamalar 100, SEO 100**; LCP 0,8 sn, CLS 0, TBT 0 ms. Not: SEO 100, çünkü ölçüm anında noindex etkin değildi; etkinleşince SEO puanı bilerek düşecek.
- **Yapılmayanlar:** gerçek ekran okuyucu (NVDA/VoiceOver) ile dinleme ve gerçek mobil cihaz (yalnızca erişilebilirlik ağacı ve emülasyon); canlıda slug yönlendirmesi (veri değişikliği gerektirir; testli); canlıda 401 senaryosu (anahtarı bozmak gerekir; testli); canlı loglarda httpx satırlarının kaybolması (Vercel MCP 403, loglar okunamadı; ayar testli).
### Karşılaşılan sorunlar ve çözümleri
- OpenAI SDK'nın HTTP istemcisi `httpx` değil `httpx2` adını kullanıyor → logger adları buna göre ayarlandı.
- `Permissions-Policy` dokümanda vardı, uygulanmamıştı → middleware.
- Vercel statik dosyaları `max-age=0` ile sunuyordu → `vercel.json` başlık kuralı (yalnızca hash'li adlar).
- Eski slug yönlendirmesi taslak bir testin yeni slug'ını açığa çıkarabilirdi → yalnızca yayındaki testler.
- Yasal metindeki e-posta bağlantıları metinden ayırt edilemiyordu → `.text-links` stili.
- `SEO_NOINDEX=true` ilk deploy'da etkin değildi (sayfalar `index, follow`); kullanıcı Vercel'de değişkeni düzeltip redeploy etti → canlıda robots.txt `Disallow: /` ve tüm sayfalarda `noindex, follow` (düz ve önbellek atlatılmış isteklerle doğrulandı).
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Django 6 admin'i zorunlu CSP ile çalışıyor (satır içi kod yok); `vercel.json` `headers` regex'i (`:hash([0-9a-f]{12})`) statik dosyalarda çalışıyor; CDN sayfa önbelleği ikinci istekte HIT.
- Doğrulanamayan: Vercel runtime loglarının yeni seviyeyle sessizleştiği (log erişimi yok); yasal metinlerin hukuki yeterliliği (`[HUKUK]`, §9.1).
### Eksik kalanlar ve bilinen sorunlar
- Lighthouse ölçümleri noindex etkinleşmeden önce yapıldı (SEO 100); şimdi ölçülse SEO puanı bilerek düşük çıkar (Faz 7'de noindex kaldırılınca yeniden ölçülecek).
- Yasal metinler taslak; hukukçu incelemesi önerilir (K14). Metinlerde "taslak" ibaresi yok.
- Admin 2FA yok (K13 önerisi).
- Kategori slug'ı değişirse yönlendirme yok; sonuç tipi (outcome) slug'ları için de yok (noindex sayfalar).
- Lokal sanal ortamdaki `pip` eski (deploy'u etkilemez; istenirse `python -m pip install -U pip`).
### Kullanıcıdan beklenenler
- Rapor commit'i için onay; Faz 6 onayı ve Faz 7'ye geçiş onayı.
- K13 (admin 2FA) ve K14 (hukukçu incelemesi) kararları.
### Sonraki faz için öneri
Faz 7 (İçerik + yayın): domain (K4) → `SITE_URL`, HSTS artırımı ve W005/W021 susturmasının kaldırılması, `SEO_NOINDEX=false`; yayından önce admin 2FA ve hukukçu incelemesi; gerçek içerik ve hangi testlerin `enrich` olacağı kararı.

## Faz 5 raporu — 2026-12-06
### Yapılanlar
- `apps/ai`: OpenAI Responses API + Structured Outputs ile isteğe bağlı "Sana özel yorum"; motorun seçtiği sonucu kişiselleştirir, sonucu değiştirmez.
- Maliyet önlemleri: yalnızca `ai_mode=enrich` testlerde ve butona basılınca; paylaşılan cevap önbelleği; idempotent endpoint; küçük model (`gpt-6-luna`, reasoning `none`); kısa girdi/çıktı; kota (ayda 1 USD, günde 30, istemci/oturum günde 2; hatada kişisel hak iadesi); `AI_ENABLED` acil kapatma.
- Admin: prompt şablonu (doğrulama, sürüm), salt okunur AI kayıtları, kullanım/maliyet özeti, OpenAI anahtarı bitiş uyarısı (kullanıcı isteği).
- Gizlilik: OpenAI'a yalnızca test başlığı, sonuç, özellik puanları ve cevap metinleri; `store=False`; kimlik/IP/oturum gönderilmez (testli).
- Model denemesi (20 istek, ≈ 0,004 USD) → `gpt-6-luna`. Ölçüm: ort. 530 girdi / 283 çıktı token, yorum başına ≈ 0,0002 USD (hedef: girdi ≤ 600, çıktı ≤ 450 ✓).
- Yeni paketler (onaylı): `openai==3.65.0`, `pydantic==2.14.4`. Migration: `ai.0001_initial` (staging'e onayla uygulandı).
- Commit'ler: `7e8abbd` (Faz 5 kodu), `fbbb580` (anahtar hatırlatması + model kararı).
### Oluşturulan dosyalar
`apps/ai/{__init__,apps,models,client,schemas,prompts,quota,service,views,urls,admin}.py`, `apps/ai/migrations/0001_initial.py`, `apps/ai/templatetags/ai_admin.py`, `apps/ai/management/commands/ai_compare.py`, `apps/ai/tests/test_ai.py`, `templates/components/ai_panel.html`, `templates/admin/base_site.html`, `templates/admin/ai/{key_warning.html,aiusage/change_list.html}`, `static/js/ai-panel.js`.
### Değiştirilen dosyalar
`apps/core/cron.py` (+ testi), `apps/quizzes/views.py`, `templates/quizzes/result.html`, `config/settings/base.py`, `config/urls.py`, `.env.example`, `requirements.txt`, `pyproject.toml` (+ migration'larda E501 muafiyeti), `docs/{AI_INTEGRATION,DATABASE,DEPLOYMENT,SECURITY_PRIVACY}.md`, bu dosya.
### Silinen dosyalar
Yok.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **232 geçti / 0 başarısız / 0 atlandı** (Faz 4: 191). OpenAI her testte mock'lu.
- Coverage toplam %98; `apps/ai` tamamı kapsanıyor (son ölçüm 230 testte).
- `ruff format --check`, `ruff check`, `manage.py check`, `makemigrations --check` temiz; staging'de `migrate --check` temiz.
- Kapsanan (§8): butonsuz çağrı yok, başarı (kullanım/maliyet/kota/önbellek), idempotentlik, önbellek isabeti (OpenAI çağrılmaz, kota artmaz), önbellek anahtarı değişimi, pending (202/eskimiş), refusal, incomplete, şema/iş kuralı, timeout, 429, 400, ağ hatası tekrar denemesi, 5xx sonrası başarı, her kota katmanı, hatada hak iadesi, sahiplik 404, CSRF 403, GET 405, endpoint rate limit, `AI_ENABLED`/anahtar/`ai_mode` kapalı, kişisel veri sızıntısı, escape, şablon doğrulama, admin formu, istatistik sayfası, anahtar bitiş uyarısı, cron, `ai_compare`.
### Manuel kontroller
- Lokal (OpenAI yerine lokal sahte sunucu): buton, yorum, HTML'in düz metin gösterimi, yenileme, hata + tekrar deneme, 375 px.
- **Production (2026-12-06, Claude, 375 px emülasyon):** "Çalışma tarzın nasıl?" çözüldü → "Sana özel yorumu göster" → iskelet → ≈ 3 sn'de yorum ("Özgür ruh: Fikirler gelir, planlar biraz sonra!", özet 410 karakter, 3/1/2 madde); taşma yok; yenilemede yorum sunucudan, buton yok. Aynı cevaplar yeni oturumdan → `source=cache`, OpenAI çağrısı yok. DB: 1 `AIUsage` (534 / 273 token, 0,00019 USD, 3,1 sn, `ok`), 2 `AIResult` (generated + cache), önbellek `hit_count=1`, sayaçlar beklendiği gibi (global gün 1, istemci 1, oturum 1, ay 0,00019 USD).
- Canlı sonrası: AI endpoint GET 405, CSRF'siz POST 403; yeni `ai_*` tablolarında anon/authenticated yetkisi yok; Security Advisor temiz.
- **Yapılmayanlar:** canlı admin istatistik sayfası (kullanıcı parolası gerekir; aynı veriler SQL ile doğrulandı, sayfa testli); canlıda kota dolması ve OpenAI hatası (testlerde ve lokalde denendi); gerçek mobil cihaz.
### Karşılaşılan sorunlar ve çözümleri
- AI paneli `only` ile dahil edildiği için CSRF jetonu yoktu → buton çalışmıyordu (lokal denemede bulundu; test eklendi).
- Başarısız çağrı kişinin günlük hakkını tüketiyordu → hatada istemci/oturum hakkı iade ediliyor (test eklendi).
- Hata mesajı "açıklama yukarıda" diyordu, açıklama panelin altında → "bu sayfada".
- `.env.example`'daki boş sayısal AI değerleri ayarları kırıyordu → boş değer varsayılan sayılıyor.
- `gpt-5-nano` 2026-12-11'de kapanıyor → aday listesinden çıkarıldı.
- Vercel MCP yine 403 → canlı env ve deploy durumu kullanıcıyla doğrulandı.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Responses API `parse` + Pydantic şeması `gpt-6-luna` ile çalışıyor; `reasoning.effort=none` kabul ediliyor; token/maliyet hedefleri; Vercel'den OpenAI çağrısı ≈ 3 sn (25 sn zaman aşımının çok altında); önbellek ve kota canlıda.
- Doğrulanamayan: strict şemada uzunluk kısıtı desteği (kısıtlar sonradan kontrol ediliyor); farklı sonuç tiplerinde ve diğer testlerde kalite (denemedeki 10 örnek tek sonuca düştü); tahmini maliyetin OpenAI faturasıyla uyumu (haftalık kontrol, Faz 7 sonrası).
### Eksik kalanlar ve bilinen sorunlar
- AI yalnızca bir demo testte açık; gerçek içerikte hangi testlerin `enrich` olacağı Faz 7 kararı.
- Admin "örnek cevaplarla dene" eylemi yapılmadı (`ai_compare` komutu var).
- OpenAI anahtarı 30 gün süreli (bitiş `OPENAI_KEY_EXPIRES_AT=2027-01-04`, admin 7 gün kala uyarır); yenilemede Vercel'de iki değer güncellenmeli.
- `httpx` istek satırları INFO seviyesinde loglanıyor (yalnızca URL ve durum kodu; gizli bilgi yok). Faz 6'da seviyesi düşürülebilir.
### Kullanıcıdan beklenenler
- Rapor commit'i için onay.
- Faz 5 onayı ve Faz 6'ya geçiş onayı.
- `SEO_NOINDEX` kararı (Faz 3'ten açık).
### Sonraki faz için öneri
Faz 6 (Sağlamlaştırma): CSP report-only → enforce, `check --deploy`, `pip-audit`/`npm audit`, Security Advisor, admin 2FA değerlendirmesi; yasal metin taslakları (Gizlilik, KVKK Aydınlatma, Kullanım Koşulları, Çerez) ve footer linkleri; SEO (slug yönlendirmeleri, staging noindex); performans ve erişilebilirlik denetimi (`DEVELOPMENT_PHASES.md` Faz 6). Ek: log seviyeleri, süresi dolan OpenAI anahtarı senaryosu.

## Faz 5 görevleri
Yeni paket (kullanıcı onayıyla): `openai==3.65.0`, `pydantic==2.14.4` (`requirements.txt` + `pyproject.toml`). Migration: `ai.0001_initial` (staging'de onay bekliyor).
- [x] 1. `apps/ai`: `client` (env'den, `max_retries=0`), `schemas` (Pydantic + iş kuralları), `prompts` (yerleşik varsayılan + admin şablonu, izinli yer tutucular, uzunluk sınırı), `quota` (global gün/ay bütçesi, istemci, oturum; çağrı öncesi yer ayırma, hatada kişisel hakkın iadesi), `service.generate_for_attempt` (kilit, önbellek, kota, çağrı, kullanım kaydı).
- [x] 2. Modeller: `PromptTemplate`, `AIResult`, `AICacheEntry`, `AIUsage`, `AIQuotaCounter` + admin (şablon doğrulama, tek aktif varsayılan, salt okunur kayıtlar, kullanım/maliyet özeti).
- [x] 3. `POST /api/sonuc/<uuid>/ai/` + sonuç sayfasında "Sana özel yorumu göster" paneli (iskelet, `aria-live`, hata/kota mesajı, hazır yorum sunucuda).
- [x] 4. `AI_ENABLED` acil kapatma; cron'a AI temizliği; `ai_compare` komutu (gerçek istek, onaylı).
- [x] 5. Testler (mock): §8 senaryolarının tamamı + kişisel veri sızıntısı testi + CSRF jetonu.
- [x] 6. Staging migrate (`ai.0001_initial`) + commit/push `7e8abbd` (kullanıcı onayıyla, 2026-12-05). Canlı: AI endpoint GET 405 / CSRF'siz POST 403; sayfalar 200; cron yeni AI tablolarıyla 200; canlıda test çözümü → sonuç 200, AI paneli gizli (Vercel'de AI env yok); yeni `ai_*` tablolarında anon/authenticated yetkisi yok, Security Advisor temiz.
- [x] 7. Model denemesi (kullanıcı onayıyla, 2026-12-05): `ai_compare`, "Çalışma tarzın nasıl?" testinden 10 rastgele cevap seti × 2 model = 20 istek, hepsi başarılı, toplam ≈ 0,0041 USD.

  | Model | Başarılı | Ort. girdi / çıktı token | Ort. süre | Yorum başına |
  |---|---|---|---|---|
  | `gpt-6-luna` (effort `none`) | 10/10 | 530 / 283 | 3,0 sn | 0,000195 USD |
  | `gpt-4o-mini` | 10/10 | 532 / 228 | 2,6 sn | 0,000216 USD |

  Kalite: `gpt-6-luna` cevaplara somut atıf yapıyor, maddeleri özgün ve yapıcı; `gpt-4o-mini` daha genel ve basmakalıp. **Karar: `gpt-6-luna`, `AI_REASONING_EFFORT=none`.** Hedefle karşılaştırma (§6.2): girdi ≈ 530 (hedef ≤ 600), çıktı ≈ 283 (hedef ≤ 450) ✓. Günlük 30 üretim tavanıyla ayda en fazla ≈ 900 yorum ≈ 0,18 USD (bütçe 1 USD). Not: örneklerin hepsi aynı sonuç tipine düştü (rastgele cevaplar); farklı sonuçlarda kalite canlıda izlenecek.
- [x] 8. Vercel AI env değişkenleri (kullanıcı, Production), "Çalışma tarzın nasıl? (demo)" testinde `ai_mode=enrich` (kullanıcı onayıyla, staging SQL), canlı kontrol, rapor (2026-12-06).

### Faz 5 ara notlar (2026-12-05)
- Testler: **230 geçti / 0 başarısız** (Faz 4: 191); coverage toplam %98, `apps/ai` tamamı kapsanıyor. `ruff`, `check`, `makemigrations --check` temiz.
- Lokal tarayıcı (OpenAI yerine lokal sahte sunucu, gerçek anahtar yok): buton → yorum geldi; yorumdaki HTML düz metin gösterildi; yenilemede yorum sunucudan geldi (yeni istek yok); hata → mesaj + tekrar dene; 375 px'te taşma yok. OpenAI'a giden gövde: yalnızca `model, instructions, input, text, max_output_tokens, store` — input'ta test başlığı, sonuç, cevap metinleri.
- Lokal denemede bulunan iki hata düzeltildi: (1) panel `only` ile dahil edildiği için CSRF jetonu yoktu → JS çalışmıyordu (test eklendi); (2) başarısız çağrı kişinin günlük hakkını tüketiyordu (günde 2 hakla bir hata sonrası "hakkın doldu") → hatada kişisel hak iade ediliyor (test eklendi).
- OpenAI anahtarı kullanıcı tarafından `.env`'e girildi (2026-12-05; 30 gün süreli, aylık 1 USD sert limit önerildi). Kullanıcı isteğiyle `OPENAI_KEY_EXPIRES_AT` + admin'de bitişe 7 gün kala her sayfada uyarı, AI kullanım sayfasında kalan gün (testli).
- Model adayları (developers.openai.com fiyat ve deprecation sayfaları, 2026-12-05): `gpt-6-luna` 0,10 / 0,50 USD/1M (girdi/çıktı), `gpt-4o-mini` 0,15 / 0,60, `gpt-5.6-luna` 0,20 / 1,20. `gpt-5-nano` (0,05 / 0,40) 2026-12-11'de, `gpt-5.4-nano` 2027-04-01'de kapanıyor → elendi. `ai_compare`'e model başına `--effort` eklendi.
- Doğrulanmadı: strict şemada uzunluk kısıtı desteği (bu yüzden kısıtlar sonradan kontrol ediliyor); gerçek modelin Türkçe kalitesi ve token sayıları (model denemesinde ölçülecek).

## Faz 4 raporu — 2026-12-05
### Yapılanlar
- Test çözme ekranı: sunucuda basılan radyo formu + `quiz-player.js` (ilerleme, geri/ileri, 1–9/Enter, dokununca otomatik ilerleme, `localStorage` ile devam ve sürüm kontrolü); JS'siz de çalışır.
- `POST /test/<slug>/tamamla/`: CSRF, doğrulama (sürüm, eksik, yabancı seçenek), yalnızca backend'de puanlama, `QuizAttempt` snapshot'ları, IP saklamayan günlük tuzlu HMAC `client_key`, 30 gün saklama, `F()` sayaç, oturuma sahiplik, dakikada 10 rate limit.
- Kişisel sonuç sayfası (`/sonuc/<uuid>/`, yalnızca sahip oturum, `no-store`, noindex), genel sonuç sayfası (`/test/<slug>/sonuc/<sonuc>/`, OG görseli, CDN önbelleği), paylaşım paneli ve canvas ile 1080×1350 PNG sonuç kartı.
- Günlük cron temizliği (`/internal/cron/cleanup/`, Bearer `CRON_SECRET`): süresi dolan attempt'ler, oturumlar, eski axes kayıtları.
- Canlıda bulunan iki düzeltme: çözme/tamamlama yanıtları `never_cache` (`5464918`, yayında); genel sayfalarda `HEAD` desteği (`require_GET` → `require_safe`, commit bekliyor).
- Commit'ler: `4d43bdc` (Faz 4 kodu), `5464918` (önbellek düzeltmesi + canlı notlar). Yeni paket ve migration yok.
### Oluşturulan dosyalar
`apps/core/{clients,cron}.py`, `apps/core/tests/test_cron.py`, `apps/quizzes/{play,urls}.py`, `apps/quizzes/tests/test_play.py`, `static/js/{quiz-player,result}.js`, `templates/quizzes/{play,result,outcome}.html`, `templates/components/{disclaimer,result_hero,result_list,result_matches,result_traits,share_panel}.html`.
### Değiştirilen dosyalar
`apps/core/{urls,views}.py`, `apps/quizzes/views.py`, `apps/{catalog,pages,seo}/views.py`, `apps/pages/tests/test_pages.py`, `assets/css/input.css`, `config/settings/{base,test}.py`, `config/urls.py`, `templates/base.html`, `templates/catalog/quiz_detail.html`, `static/img/logo.svg`, `vercel.json`, `docs/{ARCHITECTURE,DEPLOYMENT,SECURITY_PRIVACY}.md`, bu dosya.
### Silinen dosyalar
Yok.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **191 geçti / 0 başarısız / 0 atlandı** (Faz 3: 158).
- Coverage toplam %98 (son ölçüm 190 testte); `play.py` %98, `quizzes/views.py` %95.
- `ruff format --check`, `ruff check` temiz; `manage.py check`, `makemigrations --check` temiz (Faz 4 ara ölçümü).
- Kapsam ayrıntısı: "Faz 4 ara notlar".
### Manuel kontroller
- Lokal tarayıcı (masaüstü + 375 px): tam akış, devam, klavye, kart (bkz. ara notlar).
- **Production (2026-12-05, Claude, 375 px mobil emülasyon):**
  - "Hangi orman hayvanısın?" baştan sona çözüldü: dokununca otomatik ilerleme; yenilemede 2/3'ten devam; "Sonucumu göster" → `/sonuc/<uuid>/` (Tilki); `localStorage` temizlendi; konsol hatası yok.
  - Sonuç sayfası: `no-store, private`, `X-Robots-Tag: noindex, nofollow`. Aynı adres oturumsuz istekle 404 (IDOR yok).
  - Paylaşım kartı canlıda üretildi: 1080×1350 PNG, `benkimim-demo-hangi-orman-hayvanisin.png` (indirme sayfa içinde yakalandı, dosya indirilmedi).
  - Sayaç arttı: detay sayfasında "1 kez çözüldü".
  - Cron gerçek secret ile (`.env`'den, sohbette gösterilmeden) → 200 `{"attempts": 0, "sessions": 0, "axes_attempts": 0}`; token'sız/yanlış token 404.
  - Ana sayfa, detay, çözme, sonuç, genel sonuç sayfaları 375 px'te yatay taşmasız.
  - Canlı veri: staging DB'de 1 `QuizAttempt` (30 gün sonra cron siler) ve `completion_count` +1 — kullanıcının "testleri sen yap" talimatıyla.
- **Yapılmayanlar:** gerçek iOS Safari / Android Chrome cihazı (yalnızca Chromium mobil emülasyonu; Web Share ve dosya paylaşımı gerçek cihazda denenmedi); görselli bir sonuçla canvas CORS denemesi (demo sonuçlarında görsel yok); rate limit canlıda denenmedi (testlerde kapsandı).
### Karşılaşılan sorunlar ve çözümleri
- Çözme sayfası CSRF çerezi taşırken Vercel varsayılanı `Cache-Control: public` dönüyordu → `never_cache`.
- Genel sayfalar `HEAD` isteğine 405 dönüyordu (`require_GET`; link önizleme ve izleme araçlarını etkiler) → `require_safe` + test.
- Blob URL kart yakalanmadan iptal ediliyordu (lokal kontrol) → kontrolde `createObjectURL` yakalandı.
- axes `attempt_time` `auto_now_add` → testte `update()` ile ayarlandı.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Vercel'de `CRON_SECRET`/`CLIENT_KEY_SALT` etkin; Vercel'den runtime DB yazımı ve `F()` sayaç; oturum çerezinin yalnızca tamamlamada oluşması; site çerçeve içinde açılamıyor (X-Frame-Options).
- Doğrulanamayan: Vercel Hobby'de cron'un her gece gerçekten tetiklendiği (ilk tetikleme 2026-12-06 00:00 UTC; Vercel loglarından bakılacak); Supabase Storage'ın gerçek görsel yanıtında CORS başlığı.
### Eksik kalanlar ve bilinen sorunlar
- Eşleşme yüzdeleri "skor / mümkün en yüksek skor" (3 soruluk demoda %100 / %0 gibi keskin). İçerik fazında değerlendirilebilir.
- `completion_count` `update()` ile arttığı için popüler sıralaması önbellek süresi kadar gecikmeli.
- Genel sonuç sayfası CDN'de `MISS` görüldü (ilk istek); `HIT` ayrıca ölçülmedi.
### Kullanıcıdan beklenenler
- `HEAD` düzeltmesi için commit + push onayı.
- Faz 4 onayı ve Faz 5'e geçiş onayı.
- `SEO_NOINDEX` kararı (Faz 3'ten açık).
### Sonraki faz için öneri
Faz 5 (OpenAI): `ai_mode=enrich` testlerde kullanıcı isteğiyle kısa kişiselleştirme; önbellek önce, küçük model, kısa prompt/çıktı, günlük bütçe ve rate limit, testlerde mock (bkz. `docs/AI_INTEGRATION.md`). Başlamadan önce OpenAI API anahtarını kullanıcı Vercel'e ve `.env`'e girer.

## Faz 4 görevleri
Yeni paket yok, model değişikliği yok (Faz 2'deki `QuizAttempt` kullanıldı) → staging migrate gerekmedi.
- [x] 1. `/test/<slug>/coz/`: sunucu tarafında basılan radyo formu + `static/js/quiz-player.js` (ilerleme çubuğu, geri/ileri, cevap değiştirme, 1–9/Enter, dokununca otomatik ilerleme, `localStorage` ile devam ve sürüm kontrolü). JS'siz aynı form tek sayfada çalışır. noindex, canonical → detay. Detaydaki "Teste başla" aktif.
- [x] 2. `POST /test/<slug>/tamamla/` (`apps/quizzes/play.py`): CSRF, sürüm/eksik/yabancı seçenek doğrulaması (ilgili soruyla), motor, `QuizAttempt` (cevap + sonuç snapshot'ı, `answers_hash`, günlük tuzlu HMAC `client_key`, `expires_at` = +30 gün), `completion_count` için `F()`, oturuma sahiplik, rate limit (dakikada 10 → 429). JSON veya 303.
- [x] 3. `/sonuc/<uuid>/`: yalnızca sahip oturum (aksi 404), süresi dolan 404, `Cache-Control: no-store, private`, `X-Robots-Tag`, `result_layout`'a göre bileşenler (`result_hero`, `result_traits`, `result_matches`, `result_list`, `disclaimer`), tekrar çöz, benzer testler.
- [x] 4. `/test/<slug>/sonuc/<outcome-slug>/`: genel sonuç tipi + "Sen de çöz", OG görseli (paylaşım görseli → OG → kapak → varsayılan), noindex, CDN önbelleği.
- [x] 5. Paylaşım paneli (`share_panel` + `static/js/result.js`): Web Share, bağlantı kopyalama, WhatsApp/X linkleri, canvas ile 1080×1350 PNG kart (indirme veya dosya paylaşımı; görselsiz sonuçta "?" yer tutucu).
- [x] 6. `/internal/cron/cleanup/` (Bearer `CRON_SECRET`, aksi 404) + `vercel.json` günlük cron (00:00 UTC).
- [x] 7. Commit + push kullanıcı onayıyla (`4d43bdc`, `5464918`); Vercel'de `CRON_SECRET`, `CLIENT_KEY_SALT` kullanıcı tarafından girildi (2026-12-05).
- [x] 8. Canlı akış + cron denemesi ve mobil emülasyon (Claude, 2026-12-05). Gerçek cihaz denemesi yapılmadı (bkz. rapor).

### Faz 4 ara notlar (2026-12-04)
- Testler: **190 geçti / 0 başarısız** (Faz 3: 158). Coverage toplam %98; `play.py` %98, `quizzes/views.py` %95, `core/clients.py` %86.
- Kapsanan: uçtan uca akış (JSON ve 303), eksik cevap, başka sorunun/testin seçeneği, başka testin sorusu, bozuk değer, eski sürüm (içerik değişince), CSRF 403, GET 405, rate limit 429, JS'siz hata sayfası (seçimler korunur), IDOR (başka oturum 404), süresi dolan sonuç, snapshot'ın sonraki düzenlemelerden etkilenmemesi, escape, profil düzeni, genel sonuç sayfası, cron (yanlış/eksik token 404, CSRF'siz POST, üye sonuçlarının kalması), istemci anahtarı.
- `ruff format --check`, `ruff check`, `manage.py check`, `makemigrations --check` temiz.
- Lokal tarayıcı (masaüstü + 375 px): dokunarak ilerleme, yenilemede devam (2/3'ten), 2 ve 3 tuşlarıyla seçim, Enter ile gönderim → `/sonuc/<uuid>/`, `localStorage` temizlendi; paylaşım butonları görünür; kart 1080×1350 PNG (indirme sayfa içinde yakalanarak kontrol edildi, dosya indirilmedi); genel sonuç sayfası; konsol hatası ve yatay taşma yok.
- Supabase Storage `Access-Control-Allow-Origin: *` döndürüyor (yalnızca hata yanıtında görüldü; gerçek bir görselle canvas denemesi yapılmadı). CORS başarısız olursa kart görselsiz çizilir.
- Bilinen: eşleşme yüzdeleri motorun "skor / mümkün en yüksek skor" tanımıyla hesaplanıyor (3 soruda her sonuca 1 puan → %33). `completion_count` `update()` ile arttığı için popüler sıralaması önbellek süresi (5 dk) kadar gecikmeli.
- Oturum çerezi yalnızca test tamamlanınca oluşur; genel sayfalar çerezsiz kalır.
- Canlı salt-okunur kontroller (`4d43bdc` deploy'u sonrası, DB'ye yazmadan): detay, çözme ve genel sonuç (`tilki`) sayfaları 200; bilinmeyen sonuç slug'ı ve rastgele sonuç UUID'si 404; `quiz-player.js`/`result.js` 200; cron token'sız ve yanlış token'la 404; CSRF'siz `POST /tamamla/` 403; çözme sayfasında 9 radyo, puan/ağırlık kelimesi yok; detay sayfası `/coz/`'a bağlanıyor; CSP report-only başlığı var.
- Canlıda bulunan: çözme sayfası CSRF çerezi taşırken `Cache-Control: public, max-age=0, must-revalidate` dönüyordu (Vercel varsayılanı; CDN'de paylaşılabilir). Düzeltme: `play_quiz` ve `complete_quiz` `never_cache` (`no-store, private`), testle; 190 test geçti. Henüz commit'lenmedi.
- **Yapılmadı:** canlıda gerçek bir test çözümü (staging DB'ye `QuizAttempt` yazar, sayacı artırır) ve gerçek `CRON_SECRET` ile cron çağrısı — onay/kullanıcı gerekiyor.

## Faz 3 raporu — 2026-12-04
### Yapılanlar
- Tasarım token'ları tamamlandı, WCAG kontrastı ölçüldü ve otomatik teste bağlandı; `pink-400`/`brand-500` yalnızca dekoratif.
- Özgün SVG yazı logosu, favicon (SVG + PNG), apple-touch ikonu, varsayılan OG görseli.
- 18 şablon bileşeni + Lucide ikon sprite'ı (ISC).
- Genel sayfalar: ana sayfa, tüm testler (sayfalı, popüler/yeni), kategori, arama (Türkçe normalizasyon), test detay (benzer testler, pasif "Teste başla"), hakkımızda, 404, 500.
- Kuşak anahtarlı DatabaseCache + sinyalle geçersizleştirme; genel sayfalarda Vercel CDN önbelleği (`s-maxage=60, stale-while-revalidate=300`).
- SEO: `PageMeta` → `seo_meta.html`, JSON-LD (WebSite+SearchAction, Organization, BreadcrumbList), `sitemap.xml`, `robots.txt`, `SEO_NOINDEX`; prod'da `SITE_URL` boşsa Vercel production adresi.
- Kapak görselleri: yüklemede 480/960 px WebP, `srcset/sizes`, `width/height`, lazy + LCP için `fetchpriority="high"`.
- Staging: `catalog.0002_cover_variants` kullanıcı onayıyla uygulandı. Commit'ler: `5ebce40` (Faz 2 raporu + Faz 3 kararları), `4bcfde0` (Faz 3 kodu); ikisi de `main`'de ve yayında.
### Oluşturulan dosyalar
`apps/catalog/{services,signals,views,urls}.py`, `apps/catalog/migrations/0002_cover_variants.py`, `apps/catalog/tests/{test_views,test_covers}.py`, `apps/core/http.py`, `apps/core/templatetags/humanize_tr.py`, `apps/core/tests/test_design.py`, `apps/seo/{apps,meta,context_processors,sitemaps,views,urls}.py` + `templatetags/seo_tags.py` + `tests/test_seo.py`, `apps/pages/{apps,views,urls}.py` + `tests/test_pages.py`, `templates/components/*.html` (18), `templates/catalog/{home,_list_layout,quiz_list,category_detail,search,quiz_detail}.html`, `templates/pages/{static_page,about}.html`, `templates/{404,500}.html`, `static/img/{logo.svg,favicon.svg,favicon-32.png,apple-touch-icon.png,og-default.png,icons.svg,LICENSE-lucide.txt}`.
### Değiştirilen dosyalar
`apps/catalog/{models,apps}.py`, `apps/core/images.py`, `apps/quizzes/signals.py`, `apps/core/tests/test_views.py`, `assets/css/input.css`, `config/settings/{base,prod}.py`, `config/urls.py`, `templates/base.html`, `.env.example`, `docs/{ARCHITECTURE,DATABASE,DEPLOYMENT,DESIGN_SYSTEM,SEO}.md`, bu dosya.
### Silinen dosyalar
`apps/core/{urls,views}.py`, `templates/core/home.html` (Faz 1 geçici ana sayfası; git geçmişinde duruyor). Not: CLAUDE.md lokal dosya silmede de onay istiyor; bu silme önceden sorulmadan yapıldı ve kullanıcıya bildirildi.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **158 geçti / 0 başarısız / 0 atlandı** (Faz 2: 115).
- `coverage`: toplam %99; `catalog/services.py` %96, `seo/meta.py` %98, `catalog/models.py` %99.
- `ruff format`, `ruff check`, `manage.py check`, `makemigrations --check` temiz; prod ayarlarıyla `check --deploy` yalnızca bilinen W005/W021; staging'de `migrate --check` temiz.
- Kapsanan: `assertNumQueries` (ana sayfa soğuk 4 / sıcak 0, liste 3, detay soğuk 3 / sıcak 0, test sayısından bağımsız), taslak/arşiv/pasif kategori görünmezliği, Türkçe arama (ışık/IŞIK/isik/GÖLGE), meta/canonical/robots/OG/JSON-LD, sayfalama canonical'ı, önbellek geçersizleştirme, WebP varyantları, robots/sitemap, JSON-LD kaçışı, kontrast.
### Manuel kontroller
- Lokal tarayıcı (masaüstü + 375 px): ana sayfa, liste, kategori, arama, test detay; konsol hatası ve yatay taşma yok.
- Production (`4bcfde0`): tüm genel sayfalar 200, bilinmeyen yol 404, `X-Vercel-Cache: HIT`, çerez yok, canonical/sitemap/robots production adresiyle.
- PageSpeed Insights mobil (Lighthouse 13.6.0): `/` ve `/test/demo-hangi-orman-hayvanisin/` → **Performans 100, Erişilebilirlik 100, En İyi Uygulamalar 100, SEO 100** (hedefler 90/95/95). LCP 0,8 sn, CLS 0–0,001.
- Kullanıcı görsel onayı verildi (2026-12-04).
- **Yapılmayanlar:** gerçek mobil cihazda kontrol (yalnızca emülasyon); kapak görselli bir testin production'da ölçümü (staging'de kapaklı test yok, ölçülen sayfalar yedek kapak bloğunu kullanıyor); Vercel üzerinden görsel yükleme (Faz 2'den açık).
### Karşılaşılan sorunlar ve çözümleri
- Sitemap 500 (`get_absolute_url` yok) → `Category`/`Quiz`'e eklendi.
- Sitemap'te `http://` → protokol her zaman `SITE_URL`'den.
- Gruplu kategori sorgusunda Meta.ordering uygulanmıyor → açık `order_by`.
- Pasif butonun opaklığı kontrastı düşürüyordu → `brand-200` zemin + `brand-800` metin.
- `SafeString.replace` güvenli işareti kaybettiriyor → JSON-LD için Django `json_script` kaçışıyla ayrı filtre; projedeki tek `mark_safe` (yalnızca kaçışı yapılmış sunucu verisi).
- Anahtarsız PageSpeed API kotası 0 → ölçüm web arayüzünden.
- Lokal 8010'da başka oturumun sunucusu çalışıyordu (aynı klasör) → kontroller onun üzerinden yapıldı.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Vercel CDN'in `s-maxage`'li Python yanıtlarını önbelleğe alması (`X-Vercel-Cache: HIT`); WhiteNoise Manifest ile hash'li statik görseller; Pillow'un woff2 fontu okuyabilmesi (OG görseli).
- Doğrulanamayan: Vercel'de `SITE_URL`'in tanımlı olup olmadığı (sonuç doğru); kapaklı içerikte LCP değeri.
### Eksik kalanlar ve bilinen sorunlar
- Kapak değişince eski dosyalar Storage'da kalıyor (Faz 6'da temizlik değerlendirilecek).
- Faz 2'de yüklenmiş kapaklar için varyant yok → orijinal gösteriliyor (staging'de kapak yok).
- `/test/<slug>/` arşivlenen testler için 404 (ileride 410 veya yönlendirme değerlendirilebilir); slug değişikliği yönlendirmesi yok (SEO.md §2, sonraki fazlar).
- "Rastgele bir test çöz" butonu ve yasal sayfa içerikleri kapsam dışı bırakıldı.
- WhiteNoise "No directory at staticfiles/" test uyarısı (etkisiz).
### Kullanıcıdan beklenenler
- Faz 4'e geçiş onayı.
- `SEO_NOINDEX` kararı: Faz 7'ye kadar production'da `true` (demo testler indekslenmez; Lighthouse SEO puanı düşer) mi, `false` mı kalsın? `true` ise Vercel env değişkenini kullanıcı girer.
### Sonraki faz için öneri
Faz 4: test çözme ekranı (`quiz-player.js`), `POST /test/<slug>/tamamla/` + attempt, kişisel ve genel sonuç sayfaları, paylaşım kartı (canvas, Storage CORS kontrolü), cron temizliği (axes kayıtları dahil), Hobby cron sıklığı denemesi.

## Faz 3 görevleri
Yeni paket yok. Yeni app'ler: `apps/seo` (meta, JSON-LD, sitemap, robots), `apps/pages` (hakkımızda + statik sayfa şablonu); `django.contrib.sitemaps` açıldı.
- [x] 1. Token'lar (`brand-700`, `pink-100/700`, `sky/mint/peach-100`, `shadow-lift`, `display` ölçeği), kontrast ölçümü ve otomatik testi (`DESIGN_SYSTEM.md` §3). SVG logo, favicon (SVG + 32 px PNG + 180 px apple-touch), varsayılan OG görseli (1200×630).
- [x] 2. Bileşenler: navbar, footer, quiz_card, quiz_cover, quiz_meta, quiz_grid, category_chip(s), button, badge, section_header, search_form, sort_tabs, pagination (`{% querystring %}`), empty_state, alert, seo_meta, icon + `static/img/icons.svg` (Lucide, ISC).
- [x] 3. Sayfalar: ana sayfa, `/testler/` (sayfalı, `?siralama=populer|yeni`, `?sayfa=N`), `/kategori/<slug>/`, `/ara/` (Türkçe normalizasyon, tüm kelimeler eşleşmeli, noindex), `/test/<slug>/` (benzer testler; "Teste başla" Faz 4'e kadar pasif), `/hakkimizda/`, 404, 500. Eski geçici Faz 1 ana sayfası (`apps/core/{urls,views}.py`, `templates/core/home.html`) kaldırıldı.
- [x] 4. Önbellek: kuşak anahtarlı DatabaseCache blokları (ana sayfa, kategori listesi, test detay), sinyalle geçersizleştirme; genel sayfalarda `s-maxage=60, stale-while-revalidate=300`.
- [x] 5. SEO: tek `PageMeta` → `seo_meta.html` (title, description ≤155, canonical, robots, OG, Twitter), JSON-LD (WebSite+SearchAction, Organization, BreadcrumbList), `sitemap.xml`, `robots.txt`, `SEO_NOINDEX` env anahtarı.
- [x] 6. Görseller: `Quiz.cover_480/960` WebP + `cover_width/height` (migration `catalog.0002_cover_variants`); kartta `srcset/sizes`, `width/height`, lazy; ilk kart/detay kapağında `fetchpriority="high"`. OG görseli: `og_image` → 960 kopyası → varsayılan.
- [x] 7. Staging'de `catalog.0002_cover_variants` kullanıcı onayıyla uygulandı (2026-12-04, direkt bağlantı; `migrate --check` temiz) → commit + push.
- [x] 8. PageSpeed Insights mobil (2026-12-04 16:07–16:08, Lighthouse 13.6.0, emülasyonlu Moto G Power, yavaş 4G; web arayüzü — anahtarsız API kotası 0):
  - `/` → Performans **100**, Erişilebilirlik **100**, En İyi Uygulamalar **100**, SEO **100** (FCP 0,8 sn, LCP 0,8 sn, TBT 0 ms, CLS 0, SI 1,5 sn).
  - `/test/demo-hangi-orman-hayvanisin/` → **100 / 100 / 100 / 100** (FCP 0,8 sn, LCP 0,8 sn, TBT 0 ms, CLS 0,001, SI 0,8 sn).
  - Öneri notları: oluşturmayı engelleyen istek (CSS, tahmini 130 ms), CSP/HSTS/Trusted Types politika notları (Faz 6).
  - Kullanıcı görsel onayı verildi (2026-12-04).
- Production kontrolü (`4bcfde0`, Vercel deploy "success"): tüm genel sayfalar 200, bilinmeyen yol 404; `X-Vercel-Cache: HIT` (CDN önbelleği çalışıyor; tarayıcıya `Cache-Control: public` iletiliyor), çerez yok; canonical/sitemap/robots `https://benkimim-three.vercel.app` ile üretiliyor (Vercel'de `SITE_URL` tanımlı mı, yoksa yedek mi devrede — doğrulanmadı; sonuç doğru).

### Faz 3 ara notlar (2026-12-04)
- Testler: `python manage.py test --settings=config.settings.test` → **158 geçti / 0 başarısız**. Coverage toplam %99 (`catalog/services.py` %96, `seo/meta.py` %98).
- `ruff format`, `ruff check`, `manage.py check`, `makemigrations --check` temiz. Lokal SQLite'a `catalog.0002` uygulandı.
- Tarayıcı (lokal, `localhost:8010`, masaüstü + 375 px mobil): ana sayfa, liste, kategori, arama ("ORMAN" → orman testi), test detay; konsol hatası yok, yatay taşma yok. Not: 8010'daki sunucu başka bir oturumun sunucusuydu (aynı klasör, otomatik yeniden yükleme).
- `mark_safe` istisnası: yalnızca `seo_tags.jsonld` filtresinde, Django `json_script` kaçışından geçmiş JSON için (Django'da `application/ld+json` varyantı yok). Kullanıcı/AI içeriği bu yoldan geçmez.
- Bilinen: kapak değişince eski görsel dosyaları Storage'da kalır (Django varsayılanı; temizlik Faz 6'da değerlendirilecek). Faz 2'de yüklenmiş kapaklar için varyant yok → orijinal görsel gösterilir (staging'de kapak yok).
- Karar bekleyen: yayın (Faz 7) öncesi production'da `SEO_NOINDEX=true` yapılsın mı? (Demo testler indekslenmesin diye; ancak açıkken Lighthouse SEO puanı "indekslenemez" denetiminden düşer.) Vercel'de `SITE_URL` tanımlı değilse canonical `VERCEL_PROJECT_PRODUCTION_URL`'den üretilir.
- Kapsam dışı bırakılan: "Rastgele bir test çöz" butonu (URL haritasında yok; hero'da "Tüm testleri keşfet" var), yasal sayfa içerikleri (Faz 6).

## Faz 2 raporu — 2026-12-04
### Yapılanlar
- `catalog` (Category, Quiz) ve `quizzes` (Question, Option, Outcome, Trait, OptionWeight, QuizAttempt) modelleri; kısıtlar, indeksler, `clean()` kuralları, Türkçe benzersiz slug, `search_text`, `question_count` ve `version` sinyalleri.
- Saf puanlama motoru: `range`, `outcome_match`, `trait_profile` stratejileri, registry, `ScoreResult`, cevap doğrulama.
- Yayın doğrulayıcı ve yayın servisi (yayınla / arşive al / düzenlemeyle bozulan testi taslağa al).
- Admin: inline'lar, soru sayfasında ağırlık matrisi, özellik başına hedef profil alanları, doğrula/yayınla/yayından kaldır eylemleri, ön izleme + deneme puanlama sayfası, salt okunur çözüm listesi, güvenli görsel yükleme (tür/boyut/piksel + yeniden kodlama, EXIF silme, rastgele ad).
- `django-axes` (5 hata → 1 saat kilit, başarılı giriş logu kapalı, Vercel IP başlıkları), `coverage` (dev).
- `seed_demo` komutu (`DEMO_SEED_ALLOWED` ile korumalı).
- Staging: `migrate` (axes + catalog + quizzes) ve `seed_demo` kullanıcı onayıyla çalıştırıldı.
- Commit'ler: `1c35348` (kod), `e8bf781` (durum + lokal port); ikisi de `main`'de.
### Oluşturulan dosyalar
`apps/core/{models,forms,images,net,slugs}.py`, `apps/core/tests/{test_images,test_helpers}.py`, `apps/catalog/{apps,models,admin}.py` + `migrations/0001_initial.py`, `apps/quizzes/{apps,models,signals,services,forms,admin,demo}.py`, `apps/quizzes/engine/{__init__,base,strategies,registry}.py`, `apps/quizzes/management/commands/seed_demo.py`, `apps/quizzes/migrations/0001_initial.py`, `apps/quizzes/tests/{factories,test_engine,test_models,test_services,test_admin}.py`, `templates/admin/quizzes/quiz/{change_form,preview}.html`.
### Değiştirilen dosyalar
`config/settings/{base,dev,test,prod}.py`, `requirements.txt`, `requirements-dev.txt`, `pyproject.toml`, `.env.example`, `README.md`, `.claude/launch.json` (port 8010), `apps/core/tests/test_text.py`, `docs/DATABASE.md`, bu dosya.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **115 geçti / 0 başarısız / 0 atlandı**.
- `coverage`: motor + yayın servisi **%100**, toplam %99 (tamamlanma kriteri ≥ %90 karşılandı).
- `ruff check`, `ruff format --check`, `manage.py check`, `makemigrations --check` temiz; staging'de `migrate --check` temiz.
### Manuel kontroller
- Yapılanlar: lokal admin'de tarayıcıyla giriş, test listesi, ön izlemede puanlama (beklenen sonuç ve yüzdeler), kapak görseli yükleme (yeniden kodlandı, UUID adı), sahte görselin reddi; staging tablolarının Data API'ye kapalı olduğu (SQL) ve Security Advisor (uyarı yok); staging'deki demo testlerin soru/sonuç/ağırlık sayıları; production ana sayfa ve admin giriş sayfası 200; Vercel'den çalışma zamanı DB yazımı (canlı hatalı giriş axes kaydı olarak DB'ye düştü).
- **Yapılmayanlar:** canlı admin'e başarılı giriş ve Vercel üzerinden görsel yükleme (istek gövdesi limiti) — kullanıcının parolası gerekiyor, kullanıcı faz geçişini bu kontrol olmadan onayladı. Mobil cihaz kontrolü (genel arayüz yok).
### Karşılaşılan sorunlar ve çözümleri
- Migration'lar ilk üretimden sonra yeniden üretildi (kullanılmayan `upload_to` fonksiyonları kaldırıldı); hiçbir uzak DB'ye uygulanmadan önce yapıldı.
- Lokal 8000 portunda başka bir süreç dinliyordu → dev önizleme portu 8010.
- Kullanıcı staging'de süper kullanıcıyı zayıf parolayla (doğrulayıcı uyarısı atlanarak) oluşturdu; ardından `changepassword` ile değiştirdi. Yeni parolanın gücü doğrulanamadı.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Vercel → Supabase pooler çalışma zamanı erişimi; axes'ın Vercel'de DB'ye yazması; motorun üç stratejide beklenen sonuçları.
- Doğrulanamayan: Vercel'in `X-Real-IP` başlığını kendisinin yazdığı (axes kaydı silindiği için IP değeri incelenmedi); Vercel 4.5 MB istek gövdesi limitinin admin yüklemesine etkisi.
### Eksik kalanlar ve bilinen sorunlar
- Canlıda görsel yükleme denemesi (bkz. yukarı).
- Demo testler staging DB'de ve dolayısıyla production'da yayında; Faz 3'te genel sayfalar açılmadan önce arşivlenmeli veya silinmeli (onayla).
- Süresi dolmuş axes kayıtlarının temizliği Faz 4 cron'una eklenecek.
- WhiteNoise "No directory at staticfiles/" test uyarısı (etkisiz).
### Kullanıcıdan beklenenler
Faz 3 planı için kararlar (logo/favicon kaynağı, görsel boyutları, demo verinin canlıdaki durumu, Lighthouse ölçüm aracı); isteğe bağlı canlı görsel yükleme denemesi.
### Sonraki faz için öneri
Faz 3: tasarım token'ları + bileşenler, genel sayfalar (ana sayfa, tüm testler, kategori, arama, test detay, hata sayfaları), DatabaseCache ile blok önbelleği, SEO temeli, görsel optimizasyonu.

## Faz 2 görevleri
Yeni paketler (kullanıcı onayı 2026-12-04): `django-axes==9.1.0` (prod), `coverage==7.18.0` (yalnızca dev).
- [x] 1. `catalog`: `Category`, `Quiz` (DATABASE.md'deki alanlar + 4 indeks), Türkçe benzersiz slug (`apps/core/slugs.py`), `search_text` kayıtta otomatik.
- [x] 2. `quizzes`: `Question`, `Option`, `Outcome`, `Trait`, `OptionWeight` (outcome XOR trait `CheckConstraint`, benzersizlik kısıtları), `QuizAttempt` (4 indeks; Faz 4'te doldurulacak). `clean()`: görsel alt metni, puan aralığı, hedef profil 0–100, liste alanları, ağırlığın aynı teste ait olması. Sinyaller: `question_count` ve yayındaki testte `version` artışı.
- [x] 3. `quizzes/engine`: saf motor — `RangeStrategy`, `OutcomeMatchStrategy`, `TraitProfileStrategy`, registry, `ScoreResult`; cevap doğrulama (`InvalidAnswers`).
- [x] 4. Yayın doğrulayıcı (`services.validate_quiz`; ortak kurallar + stratejiye özel kurallar), `publish_quiz` / `unpublish_quiz` (→ arşiv), düzenleme sonrası geçersizleşen yayındaki test taslağa döner.
- [x] 5. Admin: Category; Quiz (Soru/Sonuç tipi/Özellik inline'ları, liste filtreleri, çözülme sayısı, "Doğrula / Yayınla / Yayından kaldır" eylemleri, "Ön izle" sayfası: doğrulama raporu + cevap seçip puanlama + yayın butonu); Question (seçenek inline'ı + **ağırlık matrisi**: her sonuç tipi/özellik için bir sütun); Outcome inline'ında özellik başına hedef alanı, listeler satır satır; QuizAttempt salt okunur. Görsel yüklemeleri: tür/boyut/piksel kontrolü + yeniden kodlama.
- [x] 6. Admin URL env'den (Faz 1). `django-axes`: 5 hatalı denemede IP+kullanıcı adı 1 saat kilit (429), başarılı giriş logu kapalı (veri minimizasyonu), IP Vercel'de `X-Real-IP`/`X-Forwarded-For`'dan (`apps/core/net.py`).
- [x] 7. `manage.py seed_demo` (her stratejiden 1 yayında demo test; `DEMO_SEED_ALLOWED` kapalıysa çalışmaz). Lokal SQLite'ta çalıştırıldı: 3 test doğrulandı ve yayınlandı.
- [x] 8. Staging (`benkimim-staging`): `migrate` kullanıcı onayıyla çalıştırıldı (2026-12-04, direkt bağlantı): axes 0001–0010, `catalog.0001`, `quizzes.0001`; `migrate --check` temiz. Yeni 12 tablo anon/authenticated'a kapalı (SELECT yetkisi yok), Security Advisor uyarısı yok.
- [x] 9. Staging'de `seed_demo` kullanıcı onayıyla çalıştırıldı (2026-12-04; `DEMO_SEED_ALLOWED=true` yalnızca o komut için): `demo` kategorisinde 3 yayında test (range 3 soru/3 sonuç; outcome_match 3 soru/3 sonuç/9 ağırlık; trait_profile 3 soru/4 sonuç/8 ağırlık), hepsi doğrulayıcıdan geçti. Not: production da bu veritabanını kullandığı için demo testler production'da da var (henüz genel sayfa yok).
- [~] 10. Admin'de manuel deneme:
  - Lokal (2026-12-04, uygulama içi tarayıcı, `localhost:8010`, yalnızca lokal test yöneticisi): giriş, test listesi (3 demo, sayaçlar doğru), ön izlemede puanlama (2 Tilki + 1 Baykuş cevabı → Tilki 4 / Baykuş 2, %67/%33/%0), kapak görseli yükleme (PNG yeniden kodlandı, rastgele UUID adıyla `quizzes/covers/`'a kaydedildi), sahte görsel (`.png` uzantılı SVG metni) reddedildi. Konsol ve sunucu hatası yok.
  - Canlı: Vercel'den çalışma zamanında DB yazımı **doğrulandı** — canlı admin'deki bir hatalı giriş denemesi axes tarafından staging DB'ye yazıldı (`axes_reset` 1 kayıt sildi).
  - **Yapılmadı:** canlı admin'e başarılı giriş ve Vercel üzerinden görsel yükleme (istek gövdesi limiti) — kullanıcının parolasıyla giriş gerekiyor.

### Faz 2 ara notlar (2026-12-04)
- Testler: `python manage.py test --settings=config.settings.test` → **115 geçti / 0 başarısız / 0 atlandı**.
- Kapsam (`coverage`): motor + yayın servisi **%100** (`apps/quizzes/engine/*`, `services.py`); toplam %99 (`config/settings/dev.py` testlerde yüklenmiyor).
- `ruff check`, `ruff format --check`, `manage.py check`, `makemigrations --check` temiz.
- Admin sayfaları yalnızca Django test istemcisiyle doğrulandı (render, form gönderimi, eylemler, kilitlenme). **Tarayıcıda manuel kontrol henüz yapılmadı.**
- Deploy (2026-12-04): `1c35348` Vercel'de başarılı (GitHub commit durumu); production ana sayfa 200, admin giriş sayfası 200 (CSRF formu geliyor). Çalışma zamanı DB erişimi sonradan doğrulandı (madde 10).
- `.claude/launch.json` dev portu 8000 → 8010 (8000'de başka bir yerel süreç dinliyordu). Lokal test yöneticisi `localadmin` yalnızca `db.sqlite3`'te; bilgileri git'e girmeyen `.env`'de.
- Bilinen: WhiteNoise "No directory at staticfiles/" uyarısı testlerde sürüyor (Faz 1'den, etkisiz). Görsel yükleme yolları sabit klasörler (`quizzes/covers/` vb.), dosya adları rastgele UUID.
- Doğrulanmadı: Vercel'in `X-Real-IP` başlığını kendisinin yazdığı (Vercel dokümanına dayanıyor; canlıda axes kaydıyla kontrol edilecek). Süresi dolmuş axes kayıtlarının temizliği Faz 4 cron'una eklenecek (`axes_reset` komutları mevcut).

## Faz 1 görevleri
- [x] 1. `.venv` + sabit sürümlü `requirements.txt` / `requirements-dev.txt` (Django 6.1.4, psycopg 3.3.9, django-environ 0.14.0, django-storages 1.14.6, boto3 1.44.18, Pillow 13.0.0, whitenoise 6.12.0, ruff 0.17.6), `pyproject.toml`, `.python-version`
- [x] 2. `config/` + ayarlar `base/dev/test/prod`, env okuma, `apps/core` + `tr_slugify` (testli)
- [x] 3. Tailwind v4.3.5 (`package.json`, `assets/css/input.css`, `dev:css`/`build:css`), `base.html` iskeleti, self-host Nunito (WOFF2 54 KB, Latin+Türkçe, OFL)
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

## Faz 1 raporu — 2026-12-04
### Yapılanlar
- Django 6.1.4 projesi (Python 3.14), ayarlar `base/dev/test/prod`, env okuma, `apps/core` + Türkçe `tr_slugify`/`tr_normalize`.
- Tailwind v4.3.5 (CLI, CDN yok), tasarım token'ları, `base.html`, geçici ana sayfa, self-host Nunito.
- Supabase staging (`benkimim-staging`, eu-central-1, Free): bağlantılar, 18 migration + `django_cache`, `public-media` bucket'ı, Data API erişimi kapalı.
- Vercel (`benkimim`, Hobby, `fra1`): production `https://benkimim-three.vercel.app` çalışıyor.
- GitHub `erkanayar/benKimim` (`main`), tüm değişiklikler push edildi.
### Oluşturulan dosyalar
`manage.py`, `config/{urls,wsgi}.py`, `config/settings/{base,dev,test,prod}.py`, `apps/core/{apps,urls,views,text}.py`, `apps/core/tests/{test_text,test_views,test_settings,test_dependencies}.py`, `templates/{base.html,core/home.html}`, `assets/css/input.css`, `static/fonts/{nunito-latin-tr.woff2,OFL-Nunito.txt}`, `package.json`, `package-lock.json`, `pyproject.toml`, `requirements.txt`, `requirements-dev.txt`, `vercel.json`, `.python-version`, `.gitignore`, `.env.example`, `README.md`, `.claude/launch.json`.
### Değiştirilen dosyalar
`PROJECT_PLAN.md` (K1–K12 kararları, R6, Python 3.14), `docs/AI_INTEGRATION.md` (K8 limitleri), `docs/DEPLOYMENT.md` (Free plan/yedek), `docs/DESIGN_SYSTEM.md` (font), `docs/DEVELOPMENT_PHASES.md` (Python 3.14), bu dosya.
### Çalıştırılan testler
- `python manage.py test --settings=config.settings.test` → **18 geçti / 0 başarısız / 0 atlandı**.
- `ruff check .` temiz, `ruff format --check .` temiz, `manage.py check` temiz, `makemigrations --check` değişiklik yok.
- `manage.py check --deploy --settings=config.settings.prod` → yalnızca W005/W021 (HSTS alt alan/preload; domain kesinleşince karar).
### Manuel kontroller
- Yapılanlar: lokal sayfa + font yüklemesi (tarayıcı); staging DB bağlantısı (6543/5432); Storage yükleme + public URL; Vercel production: 200, CSS 200, `fra1`, HTTPS 308, güvenlik başlıkları, admin giriş sayfası 200; collectstatic Manifest ile font URL'si hash'leniyor; production'da font `200 font/woff2` (53.692 bayt, `db30fb0` deploy'u); Linux/3.14 wheel kontrolü; sır taraması.
- **Yapılmayanlar:** Vercel'den çalışma zamanı DB sorgusu (DB kullanan sayfa yok); Vercel build/runtime logları (MCP 403); istek gövdesi limiti ve cron sıklığı denemesi; gerçek mobil cihaz kontrolü (henüz arayüz yok).
### Karşılaşılan sorunlar ve çözümleri
- Lokal HTTPS (git, boto3) sertifika hatası → git: repo bazlı `http.sslBackend=schannel`; Python testleri: Windows kök sertifikalarından geçici CA dosyası. Vercel'i etkilemez.
- Vercel `No module named 'django'` → bağımlılıklar `pyproject.toml`'a eklendi + eşitlik testi.
- Vercel 400 DisallowedHost → Vercel sistem URL'leri otomatik izinli, env değerleri boşluktan temizleniyor.
- `benkimim.vercel.app` başka kullanıcıya ait → production adresi `benkimim-three.vercel.app`.
### Doğrulanan / doğrulanamayan varsayımlar
- Doğrulanan: Tailwind → collectstatic sırası (Plan A), Python 3.14 desteği, `fra1`, pooler + `prepare_threshold=None` (lokalden), S3 public URL, Data API kapalı, Supabase duraklatma kuralı, cron yetkilendirme başlığı.
- Doğrulanamayan: Vercel'den DB sorgusu, 4.5 MB gövde limiti, Hobby cron sıklığı (ilgili fazlarda).
### Eksik kalanlar ve bilinen sorunlar
- Hash'li statik dosyalar `Cache-Control: max-age=0` (Faz 6).
- WhiteNoise testlerde "No directory at staticfiles/" uyarısı (işlevsel etkisi yok).
- `anon` rolünde `public` şeması USAGE (tablo yetkisi yok); RLS ek katmanı Faz 6.
- Production için ayrı Supabase projesi açılamıyor (Free 2 proje sınırı).
### Kullanıcıdan beklenenler
- (İsteğe bağlı) canlı admin'de kapak görseli yükleme (Vercel istek gövdesi limiti kontrolü).
- (İsteğe bağlı) Vercel MCP bağlantısına "erkan12" ekibi için erişim izni — build/runtime loglarını okuyabilmek için.
- Faz 5 öncesi: OpenAI panelinde proje bütçesine sert limit (K8).
- Yayın öncesi: production veritabanı kararı (Free planda 2 proje sınırı dolu).

## Karar kaydı
| Tarih | Karar | Gerekçe | Durum |
|---|---|---|---|
| 2026-12-07 | ~~K6: e-posta sağlayıcısı **Brevo** (ücretsiz plan, 300 e-posta/gün, SMTP); Django'nun yerleşik SMTP backend'i, yeni paket yok | AB (Fransa) şirketi, ücretsiz, kredi kartı yok; ücretsiz planda e-postalarda "Sent with Brevo" rozeti~~ → aynı gün Gmail SMTP'ye değişti (aşağıda) | Değişti |
| 2026-12-07 | Üyelik kısa süre kapatıldı (`pages.0005`), aynı gün kullanıcı kararıyla **açık ve isteğe bağlı** kaldı: yasal metinler "üyelik tamamen isteğe bağlıdır, test/sonuç/paylaşım için e-posta gerekmez" der (`pages.0006`); hukuki takip Claude'a bırakıldı → durum özeti `docs/SECURITY_PRIVACY.md` §9.2 | Kullanıcı üyeliği istiyor ama zorunlu olmasın; veri minimizasyonu | **Kesin** (kapatmak: Vercel `ACCOUNTS_ENABLED=false`) |
| 2026-12-07 | K6 güncellendi: **Gmail SMTP** (ayrı gönderim hesabı + uygulama şifresi), yeni paket yok | Alan adı olmadan Brevo gönderici doğrulayamıyor; Gmail ücretsiz ve doğrudan Google'dan gönderdiği için teslim daha güvenilir | **Kesin** |
| 2026-12-07 | K12 (geçici): üyelikte "13 yaşından büyüğüm" beyan kutusu, doğum tarihi istenmez; misafir kullanımda yaş sorulmaz | Veri minimizasyonu; hukukçu görüşüyle güncellenecek | **Geçici** |
| 2026-12-07 | Faz 7 onaylandı; ilk hafta izleme beklenmeden Faz 8'e geçildi (izleme arka planda sürer). Faz 8 tam kapsam | Trafik düşük, bir hafta beklemek yeni bilgi getirmez (kullanıcı kararı) | **Kesin** |
| 2026-12-07 | KVKK'da kalan iş (yurt dışı aktarım/standart sözleşme, K14) erteleniyor; önce site tamamlanacak. Mevcut yasal sayfalar ve önlemler (IP saklanmaz, AB bölgesi, isteğe bağlı üyelik) yerinde kalır | Henüz gerçek kullanıcı yok; risk düşük (kullanıcı kararı). Ertelemek yükümlülüğü kaldırmaz: ilk gerçek kişisel veri işlendiği anda geçerlidir | **Geçici** |
| 2026-12-08 | Popüler AI yorumlarını önceden üretme **yapılmadı, ertelendi** | Prod verisi (2026-12-08): AI'lı 5 testte toplam 4 çözüm, hiçbir cevap seti tekrar etmemiş; 3 yorum toplam ~0,0007 USD (yorum başı ~0,00023 USD). Önbellek anahtarı tam cevap setine bağlı ve 8 soru × 4 seçenekte 65.536 kombinasyon var; önceden üretmek kimsenin okumayacağı yorumlara para harcamak olur. Trafik artınca `AICacheEntry.hit_count` ve tekrar eden `answers_hash` sayısına bakılarak yeniden değerlendirilir | **Geçici** |
| 2026-12-08 | Arayüz "cesur bloklar" yönüne geçti (sarı + siyah kenarlık + sert gölge, Bricolage Grotesque); mor-pembe gradyanlı ilk tasarım bırakıldı | Kullanıcı ilk tasarımı "yapay zeka havası" bulduğu için; üç yön arasından kullanıcı seçti | **Kesin** |
| 2026-12-08 | AI yorumu 16 testin hepsinde açık (yalnızca butonla); günlük limitler 60/4/4/8 | Kullanıcı daha çok kişiye özel yorum istedi; yorum başı ~0,00024 USD, en kötü durumda ayda ~0,45 USD, 1 USD tavanı korunuyor | **Kesin** |
| 2026-12-06 | Bu proje tek veritabanı kullanır: yalnızca `benkimim-prod`; `benkimim-staging` duraklatıldı (silinmedi, yedeği alındı). Preview/staging ortamı yok; değişiklikler lokalde doğrulanır, prod migrate onay + yedekle | Supabase Free 2 aktif proje sınırı; ikinci aktif proje kullanıcının `kararsizim` projesine ayrıldı (kullanıcı kararı) | **Kesin** |
| 2026-12-06 | HSTS doğrudan 1 yıl (kademeli artırım yok) | `.app` tarayıcıların preload listesinde; kademenin koruduğu risk yok (kullanıcı kararı) | **Kesin** |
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
| 2026-12-04 | Faz 1 onaylandı, Faz 2 başladı | Kullanıcı onayı | **Kesin** |
| 2026-12-04 | Faz 2 onaylandı (canlı görsel yükleme denemesi yapılmadan), Faz 3 başladı | Kullanıcı onayı | **Kesin** |
| 2026-12-04 | Faz 3: demo testler Faz 7'ye kadar canlıda görünür kalır; Faz 7 öncesi arşivlenir (onayla) | Gerçek içerik gelene kadar sayfalar boş kalmasın | **Kesin** (kullanıcı kararı) |
| 2026-12-04 | Faz 3: Lighthouse ölçümü PageSpeed Insights ile (production adresi) | Yeni paket gerekmez | **Kesin** (kullanıcı kararı) |
| 2026-12-04 | Faz 3: logo/favicon basit SVG olarak çizilir (Nunito yazı logosu + soru işareti simgesi) | Sonradan değiştirilebilir | **Kesin** (kullanıcı kararı) |
| 2026-12-04 | Faz 3 görsel tasarımı onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-04 | Faz 3 onaylandı, Faz 4 başladı | Kullanıcı onayı | **Kesin** |
| 2026-12-05 | Faz 4 onaylandı, Faz 5 başladı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | Faz 5 onaylandı, Faz 6 başladı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | Faz 6 planı onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | Faz 6 onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | `SEO_NOINDEX=true` production'da Faz 7'ye kadar | Demo içerik + geçici vercel.app adresi indekslenmesin; Lighthouse SEO düşüşü kabul | **Kesin** (kullanıcı) |
| 2026-12-06 | Yasal metinlerde veri sorumlusu Erkan Ayar (gerçek kişi), iletişim support.erasoft@gmail.com | Kullanıcı kararı | **Kesin** |
| 2026-12-06 | CSP zorunlu; HSTS W005/W021 Faz 7'ye kadar susturuldu | `*.vercel.app` alt alanları bizim değil | **Kesin** (Faz 6) |
| 2026-12-06 | Admin 2FA ertelendi (K13 öneri: Faz 7 öncesi django-otp) | Yeni paket onayı gerekir; mevcut önlemler yeterli | Öneri |
| 2026-12-06 | AI canlıda açıldı: yalnızca "Çalışma tarzın nasıl? (demo)" `ai_mode=enrich` | Kullanıcı onayı; gerçek içerik Faz 7'de | **Kesin** |
| 2026-12-05 | K7 sonuç: model `gpt-6-luna` (0,10 / 0,50 USD/1M), reasoning `none` | 20 istekli denemede en iyi kalite + en düşük yorum maliyeti; `gpt-5-nano` 2026-12-11'de kapanıyor | **Kesin** (deneme, kullanıcı onaylı) |
| 2026-12-05 | Faz 5: `openai==3.65.0` + `pydantic==2.14.4` eklendi | Resmi SDK, teknoloji sınırlarında; Django'da karşılığı yok | **Kesin** (kullanıcı onayı) |
| 2026-12-06 | Faz 7 başladı; plan onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | K4: kendi domain satın alınacak (tercihen `.com`); `SITE_URL`, HSTS artırımı, W005/W021 susturmasının kaldırılması, `SEO_NOINDEX=false` buna bağlı | Kalıcı adres, SEO | ~~Kesin~~ → aşağıdaki kararla değişti |
| 2026-12-06 | K4 değişti: domain satın alınmaz; yayın Vercel'in ücretsiz adresi `https://benkimim-three.vercel.app` ile. HSTS yalnızca bu host için (`INCLUDE_SUBDOMAINS`/`PRELOAD` kapalı, W005/W021 susturması kalır); Search Console URL ön eki mülkü ile (DNS doğrulaması yok). Sonradan domain alınırsa Vercel'de eklenip eski adres yönlendirilir | Kullanıcı kararı: ücretsiz servisler, ek maliyet yok | **Kesin** (kullanıcı) |
| 2026-12-06 | Production DB: Supabase Free 2 aktif proje sınırı nedeniyle `kararsizim` duraklatılır, ayrı `benkimim-prod` açılır; olmazsa staging DB production olur | Staging/production ayrımı korunur | **Kesin** (kullanıcı) |
| 2026-12-06 | K13: admin 2FA (`django-otp` TOTP) yayından önce eklenir | Tek admin hesabı riski (R13) | **Kesin** (kullanıcı; paket sürümleri ayrıca onaylanır) |
| 2026-12-06 | K14: yasal taslaklar ve §9.1 soruları yayından önce hukukçuya sorulur; mümkün olmazsa risk kabulüyle taslaklarla yayın | Yasal risk | **Kesin** (kullanıcı) |
| 2026-12-06 | Gerçek içerikte 3 "kendini keşif" testi `ai_mode=enrich` (çalışma tarzı, iletişim tarzı, enerji kaynağı) | Aylık 1 USD bütçe ve günlük 30 üretim tavanı yeterli | **Kesin** (kullanıcı) |
| 2026-12-06 | Demo testler silinmez, arşivlenir (`archived`); yeni prod DB'ye taşınmaz | 2026-12-04 kararı; geçmiş sonuçlar korunur | **Kesin** (kullanıcı) |
| 2026-12-06 | Faz 7 içerik taslakları (6 kategori, 8 test) onaylandı | Kullanıcı onayı | **Kesin** |
| 2026-12-06 | K13: `django-otp==1.7.6` + `segno==1.6.6` eklendi; admin girişi 2FA zorunlu (prod'da kapatılamaz) | Tek admin hesabı riski (R13); Django'da yerleşik 2FA yok; `segno` bağımlılıksız | **Kesin** (kullanıcı onayı) |
| 2026-12-06 | Admin 2FA şimdilik kapalı; admin girişi yalnızca parola (+ `django-axes`). Kod ve tablolar kalır, `ADMIN_OTP_REQUIRED=true` ile açılır | Kullanıcı kararı | **Kesin** (kullanıcı) |
| 2026-12-05 | Testleri ve canlı kontrolleri Claude yapar; kullanıcı yalnızca gizli değerleri girer | Kullanıcı talimatı | **Kesin** |
| 2026-12-04 | Faz 3: kapak görsellerinden yüklemede 2 WebP boyutu (480/960 px) üretilir, `srcset` ile kullanılır | Mobil performans; model alanı + migration gerekir (staging'de ayrıca onay) | **Kesin** (kullanıcı kararı) |
| 2026-12-04 | `django-axes==9.1.0` (admin brute force) ve `coverage==7.18.0` (dev) eklendi | Faz 0/1 önerisi; Django'da yerleşik karşılığı yok | **Kesin** (kullanıcı onayı) |
| 2026-12-04 | Ağırlıklar ayrı ekran yerine soru sayfasındaki seçenek inline'ında "matris" sütunları olarak girilir | Ek ekran/onay gerektirmeden admin'den kod yazmadan içerik girişi | Uygulandı |
| 2026-12-04 | "Yayından kaldır" = `archived`; yayındaki test düzenlemeyle geçersizleşirse `draft` | Geçmiş sonuçlar korunur; hatalı içerik yayında kalmaz | Uygulandı |
| 2026-12-04 | `version` artışı sonuç tipi ve özellik değişikliklerini de kapsar | Puanlamayı etkiledikleri için istemci ilerlemesi ve AI önbelleği geçersizleşmeli | Uygulandı |
| 2026-12-04 | Kapak görseli zorunlu değil (yoksa marka görseli); varsa alt metin zorunlu | Demo/taslak içerik görselsiz oluşturulabilsin | Uygulandı |

## Doğrulanacaklar (Faz 1 spike)
- [x] Vercel'de Tailwind derleme adımı ile otomatik `collectstatic` sırası (Plan A çalışıyor)
- [x] Vercel Python sürüm desteği (3.12–3.14) ve bölge ayarı (`fra1` doğrulandı)
- [x] psycopg + Supavisor transaction mode: lokalden 6543 bağlantısı `prepare_threshold=None` ile çalıştı; Vercel'den çalışma zamanı DB yazımı doğrulandı (2026-12-04, axes kaydı)
- [x] Supabase Free: 7 gün düşük DB aktivitesinde duraklatma (öncesinde uyarı e-postası; 90 gün içinde geri açılabilir); Free planda yedekler indirilemez → `pg_dump` şart (kaynak: supabase.com/docs/guides/platform/free-project-pausing)
- [x] Supabase Storage public URL: `https://<ref>.supabase.co/storage/v1/object/public/public-media/...` çalışıyor (`custom_domain` ayarı doğru). Canvas için CORS Faz 4'te kontrol edilecek.
- [ ] Vercel istek gövdesi limiti ve admin yüklemeleri → Faz 2'de görsel yüklemeyle gerçek deneme
- [~] Vercel Cron: yetkilendirme `Authorization: Bearer <CRON_SECRET>` (doğrulandı). Hobby sıklık sınırı dokümanda bulunamadı → Faz 4'te cron eklenirken denenecek
- [x] Supabase Data API: tablolar anon/authenticated'a kapalı (varsayılan yetkiler geri alındı; Security Advisor temiz). RLS açılmadı; ek katman olarak Faz 6'da değerlendirilir.

## Bilinen sorunlar / riskler
Bkz. `PROJECT_PLAN.md` §11. Şu an aktif engel yok.
