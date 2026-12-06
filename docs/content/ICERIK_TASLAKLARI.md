# İçerik taslakları — Faz 7 (onaylandı 2026-12-06)

> Kaynak: `apps/quizzes/content/` (JSON). Bu dosya JSON'dan üretilir; düzeltmeleri bana söyle, ben JSON'a işlerim.
> Tüm testler puanlama motorunun yayın doğrulamasından geçti (hata/uyarı yok).

## Özet

| # | Test | Kategori | Strateji | AI | Tür | Soru | Öne çıkan |
|---|---|---|---|---|---|---|---|
| 1 | Enerjini nereden topluyorsun? | Kişilik | Özellik profili | ✔ enrich | Kendini keşif | 8 | ✔ |
| 2 | Ekipte hangi rolü üstlenirsin? | Kariyer ve Çalışma | Kategori eşleştirme | — | Kendini keşif | 8 |  |
| 3 | Çalışma tarzın nasıl? | Kariyer ve Çalışma | Özellik profili | ✔ enrich | Kendini keşif | 8 | ✔ |
| 4 | İletişim tarzın ne? | İlişkiler ve İletişim | Kategori eşleştirme | ✔ enrich | Kendini keşif | 8 | ✔ |
| 5 | Hafta sonu ruhun hangisi? | Yaşam Tarzı | Kategori eşleştirme | — | Eğlence | 8 |  |
| 6 | Ne kadar meraklısın? | Zihin ve Alışkanlıklar | Klasik puanlama | — | Eğlence | 8 |  |
| 7 | Hangi kahve türüsün? | Eğlence | Kategori eşleştirme | — | Eğlence | 8 | ✔ |
| 8 | Ne kadar nostaljiksin? | Eğlence | Klasik puanlama | — | Eğlence | 8 |  |

## Kategoriler

### 1. Kişilik (`/kisilik/`)

Enerjini nereden topladığını, nelerden keyif aldığını ve dünyaya nasıl baktığını keşfetmek için kısa, eğlenceli testler.

- SEO başlığı: Kişilik testleri | benkimim?
- SEO açıklaması: Kendini daha iyi tanımak için kısa ve eğlenceli kişilik testleri. Ücretsiz, üyeliksiz, birkaç dakikada sonuç.

### 2. Kariyer ve Çalışma (`/kariyer-ve-calisma/`)

Nasıl çalıştığını, ekipte hangi rolü üstlendiğini ve seni neyin motive ettiğini fark etmeni sağlayan testler.

- SEO başlığı: Kariyer ve çalışma tarzı testleri | benkimim?
- SEO açıklaması: Çalışma tarzını ve ekip rolünü keşfet. Kendini tanıma amaçlı, ücretsiz ve kısa testler.

### 3. İlişkiler ve İletişim (`/iliskiler-ve-iletisim/`)

İnsanlarla nasıl konuştuğunu, anlaşmazlıklarda nasıl davrandığını ve ilişkilerde neye önem verdiğini keşfet.

- SEO başlığı: İletişim ve ilişki testleri | benkimim?
- SEO açıklaması: İletişim tarzını keşfetmek için kısa ve eğlenceli testler. Ücretsiz, üyelik gerekmez.

### 4. Yaşam Tarzı (`/yasam-tarzi/`)

Hafta sonlarından gündelik alışkanlıklara, nasıl yaşamayı sevdiğine dair hafif ve eğlenceli testler.

- SEO başlığı: Yaşam tarzı testleri | benkimim?
- SEO açıklaması: Hafta sonu ruhundan günlük alışkanlıklarına, yaşam tarzını keşfeden eğlenceli testler.

### 5. Zihin ve Alışkanlıklar (`/zihin-ve-aliskanliklar/`)

Merakını, düşünme alışkanlıklarını ve yeni şeylere nasıl yaklaştığını keşfetmek için eğlenceli testler.

- SEO başlığı: Zihin ve alışkanlık testleri | benkimim?
- SEO açıklaması: Ne kadar meraklısın, yeni şeylere nasıl yaklaşıyorsun? Kısa ve eğlenceli testlerle keşfet.

### 6. Eğlence (`/eglence/`)

Hiçbir iddiası olmayan, sadece keyif için çözülen testler. Sonucu arkadaşlarınla paylaş, karşılaştır, gül.

- SEO başlığı: Eğlenceli testler | benkimim?
- SEO açıklaması: Sadece keyif için: hangi kahve türüsün, ne kadar nostaljiksin? Eğlenceli testler, paylaşmaya hazır sonuçlar.

---

## Test 1: Enerjini nereden topluyorsun?

- Adres: `/test/enerjini-nereden-topluyorsun/` · Kategori: Kişilik · Strateji: Özellik profili · AI: enrich · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: Enerjini nereden topluyorsun? Enerji profili testi
- SEO açıklaması: İnsanlarla mı yalnız mı şarj oluyorsun? 8 soruluk ücretsiz testle enerji profilini keşfet, sonucunu paylaş.
- Kısa açıklama: İnsanlarla mı, yalnız kalınca mı şarj oluyorsun? Hareket mi, sakinlik mi istiyorsun? 8 soruda enerji profilini keşfet.

**Açıklama**

Bazı insanlar kalabalık bir akşamdan enerjik döner, bazıları ise aynı akşamın ardından bir gün sessizliğe ihtiyaç duyar. Kimi yeni yerler ve sürprizlerle canlanır, kimi tanıdık bir düzende rahatlar. Bu test, gündelik durumlara verdiğin cevaplardan iki eksende bir enerji profili çıkarır: insanlarla vakit geçirmenin seni ne kadar şarj ettiği ve hareket, yenilik ve tempo isteğin.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Doğru ya da yanlış cevap yoktur; ilk aklına gelen, sana en yakın seçeneği işaretlemen yeterli. Sonuçta dört enerji tipinden sana en yakın olanı, iki eksendeki yerini ve diğer tiplere ne kadar yakın olduğunu görürsün. İstersen cevaplarına göre hazırlanan kısa, kişisel bir yorum da alabilirsin.

Bu test bir kişilik envanteri ya da psikolojik bir ölçüm değildir; içe dönüklük veya dışa dönüklük gibi kavramları ölçtüğünü iddia etmez. Sonucunu, kendini daha iyi gözlemlemen için eğlenceli bir başlangıç noktası olarak gör. Enerjin günden güne, ortama ve hayatındaki döneme göre değişebilir; farklı bir zamanda testi tekrar çözüp sonuçları karşılaştırmak da keyifli olabilir.

**Özellikler (eksenler)**

- `insan` İnsanlarla şarj olma: Başkalarıyla vakit geçirmenin sana ne kadar enerji verdiği.
- `tempo` Hareket ve yenilik: Yeni yerler, sürprizler ve hareketli bir tempo isteğin.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Yorucu bir haftanın ardından cuma akşamı seni en çok ne dinlendirir?
   - Kalabalık bir buluşma, bol kahkaha _(insan +2, tempo +2)_
   - Yakın birkaç arkadaşla evde sohbet _(insan +2)_
   - Tek başıma yeni bir yere gitmek _(tempo +2)_
   - Evde kendi başıma sessiz bir akşam _(insan -1, tempo -1)_
2. Bütün gün kimseyle konuşmadığını düşün. Akşam nasıl hissedersin?
   - Bunalmış hissederim, hemen birini ararım _(insan +2)_
   - Biraz özlerim ama fena değil _(insan +1)_
   - Gayet huzurlu _(etkisiz)_
   - Şarj olmuş, harika _(insan -1)_
3. Tatilde hangi plan sana daha çekici gelir?
   - Her gün başka bir şehir _(tempo +2)_
   - Kalabalık bir arkadaş grubuyla tatil _(insan +2, tempo +1)_
   - Aynı sakin kasabada bir hafta _(tempo -1)_
   - Tanıdık bir yerde, sevdiklerimle _(insan +1, tempo -1)_
4. Bir haftada kaç sosyal plan seni mutlu eder?
   - Neredeyse her akşam bir şey _(insan +2, tempo +1)_
   - İki üç buluşma yeter _(insan +1)_
   - Bir tane, o da yakın biriyle _(etkisiz)_
   - Planlar iptal olunca içten içe sevinirim _(insan -1)_
5. Günlük düzenin beklenmedik şekilde bozuldu. Ne hissedersin?
   - Heyecan! Sürprizleri severim _(tempo +2)_
   - Biraz şaşırırım ama uyum sağlarım _(tempo +1)_
   - Toparlanmak için biraz zamana ihtiyaç duyarım _(etkisiz)_
   - Huzursuz olurum, düzenimi severim _(tempo -1)_
6. Yeni bir hobi seçecek olsan hangisi olurdu?
   - Takım sporu ya da dans grubu _(insan +2, tempo +2)_
   - Koro ya da kitap kulübü _(insan +2)_
   - Tek başına doğa yürüyüşü ya da kamp _(tempo +2)_
   - Örgü, bahçe işi ya da yapboz _(tempo -1)_
7. Bir kafe seçerken neye bakarsın?
   - Canlı müzik ve hareketli bir ortam _(insan +1, tempo +2)_
   - Tanıdık yüzlerin olduğu mahalle kafesi _(insan +2, tempo -1)_
   - Daha önce gitmediğim yeni bir yer _(tempo +1)_
   - Köşede sessiz bir masa _(insan -1)_
8. Uzun bir telefon görüşmesinden sonra…
   - Enerjim yükselir, bir tane daha yapabilirim _(insan +2)_
   - Keyifliydi ama artık başka bir şey yapmak isterim _(tempo +1)_
   - Biraz sessizlik iyi gelir _(insan -1)_
   - Hemen yürüyüşe çıkıp kafamı dağıtırım _(insan -1, tempo +2)_

**Sonuçlar**

#### Sahne ışığı — hedef profil insan 70, tempo 70

_İnsanlar ve hareket seni besliyor. Kalabalık, yenilik ve sürpriz olan her yerde enerjin yükseliyor._

Senin için en iyi dinlenme, aslında hiç durmamak gibi görünebilir. Yeni insanlarla tanışmak, hareketli bir akşam ya da son dakika planları seni yormak yerine canlandırıyor. Çevrendekiler enerjini hisseder; ortama hayat katan, insanları bir araya getiren kişi çoğu zaman sensin. Yine de herkes gibi senin de pilin bir noktada biter; bunu fark etmek bazen başkalarından daha uzun sürebilir.

