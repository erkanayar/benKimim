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

---

# Faz 9 — Büyüme havuzu: 6 yeni test (taslak, 2026-12-07)

> Kaynak yine `apps/quizzes/content/quizzes/*.json`. Testler 9–14; içerik denetimi (yasaklı kelime, SEO uzunlukları, en az 120 kelimelik açıklama) ve yayın doğrulaması testlerle geçti.

## Özet

| # | Test | Kategori | Strateji | AI | Tür | Soru |
|---|---|---|---|---|---|---|
| 9 | Stres anında nasıl birisin? | Kişilik | Kategori eşleştirme | ✔ enrich | Kendini keşif | 8 |
| 10 | Arkadaş grubunda hangi rolsün? | İlişkiler ve İletişim | Kategori eşleştirme | — | Eğlence | 8 |
| 11 | Sabah insanı mısın, gece kuşu mu? | Yaşam Tarzı | Klasik puanlama | — | Eğlence | 8 |
| 12 | Karar verirken nasıl düşünürsün? | Zihin ve Alışkanlıklar | Özellik profili | ✔ enrich | Kendini keşif | 8 |
| 13 | Hangi mevsimsin? | Eğlence | Kategori eşleştirme | — | Eğlence | 8 |
| 14 | Nasıl öğreniyorsun? | Kariyer ve Çalışma | Kategori eşleştirme | — | Kendini keşif | 8 |

---

## Test 9: Stres anında nasıl birisin?

- Adres: `/test/stres-aninda-nasil-birisin/` · Kategori: Kişilik · Strateji: Kategori eşleştirme · AI: enrich · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: Stres anında nasıl birisin? Kendini tanıma testi
- SEO açıklaması: Zor anlarda sakin mi kalıyorsun, harekete mi geçiyorsun? 8 soruluk ücretsiz testle stres anındaki tavrını keşfet.
- Kısa açıklama: İşler sarpa sardığında sakinleşip dümene mi geçiyorsun, hemen harekete mi, birine mi açılıyorsun, liste mi yapıyorsun? 8 soruda keşfet.

**Açıklama**

Herkes zaman zaman zor anlar yaşar: son dakikaya kalan bir iş, planların bozulduğu bir gün ya da üst üste gelen küçük aksilikler. Bu anlarda kimimiz derin bir nefes alıp sakinleşir, kimimiz hemen çözüm aramaya koyulur, kimimiz bir arkadaşını arar, kimimiz de oturup her şeyi bir listeye döker. Bu test, gündelik durumlara verdiğin cevaplara bakarak baskı altındayken en çok hangi yolu seçtiğini gösterir.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Doğru ya da yanlış cevap yoktur; kendini en çok hangi seçenekte görüyorsan onu işaretlemen yeterli. Sonuçta sana en yakın tavrı ve diğer tavırlara ne kadar benzediğini görürsün. İstersen cevaplarına göre hazırlanan kısa, kişisel bir yorum da alabilirsin.

Bu test bir stres ölçeği ya da psikolojik bir değerlendirme değildir; kaygı veya stres düzeyini ölçtüğünü iddia etmez. Sonucunu, kendini gözlemlemen için eğlenceli bir başlangıç noktası olarak gör. Uzun süredir kendini çok bunalmış hissediyorsan bir uzmana danışmak her zaman iyi bir fikirdir.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Teslim tarihine bir gün kala işin yarısının bittiğini fark ettin. İlk tepkin ne olur?
   - Derin bir nefes alır, neyin yetişeceğine sakince bakarım _(Sakin kaptan +2)_
   - Hemen oturur, en kritik kısımdan başlarım _(Hızlı çözümcü +2)_
   - Birine durumu anlatır, fikrini sorarım _(Paylaşarak rahatlayan +2)_
   - Kalan işleri listeler, saat saat plan yaparım _(Liste ustası +2)_
2. Yolculuğa çıkacağın gün uçuşun iptal oldu. Ne yaparsın?
   - Önce bir kahve alır, seçenekleri düşünürüm _(Sakin kaptan +2)_
   - Hemen başka bir uçuş ya da otobüs ararım _(Hızlı çözümcü +2)_
   - Yakın birini arayıp dertleşirim _(Paylaşarak rahatlayan +2)_
   - Tüm alternatifleri yazıp karşılaştırırım _(Liste ustası +2)_
3. Kalabalık ve gergin bir toplantıdasın. Sen hangisisin?
   - Ortamı yumuşatan sakin ses _(Sakin kaptan +2)_
   - "Ne yapıyoruz?" diye somut adım isteyen kişi _(Hızlı çözümcü +2)_
   - Herkesin ne hissettiğini anlamaya çalışan kişi _(Paylaşarak rahatlayan +2)_
   - Konuşulanları not alıp toparlayan kişi _(Liste ustası +2)_
4. Zor bir günün akşamında seni en çok ne rahatlatır?
   - Sessiz bir ortamda biraz kendi başıma kalmak _(Sakin kaptan +2)_
   - Ertelediğim bir işi bitirmek _(Hızlı çözümcü +2)_
   - Bir arkadaşla uzun bir telefon konuşması _(Paylaşarak rahatlayan +2)_
   - Yarının planını yapıp kafamı boşaltmak _(Liste ustası +2)_
5. Bilgisayarın tam önemli bir anda çöktü. Aklından ne geçer?
   - "Panik yok, bir çözümü vardır" _(Sakin kaptan +2)_
   - "Hemen yeniden başlatayım, olmazsa başka bilgisayar bulurum" _(Hızlı çözümcü +2)_
   - "Bunu anlamayan birini arayıp söylenmem lazım" _(Paylaşarak rahatlayan +1, Hızlı çözümcü +1)_
   - "Neyi kaybettim, neyi kurtarabilirim, sırayla bakayım" _(Liste ustası +2)_
6. Arkadaşların seni stresli bir anda nasıl tarif eder?
   - "Hiç belli etmez, sakin görünür" _(Sakin kaptan +2)_
   - "Hemen kolları sıvar" _(Hızlı çözümcü +2)_
   - "Bizi arar, konuşunca rahatlar" _(Paylaşarak rahatlayan +2)_
   - "Defterini çıkarır" _(Liste ustası +2)_
7. Aynı hafta üç farklı işin teslimi çakıştı. Nasıl ilerlersin?
   - Birini erteleyebilir miyim diye sakince bakarım _(Sakin kaptan +1, Liste ustası +1)_
   - En kolayından başlayıp hızla bitiririm _(Hızlı çözümcü +2)_
   - Yardım isteyebileceğim birini bulurum _(Paylaşarak rahatlayan +2)_
   - Takvime yerleştirip her güne bir parça veririm _(Liste ustası +2)_
8. Stresli bir dönem bittiğinde ilk ne yaparsın?
   - Kendime sessiz ve sakin bir gün ayırırım _(Sakin kaptan +2)_
   - Hemen yeni bir işe girişirim _(Hızlı çözümcü +2)_
   - Sevdiklerimle buluşup kutlarım _(Paylaşarak rahatlayan +2)_
   - Neler iyi gitti, neler gitmedi, not alırım _(Liste ustası +2)_

**Sonuçlar**

#### Sakin kaptan

_Fırtına çıktığında önce derin bir nefes alıyor, sonra dümene geçiyorsun. Panik yerine sakinlik senin süper gücün._

İşler karıştığında herkes telaşlanırken sen bir adım geri çekilip durumu tartıyorsun. Bu sakinlik çevrendekilere de iyi geliyor; zor bir günde insanlar senin yanında daha rahat nefes alıyor. Hemen tepki vermek yerine resmin bütününe bakmayı seçiyorsun. Yalnız bu sakinlik bazen dışarıdan ilgisizlik gibi görünebilir ya da harekete geçmen gereken anı biraz geciktirebilir.

- Güçlü yönler: Baskı altında soğukkanlı kalırsın. · Çevrendekilere güven verirsin. · Aceleyle karar vermek yerine durumu tartarsın.
- Geliştirilebilir: Sakinliğin bazen ilgisizlik gibi algılanabilir. · Hızlı davranman gereken anları kaçırabilirsin.
- Öneriler: Sakin kalırken ne düşündüğünü çevrendekilerle kısaca paylaş. · Gerçekten acil olan işler için kendine küçük bir süre sınırı koy.

#### Hızlı çözümcü

_Sorun mu var? Beklemek sana göre değil. Kolları sıvayıp hemen harekete geçiyor, çözüm bulana kadar durmuyorsun._

Stresli bir durumda en çok iyi gelen şey senin için bir şeyler yapmak. Oturup düşünmek yerine telefonu eline alıyor, ilk adımı atıyor, işi yoluna koyuyorsun. Bu enerji çoğu zaman sorunların hızla çözülmesini sağlıyor ve çevrendekiler zor bir anda ilk seni arıyor. Yine de her sorun hemen çözülmüyor; bazen biraz beklemek, en hızlı çözümden daha iyi sonuç verebilir.

- Güçlü yönler: Zor anlarda harekete geçmekten çekinmezsin. · Somut adımlarla ilerlersin. · Krizleri hızla toparlarsın.
- Geliştirilebilir: Düşünmeden hareket ettiğin anlar olabilir. · Kendine dinlenme payı bırakmayı unutabilirsin.
- Öneriler: Harekete geçmeden önce kendine bir dakikalık düşünme molası ver. · Sorun çözüldükten sonra yorgunluğunu fark etmek için kısa bir ara ver.

#### Paylaşarak rahatlayan

_Zor anlarda yalnız kalmak yerine güvendiğin birine açılıyorsun. Bir sohbet, en büyük yükü bile hafifletiyor._

Senin için stresi azaltmanın en iyi yolu onu paylaşmak. Bir arkadaşınla konuşmak, birinin seni dinlemesi ya da birlikte gülmek, kafandaki karmaşayı toparlamana yardım ediyor. Bu yüzden ilişkilerin senin için güçlü bir destek ağı. Başkalarının zor anlarında da kapın hep açık. Yalnız bazen kendi duygularını anlamak için biraz yalnız kalmak da iyi gelebilir.

- Güçlü yönler: Güçlü bir destek ağın vardır. · Duygularını ifade etmekten çekinmezsin. · Başkalarının zor anlarında iyi bir dayanaksın.
- Geliştirilebilir: Kendi başına sakinleşmekte zorlanabilirsin. · Bazen başkalarının fikirlerine fazla yaslanabilirsin.
- Öneriler: Birine açılmadan önce ne hissettiğini kendine bir cümleyle anlat. · Zor bir günün sonunda kısa, yalnız bir yürüyüşü de dene.

#### Liste ustası

_Kafandaki karmaşayı kâğıda döküyor, her şeyi sıraya koyuyorsun. Plan hazır olunca içine su serpiliyor._

Stres seni dağıtmak yerine düzenlemeye itiyor. Oturup yapılacakları yazıyor, öncelikleri belirliyor ve adım adım ilerliyorsun. Elinde bir plan olduğunda en zor durum bile daha yönetilebilir görünüyor. Bu düzen hem sana hem çevrene güven veriyor. Yine de her şey planlandığı gibi gitmeyebilir; listeye sığmayan sürprizlere biraz esneklik payı bırakmak işini kolaylaştırır.

- Güçlü yönler: Karmaşayı düzene sokarsın. · Öncelikleri iyi belirlersin. · Adım adım ilerleyerek işi bitirirsin.
- Geliştirilebilir: Plan bozulunca beklediğinden fazla etkilenebilirsin. · Plan yapmak bazen harekete geçmeyi geciktirebilir.
- Öneriler: Listene bir madde olarak 'beklenmedik şeyler' payı ekle. · Planın yarısı hazır olduğunda ilk adımı atmayı dene.

---

## Test 10: Arkadaş grubunda hangi rolsün?

- Adres: `/test/arkadas-grubunda-hangi-rolsun/` · Kategori: İlişkiler ve İletişim · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Arkadaş grubunda hangi rolsün? Eğlenceli test
- SEO açıklaması: Organizatör, neşe kaynağı, sırdaş ya da maceracı? 8 soruluk eğlenceli testle arkadaş grubundaki rolünü öğren.
- Kısa açıklama: Planı kuran organizatör mü, herkesi güldüren neşe kaynağı mı, sırları saklayan sırdaş mı, yeni maceralar bulan kâşif mi? 8 soruda öğren.

**Açıklama**

Her arkadaş grubunun görünmez bir rol dağılımı vardır. Biri buluşmanın yerini ve saatini ayarlar, biri ortam soğuduğunda herkesi güldürür, biri dertleri dinler ve sırları saklar, biri de "Hadi bu hafta sonu bambaşka bir şey yapalım" diye herkesi yeni maceralara sürükler. Bu test, arkadaşlarınla geçirdiğin anlara dair küçük sorulara verdiğin cevaplardan grubundaki rolünü tahmin eder.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Doğru ya da yanlış cevap yoktur; aklına ilk gelen seçeneği işaretlemen yeterli. Sonuçta sana en yakın rolü ve diğer rollere ne kadar benzediğini yüzde olarak görürsün.

Bu test eğlence amaçlıdır; ilişkilerini ya da kişiliğini ölçmez. Çoğu insan farklı gruplarda farklı roller üstlenir; iş arkadaşlarınla başka, çocukluk arkadaşlarınla başka biri olabilirsin. Sonucunu arkadaş grubunla paylaş ve herkesin kendini nasıl gördüğünü karşılaştırın; tahminleriniz birbirini tutuyor mu, birlikte bakın.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Arkadaş grubunun mesajlaşma grubunda en çok ne yaparsın?
   - Buluşma için anket açar, gün belirlerim _(Organizatör +2)_
   - Komik videolar ve çıkartmalar atarım _(Neşe kaynağı +2)_
   - Pek yazmam ama birebir mesajlarda hep oradayım _(Sırdaş +2)_
   - "Şuraya gidelim mi?" diye yeni yerler paylaşırım _(Maceracı +2)_
2. Bir arkadaşının doğum günü yaklaşıyor. Senin katkın ne olur?
   - Sürpriz partiyi baştan sona ben ayarlarım _(Organizatör +2)_
   - Herkesi güldürecek bir konuşma hazırlarım _(Neşe kaynağı +2)_
   - Ona özel, anlamlı bir hediye seçerim _(Sırdaş +2)_
   - Hiç yapılmamış bir deneyim hediye ederim _(Maceracı +2)_
3. Gece yarısı bir arkadaşın "Konuşabilir miyiz?" diye yazdı. Ne yaparsın?
   - Hemen ararım, ne olduysa dinlerim _(Sırdaş +2)_
   - Önce onu biraz güldürüp moralini yükseltirim _(Neşe kaynağı +2)_
   - Ertesi gün buluşmak için plan yaparım _(Organizatör +2)_
   - "Hadi kafa dağıtmaya çıkalım" derim _(Maceracı +2)_
4. Tatil planı yapılıyor. Sen ne yaparsın?
   - Konaklamayı, ulaşımı ve bütçeyi hesaplarım _(Organizatör +2)_
   - Yolculuğun eğlenceli geçmesini sağlarım _(Neşe kaynağı +2)_
   - Herkesin ne istediğini dinleyip ortayı bulurum _(Sırdaş +1, Organizatör +1)_
   - Kimsenin bilmediği bir rota öneririm _(Maceracı +2)_
5. Grupta küçük bir tartışma çıktı. Nasıl davranırsın?
   - Konuyu toparlayıp bir sonraki plana geçeriz _(Organizatör +2)_
   - Bir espriyle gerginliği dağıtırım _(Neşe kaynağı +2)_
   - Sonra iki tarafla ayrı ayrı konuşurum _(Sırdaş +2)_
   - Ortam değişsin diye herkesi dışarı çıkarırım _(Maceracı +2)_
6. Arkadaşlarının telefonunda adın nasıl kayıtlı olabilir?
   - "Plan Bakanı" _(Organizatör +2)_
   - "Kahkaha Makinesi" _(Neşe kaynağı +2)_
   - "Dert Ortağı" _(Sırdaş +2)_
   - "Yolda" _(Maceracı +2)_
7. Hafta sonu boş. Gruba ne önerirsin?
   - Herkesin geleceği bir kahvaltı, saati de belli _(Organizatör +2)_
   - Oyun gecesi, bol kahkahalı _(Neşe kaynağı +2)_
   - Birkaç kişiyle sakin bir sohbet akşamı _(Sırdaş +2)_
   - Daha önce hiç gitmediğimiz bir kasabaya günübirlik gezi _(Maceracı +2)_
8. Yıllar sonra arkadaşların seni en çok hangi anıyla hatırlar?
   - Kusursuz organize ettiğim o büyük buluşma _(Organizatör +2)_
   - Hepimizin gözünden yaş gelene kadar güldüğümüz an _(Neşe kaynağı +2)_
   - Zor bir günde yanlarında olduğum gece _(Sırdaş +2)_
   - Birlikte kaybolup en güzel yeri bulduğumuz yolculuk _(Maceracı +2)_

**Sonuçlar**

#### Organizatör

_Grubun planlarını kuran, mesaj grubunu canlı tutan ve "Saat kaçta, nerede?" sorusunun cevabını bilen kişi sensin._

Sen olmasan o buluşma belki hiç gerçekleşmezdi. Herkesin uygun olduğu günü buluyor, yeri ayarlıyor, son dakika değişikliklerini toparlıyorsun. Arkadaşların bir şey planlamak istediğinde ilk sana yazıyor. Bu rol çoğu zaman görünmez ama grubun bir arada kalmasında büyük payın var. Arada bir planı başkasına bırakıp sadece keyfini çıkarmak da sana iyi gelebilir.

- Güçlü yönler: İnsanları bir araya getirirsin. · Ayrıntıları kaçırmazsın. · Grubun düzenli buluşmasını sağlarsın.
- Geliştirilebilir: Her şeyi üstlenip yorulabilirsin. · Plan bozulunca canın sıkılabilir.
- Öneriler: Bir sonraki buluşmanın planını başka birine bırak. · Plansız, kendiliğinden gelişen bir buluşmaya da şans ver.

#### Neşe kaynağı

_Ortam soğuduğunda ısıtan, en sıkıcı anı bile komik bir hikâyeye çeviren kişi sensin. Seninle her buluşma bir anıya dönüşüyor._

Grubun gülme sebebi çoğu zaman sensin. Esprilerin, taklitlerin ya da en sıradan olayı anlatış biçimin herkesi kahkahaya boğuyor. Bir buluşmaya geldiğinde ortamın enerjisi yükseliyor. Bu neşe, zor günlerde arkadaşlarına da iyi geliyor. Yalnız bazen kendi dertlerini şakaların arkasına saklayabilirsin; ciddi bir şeyi paylaşmak da arkadaşlığın bir parçası.

- Güçlü yönler: Ortamı hemen canlandırırsın. · Zor anlarda bile gülmeyi bulursun. · Unutulmaz anılar yaratırsın.
- Geliştirilebilir: Kendi dertlerini şakayla geçiştirebilirsin. · Ciddi anlarda espri yapmak bazen yanlış anlaşılabilir.
- Öneriler: Güvendiğin bir arkadaşınla şakasız, uzun bir sohbet et. · Ortamın havasını okumak için espriden önce bir an bekle.

#### Sırdaş

_Arkadaşların bir derdi olduğunda ilk sana geliyor. İyi dinliyor, sırları saklıyor ve doğru zamanda doğru sözü söylüyorsun._

Grubun güvenli limanı sensin. İnsanlar sana açılırken kendilerini rahat hissediyor, çünkü yargılamadan dinliyor ve söylenenleri kendine saklıyorsun. Bir sorun olduğunda tavsiyene güveniliyor. Kalabalık ortamlarda belki en çok konuşan sen değilsin ama birebir sohbetlerde gerçek bağlar kuruyorsun. Başkalarını dinlerken kendi duygularını paylaşmayı da ihmal etme.

- Güçlü yönler: Güvenilir ve sır saklayan birisin. · İnsanları yargılamadan dinlersin. · Derin ve kalıcı bağlar kurarsın.
- Geliştirilebilir: Başkalarının yükünü fazla sırtlanabilirsin. · Kendi dertlerini paylaşmakta geri durabilirsin.
- Öneriler: Bu hafta bir arkadaşına kendi gündemini anlat. · Dinlemekten yorulduğunda bunu nazikçe söylemekten çekinme.

#### Maceracı

_"Hadi bu sefer farklı bir şey yapalım!" diyen sensin. Yeni mekânlar, yeni deneyimler ve plansız yolculuklar senin işin._

Grubu alışkanlıklarından çıkaran kişi sensin. Herkes aynı kafeye gitmeye hazırlanırken sen yeni açılan bir yeri, hiç gidilmemiş bir koyu ya da denenmemiş bir etkinliği öneriyorsun. Senin sayende grubun en güzel hikâyeleri yazılıyor. Merakın ve cesaretin bulaşıcı. Yalnız herkes senin kadar hızlı değil; bazen grubun temposuna uymak, maceranın herkese keyif vermesini sağlar.

- Güçlü yönler: Gruba yeni deneyimler kazandırırsın. · Değişikliğe kolay uyum sağlarsın. · Cesaretinle başkalarına ilham verirsin.
- Geliştirilebilir: Rutinleri sıkıcı bulup erteleyebilirsin. · Herkesin aynı hevesi taşımadığını gözden kaçırabilirsin.
- Öneriler: Bir sonraki macerayı grupla birlikte seçin. · Tanıdık bir buluşmanın da keyfini çıkarmayı dene.

---

## Test 11: Sabah insanı mısın, gece kuşu mu?

- Adres: `/test/sabah-insani-misin-gece-kusu-mu/` · Kategori: Yaşam Tarzı · Strateji: Klasik puanlama · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Sabah insanı mısın, gece kuşu mu? Eğlenceli test
- SEO açıklaması: Erken kuş mu, gece kuşu mu, yoksa esnek saatli mi? 8 soruluk eğlenceli testle gün içindeki ritmini öğren.
- Kısa açıklama: Güneşle birlikte mi uyanıyorsun, yoksa en verimli saatlerin herkes uyurken mi başlıyor? 8 soruda gün içindeki ritmini keşfet.

**Açıklama**

Kimimiz alarmdan önce gözünü açar ve sabahın sessizliğini sever; kimimiz için gün ancak öğleden sonra başlar, en iyi fikirler gece yarısına doğru gelir. Bir de ikisinin arasında, duruma göre ritmini ayarlayabilenler var. Bu test, uyku alışkanlıklarından hafta sonu tercihlerine kadar gündelik sorulara verdiğin cevaplara bakarak gün içindeki ritmini tahmin eder.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Her soruda sana en uygun seçeneği işaretlemen yeterli. Sonuçta üç ritimden hangisine yakın olduğunu ve kısa bir açıklamasını görürsün.

Bu test eğlence amaçlıdır; uyku düzenini ya da sağlığını değerlendirmez ve tıbbi bir öneri içermez. Ritmimiz yaşa, işe, mevsime ve hayatımızdaki döneme göre değişebilir. Uykuyla ilgili sürekli bir sorun yaşıyorsan bir sağlık uzmanına danışmak en doğrusu. Sonucunu arkadaşlarınla paylaş; belki bir sonraki buluşmanın saatini de böylece daha kolay belirlersiniz.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Hafta sonu alarm yok. Kendiliğinden kaçta uyanırsın?
   - Hafta içindeki saatte, belki daha erken _(0 puan)_
   - Biraz geç ama öğleni bulmadan _(1 puan)_
   - Öğlen ya da sonrası _(2 puan)_
2. Günün hangi saatinde kafan en iyi çalışır?
   - Sabah erken _(0 puan)_
   - Öğleden sonra _(1 puan)_
   - Gece geç saatlerde _(2 puan)_
3. Gece yarısı bir arkadaşın "Çıkalım mı?" diye yazdı. Ne yaparsın?
   - Çoktan uyumuşumdur _(0 puan)_
   - Bağlıdır, keyfime göre _(1 puan)_
   - Hemen hazırlanırım _(2 puan)_
4. Kahvaltı senin için ne ifade eder?
   - Günün en sevdiğim öğünü _(0 puan)_
   - Vakit varsa güzel _(1 puan)_
   - Benim kahvaltım öğlen yapılır _(2 puan)_
5. Sabah alarmı çaldığında ne olur?
   - Genelde ondan önce uyanmış olurum _(0 puan)_
   - Bir kez ertelerim, sonra kalkarım _(1 puan)_
   - Birkaç kez erteler, son dakikada kalkarım _(2 puan)_
6. En sevdiğin yürüyüş saati hangisi?
   - Gün doğarken _(0 puan)_
   - Gün batarken _(1 puan)_
   - Sokakların sessizleştiği gece saatleri _(2 puan)_
7. Uzun bir yolculuğa çıkacaksın. Hangi saati seçersin?
   - Sabahın köründe, yollar boşken _(0 puan)_
   - Gün ortasında, rahat rahat _(1 puan)_
   - Gece, herkes uyurken _(2 puan)_
8. Bir dizinin yeni bölümü gece yarısı yayınlanıyor. Ne yaparsın?
   - Sabah kalkınca izlerim _(0 puan)_
   - Ertesi akşam izlerim _(1 puan)_
   - Yayınlandığı anda izlerim _(2 puan)_

**Sonuçlar**

#### Erken kuş — puan 0–5

_Gün doğarken uyanıyor, herkes daha yataktayken işlerinin yarısını bitiriyorsun. Sabahın sessizliği senin en verimli zamanın._

Senin için günün en güzel saatleri sabahın ilk saatleri. Kahveni ya da çayını sessizlik içinde içmek, şehir uyanmadan yürüyüşe çıkmak ya da güne bir listeyle başlamak sana iyi geliyor. Enerjin öğleden önce zirvede. Akşamları ise erkenden yorulman ve gece yarısına kadar süren buluşmalarda göz kapaklarının ağırlaşması çok normal. Arkadaşların seni bazen kahvaltıya, nadiren gece yarısı sohbetine davet ediyor olabilir.

- Güçlü yönler: Güne erken ve planlı başlarsın. · Sabah saatlerinde odaklanman kolaydır. · Düzenli bir günlük ritmin vardır.
- Geliştirilebilir: Geç saatlerdeki buluşmalar seni yorabilir. · Akşam saatlerinde enerjin hızla düşebilir.
- Öneriler: Önemli işlerini öğleden önceye yerleştir. · Arkadaşlarınla arada bir kahvaltı buluşması öner.

#### Esnek saatli — puan 6–10

_Ne tam sabahçısın ne tam gececi. Duruma göre ritmini ayarlıyor, hem kahvaltıya hem gece sohbetine yetişebiliyorsun._

Gün içindeki ritmin oldukça esnek. Gerektiğinde erken kalkabiliyor, gerektiğinde gece geç saate kadar ayakta kalabiliyorsun. Bu uyum yeteneği, farklı programları olan insanlarla vakit geçirmeni kolaylaştırıyor. Enerjin çoğunlukla gün ortasında yüksek. Yalnız bu esneklik bazen düzensizliğe dönüşebilir; hangi saatlerde gerçekten en iyi hissettiğini fark etmek işini kolaylaştırır.