- Güçlü yönler: Yeni ortamlara hızla uyum sağlarsın. · İnsanları bir araya getirmekte iyisin. · Sürprizleri ve değişimi fırsat olarak görürsün.
- Geliştirilebilir: Dinlenmeye ihtiyaç duyduğun anları geç fark edebilirsin. · Sessiz ve rutin dönemler sana gereğinden uzun gelebilir.
- Öneriler: Takviminde hiçbir planın olmadığı küçük boşluklar bırak. · Yoğun bir haftadan sonra enerjini gerçekten neyin yenilediğini not et.

#### Sıcak ocak — hedef profil insan 70, tempo 25

_Enerjini yakın insanlardan ve tanıdık ortamlardan alıyorsun. Sevdiklerinle sakin bir akşam senin için en iyi şarj istasyonu._

Kalabalık ya da sürekli değişen planlar yerine, güvendiğin insanlarla geçirilen samimi anlar seni dolduruyor. Uzun sohbetler, tanıdık mekânlar ve paylaşılan rutinler sana iyi geliyor. İnsanlar yanında rahat ettikleri için sana kolayca açılır. Yeni ve hareketli durumlar seni bazen yorabilir; bunun bir eksiklik değil, sadece enerjini nasıl kullandığınla ilgili olduğunu hatırla.

- Güçlü yönler: Derin ve kalıcı ilişkiler kurarsın. · Çevrene güven ve huzur verirsin. · Rutinleri keyifli hale getirmeyi bilirsin.
- Geliştirilebilir: Yeni deneyimleri gereğinden fazla erteleyebilirsin. · Plan değişiklikleri seni beklediğinden fazla etkileyebilir.
- Öneriler: Ayda bir kez, güvendiğin biriyle birlikte yeni bir şey dene. · Değişiklik olduğunda kendine uyum için biraz zaman tanı.

#### Keşif gezgini — hedef profil insan 25, tempo 70

_Yenilik ve hareket seni canlandırıyor ama bunu çoğu zaman kendi başına yapmayı seviyorsun._

Yeni bir şehir, denenmemiş bir rota ya da tek başına çıkılan bir yürüyüş senin için harika bir şarj yöntemi. Merakın ve hareket isteğin yüksek, ama bu yolculukta kalabalığa ihtiyaç duymuyorsun; kendi temponda keşfetmek sana özgürlük hissi veriyor. Çevrendekiler bağımsızlığına hayran olabilir; bazen de nerede olduğunu merak edebilirler.

- Güçlü yönler: Bağımsız hareket etmekten çekinmezsin. · Merakın seni yeni deneyimlere taşır. · Belirsiz durumlarda kendi yolunu bulursun.
- Geliştirilebilir: Keşiflerini paylaşmayı unutabilirsin. · Uzun süre aynı yerde kalmak seni huzursuz edebilir.
- Öneriler: Keşfettiğin bir yeri ya da deneyimi bir arkadaşınla paylaş. · Rutin işler için kendine küçük yenilikler ekle.

#### Sessiz liman — hedef profil insan 25, tempo 25

_Sakinlik ve kendine ayırdığın zaman seni yeniden dolduruyor. Gürültüden uzak, tanıdık bir köşe senin için en iyisi._

Kendi başına geçirdiğin sakin anlar senin için bir lüks değil, ihtiyaç. Bir kitap, sessiz bir yürüyüş ya da sevdiğin bir uğraş seni yeniden toparlıyor. Yoğun ve gürültülü ortamlardan sonra dinlenmeye ihtiyaç duyman çok doğal. Bu sakinlik sana derin düşünme ve odaklanma becerisi kazandırıyor; çevrendekiler de senin yanında huzur buluyor.

- Güçlü yönler: Odaklanma ve derin düşünme becerin yüksek. · Kendi kendine yetebilmeyi bilirsin. · Çevrene sakinlik ve denge verirsin.
- Geliştirilebilir: Sosyal davetleri gereğinden çok geri çevirebilirsin. · Yeni durumlara alışmak sana biraz zaman alabilir.
- Öneriler: Sosyal planlarından sonra kendine dinlenme zamanı ayır. · Arada bir, küçük ve sakin bir yenilik dene.

---

## Test 2: Ekipte hangi rolü üstlenirsin?

- Adres: `/test/ekipte-hangi-rolu-ustlenirsin/` · Kategori: Kariyer ve Çalışma · Strateji: Kategori eşleştirme · AI: off · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: Ekipte hangi rolü üstlenirsin? Ekip rolü testi
- SEO açıklaması: Fikir üreten mi, toparlayan mı, köprü kuran mı, detay ustası mı? 8 soruluk ücretsiz testle ekip rolünü bul.
- Kısa açıklama: Fikir mi üretirsin, işi mi toparlarsın, insanları mı bir araya getirirsin? 8 soruda ekipteki doğal rolünü keşfet.

**Açıklama**

Bir ekip ya da arkadaş grubu bir işe giriştiğinde herkes farkında olmadan bir rol üstlenir. Biri ilk fikri ortaya atar, biri takvimi ve görev dağılımını çıkarır, biri herkesin sesinin duyulmasını sağlar, biri de en küçük ayrıntıyı bile gözden kaçırmaz. Bu test, okul, iş ve arkadaş ortamından tanıdık durumlara verdiğin cevaplara göre dört ekip rolünden hangisine en yakın olduğunu gösterir.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Her soruda en çok sana benzeyen seçeneği işaretle. Sonuçta sana en yakın rolü ve diğer iki role ne kadar yakın olduğunu yüzde olarak görürsün; çünkü çoğu insan birden fazla rolün özelliklerini taşır.

Bu test kendini tanıma amaçlıdır; liderlik, yetenek ya da işe uygunluk ölçmez ve kariyer kararları için tek başına kullanılmamalıdır. Ekipteki rolün ortama, konuya ve birlikte çalıştığın insanlara göre değişebilir. Sonucunu ekip arkadaşlarınla paylaşıp karşılaştırmak, birbirinizi daha iyi tamamlamanıza yardımcı olabilir.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Ekip yeni bir işe başlıyor. İlk olarak ne yaparsın?
   - Aklıma gelen birkaç fikri hemen ortaya atarım _(Fikir kıvılcımı +2)_
   - Kim neyi ne zamana yapacak, bir tablo açarım _(Toparlayıcı +2)_
   - Herkesin ne düşündüğünü sorarım _(Köprü kurucu +2)_
   - Önceki benzer işlerin kayıtlarını incelerim _(Detay ustası +2)_
2. Toplantıda en çok hangi cümleyi kurarsın?
   - “Peki ya şöyle yapsak?” _(Fikir kıvılcımı +2)_
   - “Sonraki adımları netleştirelim.” _(Toparlayıcı +2)_
   - “Bunu bir de diğer açıdan dinleyelim.” _(Köprü kurucu +2)_
   - “Bu rakamı bir kez daha kontrol edelim.” _(Detay ustası +2)_
3. Ekipte bir anlaşmazlık çıktı. Ne yaparsın?
   - Herkesi memnun edecek yepyeni bir seçenek öneririm _(Fikir kıvılcımı +2, Köprü kurucu +1)_
   - Bir karar verip işi yürütürüz, zaman daralıyor _(Toparlayıcı +2)_
   - Tarafları ayrı ayrı dinler, ortak noktayı bulurum _(Köprü kurucu +2)_
   - Verilere bakıp hangi seçeneğin daha sağlam olduğunu gösteririm _(Detay ustası +2)_
4. Bir projede seni en çok ne sıkar?
   - Her şeyin hep aynı şekilde yapılması _(Fikir kıvılcımı +2)_
   - Kimsenin sorumluluk almaması _(Toparlayıcı +2)_
   - Ekipte gerginlik olması _(Köprü kurucu +2)_
   - Özensiz, aceleye getirilmiş işler _(Detay ustası +2)_
5. Arkadaşların seni en çok hangi özelliğinle anlatır?
   - Hayal gücüm _(Fikir kıvılcımı +2)_
   - Organizasyon yeteneğim _(Toparlayıcı +2)_
   - Herkesle iyi geçinmem _(Köprü kurucu +2)_
   - Titizliğim _(Detay ustası +2)_
6. Proje bitti. Hangi geri bildirim seni en mutlu eder?
   - “Bu fikir olmasa hiçbir şey başlamazdı.” _(Fikir kıvılcımı +2)_
   - “Sayende her şey zamanında bitti.” _(Toparlayıcı +2)_
   - “Bu ekipte çalışmak çok keyifliydi.” _(Köprü kurucu +2)_
   - “Tek bir hata bile yoktu.” _(Detay ustası +2)_
7. Arkadaş grubunla bir hafta sonu planı yapılıyor. Senin katkın ne olur?
   - Daha önce kimsenin denemediği bir etkinlik öneririm _(Fikir kıvılcımı +2)_
   - Saatleri, ulaşımı ve rezervasyonu ayarlarım _(Toparlayıcı +2, Detay ustası +1)_
   - Herkesin gelebileceği bir zamanı bulmaya çalışırım _(Köprü kurucu +2)_
   - Mekânların yorumlarını ve fiyatlarını karşılaştırırım _(Detay ustası +2)_
8. Ekip yeni bir uygulama kullanmaya başlıyor. Sen ne yaparsın?
   - Bununla neler yapılabilir diye hemen kurcalarım _(Fikir kıvılcımı +2)_
   - Ekip için kullanım kurallarını belirlerim _(Toparlayıcı +2)_
   - Zorlanan arkadaşlara nasıl kullanıldığını gösteririm _(Köprü kurucu +2)_
   - Tüm ayarları tek tek incelerim _(Detay ustası +2)_

**Sonuçlar**

#### Fikir kıvılcımı

_Ekibin ilk kıvılcımı sensin. Yeni fikirler, farklı bakış açıları ve “peki ya şöyle yapsak?” soruları senden çıkıyor._

Bir iş başladığında aklın hemen olasılıklara gidiyor. Alışılmış yolların dışına çıkmayı, farklı fikirleri birleştirmeyi ve ekibe yeni bir yön göstermeyi seviyorsun. Bu enerji, ekibi harekete geçiren şeylerden biri. Fikirlerin hayata geçmesi içinse çoğu zaman bir toparlayıcıya ve bir detay ustasına ihtiyaç duyarsın; onlarla birlikte çalıştığında kıvılcımların gerçek bir ateşe dönüşür.

- Güçlü yönler: Yeni ve farklı fikirler üretirsin. · Ekibe heyecan ve hareket getirirsin. · Sorunlara alışılmadık açılardan bakarsın.
- Geliştirilebilir: Fikirleri bitirmeden yenisine geçebilirsin. · Ayrıntılar sana sıkıcı gelebilir.
- Öneriler: En sevdiğin fikri seçip ilk adımını bugün planla. · Fikirlerini bir detay ustasıyla birlikte olgunlaştır.