- Güçlü yönler: Farklı programlara kolay uyum sağlarsın. · Hem sabah hem akşam planlarına katılabilirsin. · Değişen koşullarda dengeni korursun.
- Geliştirilebilir: Uyku saatlerin zamanla düzensizleşebilir. · En verimli saatlerini fark etmeyebilirsin.
- Öneriler: Bir hafta boyunca enerjinin en yüksek olduğu saati not et. · Hafta içi ve hafta sonu kalkış saatlerini birbirine yakın tut.

#### Gece kuşu — puan 11–16

_Herkes uyurken senin günün yeni başlıyor. En iyi fikirlerin, en derin sohbetlerin ve en verimli saatlerin gecenin ilerleyen saatlerinde._

Sabah alarmı senin için küçük bir savaş olabilir ama gece olunca bambaşka birine dönüşüyorsun. Sessizlik, loş ışık ve kimsenin rahatsız etmediği saatler seni yaratıcı kılıyor. Film maratonları, uzun sohbetler ve gece yarısı fikirleri senin alanın. Yine de dünyanın büyük kısmı gündüz çalışıyor; sabah işlerin olduğunda yeterince dinlenebilmek için akşamlarına küçük bir sınır koymak iyi gelebilir.

- Güçlü yönler: Gece saatlerinde yaratıcılığın artar. · Sessiz saatlerde derin odaklanabilirsin. · Gece sohbetlerinin vazgeçilmez ismisin.
- Geliştirilebilir: Sabah saatleri sana zor gelebilir. · Geç yatmak ertesi günü etkileyebilir.
- Öneriler: Sabah işlerin olan günlerin öncesinde ekranları erken kapat. · Yaratıcı işlerini akşam saatlerine planla.

---

## Test 12: Karar verirken nasıl düşünürsün?

- Adres: `/test/karar-verirken-nasil-dusunursun/` · Kategori: Zihin ve Alışkanlıklar · Strateji: Özellik profili · AI: enrich · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 3 dk
- SEO başlığı: Karar verirken nasıl düşünürsün? Karar profili testi
- SEO açıklaması: Analiz mi, sezgi mi? Hızlı mı, temkinli mi? 8 soruluk ücretsiz testle karar verme tarzını keşfet, sonucunu paylaş.
- Kısa açıklama: Bilgi toplayıp tartıyor musun, içinden geleni mi dinliyorsun? Hızlı mı karar veriyorsun, zaman mı tanıyorsun? 8 soruda karar profilini keşfet.

**Açıklama**

Gün boyunca irili ufaklı yüzlerce karar veririz: ne yiyeceğimizden hangi işe başvuracağımıza kadar. Kimimiz yorumları okumadan tek adım atmaz, kimimiz içinden geleni dinler. Kimimiz saniyeler içinde karar verir, kimimiz üzerine bir gece uyumayı tercih eder. Bu test, gündelik durumlara verdiğin cevaplardan iki eksende bir karar profili çıkarır: karar öncesinde ne kadar bilgi toplayıp tarttığın ve ne kadar hızlı karar verdiğin.

Test 8 sorudan oluşur ve yaklaşık 3 dakika sürer. Doğru ya da yanlış cevap yoktur; sana en yakın seçeneği işaretlemen yeterli. Sonuçta dört karar tarzından sana en yakın olanı, iki eksendeki yerini ve diğer tarzlara ne kadar yakın olduğunu görürsün. İstersen cevaplarına göre hazırlanan kısa, kişisel bir yorum da alabilirsin.

Bu test bir zekâ, yetenek ya da psikolojik ölçüm değildir; karar verme becerini puanlamaz. Çoğu insan konuya göre farklı bir tarz kullanır: market alışverişinde hızlı, ev seçerken titiz olabilirsin. Sonucunu, kendini gözlemlemen için eğlenceli bir başlangıç noktası olarak gör.

**Özellikler (eksenler)**

- `analiz` Bilgi toplama ve tartma: Karar vermeden önce seçenekleri araştırma, karşılaştırma ve tartma isteğin.
- `hiz` Karar hızı: Bir seçeneğe ne kadar çabuk karar verip harekete geçtiğin.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Yeni bir telefon alacaksın. Nasıl seçersin?
   - Haftalarca karşılaştırma ve inceleme okurum _(analiz +2, hiz -1)_
   - Birkaç incelemeye bakar, aynı gün alırım _(analiz +1, hiz +2)_
   - Mağazada elime en iyi gelen hangisiyse onu alırım _(hiz +2)_
   - Biraz zaman geçsin, hangisini gerçekten istediğimi hissedeyim _(hiz -1)_
2. Restoranda menü elinde. Ne kadar sürede sipariş verirsin?
   - Hemen, zaten ne istediğimi biliyorum _(hiz +2)_
   - Menüyü hızla tarayıp makul bir seçim yaparım _(analiz +1, hiz +1)_
   - Her şeyi okurum, garsonu birkaç kez geri gönderirim _(analiz +2, hiz -1)_
   - Canımın ne çektiğini hissetmek için biraz düşünürüm _(hiz -1)_
3. Bir arkadaşın sana iş teklifi aldığını ve ne yapacağını bilmediğini söyledi. Ne önerirsin?
   - Maaşı, yolu, ekibi tek tek yazıp karşılaştırmasını _(analiz +2)_
   - Önemli üç kritere bakıp bu hafta karar vermesini _(analiz +1, hiz +1)_
   - İlk hissine güvenmesini _(hiz +2, analiz -1)_
   - Acele etmemesini, içine sinene kadar beklemesini _(hiz -1, analiz -1)_
4. Tatil yeri seçiyorsun. Seni ne ikna eder?
   - Yorumlar, puanlar ve fiyat karşılaştırması _(analiz +2)_
   - Uygun fiyatlı ve iyi puanlı ilk seçenek _(analiz +1, hiz +2)_
   - Bir fotoğraf görüp "İşte burası!" demek _(hiz +2, analiz -1)_
   - Orada nasıl hissedeceğimi hayal etmek _(analiz -1)_
5. Bir kararından sonra genellikle ne hissedersin?
   - Rahatım, her şeye baktım _(analiz +2)_
   - Tamam, sıradaki işe geçelim _(hiz +2)_
   - Heyecanlıyım, bakalım ne olacak _(hiz +1, analiz -1)_
   - İçime sindiyse huzurluyum _(hiz -1)_
6. Önemli bir kararı vermek için ideal süre senin için ne kadar?
   - Birkaç dakika yeter _(hiz +2)_
   - Bir gün, araştırma için _(analiz +1, hiz +1)_
   - Bir hafta, her yönüyle incelemek için _(analiz +2, hiz -1)_
   - Ne kadar gerekirse, kendimi hazır hissedene kadar _(hiz -1, analiz -1)_
7. Grup olarak hangi filme gideceğinize karar verilemiyor. Sen ne yaparsın?
   - Puanlarına ve yorumlarına bakıp en iyisini öneririm _(analiz +2)_
   - "Şunu izleyelim" deyip biletleri alırım _(hiz +2)_
   - Herkesin içinden geleni sorarım _(analiz -1)_
   - Kısa bir oylama yapıp hemen karar veririz _(analiz +1, hiz +1)_
8. Pişman olduğun kararlar genelde hangisidir?
   - Çok düşünüp fırsatı kaçırdıklarım _(analiz +2, hiz -1)_
   - Pek pişmanlık yaşamam, hızla toparlarım _(hiz +2, analiz +1)_
   - Hiç düşünmeden atladıklarım _(hiz +1, analiz -1)_
   - İçimin sesini dinlemediklerim _(analiz -1, hiz -1)_

**Sonuçlar**

#### Titiz analist — hedef profil analiz 75, hiz 25

_Karar vermeden önce her ayrıntıya bakıyor, seçenekleri tartıyor ve acele etmiyorsun. Verdiğin karar arkasında durabileceğin bir karar oluyor._

Senin için iyi bir karar, iyi bir araştırmayla başlar. Yorumları okuyor, fiyatları karşılaştırıyor, artıları ve eksileri tartıyorsun. Bu titizlik seni aceleyle verilen kararların pişmanlığından koruyor; çevrendekiler önemli bir konuda fikrini almak istiyor. Yalnız her kararın bu kadar derin bir incelemeye ihtiyacı yok; küçük seçimlerde kendine hız tanımak zihnini yormaz.

- Güçlü yönler: Kararlarını sağlam bilgiye dayandırırsın. · Riskleri önceden görürsün. · Aceleyle hata yapma olasılığın düşüktür.
- Geliştirilebilir: Küçük kararlarda bile fazla zaman harcayabilirsin. · Her zaman daha fazla bilgi aramak seni bekletebilir.
- Öneriler: Küçük kararlar için kendine beş dakikalık bir süre koy. · Bir karar için kaç seçeneğe bakacağını baştan belirle.

#### Pratik karar verici — hedef profil analiz 75, hiz 75

_Gerekli bilgiyi hızlıca topluyor, tartıyor ve vakit kaybetmeden karar veriyorsun. Hem dikkatli hem çevik olmayı başarıyorsun._

Senin tarzın verimlilik. Bir konuyu araştırırken neyin önemli olduğunu çabucak ayırt ediyor, gereksiz ayrıntıda kaybolmadan sonuca gidiyorsun. Bu yüzden hem iş hem günlük hayatta işler senin elinde hızla yürüyor. İnsanlar zor bir seçim yaparken senin net bakışına güveniyor. Yine de hızın, başkalarının senin kadar çabuk ikna olmadığı durumlarda onları geride bırakabilir.

- Güçlü yönler: Önemli bilgiyi hızla ayırt edersin. · Kararlarını gecikmeden uygularsın. · Belirsizlik karşısında net kalırsın.
- Geliştirilebilir: Başkalarına düşünme payı bırakmayı unutabilirsin. · Duygusal yanları hızlı geçebilirsin.
- Öneriler: Ortak kararlarda herkesin fikrini almak için kısa bir tur yap. · Önemli bir karardan sonra nasıl hissettiğini de not et.

#### Sezgisel atak — hedef profil analiz 25, hiz 75

_İçinden geleni dinliyor ve hızla harekete geçiyorsun. Uzun uzun düşünmek yerine ilk hissine güveniyorsun._

Senin için çoğu karar bir histir: bir şey doğru geliyorsa hemen yapıyorsun. Bu cesaret, başkalarının tereddüt ettiği fırsatları yakalamanı sağlıyor ve hayatına renk katıyor. Sezgilerin çoğu zaman seni doğru yere götürüyor. Ama önemli ve geri dönüşü zor kararlarda, ilk hissini kısa bir kontrolle desteklemek sürprizleri azaltır.

- Güçlü yönler: Fırsatları hızla yakalarsın. · Belirsizlikten korkmazsın. · Sezgilerin çoğu zaman güçlüdür.
- Geliştirilebilir: Önemli ayrıntıları gözden kaçırabilirsin. · Aceleyle verilen kararlar bazen pişmanlık yaratabilir.
- Öneriler: Büyük kararlar için ilk hissinden sonra bir gece bekle. · Karar vermeden önce güvendiğin bir kişiye tek bir soru sor.

#### Kalbinin sesini dinleyen — hedef profil analiz 25, hiz 25

_Kararlarını içinde olgunlaşmaya bırakıyorsun. Acele etmeden, sana iyi gelen seçeneği hissederek buluyorsun._

Senin için doğru karar, kâğıt üzerinde en mantıklı olan değil, içine en çok sinen seçenek. Bu yüzden kararlarının olgunlaşması için zaman tanıyorsun; üzerine uyuyor, birkaç gün düşünüyor, sonra yönünü buluyorsun. Bu yaklaşım, değerlerine uygun ve huzurlu kararlar vermeni sağlıyor. Yalnız bazı durumlar beklemeye izin vermez; böyle anlarda içindeki sesi biraz daha hızlı dinlemeyi denemek işini kolaylaştırır.

- Güçlü yönler: Değerlerine uygun kararlar verirsin. · Kararlarından sonra huzurlu hissedersin. · Başkalarının duygularını da hesaba katarsın.
- Geliştirilebilir: Karar vermeyi gereğinden uzun erteleyebilirsin. · Somut verileri bazen geri planda bırakabilirsin.
- Öneriler: Bekleyen bir karar için kendine nazik bir son tarih belirle. · Hislerinin yanına iki somut artı ve eksi ekle.

---

## Test 13: Hangi mevsimsin?

- Adres: `/test/hangi-mevsimsin/` · Kategori: Eğlence · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Hangi mevsimsin? Eğlenceli kişilik testi
- SEO açıklaması: İlkbahar, yaz, sonbahar ya da kış? 8 soruluk eğlenceli testle hangi mevsime benzediğini öğren, sonucunu paylaş.
- Kısa açıklama: Taze ve umut dolu bir ilkbahar mı, sıcak ve neşeli bir yaz mı, derin ve nostaljik bir sonbahar mı, huzurlu ve sıcacık bir kış mı? 8 soruda öğren.

**Açıklama**

Her mevsimin kendine özgü bir havası var. İlkbahar yeni başlangıçların ve merakın mevsimi, yaz neşenin ve enerjinin, sonbahar düşünmenin ve derinliğin, kış ise sıcak bir evin, sevdiklerle paylaşılan sakin akşamların. Bu test, sevdiğin renklerden tatil hayallerine kadar küçük sorulara verdiğin cevaplara bakarak hangi mevsime en çok benzediğini söyler.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Doğru ya da yanlış cevap yoktur; aklına ilk gelen seçeneği işaretlemen yeterli. Sonuçta sana en yakın mevsimi ve diğer mevsimlere ne kadar benzediğini yüzde olarak görürsün.

Bu test tamamen eğlence amaçlıdır; kişiliğini ölçmez, yalnızca keyifli bir tahmin yapar. En sevdiğin mevsimle sonucun farklı çıkabilir; bu da gayet normal. Sonucunu arkadaşlarınla paylaş ve hangi mevsimlerin bir araya geldiğine birlikte bakın; belki grubunuzda dört mevsim birden vardır.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Hangi renk paleti seni daha çok yansıtır?
   - Açık yeşil ve pastel pembe _(İlkbahar +2)_
   - Parlak sarı ve turkuaz _(Yaz +2)_
   - Hardal, bordo ve kahverengi _(Sonbahar +2)_
   - Beyaz, gri ve lacivert _(Kış +2)_
2. Hayalindeki tatil hangisi?
   - Çiçek açmış bir köyde bisiklet turu _(İlkbahar +2)_
   - Kalabalık bir sahil kasabası _(Yaz +2)_
   - Ormanın içinde ahşap bir kulübe _(Sonbahar +2)_
   - Karlı bir dağ evi ve şömine _(Kış +2)_
3. En sevdiğin içecek hangisi?
   - Taze sıkılmış meyve suyu _(İlkbahar +2)_
   - Buz gibi limonata _(Yaz +2)_
   - Tarçınlı bir kahve _(Sonbahar +2)_
   - Sıcak salep ya da çikolata _(Kış +2)_
4. Hafta sonu sabahı uyandın. İlk ne yapmak istersin?
   - Pencereyi açıp güne yeni bir planla başlamak _(İlkbahar +2)_
   - Arkadaşlarla dışarıda kahvaltı _(Yaz +2)_
   - Yavaş bir sabah, kitap ve müzik _(Sonbahar +2)_
   - Battaniyenin altında biraz daha kalmak _(Kış +2)_
5. Arkadaşların seni hangi kelimeyle tarif eder?
   - Meraklı _(İlkbahar +2)_
   - Neşeli _(Yaz +2)_
   - Derin _(Sonbahar +2)_
   - Güvenilir _(Kış +2)_
6. Hangi ses sana en çok huzur verir?
   - Kuş cıvıltıları _(İlkbahar +2)_
   - Dalga sesi _(Yaz +2)_
   - Cama vuran yağmur _(Sonbahar +2)_
   - Çıtırdayan şömine _(Kış +2)_
7. Yeni bir hobi edinecek olsan hangisini seçerdin?
   - Bahçecilik _(İlkbahar +2)_
   - Sörf ya da dans _(Yaz +2)_
   - Fotoğrafçılık ya da yazı yazmak _(Sonbahar +2)_
   - Örgü ya da yemek yapmak _(Kış +2)_
8. Bir partide sen nerede olursun?
   - Yeni insanlarla tanışırken _(İlkbahar +1, Yaz +1)_
   - Dans pistinin ortasında _(Yaz +2)_
   - Köşede, birkaç kişiyle derin bir sohbette _(Sonbahar +2)_
   - Mutfakta, herkesin tabağını doldururken _(Kış +2)_

**Sonuçlar**

#### İlkbahar

_Taze, meraklı ve umut dolusun. Yeni başlangıçlar seni heyecanlandırıyor, her günü bir fırsat olarak görüyorsun._

Tıpkı ilkbahar gibi, girdiğin her ortama tazelik getiriyorsun. Yeni bir hobiye başlamak, yeni insanlarla tanışmak ya da bir şeyi ilk kez denemek seni mutlu ediyor. İyimserliğin çevrendekilere de bulaşıyor. Bazen çok fazla şeye aynı anda başlayıp hepsini tamamlamakta zorlanabilirsin; ama senin için asıl keyif zaten yolun başında.

- Güçlü yönler: Yeniliklere açıksın. · İyimserliğinle çevrene enerji verirsin. · Değişime kolay uyum sağlarsın.
- Geliştirilebilir: Başladığın işleri bitirmekte zorlanabilirsin. · Heyecanın bazen çabuk sönebilir.
- Öneriler: Başladığın bir işi bu ay bitirmeyi hedefle. · Yeni bir şey denerken eskisini bir kenara not et.

#### Yaz

_Neşeli, sıcakkanlı ve enerji dolusun. Kalabalık sofralar, uzun günler ve spontane planlar tam sana göre._

Sen yaz gibi parlak ve sıcak birisin. Arkadaşlarınla dışarıda geçen uzun akşamlar, deniz kenarı, müzik ve kahkaha senin doğal ortamın. İnsanlar yanında kendilerini rahat hissediyor, çünkü neşen bulaşıcı. Tempon yüksek; bu yüzden ara sıra gölgede biraz dinlenmek, enerjini uzun süre korumana yardımcı olur.

- Güçlü yönler: Sıcakkanlı ve sosyalsin. · Ortama neşe katarsın. · Anın tadını çıkarmayı bilirsin.
- Geliştirilebilir: Sakin ve yalnız anlarda sıkılabilirsin. · Yoğun tempoda dinlenmeyi unutabilirsin.
- Öneriler: Haftada bir akşamı tamamen sakin geçir. · Enerjinin düştüğü anları fark etmek için kendine kulak ver.

#### Sonbahar

_Derin düşünen, nostaljik ve estetiğe düşkün birisin. Bir fincan sıcak içecek, güzel bir kitap ve anlamlı sohbetler sana yetiyor._

Sonbahar gibi sakin ama derin bir ruhun var. Renklere, kokulara ve küçük ayrıntılara dikkat ediyorsun. Kalabalık eğlenceler yerine birkaç yakın dostla uzun sohbetleri, yağmurlu bir günde kitap okumayı ya da hatıralar üzerine düşünmeyi seviyorsun. İnsanlar senin anlayışına ve derinliğine değer veriyor. Arada bir geçmişe değil, gelecekteki güzel şeylere bakmak da sana iyi gelecek.

- Güçlü yönler: Ayrıntıları ve güzellikleri fark edersin. · Derin ve anlamlı sohbetler kurarsın. · Duygularını iyi tanırsın.
- Geliştirilebilir: Bazen geçmişe fazla takılabilirsin. · Değişimlere alışmak zaman alabilir.
- Öneriler: Bu hafta geleceğe dair küçük bir plan yap. · Sevdiğin bir anıyı bir arkadaşınla paylaş.

#### Kış

_Sakin, güvenilir ve sıcacık bir yuva gibisin. Dışarısı soğuk olsa da senin yanında herkes kendini evinde hissediyor._

Kış gibi sakin ve dingin bir tarafın var ama içinde bir şömine sıcaklığı taşıyorsun. Sevdiklerinle evde geçen akşamlar, battaniye, sıcak bir çorba ve uzun film geceleri sana huzur veriyor. Sözüne güvenilir, istikrarlı birisin; insanlar zor zamanlarda sana yaslanıyor. Yalnız bazen kabuğuna fazla çekilebilirsin; arada bir dışarı çıkıp yeni şeyler denemek, sıcaklığını daha çok insanla paylaşmanı sağlar.

- Güçlü yönler: Güvenilir ve istikrarlısın. · Sevdiklerine sıcak bir yuva sunarsın. · Sakinliğinle çevrene huzur verirsin.
- Geliştirilebilir: Konfor alanından çıkmakta zorlanabilirsin. · Yeni insanlara açılman zaman alabilir.
- Öneriler: Bu ay hiç gitmediğin bir yeri ziyaret et. · Evde topladığın keyifli bir akşama yeni birini davet et.

---

## Test 14: Nasıl öğreniyorsun?

- Adres: `/test/nasil-ogreniyorsun/` · Kategori: Kariyer ve Çalışma · Strateji: Kategori eşleştirme · AI: off · Tür: Kendini keşif (“bilimsel/profesyonel değerlendirme değildir” notu) · Süre: 2 dk
- SEO başlığı: Nasıl öğreniyorsun? Öğrenme tarzı testi
- SEO açıklaması: Deneyerek, okuyarak, izleyerek ya da konuşarak mı? 8 soruluk ücretsiz testle en sevdiğin öğrenme yolunu keşfet.
- Kısa açıklama: Deneyerek mi, okuyarak mı, izleyerek mi, konuşarak mı? Yeni bir şey öğrenirken en çok hangi yolu sevdiğini 8 soruda keşfet.

**Açıklama**

Yeni bir program, bir dil, bir tarif ya da yeni bir işin incelikleri... Öğrenme hayatımız boyunca hiç bitmiyor. Kimimiz kılavuzu bir kenara atıp hemen denemeye başlar, kimimiz önce baştan sona okur. Kimimiz birinin nasıl yaptığını izlemeden adım atmaz, kimimiz de konuyu biriyle konuşarak kafasında oturtur. Bu test, gündelik öğrenme anlarına verdiğin cevaplara bakarak hangi yolu daha çok sevdiğini gösterir.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Doğru ya da yanlış cevap yoktur; kendine en yakın seçeneği işaretlemen yeterli. Sonuçta sana en yakın öğrenme tarzını ve diğer tarzlara ne kadar benzediğini yüzde olarak görürsün.

Bu test bir öğrenme stili ölçeği değildir ve öğrenme başarını ya da yeteneğini değerlendirmez. Araştırmalar çoğu insanın konuya göre farklı yollardan öğrendiğini ve birden fazla yolu birleştirmenin genellikle iyi sonuç verdiğini gösteriyor. Sonucunu, hangi yöntemleri daha keyifli bulduğunu fark etmek için bir başlangıç noktası olarak kullan.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Yeni bir uygulama indirdin. İlk ne yaparsın?
   - Hemen kurcalamaya başlarım _(Deneyerek öğrenen +2)_
   - Yardım sayfasına göz atarım _(Okuyarak öğrenen +2)_
   - Kısa bir tanıtım videosu izlerim _(İzleyerek öğrenen +2)_
   - Kullanan birine nasıl olduğunu sorarım _(Konuşarak öğrenen +2)_
2. Daha önce hiç yapmadığın bir yemeği yapacaksın. Nasıl başlarsın?
   - Göz kararı, tadına bakarak ilerlerim _(Deneyerek öğrenen +2)_
   - Tarifi baştan sona okur, malzemeleri hazırlarım _(Okuyarak öğrenen +2)_
   - Yapılışını gösteren bir video açarım _(İzleyerek öğrenen +2)_
   - Annemi ya da bilen birini ararım _(Konuşarak öğrenen +2)_
3. Okulda ya da kursta en çok hangi derslerden keyif aldın?
   - Laboratuvar ve atölye dersleri _(Deneyerek öğrenen +2)_
   - Bol okumalı, kaynakçalı dersler _(Okuyarak öğrenen +2)_
   - Görsellerle ve gösterimlerle anlatılan dersler _(İzleyerek öğrenen +2)_
   - Tartışmalı, grup çalışmalı dersler _(Konuşarak öğrenen +2)_
4. Bir sınava ya da sunuma nasıl hazırlanırsın?
   - Örnek sorular çözerek ya da prova yaparak _(Deneyerek öğrenen +2)_
   - Notlarımı ve kaynakları tekrar okuyarak _(Okuyarak öğrenen +2)_
   - Konu anlatım videoları izleyerek _(İzleyerek öğrenen +2)_
   - Bir arkadaşla birbirimize anlatarak _(Konuşarak öğrenen +2)_
5. Yeni bir işe başladın. İlk haftayı nasıl geçirmek istersin?
   - Hemen küçük bir işi üstlenerek _(Deneyerek öğrenen +2)_
   - Şirketin belgelerini ve süreçlerini okuyarak _(Okuyarak öğrenen +2)_
   - Deneyimli birinin yanında onu izleyerek _(İzleyerek öğrenen +2)_
   - Ekipteki herkesle tanışıp sorular sorarak _(Konuşarak öğrenen +2)_
6. Yeni bir dil öğrenmek istiyorsun. Hangi yöntem sana daha çekici gelir?
   - O dilin konuşulduğu bir yere gidip yaşayarak _(Deneyerek öğrenen +1, Konuşarak öğrenen +1)_
   - Dilbilgisi kitabıyla düzenli çalışarak _(Okuyarak öğrenen +2)_
   - O dilde dizi ve film izleyerek _(İzleyerek öğrenen +2)_
   - Bir konuşma partneriyle haftalık sohbet ederek _(Konuşarak öğrenen +2)_
7. Mobilya kurman gerekiyor. Ne yaparsın?
   - Parçalara bakıp sezgiyle kurarım _(Deneyerek öğrenen +2)_
   - Kılavuzu adım adım takip ederim _(Okuyarak öğrenen +2)_
   - Kurulum videosu ararım _(İzleyerek öğrenen +2)_
   - Bir arkadaşı çağırır, birlikte kurarız _(Konuşarak öğrenen +2)_
8. Öğrendiğin bir şeyi en iyi ne zaman anladığını hissedersin?
   - Kendi başıma yapabildiğimde _(Deneyerek öğrenen +2)_
   - Mantığını tam olarak kavradığımda _(Okuyarak öğrenen +2)_
   - Gözümde canlandırabildiğimde _(İzleyerek öğrenen +2)_
   - Başkasına anlatabildiğimde _(Konuşarak öğrenen +2)_

**Sonuçlar**

#### Deneyerek öğrenen

_Kılavuzu sonra okursun, önce elini işe sokarsın. Denemek, yanılmak ve yeniden denemek senin en iyi öğretmenin._