#### Toparlayıcı

_İşin yürümesini sen sağlıyorsun. Kim neyi ne zaman yapacak, sıradaki adım ne; bunlar senin elinde netleşiyor._

Bir ekipte belirsizlik uzadığında sabrın azalır ve işi toparlamak için öne çıkarsın. Görevleri dağıtmak, takvimi netleştirmek ve kararları uygulamaya dökmek sana doğal geliyor. Ekip arkadaşların, işlerin seninle birlikte yoluna gireceğini bilir. Hızlı ilerleme isteğin bazen farklı fikirlere yeterince alan bırakmamana yol açabilir; kısa bir dinleme molası ekibin sana bağlılığını artırır.

- Güçlü yönler: Belirsizliği somut adımlara dönüştürürsün. · Sorumluluk almaktan çekinmezsin. · İşleri zamanında bitirirsin.
- Geliştirilebilir: Kararları hızlandırırken bazı sesleri atlayabilirsin. · Görevleri devretmek yerine üstlenmeye eğilimlisin.
- Öneriler: Karar vermeden önce herkese kısa bir söz hakkı ver. · Bir görevi bilinçli olarak devret ve takibini de bırak.

#### Köprü kurucu

_Ekibin yapıştırıcısı sensin. İnsanları dinliyor, gerginlikleri yumuşatıyor ve herkesin kendini dahil hissetmesini sağlıyorsun._

Bir ekipte işin kadar insanların nasıl hissettiği de senin için önemli. Farklı görüşleri dinlemek, ortak noktayı bulmak ve sessiz kalan birine söz hakkı vermek sana doğal geliyor. Ekip içinde güven ve keyif çoğu zaman senin sayende artar. Herkesi memnun etmeye çalışırken kendi görüşünü geri planda bırakabilirsin; senin sesin de ekibin önemli bir parçası.

- Güçlü yönler: Farklı görüşleri bir araya getirirsin. · Ekip içinde güven ortamı yaratırsın. · Gerginlikleri erken fark edersin.
- Geliştirilebilir: Kendi görüşünü söylemeyi erteleyebilirsin. · Çatışmadan kaçınmak bazı kararları geciktirebilir.
- Öneriler: Bir sonraki toplantıda kendi fikrini ilk sen söyle. · Anlaşmazlıkları ertelemek yerine kısa ve açık bir konuşmayla ele al.

#### Detay ustası

_Kaliteyi sen koruyorsun. Rakamları, kaynakları ve küçük ayrıntıları kontrol eden, işi sağlam bitiren kişi sensin._

Başkalarının gözünden kaçan küçük hataları fark etmek senin süper gücün. Bir işin sağlam temellere dayanmasını, verilerin doğru ve sonucun özenli olmasını istiyorsun. Ekip arkadaşların teslimden önce son kontrolü sana bırakmaktan rahatlık duyar. Mükemmeli ararken zaman zaman işin tamamlanmasını geciktirebilirsin; her ayrıntının aynı önemde olmadığını hatırlamak işini kolaylaştırır.

- Güçlü yönler: Hataları erkenden yakalarsın. · Özenli ve güvenilir işler çıkarırsın. · Kararları verilere dayandırırsın.
- Geliştirilebilir: Mükemmeliyetçilik işleri yavaşlatabilir. · Büyük resmi ayrıntılar arasında kaybedebilirsin.
- Öneriler: Her iş için “yeterince iyi” ölçütünü baştan belirle. · Kontrol listeni ekiple paylaş; herkes kaliteye katkı versin.

---

## Test 3: Çalışma tarzın nasıl?

- Adres: `/test/calisma-tarzin-nasil/` · Kategori: Kariyer ve Çalışma · Strateji: Özellik profili · AI: enrich · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: Çalışma tarzın nasıl? Ücretsiz çalışma tarzı testi
- SEO açıklaması: Ekiple mi tek başına mı, planla mı akışında mı? 8 soruluk ücretsiz testle çalışma tarzını keşfet.
- Kısa açıklama: Ekiple mi, tek başına mı? Planla mı, akışında mı? 8 soruda iş birliği ve planlılık eksenlerinde çalışma tarzını keşfet.

**Açıklama**

Herkesin işe yaklaşımı farklıdır. Kimi bir projeye adım adım bir planla başlar, kimi önce denemeye girişip yolu yürürken bulur. Kimi en iyi fikirlerini ekip arkadaşlarıyla konuşurken üretir, kimi sessiz bir köşede tek başına. Bu test, iş ve okul hayatından tanıdık durumlara verdiğin cevaplardan iki eksende bir çalışma profili çıkarır: iş birliği ve planlılık.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Her soruda sana en yakın seçeneği işaretle; ideal olanı değil, gerçekte yaptığını seçmen sonucu daha anlamlı kılar. Sonuçta dört çalışma tarzından sana en yakın olanı, iki eksendeki yerini ve diğer tarzlara ne kadar yakın olduğunu görürsün. İstersen cevaplarına göre hazırlanan kısa, kişisel bir yorum da alabilirsin.

Bu test kendini tanıma amaçlıdır; bir yetenek, performans ya da işe uygunluk ölçümü değildir ve kariyer kararları için tek başına kullanılmamalıdır. Çalışma tarzın işin türüne, ekibe ve döneme göre değişebilir. Sonucunu, güçlü yönlerini fark etmek ve ekip arkadaşlarınla nasıl daha iyi çalışabileceğini konuşmak için bir başlangıç olarak kullan.

**Özellikler (eksenler)**

- `isbirligi` İş birliği: Başkalarıyla birlikte düşünmekten ve çalışmaktan ne kadar beslendiğin.
- `planlilik` Planlılık: İşlerini önceden planlama, düzenleme ve takip etme eğilimin.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Yeni bir projeye nasıl başlarsın?
   - Ekiple bir fikir toplantısı yaparım _(isbirligi +2)_
   - Adım adım bir plan çıkarırım _(planlilik +2)_
   - Ekibi toplayıp birlikte bir yol haritası çizeriz _(isbirligi +1, planlilik +1)_
   - Hemen denemeye başlarım, yol yürürken açılır _(planlilik -1)_
2. Toplantılar senin için…
   - Fikirlerin olgunlaştığı yer _(isbirligi +2)_
   - Gündemi ve süresi belli olduğu sürece faydalı _(planlilik +2)_
   - Kısa ve odaklı olunca keyifli _(isbirligi +1)_
   - Mümkünse bir mesajla hallederim _(isbirligi -1)_
3. Teslim tarihi yaklaşırken genelde ne durumdasın?
   - Günler önce hazırım _(planlilik +2)_
   - Ekipçe son düzlüğe gireriz, birbirimize destek oluruz _(isbirligi +2)_
   - Planladığım tempodayım, ekibe de durumu bildiririm _(isbirligi +1, planlilik +1)_
   - En iyi fikirler son dakikada gelir _(planlilik -1)_
4. Masan ya da dijital klasörlerin nasıl görünür?
   - Her şey etiketli ve yerinde _(planlilik +2)_
   - Kendi düzenim var, ben bulurum _(etkisiz)_
   - Ortak klasörler düzenli, benimkiler biraz karışık _(isbirligi +1)_
   - Kaos, ama yaratıcı bir kaos _(planlilik -1)_
5. Zor bir sorunla karşılaştığında ilk ne yaparsın?
   - Bir arkadaşıma danışırım _(isbirligi +2)_
   - Sorunu parçalara ayırıp bir liste yaparım _(planlilik +2)_
   - Kısa bir ekip görüşmesi ayarlarım _(isbirligi +1, planlilik +1)_
   - Kendi başıma kurcalar, bir yolunu bulurum _(isbirligi -1)_
6. En verimli çalıştığın ortam hangisi?
   - Hareketli bir ortak çalışma alanı _(isbirligi +2)_
   - Sessiz bir oda ve net bir yapılacaklar listesi _(isbirligi -1, planlilik +2)_
   - Ekiple aynı masada, takvim duvarda _(isbirligi +1, planlilik +1)_
   - Gün içinde yer değiştirerek, nerede canım isterse _(planlilik -1)_
7. Bir işi başkasına devretmen gerekiyor. Ne yaparsın?
   - Adım adım yazılı bir devir notu hazırlarım _(planlilik +2)_
   - Oturup birlikte üzerinden geçeriz _(isbirligi +2)_
   - Not hazırlar, bir de kısa görüşme ayarlarım _(isbirligi +1, planlilik +1)_
   - Sorusu olursa yazar, hallederiz _(etkisiz)_
8. Bir iş gününün sonunda seni en çok ne memnun eder?
   - Listemdeki her şeyin bitmiş olması _(planlilik +2)_
   - Ekipçe güzel bir şey başarmış olmak _(isbirligi +2)_
   - Hem plana uymuş olmak hem herkesin mutlu olması _(isbirligi +1, planlilik +1)_
   - Beklemediğim yeni bir fikir bulmuş olmak _(isbirligi -1, planlilik -1)_

**Sonuçlar**

#### Takım oyuncusu — hedef profil isbirligi 70, planlilik 25

_En iyi işini insanlarla birlikte, akışın içinde çıkarıyorsun. Fikirlerin konuşurken, ekip içinde şekilleniyor._

Senin için iş, aynı zamanda bir ekip deneyimi. Beyin fırtınaları, hızlı sohbetler ve birlikte çözülen sorunlar sana enerji veriyor. Planlar senin için bir rehber; ama gerekirse ekiple birlikte rotayı hemen değiştirebiliyorsun. Çevrendekiler seni ulaşılabilir ve destekleyici biri olarak görür. Bazen ayrıntıları ve takvimi gözden kaçırma riskin olabilir; bu noktada planlı bir ekip arkadaşı en iyi tamamlayıcın olur.

- Güçlü yönler: Ekip içinde iletişimi canlı tutarsın. · Değişen koşullara hızla uyum sağlarsın. · Başkalarının fikirlerini geliştirmeyi bilirsin.
- Geliştirilebilir: Ayrıntılar ve tarihler bazen gözden kaçabilir. · Tek başına odaklanman gereken işleri erteleyebilirsin.
- Öneriler: Toplantı sonunda kısa bir yapılacaklar listesi çıkar. · Gün içinde kendine kısa ve sessiz odak blokları ayır.

#### Stratejist — hedef profil isbirligi 25, planlilik 70

_Planlı, odaklı ve bağımsız çalışıyorsun. Net bir hedef ve sessiz bir ortam sana en iyi sonucu getiriyor._

Bir işe başlamadan önce resmin tamamını görmek istiyorsun. Adımları, riskleri ve tarihleri netleştirdiğinde rahatlıyor, sonra derin bir odakla ilerliyorsun. Kendi başına çalışmak sana verim ve kontrol hissi veriyor. Çevrendekiler sana güvenilir ve titiz biri olarak bakar. Plan dışı değişiklikler ve uzun toplantılar seni yorabilir; fikirlerini erken paylaşmak ise işini daha da güçlendirebilir.

- Güçlü yönler: Karmaşık işleri adımlara bölmekte iyisin. · Uzun süre odaklanabilirsin. · Verdiğin sözü zamanında tutarsın.
- Geliştirilebilir: Plan değişikliklerine uyum sağlamak seni zorlayabilir. · Fikirlerini ekiple geç paylaşabilirsin.
- Öneriler: Planının erken bir taslağını bir ekip arkadaşına göster. · Takviminde beklenmedik işler için küçük boşluklar bırak.

#### Orkestra şefi — hedef profil isbirligi 65, planlilik 65

_Hem plan yapıyor hem ekibi bir araya getiriyorsun. İnsanları ortak bir hedefe doğru düzenli şekilde taşımayı seviyorsun._

Senin için iyi bir iş, iyi bir plan ile iyi bir ekibin buluştuğu yerde ortaya çıkıyor. Kimin neyi ne zaman yapacağını netleştirmeyi, herkesin sesini duymayı ve işi düzenli ilerletmeyi seviyorsun. Çevrendekiler seni doğal bir koordinatör olarak görebilir. Her şeyi bir arada tutmaya çalışırken yükün fazlası sende kalabilir; görev paylaşmak hem sana hem ekibe iyi gelir.

- Güçlü yönler: İnsanları ortak bir hedef etrafında toplarsın. · Planı ekibe anlaşılır şekilde aktarırsın. · Hem ilişkileri hem ayrıntıları takip edersin.
- Geliştirilebilir: Her şeyi kendin takip etmeye çalışıp yorulabilirsin. · Plana uymayan fikirlere karşı fazla temkinli olabilirsin.
- Öneriler: Sorumlulukları açıkça paylaştır ve takibini de devret. · Arada bir, plansız bir fikir toplantısına alan aç.

#### Özgür ruh — hedef profil isbirligi 20, planlilik 20

_Kendi temponda, esnek ve doğaçlama çalışmayı seviyorsun. İlham geldiğinde hızla ve yaratıcı biçimde ilerliyorsun._

Katı planlar ve uzun toplantılar yerine, kendi ritminde çalışabildiğin bir alan sana en iyi sonucu getiriyor. Bir fikre kapıldığında hızla denemeye başlıyor, yolu yürürken buluyorsun. Bu esneklik seni beklenmedik durumlarda yaratıcı kılıyor. Çevrendekiler bazen nasıl ilerlediğini merak edebilir; ara sıra kısa bir durum paylaşımı, özgürlüğünden ödün vermeden güven inşa etmeni sağlar.

- Güçlü yönler: Belirsizlik karşısında rahat ve yaratıcısın. · Yeni fikirleri hızla denersin. · Kendi kendini motive edebilirsin.
- Geliştirilebilir: Son tarihler sıkışabilir. · Ekip ne yaptığını her zaman göremeyebilir.
- Öneriler: Büyük işler için yalnızca iki üç ara hedef belirle. · Haftada bir, kısa bir ilerleme notu paylaş.

---

## Test 4: İletişim tarzın ne?

- Adres: `/test/iletisim-tarzin-ne/` · Kategori: İlişkiler ve İletişim · Strateji: Kategori eşleştirme · AI: enrich · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: İletişim tarzın ne? Ücretsiz iletişim tarzı testi
- SEO açıklaması: Açık sözlü, arabulucu, iyi dinleyici ya da hikâye anlatıcısı mısın? 8 soruluk ücretsiz testle keşfet.
- Kısa açıklama: Açık sözlü mü, arabulucu mu, iyi bir dinleyici mi, hikâye anlatıcısı mı? 8 soruda iletişim tarzını keşfet.

**Açıklama**

Aynı cümleyi herkes farklı söyler. Kimi düşündüğünü dolandırmadan söyler, kimi iki taraf arasında köprü kurar, kimi sessizce dinleyip karşısındakinin anlaşıldığını hissetmesini sağlar, kimi de her şeyi bir hikâyeyle anlatır. Bu test, arkadaşlar, aile ve iş ortamından tanıdık durumlara verdiğin cevaplara göre dört iletişim tarzından hangisine en yakın olduğunu gösterir.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Her soruda gerçekte en sık yaptığın şeyi seç; ideal davranışı değil. Sonuçta sana en yakın tarzı ve diğer iki tarza ne kadar yakın olduğunu yüzde olarak görürsün. İstersen cevaplarına göre hazırlanan kısa, kişisel bir yorum da alabilirsin.

Bu test kendini tanıma amaçlıdır; ilişki danışmanlığı yerine geçmez ve iletişim becerini puanlamaz. Hiçbir tarz diğerinden daha iyi değildir; her birinin güçlü yanları ve zorlandığı anlar vardır. İletişim tarzın konuştuğun kişiye, konuya ve o günkü ruh haline göre değişebilir. Sonucunu yakınlarınla paylaşıp onların seni nasıl gördüğünü sormak, testin en keyifli kısmı olabilir.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Bir arkadaşın yeni saç kesimi hakkında fikrini soruyor ama pek beğenmedin. Ne yaparsın?
   - Nazikçe ama dürüstçe söylerim _(Açık sözlü +2)_
   - Olumlu bir yanını bulup onu öne çıkarırım _(Arabulucu +2)_
   - Önce kendisinin nasıl bulduğunu sorarım _(İyi dinleyici +2)_
   - Kendi saç faciamı anlatıp ortamı yumuşatırım _(Hikâye anlatıcısı +2)_
2. Grup sohbetlerinde genelde ne yaparsın?
   - Konuyu toparlayan net mesajı ben yazarım _(Açık sözlü +2)_
   - Yanlış anlaşılmaları düzeltirim _(Arabulucu +2)_
   - Okurum, gerektiğinde kısa cevap veririm _(İyi dinleyici +2)_
   - Komik bir anı ya da görselle katılırım _(Hikâye anlatıcısı +2)_
3. Biri sana derdini anlatıyor. Ne yaparsın?
   - Çözüm önerilerimi sıralarım _(Açık sözlü +2)_
   - Karşı tarafın bakış açısını da düşünmesine yardım ederim _(Arabulucu +2)_
   - Sözünü kesmeden sonuna kadar dinlerim _(İyi dinleyici +2)_
   - Benzer bir deneyimimi anlatırım _(Hikâye anlatıcısı +2)_
4. Bir toplantıda katılmadığın bir fikir konuşuluyor.
   - Neden katılmadığımı açıkça söylerim _(Açık sözlü +2)_
   - İki görüşü birleştiren bir orta yol öneririm _(Arabulucu +2)_
   - Önce sorular sorup fikri anlamaya çalışırım _(İyi dinleyici +2)_
   - Bir örnekle neden işe yaramayabileceğini anlatırım _(Hikâye anlatıcısı +2, Açık sözlü +1)_
5. Mesajlaşırken senin tarzın hangisine benzer?
   - Kısa ve öz _(Açık sözlü +2)_
   - Yumuşak, bol emojili _(Arabulucu +2)_
   - Karşımdakinin tarzına uyarım _(İyi dinleyici +2, Arabulucu +1)_
   - Uzun, ayrıntılı, hatta sesli mesaj _(Hikâye anlatıcısı +2)_
6. Arkadaş grubunda iki kişi birbirine küs. Ne yaparsın?
   - İkisine de durumu açıkça söyler, konuşmalarını isterim _(Açık sözlü +2)_
   - Aralarında köprü olup barıştırmaya çalışırım _(Arabulucu +2)_
   - İkisini de ayrı ayrı dinlerim _(İyi dinleyici +2)_
   - Birlikte yaşadığımız güzel anıları hatırlatırım _(Hikâye anlatıcısı +2)_
7. İnsanlar sana en çok ne için gelir?
   - Dürüst bir görüş almak için _(Açık sözlü +2)_
   - Bir sorunu tatlıya bağlamak için _(Arabulucu +2)_
   - Rahatlamak ve anlaşıldığını hissetmek için _(İyi dinleyici +2)_
   - Moral ve kahkaha için _(Hikâye anlatıcısı +2)_
8. Yanlış anlaşıldığını fark ettin. Ne yaparsın?
   - Hemen netleştiririm: “Şunu demek istedim.” _(Açık sözlü +2)_
   - Neden öyle anlaşıldığını düşünüp ortak noktayı ararım _(Arabulucu +2)_
   - Karşımdakine nasıl anladığını sorarım _(İyi dinleyici +2)_
   - Bir benzetmeyle yeniden anlatırım _(Hikâye anlatıcısı +2)_

**Sonuçlar**

#### Açık sözlü

_Düşündüğünü net ve dolandırmadan söylüyorsun. Seninle konuşan herkes nerede durduğunu bilir._

Senin iletişiminde netlik ve dürüstlük ön planda. Bir sorunu uzatmak yerine doğrudan konuşmayı, belirsizliği hızla gidermeyi tercih ediyorsun. İnsanlar dürüst bir görüş almak istediklerinde sana gelir. Netliğin büyük bir güç; yine de herkes aynı doğrudanlıkla rahat etmeyebilir. Söyleyeceğin şeyin yanına küçük bir sıcaklık eklemek, mesajının daha kolay duyulmasını sağlar.

- Güçlü yönler: Belirsizliği hızla giderirsin. · Dürüst geri bildirim verirsin. · Sorunları büyümeden konuşursun.
- Geliştirilebilir: Doğrudanlığın bazen sert algılanabilir. · Karşındakinin duygusunu sormayı atlayabilirsin.
- Öneriler: Eleştiriden önce gerçekten beğendiğin bir şeyi söyle. · Konuşmanın sonunda “Sen ne düşünüyorsun?” diye sor.

#### Arabulucu

_Farklı görüşler arasında köprü kuruyorsun. Gerginliği yumuşatmak ve herkesin kabul edebileceği orta yolu bulmak senin işin._

Bir tartışmada kazanan ya da kaybeden değil, herkesin kendini duyulmuş hissetmesini önemsiyorsun. Farklı bakış açılarını anlamak ve bunları birleştiren bir yol bulmak sana doğal geliyor. Arkadaş grubunda ya da ekipte ortam gerildiğinde gözler genellikle sana döner. Herkesi memnun etmeye çalışırken kendi ihtiyacını geri plana atabilirsin; senin görüşün de masada olmayı hak ediyor.