Senin için bir şeyi anlamanın en iyi yolu onu yapmak. Yeni bir uygulamayı açıp düğmelere basarak, bir tarifi göz kararıyla deneyerek ya da bir aleti söküp takarak öğreniyorsun. Hatalardan korkmuyorsun; her deneme sana bir şey öğretiyor. Bu cesaret seni hızlı ilerletiyor. Yalnız bazı konularda temel bilgiyi önce edinmek, aynı hatayı tekrar tekrar yapmanı önler.

- Güçlü yönler: Hatalardan korkmazsın. · Pratikte hızla ilerlersin. · Somut sonuç almayı seversin.
- Geliştirilebilir: Temel bilgileri atlayabilirsin. · Aynı hatayı birkaç kez tekrarlayabilirsin.
- Öneriler: Yeni bir şeye başlamadan önce beş dakikalık kısa bir özet oku. · Denemelerinden öğrendiklerini kısaca not al.

#### Okuyarak öğrenen

_Önce okur, anlar, sonra başlarsın. Kitaplar, makaleler ve iyi yazılmış notlar senin en sevdiğin kaynaklar._

Yeni bir konuya başlarken önce sağlam bir zemin kurmayı seviyorsun. Kılavuzu baştan sona okuyor, not alıyor, konunun mantığını kavradıktan sonra uygulamaya geçiyorsun. Bu sayede öğrendiğin şeyleri derinlemesine anlıyor ve uzun süre hatırlıyorsun. Yalnız bazen okumak, başlamayı geciktirebilir; ilk adımı atmak için her şeyi bilmen gerekmez.

- Güçlü yönler: Konuları derinlemesine anlarsın. · Düzenli notlar tutarsın. · Öğrendiklerini uzun süre hatırlarsın.
- Geliştirilebilir: Uygulamaya geçmeyi erteleyebilirsin. · Teoride fazla vakit geçirebilirsin.
- Öneriler: Okuduğun her bölümden sonra küçük bir uygulama yap. · Bir konuyu birine anlatarak bilgini test et.

#### İzleyerek öğrenen

_Birinin nasıl yaptığını görmek senin için her şeyi kolaylaştırıyor. Videolar, gösterimler ve görsel örnekler senin dilin._

Bir şeyin nasıl yapıldığını görmek, senin için uzun açıklamalardan çok daha değerli. Bir video izleyerek, bir ustayı gözlemleyerek ya da şemalara bakarak hızla kavrıyorsun. Görsel hafızan güçlü; gördüğün bir adımı kolayca hatırlıyorsun. Yalnız izlemek ile yapmak aynı şey değil; izlediğin şeyi hemen ardından denemek, öğrendiklerini kalıcı hale getirir.

- Güçlü yönler: Görsel hafızan güçlüdür. · Örneklerden hızla öğrenirsin. · Ustaları gözlemleyerek incelikleri yakalarsın.
- Geliştirilebilir: İzlemekte kalıp denemeyi erteleyebilirsin. · Yazılı kaynaklar sana sıkıcı gelebilir.
- Öneriler: Bir video izledikten hemen sonra aynı adımı kendin dene. · Öğrendiklerini küçük çizimler ya da şemalarla not al.

#### Konuşarak öğrenen

_Bir konuyu birine anlatınca ya da tartışınca kafanda netleşiyor. Sorular sormak ve fikir alışverişi senin öğrenme yolun._

Senin için öğrenmek sosyal bir şey. Bir konuyu arkadaşlarınla tartışırken, uzman birine sorular sorarken ya da öğrendiğini birine anlatırken en iyi anlıyorsun. Çalışma grupları, atölyeler ve sohbetler sana çok şey katıyor. Farklı bakış açılarını duymak düşünceni zenginleştiriyor. Yalnız bazen tek başına düşünmek ve konuyu kendi kafanda oturtmak da öğrenmenin önemli bir parçası.

- Güçlü yönler: Soru sormaktan çekinmezsin. · Farklı bakış açılarından beslenirsin. · Öğrendiklerini başkalarına iyi anlatırsın.
- Geliştirilebilir: Tek başına çalışırken motivasyonun düşebilir. · Başkalarının fikirlerine fazla yaslanabilirsin.
- Öneriler: Öğrendiğin bir şeyi bu hafta bir arkadaşına anlat. · Konuşmadan önce kendi düşüncelerini kısaca yaz.

---

## Faz 9 görselleri ve alt metinleri

Aynı yöntemle üretildi (`manage.py build_content_images --quiz <slug>`); yeni motifler `apps/quizzes/art/motifs.py` sonunda.

### Stres anında nasıl birisin?

| Görsel | Alt metin |
|---|---|
| Kapak | Yağmur damlaları altında açılmış mor bir şemsiye ve çevresinde dümen, hedef, çay bardakları ve not panosu simgeleri |
| Sakin kaptan | Dalgaların üzerinde duran mor ve beyaz bir gemi dümeni çizimi |
| Hızlı çözümcü | Ortasına bir ok saplanmış pembe ve mor halkalı bir hedef tahtası çizimi |
| Paylaşarak rahatlayan | Buharı tüten, tabaklarında duran iki çay bardağı ve aralarında küçük bir kalp çizimi |
| Liste ustası | Üzerinde işaretlenmiş maddeler olan mor bir not panosu çizimi |

### Arkadaş grubunda hangi rolsün?

| Görsel | Alt metin |
|---|---|
| Kapak | Yan yana duran üç kişi figürü ve çevresinde takvim, gülen yüz, anahtar ve pusula simgeleri |
| Organizatör | Mor başlıklı, bir günü kalple işaretlenmiş bir takvim çizimi |
| Neşe kaynağı | Kocaman gülümseyen, yanakları pembe turuncu bir yüz çizimi |
| Sırdaş | Mor bir asma kilidin yanında duran pembe bir anahtar çizimi |
| Maceracı | İğnesi kuzeydoğuyu gösteren mor çerçeveli bir pusula çizimi |

### Sabah insanı mısın, gece kuşu mu?

| Görsel | Alt metin |
|---|---|
| Kapak | Yarısı güneş yarısı hilal olan mor bir daire ve çevresinde doğan güneş, saat ve yıldızlı ay simgeleri |
| Erken kuş | Ufukta yükselen turuncu bir güneş ve önünde yumuşak tepeler çizimi |
| Esnek saatli | Akrep ve yelkovanı olan, kenarında küçük yıldızlar bulunan mor bir duvar saati çizimi |
| Gece kuşu | Çevresinde parlayan yıldızlar olan mor bir hilal çizimi |

### Karar verirken nasıl düşünürsün?

| Görsel | Alt metin |
|---|---|
| Kapak | Biri mor biri pembe, iki yöne ok gösteren bir yol tabelası ve çevresinde büyüteç, hedef, kâğıt uçak ve kalp simgeleri |
| Titiz analist | Camında pembe bir yıldız parlayan, koyu mor saplı bir büyüteç çizimi |
| Pratik karar verici | Ortasına bir ok saplanmış mor ve pembe halkalı bir hedef tahtası çizimi |
| Sezgisel atak | Noktalı bir iz bırakarak yukarı süzülen beyaz bir kâğıt uçak ve bulut çizimi |
| Kalbinin sesini dinleyen | Çevresinde küçük parıltılar olan büyük pembe bir kalp çizimi |

### Hangi mevsimsin?

| Görsel | Alt metin |
|---|---|
| Kapak | Yaprakları mor ve pembe olan yuvarlak bir ağaç ve çevresinde çiçek, güneş, yaprak ve kar tanesi simgeleri |
| İlkbahar | Beş pembe yapraklı, ortası turuncu bir çiçek ve iki yeşil yaprak çizimi |
| Yaz | Işınları dalgalı, gülümseyen turuncu bir güneş çizimi |
| Sonbahar | Ortasından damarları geçen, turuncu ve pembe tonlarında bir sonbahar yaprağı çizimi |
| Kış | Altı kollu, uçları çatallı açık mavi bir kar tanesi çizimi |

### Nasıl öğreniyorsun?

| Görsel | Alt metin |
|---|---|
| Kapak | Parlayan turuncu bir ampul ve çevresinde dişli çark, açık kitap, oynat düğmeli ekran ve konuşma balonları simgeleri |
| Deneyerek öğrenen | İç içe geçmiş mor ve pembe iki dişli çark çizimi |
| Okuyarak öğrenen | Üzerinde küçük yıldızlar parlayan, açık duran mor kapaklı bir kitap çizimi |
| İzleyerek öğrenen | Ortasında pembe bir oynat düğmesi olan mor çerçeveli bir ekran çizimi |
| Konuşarak öğrenen | Üç noktalı mor bir konuşma balonu ve kalpli pembe bir konuşma balonu çizimi |

---

# Faz 9 — Burç testleri (2026-12-07)

> Kaynak yine `apps/quizzes/content/quizzes/*.json`. Testler 15–16; kullanıcı isteğiyle eklendi, doğum tarihi sorulmaz; içerik denetimi (yasaklı kelime, SEO uzunlukları, en az 120 kelimelik açıklama) ve yayın doğrulaması testlerle geçti.

## Özet

| # | Test | Kategori | Strateji | AI | Tür | Soru |
|---|---|---|---|---|---|---|
| 15 | Karakterine göre hangi elementsin? | Eğlence | Kategori eşleştirme | — | Eğlence | 8 |
| 16 | Karakterine göre hangi burçsun? | Eğlence | Kategori eşleştirme | — | Eğlence | 10 |

---

## Test 15: Karakterine göre hangi elementsin?

- Adres: `/test/karakterine-gore-hangi-elementsin/` · Kategori: Eğlence · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 2 dk
- SEO başlığı: Karakterine göre hangi elementsin? Burç elementi testi
- SEO açıklaması: Ateş, toprak, hava ya da su? 8 soruluk eğlenceli burç testiyle karakterinin hangi elemente benzediğini öğren, sonucunu paylaş.
- Kısa açıklama: Ateş gibi coşkulu mu, toprak gibi sağlam mı, hava gibi meraklı mı, su gibi derin mi? Burçların dört elementinden hangisine benzediğini 8 soruda öğren.

**Açıklama**

Astrolojide on iki burç dört elemente ayrılır: Koç, Aslan ve Yay ateş; Boğa, Başak ve Oğlak toprak; İkizler, Terazi ve Kova hava; Yengeç, Akrep ve Balık ise su grubundadır. Her elemente geleneksel olarak bazı özellikler yakıştırılır: ateş coşkuyu ve cesareti, toprak sabrı ve sağlamlığı, hava merakı ve iletişimi, su ise duyguları ve sezgiyi anlatır. Bu test doğum tarihine bakmaz; gündelik durumlara verdiğin cevaplara göre karakterinin hangi elementin anlatılan özelliklerine daha çok benzediğini tahmin eder.

Test 8 sorudan oluşur ve yaklaşık 2 dakika sürer. Doğru ya da yanlış cevap yoktur; aklına ilk gelen seçeneği işaretlemen yeterli. Sonuçta sana en yakın elementi ve diğer elementlere ne kadar benzediğini yüzde olarak görürsün.

Bu test tamamen eğlence amaçlıdır; burçların ya da elementlerin kişiliği belirlediğini iddia etmez ve senin hakkında bir değerlendirme yapmaz. Sonucun kendi burcunun elementiyle aynı çıkabilir ya da çıkmayabilir; ikisi de eğlencenin bir parçası. Sonucunu arkadaşlarınla paylaş, grubunuzda kimin ateş, kimin su olduğuna birlikte bakın.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Bir arkadaş buluşmasında genelde nasılsındır?
   - Ortamı coşturan, ilk dansa kalkan kişiyim _(Ateş +2)_
   - Herkesin rahat ettiğinden emin olan kişiyim _(Toprak +3)_
   - Masadan masaya gezip herkesle sohbet ederim _(Hava +2)_
   - Birkaç kişiyle derin bir sohbete dalarım _(Su +2)_
2. Önemli bir karar verirken en çok neye güvenirsin?
   - İçimdeki heyecana _(Ateş +2)_
   - Somut bilgilere ve deneyime _(Toprak +2)_
   - Farklı fikirleri dinleyip tartmaya _(Hava +3)_
   - Sezgilerime ve hislerime _(Su +2)_
3. Hangi manzara seni daha çok çeker?
   - Gün batımında kızıl bir gökyüzü _(Ateş +2)_
   - Uçsuz bucaksız yeşil bir orman _(Toprak +2)_
   - Rüzgârlı bir tepeden şehir manzarası _(Hava +2)_
   - Dalgaların vurduğu sakin bir sahil _(Su +3)_
4. Bir sorunla karşılaştığında ilk ne yaparsın?
   - Hemen harekete geçerim _(Ateş +3)_
   - Adım adım bir plan yaparım _(Toprak +2)_
   - Konuyu biriyle konuşup fikir alırım _(Hava +2)_
   - Önce ne hissettiğimi anlamaya çalışırım _(Su +2)_
5. Arkadaşların seni en çok neyle tanır?
   - Cesaretim ve enerjimle _(Ateş +2)_
   - Güvenilirliğim ve sabrımla _(Toprak +3)_
   - Esprilerim ve meraklı sorularımla _(Hava +2)_
   - Anlayışım ve şefkatimle _(Su +2)_
6. Boş bir günün nasıl geçsin istersin?
   - Yeni bir macerayla: spor, gezi ya da bir etkinlik _(Ateş +2)_
   - Evde yemek yaparak ya da bir el işiyle uğraşarak _(Toprak +2)_
   - Kitap, podcast ve arkadaşlarla uzun sohbetlerle _(Hava +3)_
   - Müzik, film ve kendime ayırdığım sakin saatlerle _(Su +2)_