- Güçlü yönler: Farklı bakış açılarını anlarsın. · Gerginliği yumuşatmayı bilirsin. · Ortak noktaları hızla bulursun.
- Geliştirilebilir: Kendi görüşünü geri planda bırakabilirsin. · Gerekli bir yüzleşmeyi erteleyebilirsin.
- Öneriler: Bir sonraki tartışmada önce kendi tercihini açıkça söyle. · Her anlaşmazlığın hemen çözülmesi gerekmediğini kabul et.

#### İyi dinleyici

_İnsanlar seninle konuşunca anlaşıldığını hissediyor. Sözü kesmeden dinliyor, doğru soruları soruyorsun._

Senin iletişimindeki en güçlü yan, söylediklerin kadar dinleyişin. Karşındakine alan açıyor, acele etmeden onu anlamaya çalışıyorsun. Bu yüzden insanlar dertlerini paylaşmak için sana gelir. Sessizliğin bir güç; ama bazen düşüncelerini kendine sakladığın için çevrendekiler senin ne hissettiğini bilemeyebilir. Arada bir sen de anlatmaya başladığında ilişkilerin daha da derinleşir.

- Güçlü yönler: İnsanlara anlaşıldıklarını hissettirirsin. · Doğru zamanda doğru soruyu sorarsın. · Sakin ve güven veren bir duruşun var.
- Geliştirilebilir: Kendi düşüncelerini paylaşmayı erteleyebilirsin. · Kalabalık sohbetlerde sesin duyulmayabilir.
- Öneriler: Bu hafta bir arkadaşına kendi gününü ayrıntılı anlat. · Grup sohbetlerinde en az bir kez ilk sözü sen al.

#### Hikâye anlatıcısı

_Her şeyi bir hikâyeyle, bir benzetmeyle ya da bir anıyla anlatıyorsun. Konuştuğunda ortam canlanıyor._

Bir fikri anlatmanın en iyi yolu senin için bir hikâye. Anılar, örnekler ve esprilerle konuşmayı canlandırıyor, insanları kolayca etkiliyorsun. Arkadaşların seni moral ve kahkaha kaynağı olarak görür. Anlatma isteğin bazen karşındakinin sözünü almana ya da konunun dağılmasına yol açabilir; hikâyeni kısaltıp sözü paslamak, sohbeti herkes için daha keyifli kılar.

- Güçlü yönler: Karmaşık şeyleri anlaşılır hale getirirsin. · Ortama enerji ve neşe katarsın. · İnsanları kolayca etkilersin.
- Geliştirilebilir: Sohbeti farkında olmadan üstlenebilirsin. · Ciddi anlarda espriye kaçabilirsin.
- Öneriler: Hikâyeni anlattıktan sonra karşındakine soru sor. · Zor bir konuşmada önce dinle, sonra anlat.

---

## Test 5: Hafta sonu ruhun hangisi?

- Adres: `/test/hafta-sonu-ruhun-hangisi/` · Kategori: Yaşam Tarzı · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Hafta sonu ruhun hangisi? Eğlenceli hafta sonu testi
- SEO açıklaması: Doğa kaçkını, şehir kâşifi, ev keyfi uzmanı ya da sosyal kelebek misin? 8 soruluk eğlenceli testle öğren.
- Kısa açıklama: Doğaya mı kaçarsın, şehri mi keşfedersin, kanepeden mi kalkmazsın, yoksa herkesi bir araya mı toplarsın? 8 soruda öğren.

**Açıklama**

Hafta sonu geldiğinde herkesin aklında farklı bir plan belirir. Kimi sırt çantasını alıp şehirden uzaklaşmak ister, kimi hiç görmediği bir semtin sokaklarında kaybolmak. Kimi için en güzel hafta sonu pijamayla geçen bir pazar, kimi içinse dostlarla uzayan bir sofra. Bu test, cumartesi sabahından pazar akşamına kadar küçük tercihlerine bakarak hafta sonu ruhunun dört tipten hangisine en yakın olduğunu gösterir.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Her soruda içinden gelen ilk seçeneği işaretle; bütçe ya da hava durumu gibi engelleri düşünmeden, gerçekten canının ne istediğine odaklan. Sonuçta sana en yakın hafta sonu tipini ve diğer iki tipe ne kadar yakın olduğunu yüzde olarak görürsün.

Bu test tamamen eğlence amaçlıdır; kişiliğini ölçmez ve bir iddiası yoktur. Hafta sonu ruhun mevsime, yorgunluğuna ve kiminle olduğuna göre değişebilir; belki bu hafta sonu bambaşka bir sonuç çıkar. Sonucunu arkadaşlarınla paylaşıp bir sonraki hafta sonu planını birlikte yapmak için güzel bir bahane olarak kullanabilirsin.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Cumartesi sabahı alarmsız uyandın. Aklına gelen ilk şey ne?
   - Hava güzel, hemen dışarı! _(Doğa kaçkını +2)_
   - Bugün hangi semti keşfetsem? _(Şehir kâşifi +2)_
   - Pijamalar bugün çıkmıyor _(Ev keyfi uzmanı +2)_
   - Kimlerle buluşsak? _(Sosyal kelebek +2)_
2. Hafta sonu kahvaltısı nerede?
   - Piknik örtüsüyle, bir orman kenarında _(Doğa kaçkını +2)_
   - Yeni açılan bir kahvaltı mekânında _(Şehir kâşifi +2)_
   - Kendi mutfağımda, yavaş yavaş _(Ev keyfi uzmanı +2)_
   - Kalabalık bir masada, herkesle _(Sosyal kelebek +2)_
3. Çantanda mutlaka ne olur?
   - Matara ve rüzgârlık _(Doğa kaçkını +2)_
   - Ulaşım kartı ve kulaklık _(Şehir kâşifi +2)_
   - Çanta mı? Kanepeden kalkmıyorum _(Ev keyfi uzmanı +2)_
   - Şarjı dolu telefon, grup sohbeti açık _(Sosyal kelebek +2)_
4. Hava yağmurlu. Planın ne olur?
   - Yağmurda yürüyüş de güzel _(Doğa kaçkını +2)_
   - Bir müze ya da sergi tam zamanı _(Şehir kâşifi +2)_
   - Battaniye, film ve sıcak bir içecek _(Ev keyfi uzmanı +2)_
   - Arkadaşları kutu oyunu için eve çağırırım _(Sosyal kelebek +2, Ev keyfi uzmanı +1)_
5. Telefonunun galerisinde hafta sonundan ne kalır?
   - Manzaralar ve gün batımı _(Doğa kaçkını +2)_
   - Sokaklar, vitrinler ve binalar _(Şehir kâşifi +2)_
   - Kitabım, kahvem ve evdeki köşem _(Ev keyfi uzmanı +2)_
   - Kalabalık grup fotoğrafları _(Sosyal kelebek +2)_
6. Pazar akşamı nasıl bitsin?
   - Ateş başında, yıldızların altında _(Doğa kaçkını +2)_
   - Küçük bir konser ya da tiyatro oyunuyla _(Şehir kâşifi +2)_
   - Erkenden yatakta, bir dizi bölümüyle _(Ev keyfi uzmanı +2)_
   - Dostlarla uzun bir akşam yemeğinde _(Sosyal kelebek +2)_
7. Sana bir hafta sonu tatili hediye edildi. Nereyi seçersin?
   - Bir dağ evi _(Doğa kaçkını +2)_
   - Hiç gitmediğim bir şehrin merkezi _(Şehir kâşifi +2)_
   - Seçmem, evde dinlenmek en güzeli _(Ev keyfi uzmanı +2)_
   - Arkadaşlarla birlikte tutulmuş bir yazlık _(Sosyal kelebek +2)_
8. Hafta sonundan en çok ne beklersin?
   - Temiz hava _(Doğa kaçkını +2)_
   - Yeni bir şey görmek _(Şehir kâşifi +2)_
   - Gerçekten dinlenmek _(Ev keyfi uzmanı +2)_
   - Sevdiklerimle vakit geçirmek _(Sosyal kelebek +2)_

**Sonuçlar**

#### Doğa kaçkını

_Hafta sonu geldi mi aklın şehrin dışında. Temiz hava, yürüyüş yolları ve gün batımı senin için en iyi dinlenme._

Beton ve ekranlardan uzaklaştığında kendine geliyorsun. Bir orman yolu, bir göl kenarı ya da sadece yeşil bir park bile sana iyi geliyor. Hava biraz bozsa da planını değiştirmiyorsun; yağmurda yürümek de bir deneyim. Arkadaşların seni çantası hep hazır, yol tarifi hep cebinde olan kişi olarak tanır. Bir sonraki rota için şimdiden fikrin vardır.

- Güçlü yönler: Kendini doğada hızla toparlarsın. · Plan bozulsa da keyfini kaçırmazsın. · Basit şeylerden mutlu olmayı bilirsin.
- Geliştirilebilir: Şehirde geçen hafta sonları sana uzun gelebilir. · Herkes senin temponda yürümeyebilir.
- Öneriler: Şehirdeki yeşil alanlardan bir “mini kaçış” listesi yap. · Bir sonraki rotaya ilk kez gelecek bir arkadaşını davet et.

#### Şehir kâşifi

_Yeni bir semt, gizli bir kafe, ilginç bir sergi… Şehrin her köşesinde keşfedilecek bir şey buluyorsun._

Senin için hafta sonu, yaşadığın şehri bir turist gibi gezmek için harika bir fırsat. Daha önce girmediğin bir sokak, yeni açılmış bir mekân ya da küçük bir sergi seni heyecanlandırıyor. Toplu taşıma kartın ve kulaklığın hep yanında. Arkadaşların, “Nereye gitsek?” sorusunun cevabını senden bekler; çünkü sen her hafta yeni bir yer bulursun.

- Güçlü yönler: Gündelik hayatta bile yenilik bulursun. · Şehrin kültürel hayatını iyi takip edersin. · Arkadaşlarına harika öneriler sunarsın.
- Geliştirilebilir: Hiç durmadan gezmek seni yorabilir. · Dinlenme gününü sürekli erteleyebilirsin.
- Öneriler: Ayda bir hafta sonunu tamamen plansız bırak. · Keşfettiğin yerleri bir haritada topla ve paylaş.

#### Ev keyfi uzmanı

_Pijama, battaniye, sevdiğin bir dizi ve yavaş bir kahvaltı. Senin için en iyi hafta sonu, kapıdan çıkmadan geçeni._

Hafta boyunca koşturduktan sonra evin senin için gerçek bir sığınak. Yavaş yavaş hazırlanan bir kahvaltı, yarım kalmış bir kitap ya da uzun bir film maratonu seni yeniden dolduruyor. Dinlenmeyi bir sanata dönüştürmüşsün. Arkadaşların bazen seni dışarı çıkarmak için ikna etmeye çalışır; ama senin evinde geçirilen bir akşamın tadını bilenler de az değildir.

- Güçlü yönler: Gerçekten dinlenmeyi bilirsin. · Küçük ritüellerden keyif alırsın. · Evini sıcak bir buluşma noktasına çevirirsin.
- Geliştirilebilir: Davetleri gereğinden sık geri çevirebilirsin. · Uzun süre evde kalmak enerjini düşürebilir.
- Öneriler: Arkadaşlarını bir ev akşamına davet et. · Kısa bir yürüyüşü hafta sonu ritüellerine ekle.

#### Sosyal kelebek

_Hafta sonu demek, sevdiklerinle vakit demek. Uzun sofralar, kalabalık buluşmalar ve bol sohbet seni mutlu ediyor._

Senin için mekân ya da etkinlikten çok, kiminle olduğun önemli. Grup sohbetini başlatan, kahvaltıyı organize eden, herkesi aynı masada toplayan çoğu zaman sensin. Kalabalık fotoğrafların ve uzun süren akşam yemeklerin hafta sonu galerini doldurur. Herkesi bir araya getirme enerjin çevrene neşe katıyor; arada bir kendine de küçük bir sessizlik payı ayırmayı unutma.

- Güçlü yönler: İnsanları bir araya getirmekte ustasın. · Ortama neşe ve sıcaklık katarsın. · Dostluklarını canlı tutarsın.
- Geliştirilebilir: Takvimini fazla doldurup yorulabilirsin. · Plan iptal olunca hayal kırıklığı yaşayabilirsin.
- Öneriler: Bir hafta sonu yalnızca iki kişilik bir buluşma planla. · Pazar akşamını kendine ayır.

---

## Test 6: Ne kadar meraklısın?

- Adres: `/test/ne-kadar-meraklisin/` · Kategori: Zihin ve Alışkanlıklar · Strateji: Klasik puanlama · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Ne kadar meraklısın? Eğlenceli merak testi
- SEO açıklaması: Bilmediğin her şeyi araştırır mısın? 8 soruluk eğlenceli testle merak seviyeni öğren, arkadaşlarınla karşılaştır.
- Kısa açıklama: Bilmediğin bir kelimeyi hemen araştırır mısın, yoksa takılmadan geçer misin? 8 soruda merak seviyeni keşfet.

**Açıklama**

Kimi insan bir sorunun cevabını öğrenmeden rahat edemez, kimi ise ihtiyaç duyduğu kadarını bilmekle yetinir. Kimi menüde bilmediği yemeği seçer, kimi her zamanki sevdiği tabağı. Bu test, gündelik hayattan küçük durumlara verdiğin cevaplara bakarak merakının ne kadar kolay alevlendiğini puanlar ve seni üç merak seviyesinden birine yerleştirir.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Her soruda en sık yaptığın şeyi seç. Her cevabın küçük bir puanı vardır; toplam puanın hangi aralığa düşerse o sonucu görürsün. Puanlar yalnızca bu testteki cevaplarına göre hesaplanır, başka hiçbir bilgi kullanılmaz.

Bu test eğlence amaçlıdır; zekâ, öğrenme becerisi ya da başarı ölçmez. Düşük bir puan merakının az olduğu anlamına gelmez; belki merakını yalnızca seni gerçekten ilgilendiren birkaç konuya saklıyorsundur. Yüksek bir puan da her şeyi bilmen gerektiği anlamına gelmez. Sonucunu arkadaşlarınla karşılaştırıp kimin en meraklı olduğunu görmek ve birbirinize yeni şeyler önermek için kullanabilirsin.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Anlamını bilmediğin bir kelimeyle karşılaştın. Ne yaparsın?
   - Hemen bakarım, kökenine de _(2 puan)_
   - Bağlamdan tahmin ederim, gerekirse bakarım _(1 puan)_
   - Pek takılmam, okumaya devam ederim _(0 puan)_
2. Kullandığın bir eşyanın nasıl çalıştığını hiç merak ettin mi?
   - Çalışıyorsa yeter _(0 puan)_
   - Ara sıra, bir video izlerim _(1 puan)_
   - Sık sık, açıp kurcaladığım bile oldu _(2 puan)_
3. Menüde daha önce hiç denemediğin bir yemek var.
   - Arkadaşımdan bir lokma isterim _(1 puan)_
   - Tabii ki onu sipariş ederim _(2 puan)_
   - Bildiğimi yerim _(0 puan)_
4. Hiç ilgini çekmeyen bir konuda belgesel başladı.
   - Kanalı değiştiririm _(0 puan)_
   - Yine de izlerim, belki ilginçtir _(2 puan)_
   - İlk beş dakikaya şans veririm _(1 puan)_
5. İnternette bir şey okurken…
   - Bağlantıdan bağlantıya saatler geçer _(2 puan)_
   - Aradığımı bulunca kapatırım _(0 puan)_
   - Bir iki bağlantıya daha tıklarım _(1 puan)_
6. Yeni tanıştığın biriyle sohbet ederken…
   - Ortak bir konu bulana kadar sohbet ederim _(1 puan)_
   - Daha çok o sorar, ben cevaplarım _(0 puan)_
   - Hayatına dair bir sürü soru sorarım _(2 puan)_
7. Bir bulmacada takıldın.
   - Hemen cevaba bakarım _(0 puan)_
   - Biraz uğraşır, sonra cevaba bakarım _(1 puan)_
   - Çözene kadar bırakmam _(2 puan)_
8. Bir yere ikinci kez gidiyorsun.
   - Bu sefer farklı bir yoldan giderim _(2 puan)_
   - Bildiğim yoldan ama etrafa daha dikkatli bakarak _(1 puan)_
   - Bildiğim en hızlı yoldan _(0 puan)_

**Sonuçlar**

#### Seçici meraklı — puan 0–6

_Merakını her şeye harcamıyorsun; seni gerçekten ilgilendiren konulara saklıyorsun. O konularda ise kimse senin kadar derine inemez._

Her yeni şeyin peşinden koşmak yerine, ihtiyacın olanla ilgilenmeyi tercih ediyorsun. Bu sana odak ve sakinlik kazandırıyor; dikkatin dağılmıyor. Ama sevdiğin bir konu açıldığında bambaşka birine dönüşebilirsin. Belki yalnızca birkaç alanda derin bilgin var ve bu gayet yeterli. Arada bir, hiç ilgini çekmeyen bir konuya küçük bir şans vermek sana sürpriz keşifler getirebilir.

- Güçlü yönler: Odaklanmayı ve önceliklendirmeyi bilirsin. · İlgilendiğin konularda derinleşirsin. · Gereksiz bilgi yüküyle yorulmazsın.
- Geliştirilebilir: Yeni deneyimleri gereğinden sık geri çevirebilirsin. · Sürpriz fırsatları kaçırabilirsin.
- Öneriler: Bu ay hiç bilmediğin bir konuda kısa bir video izle. · Bir arkadaşından en sevdiği konuyu sana anlatmasını iste.

#### Dengeli kâşif — puan 7–9

_Merakın canlı ama kontrollü. Yeni şeyleri denemekten keyif alıyor, ne zaman duracağını da biliyorsun._

Bilmediğin bir şeyle karşılaştığında biraz araştırıyor, ama saatlerce kaybolmuyorsun. Menüdeki yeni yemeği bazen deniyor, bazen bildiğini seçiyorsun. Bu denge sana hem yeni şeyler öğrenme hem de günlük hayatını düzenli tutma imkânı veriyor. Merakını biraz daha serbest bıraktığın günlerde ise en beklenmedik ilgi alanlarını keşfedebilirsin.

- Güçlü yönler: Yenilik ile düzeni dengelersin. · Öğrendiklerini pratiğe dökersin. · Farklı konularda sohbet edebilirsin.
- Geliştirilebilir: Bazen “sonra bakarım” deyip unutabilirsin. · Merak ettiğin konuları derinleştirmeyi erteleyebilirsin.
- Öneriler: Merak ettiklerini bir notta topla ve haftada birine bak. · Ayda bir, hiç denemediğin bir etkinliğe katıl.

#### Bitmeyen soru işareti — puan 10–16

_Her cevap sana yeni bir soru getiriyor. Bir bağlantıdan diğerine atlarken saatlerin nasıl geçtiğini anlamıyorsun._

Bir şeyin nasıl çalıştığını, neden öyle olduğunu ve başka türlü olup olamayacağını merak etmeden duramıyorsun. Yeni yemekler, yeni yollar, yeni insanlar; hepsi sana bir keşif fırsatı gibi görünüyor. Bu merak seni ilginç bir sohbet arkadaşı yapıyor. Bazen bir konudan diğerine atlarken asıl yapman gereken işi unutabilirsin; ama dünyayı ilginç bulman harika bir özellik.

- Güçlü yönler: Yeni bilgileri hızla öğrenirsin. · Sorunlara farklı açılardan bakarsın. · Sohbetlere ilginç konular getirirsin.
- Geliştirilebilir: Dikkatin kolayca dağılabilir. · Başladığın konuları yarım bırakabilirsin.
- Öneriler: Araştırmalarına küçük bir süre sınırı koy. · Öğrendiklerinden birini her hafta birine anlat.

---

## Test 7: Hangi kahve türüsün?

- Adres: `/test/hangi-kahve-tursun/` · Kategori: Eğlence · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Hangi kahve türüsün? Eğlenceli kahve testi
- SEO açıklaması: Espresso, Türk kahvesi, latte ya da soğuk demleme? 8 soruluk eğlenceli testle hangi kahve türü olduğunu öğren.
- Kısa açıklama: Hızlı ve net bir espresso mu, sohbetin eşlikçisi Türk kahvesi mi, yumuşak bir latte mi, sakin bir soğuk demleme mi?

**Açıklama**

Kahve sadece bir içecek değil, biraz da bir tavır. Kimi güne hızlı ve kararlı başlar, kimi acele etmeden, sohbetle. Kimi yumuşak ve uyumludur, kimi kendi temposunda, sakin ve özgün. Bu test, sabah alışkanlıklarından müzik zevkine, tatil tercihinden hediye seçimine kadar küçük sorulara verdiğin cevaplara bakarak hangi kahve türüne en çok benzediğini söyler.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Kahve içmiyor olman hiç sorun değil; sorular kahveyle değil, senin tarzınla ilgili. Sonuçta sana en yakın kahve türünü ve diğer iki türe ne kadar benzediğini yüzde olarak görürsün.