7. Seni en çok ne yorar?
   - Uzun süre yerimde saymak _(Ateş +2)_
   - Belirsizlik ve son dakika değişiklikleri _(Toprak +2)_
   - Tekdüze, yeniliksiz günler _(Hava +2)_
   - Gergin ve soğuk ortamlar _(Su +3)_
8. Hangi söz sana daha çok uyuyor?
   - Fırsat cesur olanındır _(Ateş +3)_
   - Damlaya damlaya göl olur _(Toprak +2)_
   - Merak her şeyin başıdır _(Hava +2)_
   - Gönülden gönüle yol vardır _(Su +2)_

**Sonuçlar**

#### Ateş

_Coşkulu, cesur ve enerji dolusun. Bir fikir aklına düştüğünde beklemek yerine harekete geçmeyi seçiyorsun._

Ateş elementine yakıştırılan özellikler sana çok uyuyor: tutku, cesaret ve bulaşıcı bir enerji. Yeni bir şeye başlamak, insanları peşinden sürüklemek ve heyecanını paylaşmak sana doğal geliyor. Ortamı ısıtan, ilk adımı atan kişi çoğu zaman sensin. Yalnız ateş hızlı yanar; sabır gerektiren işlerde temponu biraz düşürmek, enerjini daha uzun süre korumana yardım eder.

- Güçlü yönler: Cesaretle ilk adımı atarsın. · Coşkunla çevreni harekete geçirirsin. · Zorluklar karşısında çabuk toparlanırsın.
- Geliştirilebilir: Sabır gerektiren işlerde çabuk sıkılabilirsin. · Heyecanla aceleci kararlar verebilirsin.
- Öneriler: Büyük bir karar vermeden önce bir gece beklemeyi dene. · Başladığın bir işi bitirmeden yenisine başlama.

#### Toprak

_Sağlam, sabırlı ve güvenilirsin. Hayaller kurarken ayakların yere basıyor; söz verdiğin şeyi yapıyorsun._

Toprak elementine yakıştırılan özellikler sende öne çıkıyor: istikrar, sabır ve somut sonuçlar. Planlı ilerlemeyi, emek verip karşılığını görmeyi seviyorsun. Çevrendekiler zor bir zamanda sana güveniyor, çünkü sakin ve ayakları yere basan birisin. Yalnız bazen alıştığın düzenin dışına çıkmak zor gelebilir; küçük değişiklikler hayatına beklemediğin bir tazelik katabilir.

- Güçlü yönler: Sözünün arkasında durursun. · Sabırla emek verip sonuç alırsın. · Pratik ve gerçekçi çözümler bulursun.
- Geliştirilebilir: Değişime alışmak zaman alabilir. · Risk almaktan fazla kaçınabilirsin.
- Öneriler: Bu ay rutinine küçük bir yenilik ekle. · Planının dışında gelen bir daveti kabul et.

#### Hava

_Meraklı, konuşkan ve fikir dolusun. Yeni insanlar, yeni bilgiler ve iyi bir sohbet seni canlandırıyor._

Hava elementine yakıştırılan özellikler sana uyuyor: merak, iletişim ve özgür bir düşünce yapısı. Bir konudan diğerine kolayca geçiyor, farklı bakış açılarını dinlemekten keyif alıyorsun. Fikirlerinle ortama hareket getiriyor, insanlar arasında köprü kuruyorsun. Yalnız bazen aklın o kadar hızlı koşuyor ki duygular geride kalabiliyor; arada bir düşünmeyi bırakıp sadece hissetmek de iyi gelir.

- Güçlü yönler: Yeni fikirlere açıksın. · İnsanlarla kolayca iletişim kurarsın. · Olaylara farklı açılardan bakabilirsin.
- Geliştirilebilir: Dikkatin çabuk dağılabilir. · Duygularını mantıkla geçiştirebilirsin.
- Öneriler: Merak ettiğin tek bir konuya bu ay derinlemesine eğil. · Bir sohbette fikirlerinin yanında hislerini de paylaş.

#### Su

_Duygusal, sezgili ve şefkatlisin. İnsanların söylemediklerini bile hissediyor, derin bağlar kuruyorsun._

Su elementine yakıştırılan özellikler sende belirgin: duygusal derinlik, sezgi ve empati. Çevrendekilerin ruh halini çabucak fark ediyor, onlara iyi gelecek sözü buluyorsun. Sanat, müzik ve anlamlı sohbetler seni besliyor. Yalnız başkalarının duygularını bu kadar kolay hissetmek bazen seni yorabilir; kendi duygusal alanını korumak da sevginin bir parçası.

- Güçlü yönler: Empati kurmakta çok iyisin. · Sezgilerin güçlüdür. · Derin ve kalıcı bağlar kurarsın.
- Geliştirilebilir: Başkalarının duygularını fazla üstlenebilirsin. · Kırgınlıkları uzun süre içinde taşıyabilirsin.
- Öneriler: Kendine haftada bir sakin, yalnız bir akşam ayır. · Seni üzen bir şeyi biriktirmeden nazikçe dile getir.

---

## Test 16: Karakterine göre hangi burçsun?

- Adres: `/test/karakterine-gore-hangi-burcsun/` · Kategori: Eğlence · Strateji: Kategori eşleştirme · AI: off · Tür: Eğlence (“Eğlence amaçlıdır” notu) · Süre: 3 dk
- SEO başlığı: Karakterine göre hangi burçsun? Eğlenceli burç testi
- SEO açıklaması: Koç, Boğa, İkizler ya da Balık? 10 soruluk eğlenceli burç testiyle karakterinin hangi burca benzediğini öğren, paylaş.
- Kısa açıklama: Koç'un cesareti mi, Boğa'nın sabrı mı, İkizler'in merakı mı, Balık'ın hayal gücü mü? Karakterinin hangi burca benzediğini 10 soruda öğren.

**Açıklama**

Burcunu doğum tarihin belirler; peki karakterin hangi burca benziyor? Astrolojide her burca geleneksel olarak bazı özellikler yakıştırılır: Koç'un cesareti, Boğa'nın sabrı, İkizler'in merakı, Yengeç'in şefkati, Aslan'ın özgüveni... Bu test doğum tarihine bakmaz. Gündelik durumlara verdiğin cevaplara göre, on iki burçtan hangisinin anlatılan özelliklerine en çok benzediğini eğlencesine tahmin eder.

Test 10 sorudan oluşur ve yaklaşık 3 dakika sürer. Sorular iki şeye bakar: dört elementten (ateş, toprak, hava, su) hangisine yakın olduğun ve işlere nasıl yaklaştığın; yani bir şeyi başlatan mı, sürdüren mi, yoksa duruma uyum sağlayan mı olduğun. Sonuçta sana en yakın burcu ve en çok benzediğin diğer burçları yüzde olarak görürsün.

Bu test tamamen eğlence amaçlıdır; burçların kişiliği belirlediğini iddia etmez ve senin hakkında bir değerlendirme yapmaz. Sonucun kendi burcunla aynı çıkarsa keyifli bir tesadüf, farklı çıkarsa güzel bir sohbet konusu olur. Sonucunu arkadaşlarınla paylaş, kimin hangi burca benzediğine birlikte bakın.

**Sorular** (parantez içi: puan / ağırlık; kullanıcıya gösterilmez)

1. Yeni bir ortama girdiğinde ilk ne yaparsın?
   - Kendimi tanıtır, ortama hemen karışırım _(Koç +3, Aslan +2, Yay +2)_
   - Önce etrafı gözlemler, sonra rahatlarım _(Boğa +3, Başak +2, Oğlak +2)_
   - En ilginç sohbeti bulup dahil olurum _(İkizler +3, Terazi +2, Kova +2)_
   - Kendimi yakın hissettiğim birini ararım _(Yengeç +3, Akrep +2, Balık +2)_
2. Bir tatil planında senin önceliğin ne olur?
   - Heyecan ve macera _(Koç +2, Aslan +3, Yay +2)_
   - Konfor ve güzel yemekler _(Boğa +2, Başak +3, Oğlak +2)_
   - Yeni insanlar ve yeni şeyler öğrenmek _(İkizler +2, Terazi +3, Kova +2)_
   - Huzur ve sevdiklerimle baş başa kalmak _(Yengeç +2, Akrep +3, Balık +2)_
3. Bir tartışmada nasıl birisin?
   - Fikrimi tutkuyla savunurum _(Koç +2, Aslan +2, Yay +3)_
   - Gerçeklere ve mantığa bakarım _(Boğa +2, Başak +2, Oğlak +3)_
   - Karşı tarafın fikrini de anlamaya çalışırım _(İkizler +2, Terazi +2, Kova +3)_
   - Kimsenin kırılmamasına dikkat ederim _(Yengeç +2, Akrep +2, Balık +3)_
4. Sana en çok hangi hediye iyi gelir?
   - Bir konser ya da macera bileti _(Koç +3, Aslan +2, Yay +2)_
   - Yıllarca kullanacağım kaliteli bir eşya _(Boğa +3, Başak +2, Oğlak +2)_
   - İlginç bir kitap ya da yeni bir hobi seti _(İkizler +3, Terazi +2, Kova +2)_
   - Anlamlı bir not ya da el yapımı bir şey _(Yengeç +3, Akrep +2, Balık +2)_
5. Stresli bir günün sonunda ne yaparsın?
   - Spor yapar, enerjimi atarım _(Koç +2, Aslan +3, Yay +2)_
   - Güzel bir yemek yer, erkenden yatarım _(Boğa +2, Başak +3, Oğlak +2)_
   - Bir arkadaşımı arayıp uzun uzun konuşurum _(İkizler +2, Terazi +3, Kova +2)_
   - Müzik açar, düşüncelerime dalarım _(Yengeç +2, Akrep +3, Balık +2)_
6. İnsanlar sana en çok hangi konuda danışır?
   - Cesaret isteyen bir adım atarken _(Koç +2, Aslan +2, Yay +3)_
   - Para, iş ya da pratik konularda _(Boğa +2, Başak +2, Oğlak +3)_
   - Yeni bir fikir ya da bakış açısı ararken _(İkizler +2, Terazi +2, Kova +3)_
   - Kalpleri kırıldığında _(Yengeç +2, Akrep +2, Balık +3)_
7. Bir projenin en çok hangi aşamasını seversin?
   - Fikri ortaya atıp işi başlatmayı _(Koç +3, Yengeç +2, Terazi +2, Oğlak +2)_
   - İşi sabırla sonuna kadar götürmeyi _(Boğa +3, Aslan +2, Akrep +2, Kova +2)_
   - İşler değiştikçe planı uyarlamayı _(İkizler +3, Başak +2, Yay +2, Balık +2)_
8. Planlar son anda değişti. Ne yaparsın?
   - Hemen yeni bir plan kurarım _(Koç +2, Yengeç +3, Terazi +2, Oğlak +2)_
   - Canım sıkılır, ilk plana bağlı kalmak isterim _(Boğa +2, Aslan +3, Akrep +2, Kova +2)_
   - Sorun değil, akışına bırakırım _(İkizler +2, Başak +3, Yay +2, Balık +2)_
9. Kendini en iyi hangi cümle anlatır?
   - Bir şeyi ben başlatırım _(Koç +2, Yengeç +2, Terazi +3, Oğlak +2)_
   - Bir şeye başladıysam bırakmam _(Boğa +2, Aslan +2, Akrep +3, Kova +2)_
   - Her duruma ayak uydururum _(İkizler +2, Başak +2, Yay +3, Balık +2)_
10. Bir grup içinde genelde hangi roldesin?
   - Yönü belirleyen _(Koç +2, Yengeç +2, Terazi +2, Oğlak +3)_
   - Herkesi bir arada tutan _(Boğa +2, Aslan +2, Akrep +2, Kova +3)_
   - Farklı fikirleri buluşturan _(İkizler +2, Başak +2, Yay +2, Balık +3)_

**Sonuçlar**

#### Koç

_Cesur, enerjik ve girişkensin. Bir şeyi başlatmak için kimseyi beklemiyor, ilk adımı sen atıyorsun._

Koç burcuna yakıştırılan özellikler sende öne çıkıyor: cesaret, enerji ve öncülük. Yeni bir işe ilk atılan, grubu harekete geçiren kişi çoğu zaman sensin. Rekabet seni canlandırıyor, zorluklar karşısında geri çekilmiyorsun. Yalnız hızın bazen sabrının önüne geçebilir; bir adım geri durup resmin bütününe bakmak, enerjini en doğru yere harcamanı sağlar.

- Güçlü yönler: İlk adımı atmaktan çekinmezsin. · Enerjinle çevrendekileri harekete geçirirsin. · Zorluklar karşısında yılmazsın.
- Geliştirilebilir: Sabırsız davranabilirsin. · Başladığın işleri yarıda bırakabilirsin.
- Öneriler: Bu hafta bir işi başlattığın hızla bitirmeyi hedefle. · Karar vermeden önce bir arkadaşının fikrini sor.

#### Boğa

_Sakin, sabırlı ve kararlısın. Güzel bir sofra, rahat bir ev ve güvendiğin insanlar sana yetiyor._

Boğa burcuna yakıştırılan özellikler sana çok uyuyor: sabır, sadakat ve hayatın güzelliklerinden keyif almak. Bir işe başladığında istikrarla sonuna kadar götürüyor, sevdiklerine sağlam bir dayanak oluyorsun. Lezzetli bir yemek, güzel bir müzik ya da konforlu bir köşe seni mutlu etmeye yetiyor. Yalnız kararlılığın bazen inada dönüşebilir; farklı bir fikre şans vermek seni şaşırtabilir.