Bu test tamamen eğlence amaçlıdır; kişiliğini ölçmez, beslenme ya da sağlıkla ilgili bir öneri içermez. Sonuçlardaki kahve türleri yalnızca birer benzetmedir ve herhangi bir marka ya da ürünle ilgisi yoktur. Sonucunu arkadaşlarınla paylaş, kimin hangi kahve olduğunu karşılaştırın; belki bir sonraki kahve buluşmasının siparişleri de böylece belli olur.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Sabahın ilk saati nasıl geçer?
   - Hızlı ve hedef odaklı _(Espresso +2)_
   - Sohbetle, acele etmeden _(Türk kahvesi +2)_
   - Yumuşak bir başlangıçla _(Latte +2)_
   - Önceden hazırladığım planla, sakin sakin _(Soğuk demleme +2)_
2. Arkadaşların seni nasıl tarif eder?
   - Kısa ve net _(Espresso +2)_
   - Muhabbeti bol, sıcak _(Türk kahvesi +2)_
   - Tatlı ve uyumlu _(Latte +2)_
   - Sakin ve özgün _(Soğuk demleme +2)_
3. Tatil tercihin hangisi?
   - Kısa ama yoğun bir şehir turu _(Espresso +2)_
   - Köklü bir kasaba, uzun kahvaltılar _(Türk kahvesi +2)_
   - Rahat bir otel, havuz başı _(Latte +2)_
   - Az bilinen bir koy, kendi temponda _(Soğuk demleme +2)_
4. Bir işe nasıl yaklaşırsın?
   - Hemen başlar, hızla bitiririm _(Espresso +2)_
   - Önce herkesle konuşur, sonra başlarım _(Türk kahvesi +2)_
   - Ekibin ritmine uyarım _(Latte +2)_
   - Uzun uzun düşünür, sonra tek seferde çıkarırım _(Soğuk demleme +2)_
5. Kulaklığında hangi müzik çalıyor?
   - Tempolu ve enerjik _(Espresso +2)_
   - Eski, hikâyesi olan şarkılar _(Türk kahvesi +2)_
   - Yumuşak pop _(Latte +2)_
   - Sakin, elektronik ve sözsüz _(Soğuk demleme +2)_
6. Beklemek senin için…
   - Zor, her şey hemen olsun _(Espresso +2)_
   - Sohbet varsa sorun değil _(Türk kahvesi +2)_
   - Bir şey okurum, geçer _(Latte +2)_
   - Güzel şeyler zaman alır _(Soğuk demleme +2)_
7. Hangi hava seni mutlu eder?
   - Serin ve berrak bir sabah _(Espresso +2)_
   - Yağmurlu bir öğleden sonra _(Türk kahvesi +2)_
   - Güneşli bir sonbahar günü _(Latte +2)_
   - Sıcak bir yaz günü _(Soğuk demleme +2)_
8. Bir arkadaşına sürpriz hediye seçecek olsan?
   - İşe yarayan, şık bir alet _(Espresso +2)_
   - El yapımı, anlamlı bir şey _(Türk kahvesi +2)_
   - Yumuşacık bir battaniye _(Latte +2)_
   - Küçük bir atölyeden özgün bir ürün _(Soğuk demleme +2)_

**Sonuçlar**

#### Espresso

_Kısa, net ve etkili. Hızlı karar veriyor, işini dolandırmadan bitiriyorsun. Az ama öz, senin mottonun ta kendisi._

Tıpkı bir espresso gibi yoğun ve doğrudansın. Uzun açıklamalar yerine net cümleleri, belirsiz planlar yerine hızlı kararları seviyorsun. Bir işe girdin mi enerjinle herkesi harekete geçiriyorsun. Arkadaşların, bir şeyin hızla çözülmesi gerektiğinde ilk seni arar. Arada bir yavaşlayıp anın tadını çıkarmak, enerjini daha uzun süre korumana yardım eder.

- Güçlü yönler: Hızlı karar verirsin. · Enerjinle çevreni harekete geçirirsin. · Lafı dolandırmazsın.
- Geliştirilebilir: Beklemek ve yavaşlamak sana zor gelebilir. · Ayrıntılı sohbetlerde sabrın azalabilir.
- Öneriler: Gün içinde beş dakikalık, hiçbir şey yapmadığın bir mola ver. · Hızlı bir karardan önce bir kişinin fikrini sor.

#### Türk kahvesi

_Sen bir sohbet insanısın. Acele etmiyor, köklerine değer veriyor ve her buluşmayı bir hatıraya dönüştürüyorsun._

Senin için önemli olan sadece fincan değil, yanındaki sohbet. Ağır ağır pişen bir kahve gibi, ilişkilerine ve anılarına zaman ayırıyorsun. Gelenekleri, el emeğini ve hikâyesi olan şeyleri seviyorsun. Arkadaşların seninle oturduklarında saatin nasıl geçtiğini anlamaz. Bu sıcaklığın en güzel özelliğin; arada bir hızlanman gerektiğinde de kendine güvenebilirsin.

- Güçlü yönler: Sohbetleri derin ve sıcak tutarsın. · Geleneklere ve anılara değer verirsin. · İnsanlara zaman ayırmayı bilirsin.
- Geliştirilebilir: Hızlı karar gereken anlarda zorlanabilirsin. · Yeniliklere karşı biraz temkinli olabilirsin.
- Öneriler: Bu hafta hiç denemediğin bir tarifi ya da mekânı dene. · Bir sohbeti başlatmak için eski bir arkadaşına ulaş.

#### Latte

_Yumuşak, uyumlu ve herkesin sevdiği. Ortama kolayca uyuyor, insanlara kendilerini rahat hissettiriyorsun._

Tıpkı köpüklü bir latte gibi yumuşak ve sıcak bir tarzın var. Farklı insanlarla kolayca anlaşıyor, ortamın ritmine uyum sağlıyorsun. Konfor ve keyif senin için önemli; güzel bir battaniye, sevdiğin bir şarkı ve sakin bir öğleden sonra seni mutlu ediyor. Herkesle iyi geçinme becerin büyük bir güç; arada bir kendi tercihini öne çıkarmak da sana çok yakışır.

- Güçlü yönler: Her ortama kolayca uyum sağlarsın. · İnsanlara rahatlık verirsin. · Gündelik hayatın keyfini çıkarmayı bilirsin.
- Geliştirilebilir: Kendi isteğini geri plana atabilirsin. · Konfor alanından çıkmak sana zor gelebilir.
- Öneriler: Bir sonraki planı sen seç ve arkadaşlarını davet et. · Ayda bir, alışkın olmadığın bir şey dene.

#### Soğuk demleme

_Sabırlı, sakin ve özgünsün. Acele etmeden demleniyor, sonra herkesi şaşırtan bir sonuçla ortaya çıkıyorsun._

Soğuk demleme gibi, en iyi hâline zamanla ulaşıyorsun. Kalabalığın temposuna değil, kendi ritmine güveniyorsun. Az bilinen şeyleri keşfetmeyi, özgün tercihler yapmayı seviyorsun. Dışarıdan sakin görünsen de kafanda uzun uzun olgunlaşan fikirler var. Bu fikirleri biraz daha erken paylaşmak, çevrendekilerin seni daha iyi tanımasını sağlar.

- Güçlü yönler: Sabırlı ve soğukkanlısın. · Özgün tercihler yaparsın. · Fikirlerini olgunlaştırmadan ortaya koymazsın.
- Geliştirilebilir: Fikirlerini paylaşmayı erteleyebilirsin. · Hızlı tempolu ortamlarda geri planda kalabilirsin.
- Öneriler: Üzerinde düşündüğün bir fikri bu hafta biriyle paylaş. · Keşfettiğin özgün bir şeyi arkadaşlarına öner.

---

## Test 8: Ne kadar nostaljiksin?

- Adres: `/test/ne-kadar-nostaljiksin/` · Kategori: Eğlence · Strateji: Klasik puanlama · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Ne kadar nostaljiksin? Eğlenceli nostalji testi
- SEO açıklaması: Eski şarkılar, çocukluk fotoğrafları, saklanan mektuplar… 8 soruluk eğlenceli testle nostalji seviyeni öğren.
- Kısa açıklama: Eski bir şarkı çalınca o yıllara mı dönersin, yoksa hep yeniyi mi ararsın? 8 soruda nostalji seviyeni öğren.

**Açıklama**

Bazılarımız eski bir şarkının ilk notasında yıllar öncesine ışınlanır, çocukluk fotoğraflarına bakarken saatlerin nasıl geçtiğini anlamaz. Bazılarımız ise geçmişi güzel bir anı olarak bırakıp hep yeniyi, sıradakini merak eder. Bu test, anılar, eşyalar ve alışkanlıklarla ilgili küçük durumlara verdiğin cevapları puanlayarak ne kadar nostaljik olduğunu üç seviyeden biriyle gösterir.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Her soruda sana en yakın seçeneği işaretle. Her cevabın küçük bir puanı vardır; toplam puanın hangi aralığa düşerse o sonucu görürsün. Puanlar yalnızca bu testteki cevaplarına göre hesaplanır.

Bu test tamamen eğlence amaçlıdır ve bir iddiası yoktur. Nostaljik olmak geçmişte yaşamak anlamına gelmez; tıpkı yeniliği sevmenin anıları önemsememek anlamına gelmediği gibi. Sonucun, o günkü ruh haline ve son zamanlarda yaşadıklarına göre değişebilir. Sonucunu eski arkadaşlarınla paylaş; belki bir “hatırlıyor musun” sohbeti başlatır.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Radyoda yıllar önce sevdiğin bir şarkı çalmaya başladı.
   - Sesi açar, o yıllara dönerim _(2 puan)_
   - Keyifle dinlerim _(1 puan)_
   - Yeni çıkanları tercih ederim, değiştiririm _(0 puan)_
2. Çocukluk fotoğraflarına ne sıklıkla bakarsın?
   - Pek bakmam _(0 puan)_
   - Sık sık, albümleri karıştırmayı severim _(2 puan)_
   - Bayramlarda, aile toplanınca _(1 puan)_
3. Dolabın dibinde eski bir oyuncağını buldun.
   - Gülümser, fotoğrafını çekerim _(1 puan)_
   - Birine hediye ederim _(0 puan)_
   - Saklarım, belki bir rafa koyarım _(2 puan)_
4. Bir diziyi ya da filmi tekrar tekrar izlemek…
   - En sevdiğim şey, sahneleri ezbere bilirim _(2 puan)_
   - Arada bir olur _(1 puan)_
   - Hep yeni bir şey izlemeyi tercih ederim _(0 puan)_
5. Arkadaş buluşmalarında “Hatırlıyor musun?” sohbetini kim başlatır?
   - Pek kurmayız, yeni planları konuşuruz _(0 puan)_
   - Başkası başlatır, ben keyifle dinlerim _(1 puan)_
   - Genellikle ben _(2 puan)_
6. Telefonundaki eski mesajlar ne durumda?
   - Silemem, hepsi birer anı _(2 puan)_
   - Düzenli olarak temizlerim _(0 puan)_
   - Önemli olanları saklarım _(1 puan)_
7. Çocukken gittiğin bir yere yıllar sonra gittin.
   - Yeni hâlini merak ederim _(0 puan)_
   - Duygulanırım, her köşede bir anı var _(2 puan)_
   - Neler değişmiş diye bakarım _(1 puan)_
8. Plak, kaset ya da elle yazılmış bir mektup… Bunlardan biri sende hâlâ var mı?
   - Bir kutuda duruyor _(1 puan)_
   - Hayır, her şeyim dijital _(0 puan)_
   - Evet, hatta arada kullanırım _(2 puan)_

**Sonuçlar**

#### Bugünün insanı — puan 0–6

_Geçmişe pek takılmıyor, gözünü hep sıradakine çeviriyorsun. Yeni şarkılar, yeni yerler, yeni planlar seni heyecanlandırıyor._

Anıların senin için değerli, ama onlara uzun uzun bakmak yerine yeni deneyimler biriktirmeyi tercih ediyorsun. Eski eşyaları saklamak yerine sadeleştirmeyi, eski dizileri tekrar izlemek yerine yenilerini keşfetmeyi seviyorsun. Bu sana hafiflik ve hareket kazandırıyor. Arada bir eski bir albümü açmak ise beklemediğin kadar keyifli olabilir.

- Güçlü yönler: Değişime kolayca uyum sağlarsın. · Yeni şeyleri ilk deneyenlerdensin. · Eşyalarını ve dijital hayatını sade tutarsın.
- Geliştirilebilir: Güzel anıları kaydetmeyi unutabilirsin. · Eski dostluklarla bağın zayıflayabilir.
- Öneriler: Bu ayın en güzel anını bir yere not et. · Uzun süredir konuşmadığın bir arkadaşına yaz.

#### Tatlı nostaljik — puan 7–9

_Geçmişi sevgiyle hatırlıyor ama orada kalmıyorsun. Eski bir şarkı seni gülümsetiyor, sonra yoluna devam ediyorsun._

Anılarınla arandaki ilişki tam kıvamında. Bayramlarda eski fotoğraflara bakmayı, arkadaşlarla “hatırlıyor musun” sohbetlerini seviyorsun; ama yeni deneyimlere de kapın her zaman açık. Önemli mesajları ve eşyaları saklıyor, gerisini bırakmayı biliyorsun. Bu denge, hem köklerine bağlı hem de geleceğe meraklı biri olmanı sağlıyor.

- Güçlü yönler: Anılarına değer verirsin. · Geçmiş ile bugün arasında denge kurarsın. · Eski ve yeni dostlukları birlikte sürdürürsün.
- Geliştirilebilir: Neyi saklayıp neyi bırakacağına karar vermek seni zorlayabilir. · Bazı anıları sonra paylaşırım diye erteleyebilirsin.
- Öneriler: En sevdiğin beş fotoğraftan küçük bir albüm yap. · Eski bir şarkı listesini arkadaşlarınla paylaş.

#### Zaman yolcusu — puan 10–16

_Eski bir şarkı, bir koku ya da bir fotoğraf seni anında yıllar öncesine götürüyor. Anıların senin hazinen._

Geçmiş senin için canlı bir yer. Eski mesajları silemiyor, oyuncakları saklıyor, sevdiğin filmleri defalarca izliyorsun. Arkadaş buluşmalarında anıları başlatan, kimin neyi unuttuğunu hatırlayan kişi çoğu zaman sensin. Bu bağlılık seni sıcak ve vefalı biri yapıyor. Arada bir yeni anılar biriktirmek için kendine alan açmak, hazinene yeni parçalar ekler.

- Güçlü yönler: Vefalı ve bağlı bir dostsun. · Ayrıntıları ve anıları iyi hatırlarsın. · Ortak geçmişi canlı tutarsın.
- Geliştirilebilir: Eşya ve dijital arşivin hızla büyüyebilir. · Yeni deneyimlere başlamak sana zor gelebilir.
- Öneriler: Sakladığın eşyalardan birini anlamıyla birlikte birine hediye et. · Bu ay yepyeni bir anı biriktirmek için bir plan yap.

## Görseller ve alt metinler (adım C, 2026-12-06)

Özgün, yazısız çizimler; Pillow ile marka renklerinde üretildi (`manage.py build_content_images`, kod `apps/quizzes/art/`). Dosyalar `apps/quizzes/content/images/<test>/`: `cover.webp` (1920×1080, kartlarda 480/960 px WebP kopyaları otomatik üretilir) ve her sonuç için `<sonuç>.webp` (640×640, sitede yuvarlak kırpılır). Kapak zemini kategorinin rengindedir. Alt metinler JSON'da `cover_alt` / `image_alt` alanlarında; en fazla 150 karakter.

### Enerjini nereden topluyorsun?

| Görsel | Alt metin |
|---|---|
| Kapak | Ortasında şimşek olan mor bir güneş ve çevresinde sahne ışığı, kamp ateşi, pusula ve hilal simgeleri |
| Sahne ışığı | Sahneye düşen spot ışığının altında parlayan pembe bir yıldız çizimi |
| Sıcak ocak | Çapraz odunların üzerinde yanan pembe ve turuncu bir kamp ateşi çizimi |
| Keşif gezgini | İğnesi yön gösteren mor çerçeveli bir pusula çizimi |
| Sessiz liman | Hilal ayın altında sakin dalgalarda yüzen küçük bir yelkenli çizimi |

### Ekipte hangi rolü üstlenirsin?

| Görsel | Alt metin |
|---|---|
| Kapak | Birbirine geçen mor, pembe, yeşil ve turuncu yapboz parçaları ve çevresinde ampul, kutular, köprü ve büyüteç simgeleri |
| Fikir kıvılcımı | Etrafına ışık saçan turuncu bir ampul çizimi |
| Toparlayıcı | Düzenli biçimde üst üste dizilmiş renkli kutular ve yeşil bir onay işareti çizimi |
| Köprü kurucu | Su üzerindeki kemerli köprünün iki ucunda duran iki figür ve ortada bir kalp çizimi |
| Detay ustası | Merceğinde küçük bir yıldız görünen mor bir büyüteç çizimi |

### Çalışma tarzın nasıl?

| Görsel | Alt metin |
|---|---|
| Kapak | İşaretli maddeleri olan mor bir yapılacaklar panosu ve çevresinde ekip, hedef tahtası, müzik notası ve kâğıt uçak simgeleri |
| Takım oyuncusu | Yan yana duran üç renkli insan figürü ve üstlerinde küçük bir kalp çizimi |
| Stratejist | Tam ortasına ok saplanmış mor ve pembe bir hedef tahtası çizimi |
| Orkestra şefi | Müzik notaları ve ucunda yıldız parlayan bir şef çubuğu çizimi |
| Özgür ruh | Arkasında noktalı bir iz bırakarak bulutun üstünde süzülen kâğıt uçak çizimi |

### İletişim tarzın ne?

| Görsel | Alt metin |
|---|---|
| Kapak | İçinde üç nokta ve kalp olan iki konuşma balonu ve çevresinde megafon, terazi, kulaklık ve kitap simgeleri |
| Açık sözlü | Ses dalgaları yayan pembe bir megafon çizimi |
| Arabulucu | İki kefesi dengede duran, tepesinde kalp olan bir terazi çizimi |
| İyi dinleyici | Ortasında küçük bir kalp olan pembe bir kulaklık çizimi |
| Hikâye anlatıcısı | Sayfalarından yıldızlar yükselen açık bir kitap çizimi |

### Hafta sonu ruhun hangisi?

| Görsel | Alt metin |
|---|---|
| Kapak | Hafta sonu günleri kalp ve güneşle işaretlenmiş bir takvim ve çevresinde dağ, ev, şehir ve kelebek simgeleri |
| Doğa kaçkını | Güneşin önünde karlı zirveli mor dağlar ve küçük bir çam ağacı çizimi |
| Şehir kâşifi | Pencereleri ışıl ışıl renkli binalar ve üstlerinde bir konum işareti çizimi |
| Ev keyfi uzmanı | Çatısında kalp olan, pencerelerinden sıcak ışık sızan küçük bir ev çizimi |
| Sosyal kelebek | Pembe ve mor kanatlı, benekli bir kelebek çizimi |

### Ne kadar meraklısın?

| Görsel | Alt metin |
|---|---|
| Kapak | Mor bir daire içinde büyük beyaz soru işareti ve çevresinde teleskop, harita ve soru işareti simgeleri |
| Seçici meraklı | Tek bir parlak yıldıza çevrilmiş mor bir teleskop çizimi |
| Dengeli kâşif | Üzerinde noktalı bir rota ve konum işareti olan katlanmış bir harita çizimi |
| Bitmeyen soru işareti | Farklı boy ve renklerde bir sürü soru işareti çizimi |

### Hangi kahve türüsün?

| Görsel | Alt metin |
|---|---|
| Kapak | Buharı tüten mor bir cezve ve çevresinde espresso, Türk kahvesi, latte ve soğuk kahve simgeleri |
| Espresso | Kreması görünen, buharı tüten mor bir espresso fincanı çizimi |
| Türk kahvesi | Tabağında lokumuyla süslü bir Türk kahvesi fincanı çizimi |
| Latte | Köpüğünde kalp deseni olan katmanlı bir latte bardağı çizimi |
| Soğuk demleme | Buz küpleri ve pembe pipetiyle bir bardak soğuk demleme kahve çizimi |

### Ne kadar nostaljiksin?

| Görsel | Alt metin |
|---|---|
| Kapak | Mor bir kaset ve çevresinde akıllı telefon, polaroid fotoğraf ve kum saati simgeleri |
| Bugünün insanı | Ekranında mesaj balonları ve kalp bildirimi olan bir akıllı telefon çizimi |
| Tatlı nostaljik | Güneşli bir manzaranın polaroid fotoğrafı ve yanında pembe bir kalp çizimi |
| Zaman yolcusu | Etrafını renkli yaylar saran bir kum saati çizimi |