- Güçlü yönler: Sabırlı ve kararlısın. · Sevdiklerine sadık ve güvenilirsin. · Hayatın küçük keyiflerini fark edersin.
- Geliştirilebilir: Değişikliklere direnebilirsin. · Fikrinden dönmekte zorlanabilirsin.
- Öneriler: Bu ay daha önce hiç denemediğin bir yemeği tat. · Bir tartışmada karşı tarafın haklı olabileceği bir nokta bul.

#### İkizler

_Meraklı, esprili ve çok yönlüsün. Aynı anda birkaç konuyla ilgilenmek ve herkesle sohbet etmek sana enerji veriyor._

İkizler burcuna yakıştırılan özellikler sende belirgin: merak, iletişim ve çok yönlülük. Bir konudan diğerine kolayca geçiyor, her ortamda konuşacak bir şey buluyorsun. Esprilerin ve ilginç bilgilerinle sohbetleri canlandırıyorsun. Yalnız ilgi alanların o kadar çok ki bazen hepsine yetişmek zorlaşabilir; birkaçını seçip derinleşmek sana yeni bir keyif verebilir.

- Güçlü yönler: Hızlı öğrenir, kolay uyum sağlarsın. · Sohbetleri canlandırırsın. · Birçok konuya ilgi duyarsın.
- Geliştirilebilir: Dikkatin çabuk dağılabilir. · Kararsız kalabilirsin.
- Öneriler: Merak ettiğin bir konuyu bu ay derinlemesine öğren. · Gününü planlarken en önemli üç işi seç.

#### Yengeç

_Şefkatli, korumacı ve duygusalsın. Sevdiklerin için sıcak bir yuva kuruyor, onları hiç yalnız bırakmıyorsun._

Yengeç burcuna yakıştırılan özellikler sende öne çıkıyor: şefkat, vefa ve sevdiklerine güçlü bir bağlılık. Yakınlarının ihtiyaçlarını onlar söylemeden fark ediyor, onlara iyi gelecek küçük jestler yapıyorsun. Evin ve anıların senin için çok değerli. Yalnız başkalarını korurken kendi duygularını içine atabilirsin; ihtiyaçlarını dile getirmek de sevginin bir parçası.

- Güçlü yönler: Sevdiklerini korur ve kollarsın. · Duyguları kolayca fark edersin. · Sadık ve vefalısın.
- Geliştirilebilir: Kırgınlıklarını içinde saklayabilirsin. · Değişikliklere karşı tedirgin olabilirsin.
- Öneriler: Bu hafta kendi ihtiyacın olan bir şeyi açıkça iste. · Uzun zamandır görüşmediğin bir arkadaşını arayıp hâlini sor.

#### Aslan

_Sıcakkanlı, cömert ve kendinden eminsin. Girdiğin ortamı aydınlatıyor, insanları etrafında topluyorsun._

Aslan burcuna yakıştırılan özellikler sana çok yakışıyor: özgüven, cömertlik ve sahne ışığı. İnsanları motive etmeyi, onlara cesaret vermeyi ve güzel anlar yaratmayı seviyorsun. Sadakatin ve sıcaklığın sayesinde etrafında seni seven insanlar eksik olmuyor. Yalnız takdir görmediğinde kırılabilirsin; kendi değerini başkalarının alkışından bağımsız görmek seni daha da güçlü kılar.

- Güçlü yönler: Özgüvenle öne çıkarsın. · Cömert ve sıcakkanlısın. · İnsanlara cesaret verirsin.
- Geliştirilebilir: Takdir görmediğinde kırılabilirsin. · Gururun bazen geri adım atmanı zorlaştırabilir.
- Öneriler: Bu hafta bir başkasının başarısını içtenlikle kutla. · Hata yaptığında bunu kabul etmeyi bir güç olarak gör.

#### Başak

_Dikkatli, düzenli ve yardımseversin. Ayrıntıları herkesten önce fark ediyor, işleri en iyi hâle getirmeye çalışıyorsun._

Başak burcuna yakıştırılan özellikler sende belirgin: titizlik, çözümleme ve yardımseverlik. Bir işin nasıl daha iyi yapılabileceğini hemen görüyor, sorunları sessizce çözüyorsun. Çevrendekiler düzenine ve güvenilirliğine hayran. Yalnız her şeyin kusursuz olmasını beklemek bazen seni yorabilir; bazı işlerin yeterince iyi olduğunda bitmiş sayılabileceğini hatırlamak içini rahatlatır.

- Güçlü yönler: Ayrıntıları gözden kaçırmazsın. · Düzenli ve planlısın. · Başkalarına pratik yardımlar sunarsın.
- Geliştirilebilir: Kendine karşı fazla eleştirel olabilirsin. · Küçük kusurlara fazla takılabilirsin.
- Öneriler: Bu hafta bir işi yeterince iyi olduğunda bitmiş say. · Kendine yaptığın her eleştiriyi bir övgüyle dengele.

#### Terazi

_Uyumlu, zarif ve adil birisin. İnsanlar arasında denge kuruyor, her ortamı daha güzel bir yere dönüştürüyorsun._

Terazi burcuna yakıştırılan özellikler sana çok uyuyor: denge, adalet duygusu ve estetik. Tartışmalarda iki tarafı da dinliyor, herkesin içine sinecek bir orta yol buluyorsun. Güzel şeylere, uyumlu renklere ve nazik sözlere değer veriyorsun. Yalnız herkesi memnun etmeye çalışırken kendi isteğini geri plana atabilirsin; bazen net bir "hayır" da dengeyi korur.

- Güçlü yönler: Adil ve diplomatiksin. · İnsanlar arasında köprü kurarsın. · Güzelliği ve uyumu fark edersin.
- Geliştirilebilir: Karar vermekte zorlanabilirsin. · Çatışmadan kaçmak için kendi isteğinden vazgeçebilirsin.
- Öneriler: Küçük bir kararı bu hafta beş dakika içinde ver. · Gerçekten istemediğin bir şeye kibarca "hayır" de.

#### Akrep

_Tutkulu, derin ve kararlısın. Yüzeyde kalmak yerine her şeyin özüne inmek istiyorsun._

Akrep burcuna yakıştırılan özellikler sende öne çıkıyor: tutku, derinlik ve güçlü bir sezgi. İnsanların söylemediklerini fark ediyor, bir konuya daldığında sonuna kadar gidiyorsun. Güvendiğin insanlara karşı son derece sadıksın. Yalnız duygularını gizli tutmayı seçtiğinde çevrendekiler seni anlamakta zorlanabilir; biraz açılmak bağlarını daha da güçlendirir.

- Güçlü yönler: Kararlı ve odaklısın. · Sezgilerin güçlüdür. · Sadakatin derindir.
- Geliştirilebilir: Duygularını fazla saklayabilirsin. · Kırgınlıkları kolay unutmayabilirsin.
- Öneriler: Güvendiğin birine bu hafta içinden geçen bir şeyi anlat. · Seni kıran eski bir olayı geride bırakmak için küçük bir adım at.

#### Yay

_Özgür ruhlu, iyimser ve maceraperestsin. Yeni yerler, yeni fikirler ve uzun yolculuklar seni çağırıyor._

Yay burcuna yakıştırılan özellikler sana çok yakışıyor: macera, iyimserlik ve özgürlük. Yeni kültürleri, farklı fikirleri ve büyük soruları keşfetmeyi seviyorsun. Neşen ve açık sözlülüğün ortama ferahlık getiriyor. Yalnız özgürlüğüne düşkünlüğün bazen sorumlulukları ertelemene yol açabilir; küçük rutinler büyük maceralarına da sağlam bir zemin hazırlar.

- Güçlü yönler: İyimserliğinle çevrene umut verirsin. · Yeniliklere ve farklılıklara açıksın. · Açık sözlü ve dürüstsün.
- Geliştirilebilir: Sorumlulukları erteleyebilirsin. · Açık sözlülüğün bazen kırıcı olabilir.
- Öneriler: Bu ay hiç gitmediğin bir yere küçük bir gezi planla. · Açık sözlü bir yorum yapmadan önce nasıl söyleyeceğini bir kez düşün.

#### Oğlak

_Hırslı, disiplinli ve sorumluluk sahibisin. Hedefine adım adım, sabırla ve emin adımlarla ilerliyorsun._

Oğlak burcuna yakıştırılan özellikler sende belirgin: disiplin, sorumluluk ve uzun vadeli düşünme. Büyük hedefler koyuyor, onlara ulaşmak için gereken emeği vermekten çekinmiyorsun. Zor zamanlarda insanlar sana yaslanıyor, çünkü sağlam ve güvenilirsin. Yalnız işe ve hedeflere odaklanırken dinlenmeyi unutabilirsin; eğlenmek de başarının bir parçası.

- Güçlü yönler: Disiplinli ve çalışkansın. · Uzun vadeli planlar yaparsın. · Sorumluluk almaktan kaçmazsın.
- Geliştirilebilir: Kendine dinlenme izni vermekte zorlanabilirsin. · Fazla ciddi görünebilirsin.
- Öneriler: Bu hafta takviminde yalnızca eğlenceye ayrılmış bir saat aç. · Ulaştığın küçük bir hedefi kendine bir ödülle kutla.

#### Kova

_Özgün, bağımsız ve yenilikçisin. Herkesin yürüdüğü yoldan değil, kendi çizdiğin yoldan gitmeyi seviyorsun._

Kova burcuna yakıştırılan özellikler sana çok uyuyor: özgünlük, bağımsızlık ve geleceğe dönük düşünme. Alışılmışın dışındaki fikirler seni heyecanlandırıyor, insanlara faydalı bir şeyler yapmak istiyorsun. Arkadaşlıklarına değer veriyor, herkesi olduğu gibi kabul ediyorsun. Yalnız bağımsızlığın bazen mesafeli görünmene yol açabilir; duygularını paylaşmak yakınlarını sana daha da bağlar.

- Güçlü yönler: Yenilikçi fikirler üretirsin. · Bağımsız düşünürsün. · İnsanları olduğu gibi kabul edersin.
- Geliştirilebilir: Mesafeli görünebilirsin. · Kurallara uymakta zorlanabilirsin.
- Öneriler: Bu hafta bir arkadaşına onu ne kadar önemsediğini söyle. · Aklındaki farklı bir fikri küçük bir denemeyle hayata geçir.

#### Balık

_Hayalperest, şefkatli ve sezgilisin. Zengin bir iç dünyan var; sanat, müzik ve duygular seni besliyor._

Balık burcuna yakıştırılan özellikler sende öne çıkıyor: hayal gücü, empati ve sezgi. Başkalarının duygularını kendininmiş gibi hissediyor, onlara içtenlikle destek oluyorsun. Yaratıcılığın ve hayal gücün seni farklı dünyalara taşıyor. Yalnız hayallere dalarken gündelik işleri unutabilirsin; küçük ve somut adımlar hayallerini gerçeğe yaklaştırır.

- Güçlü yönler: Başkalarının duygularını derinden anlarsın. · Hayal gücün zengindir. · İnsanlara koşulsuz destek olursun.
- Geliştirilebilir: Gündelik işleri erteleyebilirsin. · Başkalarının sorunlarını fazla üstlenebilirsin.
- Öneriler: Bir hayalin için bu hafta küçük ve somut bir adım at. · Yorulduğunda kendine sakin bir mola ver.

---

## Burç testlerinin görselleri ve alt metinleri

Aynı yöntemle üretildi (`manage.py build_content_images --quiz <slug>`); takımyıldızlar sadeleştirilmiş, yazısız çizimlerdir; 12 sonuçlu kapakta simgeler halka biçiminde dizilir.

### Karakterine göre hangi elementsin?

| Görsel | Alt metin |
|---|---|
| Kapak | Turuncu, yeşil, lila ve mavi dilimlere ayrılmış bir daire ve çevresinde alev, fidan, rüzgâr ve su damlası simgeleri |
| Ateş | Turuncu, pembe ve açık sarı katmanlı, yukarı doğru yükselen bir alev çizimi |
| Toprak | Turuncu bir tepenin üzerinde iki yeşil yapraklı küçük bir fidan çizimi |
| Hava | Uçları kıvrılarak birbirinin altında uzanan üç açık mavi rüzgâr çizgisi çizimi |
| Su | Parlayan açık mavi bir su damlası ve altında dalgalı çizgiler çizimi |

### Karakterine göre hangi burçsun?

| Görsel | Alt metin |
|---|---|
| Kapak | Ortasında parlayan bir yıldız olan mor bir burç çarkı ve çevresinde on iki küçük takımyıldız simgesi |
| Koç | Mor gökyüzünde birkaç parlak yıldızın kavisli bir çizgiyle birleştiği Koç takımyıldızı çizimi |
| Boğa | Mor gökyüzünde V biçiminde dizilmiş yıldızlardan oluşan Boğa takımyıldızı çizimi |
| İkizler | Mor gökyüzünde yan yana uzanan iki yıldız dizisinden oluşan İkizler takımyıldızı çizimi |
| Yengeç | Mor gökyüzünde ortadaki yıldızdan üç yöne uzanan çizgilerle Yengeç takımyıldızı çizimi |
| Aslan | Mor gökyüzünde soru işaretine benzeyen kıvrımlı bir yıldız dizisiyle Aslan takımyıldızı çizimi |
| Başak | Mor gökyüzünde uzun ve dallanan bir yıldız dizisinden oluşan Başak takımyıldızı çizimi |
| Terazi | Mor gökyüzünde iki kefeli bir teraziyi andıran yıldızlarla Terazi takımyıldızı çizimi |
| Akrep | Mor gökyüzünde kıvrık bir kuyrukla biten uzun bir yıldız dizisiyle Akrep takımyıldızı çizimi |
| Yay | Mor gökyüzünde gerilmiş bir yayı ve oku andıran yıldızlarla Yay takımyıldızı çizimi |
| Oğlak | Mor gökyüzünde üçgene benzeyen bir yıldız dizisiyle Oğlak takımyıldızı çizimi |
| Kova | Mor gökyüzünde zikzak çizen dalgaları andıran yıldızlarla Kova takımyıldızı çizimi |
| Balık | Mor gökyüzünde bir V çizgisiyle birbirine bağlanan iki yıldız kümesiyle Balık takımyıldızı çizimi |

---

# Faz 9 ikinci içerik turu: 9 test (2026-12-09)

> Kullanıcı isteği: "insanların en çok kendisini merak ettiği konularda 9 test". Tam metinler (açıklama, sorular, sonuçlar, alt metinler) yalnızca `apps/quizzes/content/quizzes/<slug>.json` içinde; bu bölüm özet ve gerekçe. Hepsi 8 soru, 5 şık, AI yorumu isteğe bağlı (`enrich`).

| # | Test | Kategori | Strateji | Sonuçlar | Neden ilgi çeker |
|---|---|---|---|---|---|
| 17 | İnsanlar seni ilk bakışta nasıl görüyor? | Kişilik | Eşleştirme | Sıcak ve samimi, Gizemli ve sakin, Kendinden emin, Enerjik ve eğlenceli | Dışarıdan nasıl göründüğümüz en sık merak edilen konu |
| 18 | Zihinsel yaşın kaç? | Eğlence | Klasik puan (0–16) | Genç ruh (0–6), Tam kıvamında (7–9), Bilge ruh (10–16) | Paylaşılan, karşılaştırılan klasik |
| 19 | Sevgini nasıl gösteriyorsun? | İlişkiler | Eşleştirme (5 sonuç) | Güzel sözler, Birlikte geçen zaman, Küçük sürprizler, Yardım eli, Sıcak dokunuş | "Sevgi dili" merakı |
| 20 | Duyguları ne kadar iyi okuyorsun? | Zihin | Özellik profili (kendi duyguları × başkalarınınki) | Duygu ustası, İç gözlemci, Duygu radarı, Akışına bırakan | Duygusal farkındalık merakı; ölçüm olmadığı açıkça yazılı |
| 21 | Hangi iş alanı sana daha çok uyar? | Kariyer | Eşleştirme (8 sonuç, 10 soru; 2026-12-09 genişletildi) | Sanat ve tasarım, Eğitim, Sağlık, Teknoloji, Bilim ve araştırma, İş ve yönetim, Hukuk ve iletişim, Doğa ve el işi | "Ne yapmalıyım?" sorusu; danışmanlık olmadığı yazılı |
| 22 | Parayla aran nasıl? | Yaşam Tarzı | Eşleştirme | Tutumlu biriktirici, Anı yaşayan, Planlı hesapçı, Cömert gönül | Para alışkanlıkları; finansal tavsiye olmadığı yazılı |
| 23 | Hangi şehir sana göre? | Yaşam Tarzı | Eşleştirme (12 sonuç, 12 soru; 2026-12-09 genişletildi) | İstanbul, Ankara, İzmir, Antalya, Eskişehir, Bursa, Trabzon, Mardin, Kapadokya, Kaş, Bozcaada, Safranbolu | Yerel, paylaşılabilir |
| 24 | Ruh hayvanın hangisi? | Eğlence | Eşleştirme (10 sonuç, 10 soru; 2026-12-09 genişletildi) | Kedi, Köpek, Baykuş, Tilki, Yunus, Kurt, Panda, Kelebek, Aslan, Kaplumbağa | En çok paylaşılan eğlence testi türü |
| 25 | Hangi renk seni anlatıyor? | Eğlence | Eşleştirme (8 sonuç, 10 soru; 2026-12-09 genişletildi) | Kırmızı, Turuncu, Sarı, Yeşil, Mavi, Mor, Pembe, Siyah | Hafif, görsel, paylaşılabilir |

**Puanlama dengesi** (20.000 rastgele cevap; gerçek kullanıcı dağılımı farklı olacaktır): eşleştirme testlerinde her sonuç %18–31 arasında. Her soruda 4 "saf" şık +2 (sorudan soruya dönüşümlü biri +3, beraberlik ilk sonuca gitmesin diye) ve bir karma şık (iki sonuca +1); karma şıklar sonuçlar arasında eşit dağıtıldı. Zihinsel yaş: %30 / %46 / %24 (aralıklar ortadaki sonuç baskın olmasın diye 0–6 / 7–9 / 10–16). Duygu testinde hedef profiller rastgele cevapların ortalamasına göre (kendi duyguları 15/65, başkalarınınki 15/70) seçildi: %31 / %23 / %26 / %20.

**Görseller:** 9 kapak + 37 sonuç (yeni motifler `apps/quizzes/art/motifs.py` sonunda; "Birlikte geçen zaman" mevcut `tea_glasses`'ı kullanır). 5 sonuçlu kapaklar için `ORB_LAYOUTS[5]` (solda üç, sağda iki). Yalnızca çizimde kullanılan yeni renkler: `red`, `violet`, `violet2`. Alt metinler çizimlerle tek tek karşılaştırıldı.

---

## Sonuç yelpazesi genişletildi: 4 test (2026-12-09)

Kullanıcı isteği: "çıkabilecek sonuç dar olmasın, gerekirse soru sayısını artıralım ki doğru sonuca ulaşalım". Sonuç yine backend'de kurallı hesaplanır (AI sonucu belirlemez; AI yorumu yalnızca butonla). Metinler ve ağırlıklar ilgili JSON dosyalarında; burada tasarım ve denge özeti var.

**Yöntem (burç testindeki gibi iki eksen):** her sonuç iki eksenin bir birleşimidir. "Öz" sorularında her şık bir grubun bütün sonuçlarına +2 verir (biri +3; hangisinin +3 alacağı sorudan soruya değişir, beraberlik sonuç sırasına gitmesin diye), 5. şık iki gruba +1 veren karma şıktır. İkinci eksenin soruları 4 şıklı bir ölçektir (uç şıklar +2/+3, ara şıklar +1). +3'lerin yeri rastgele cevap simülasyonuyla en dengeli dağılıma göre seçildi.

| Test | Sonuç | Soru | Eksenler | Rastgele 20.000 cevapta her sonuç (eşit pay) |
|---|---|---|---|---|
| Hangi şehir sana göre? | 12 | 12 (6 × 5 şık, 6 × 4 şık) | Ortam: şehir hayatı / tarih / deniz / doğa × Tempo: canlı / dengeli / sakin | %6,6–10,0 (%8,3) |
| Ruh hayvanın hangisi? | 10 | 10 (6 × 5, 4 × 4) | Öz: dostluk / akıl / özgürlük / güç / uyum × Enerji: hareketli / sakin | %7,9–11,3 (%10) |
| Hangi renk seni anlatıyor? | 8 | 10 (6 × 5, 4 × 4) | Öz: tutku / yaratıcılık / iyimserlik / kalp × Yön: dışa / içe dönük | %11,4–13,4 (%12,5) |
| Hangi iş alanı sana daha çok uyar? | 8 | 10 (6 × 5, 4 × 4) | İlgi: insan / ifade / sistemler / keşif × Biçim: anlatarak-düşünerek / elleriyle-uygulayarak | %10,8–13,5 (%12,5) |

Eşleşmeler:
- **Şehir:** şehir hayatı → İstanbul (canlı), Eskişehir (dengeli), Ankara (sakin); tarih → Bursa, Mardin, Safranbolu; deniz → İzmir, Antalya, Bozcaada; doğa → Trabzon, Kaş, Kapadokya. Açıklamada "Türkiye'nin 81 ilinin hepsini kapsamaz" notu var.
- **Hayvan:** dostluk → köpek / panda; akıl → tilki / baykuş; özgürlük → kelebek / kedi; güç → aslan / kurt; uyum → yunus / kaplumbağa (ilk hareketli, ikinci sakin).
- **Renk:** tutku → kırmızı / siyah; yaratıcılık → turuncu / mor; iyimserlik → sarı / yeşil; kalp → pembe / mavi (ilk dışa, ikinci içe dönük).
- **İş alanı:** insan → eğitim / sağlık; ifade → hukuk ve iletişim / sanat ve tasarım; sistemler → iş ve yönetim / teknoloji; keşif → bilim / doğa ve el işi (ilk anlatarak-düşünerek, ikinci elleriyle). Eski dört sonuç anahtarı (`yaratici`, `insan-odakli`, `analitik`, `girisimci`) kaldırıldı; çizimleri yeni karşılıklarına (sanat, teknoloji, iş ve yönetim) geçti.

Eski sonuçların metinleri korundu (İstanbul, İzmir, Eskişehir; kedi, köpek, baykuş, tilki; beş renk). Kaş "doğa + dengeli" konumuna geçtiği için metni yeniden yazıldı.

**Görseller:** 4 kapak + 21 yeni sonuç görseli. Yeni motifler: `atakule`, `orange_branch`, `cable_car`, `anchovy`, `stone_house`, `hot_air_balloon`, `windmill`, `wooden_mansion`; `dolphin`, `wolf_face`, `panda_face`, `butterfly_violet`, `lion_face`, `turtle`; `splash_orange`, `splash_pink`, `splash_black`, sekiz renkli `palette`; `chalkboard`, `stethoscope`, `flask`, `gavel`, `potted_plant`. Kapaklar için 8 ve 10 sonuçlu halka düzeni (`ORB_LAYOUTS[8]`, `[10]`; 12'li halka aynen). Kullanılmayan `life_buoy` ve beş renkli palet kaldırıldı. Alt metinler çizimlerle tek tek karşılaştırıldı (Bursa'nın dağı karlı ve mavi olacak şekilde düzeltildi, panda ve kurt alt metinleri çizime göre düzeltildi).

**Yükleme:** `load_content --rebuild <slug>` (yeni): testin alanlarını, sonuçlarını (anahtara göre eşlenir, JSON'da olmayan silinir), sorularını ve görsellerini JSON'a göre yeniden kurar; geçmiş sonuçlar kendi anlık görüntüleriyle kalır, sürüm artar.

## Sonuç yelpazesi genişletildi, 2. tur: 13 test (2026-12-09)

Kullanıcı isteği: "bütün testler için bu şekilde çoğalt; bazı testler için mümkün olmayabilir ama tüm mümkünler için sonuç sayısını artır". Dokunulmayanlar (kullanıcı): mevsim, element, burç, sevgi dili.

| Test | Önce | Sonra | Eklenen sonuçlar |
|---|---|---|---|
| Zihinsel yaşın kaç? | 3 | 6 (12 soru) | 10'lar, 20'ler, 30'lar, 40'lar, 50'ler, 60+ (eski 3 tip silindi) |
| Hangi kahve türüsün? | 4 | 8 | cappuccino, menengiç, filtre kahve, frappe |
| Hafta sonu ruhun hangisi? | 4 | 8 | sahil sakini, kültür meraklısı, mutfak ustası, sofra kurucusu |
| Parayla aran nasıl? | 4 | 8 | sade yaşayan, hayal biriktiricisi, fırsat avcısı, hediye ustası |
| Arkadaş grubunda hangi rolsün? | 4 | 8 | arabulucu, anı biriktirici, koruyucu, bilgi kutusu |
| Ekipte hangi rolü üstlenirsin? | 4 | 8 | araştırmacı, lider, motivasyon kaynağı, uygulayıcı |
| İletişim tarzın ne? | 4 | 8 | mantıkçı, cesaretlendirici, soru soran, esprili |
| İnsanlar seni ilk bakışta nasıl görüyor? | 4 | 8 | güven veren, sıra dışı, zarif ve özenli, zeki ve meraklı |
| Nasıl öğreniyorsun? | 4 | 8 | yazarak, çizerek, dinleyerek, adım adım |
| Stres anında nasıl birisin? | 4 | 8 | içine dönen, hareketle atan, mizahla hafifleten, mola ustası |
| Ne kadar meraklısın? | 3 | 5 | meraklı gözlemci (7), hevesli araştırmacı (9) |
| Ne kadar nostaljiksin? | 3 | 5 | anılara göz kırpan (7), anı koleksiyoncusu (9) |
| Sabah insanı mısın, gece kuşu mu? | 3 | 5 | sabaha yakın (7), akşama yakın (9) |

- 8 sonuçlu testler: 4 grup × 2 eş. 6 "grup" sorusunda dört seçenek bir grubu (+2, dönüşümlü bir üyeye +3), beşinci seçenek iki gruba +1 verir; 4 "eksen" sorusu eşleri ayırır. Tüm cevap kombinasyonları üzerinden tam dağılım: her sonuç %10,8–14,2.
- Aralık testleri: bantlar 0–6 / 7 / 8 / 9 / 10–16; tek puanlık orta bantlar, uçlarla birlikte %16–28 arası pay alır.
- Özellik profili testleri (çalışma, duygu, enerji, karar) genişletilmedi: rastgele cevaplarda profil merkezde toplanır; eklenecek "dengeli" tip sonuçların %50–65'ini alıyor, kenar tipleri köşe tiplere çok benziyor.

