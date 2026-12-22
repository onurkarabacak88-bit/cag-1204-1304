# Muhtesip tartışması: cevaplar ve uzlaşma önerisi (22 Aralık 2026)

Girdi: `raporlar/2026-12-22-muhtesip-tartisma.md` (tarih bulguları ve tasarım masasının 7 maddelik taslağı). Cevap veren altı rol: Codex (ChatGPT), Gemini, AI Studio, Grok, Mistral, Fable. **Kimi'nin cevabı yok:** "Şu anda birçok kişi Kimi ile sohbet ediyor" uyarısıyla dört denemede de mesajı kabul etmedi; gelince bu dosyaya eklenecek. Altı cevabın tam metni sonda.

## 1. Neredeyse oybirliği olanlar

| Konu | Kim | Uzlaşma |
|---|---|---|
| **Muhtesip bir kişidir, bir kod fonksiyonu değil.** Kendi kesesi, tur bütçesi ve kaydı olan bir hane; önce bot oturur, gerçek oyuncu sonra gelir | altısı da | Codex'in ayrımı benimsenir: **makam** (yetki, gelir, kayıt), **kişi** (bilgisi, ahlakı, ilişkileri, geçmişi), **yönetici** (onu oynayan bot ya da insan). Muhtesip ölse makam sürer; azledilen kişi geçmişiyle şehirde yaşamaya devam eder. İnsan, ancak makamın kuralları botla ölçüldükten sonra oturur (AI Studio, Fable). |
| **Gözü sınırlıdır.** Yalnız kendi turunda gördüğünü ve kendisine getirilen haberi bilir; oyuncu "bugün tur atıyor mu?" diye hesap yapar | altısı da | Denetleyeceği yeri seçmek muhtesibin kararıdır; bugün fırınlara bakan deri çarşısındaki hileyi kaçırır (Codex). |
| **"Muhtesip cezadan pay alır" maddesi çıkmalı** | altısı da | Kaynak yalnız esnaftan alınan harcı söylüyor (Fable). Cezadan pay alan muhtesip hilenin bitmesini istemez, oyun vergi avına döner (Codex, Grok). **Ceza parası divana/hazineye gider; muhtesibin geliri harçtır.** Para `Defter.aktar` ile geçer; harç, ceza, görev gideri, şahsi gelir ayrı kalemlerdir. |
| **Atamayı sultanın temsilcisi yapar, görünür ölçütlerle; gizli zar yok** | Fable, Codex, Gemini, AI Studio, Grok | Esnaf oylaması tarihte dayanaksız (Fable). En yüksek teklif veren kendiliğinden kazanmaz (Codex). AI Studio: adayın uygunluğunu kadı denetler. Mistral "gizli oylama ya da açık tartışma" önerdi; dayanağı olmadığı için alınmadı. |
| **İlim bir eşik değil, bir artı olsun** | Fable, Gemini, AI Studio, Grok, Mistral (Codex üç yol önerdi) | "Nesiller süren medrese" ilk sunucularda kimseyi yetkin yapmaz; makam ya ilimli doğmuşlara ya zengine kalır. **Üç yükselme yolu (Codex):** ilim (eğitim → görev tecrübesi), meslek (ustalık → esnafın güveni → muhtesip yardımcılığı), idare (kâtiplik ya da tahsilat görevi). Hepsi tasarım önerisi; 1211 için belgeli değil. Makam babadan oğula geçmez. |
| **İhlal başına ceza üst sınırı; her ceza kayıtlı bir gözleme ya da şikâyete dayanır; kanıtsız ceza yok** | Fable, Codex, Gemini, AI Studio, Grok | Ceza merdiveni: öğüt → uyarı → ihlal başı para cezası → istifçiye zorla sattırma → kadıya sevk (AI Studio). |
| **Esnafın da hukuku olsun** | Codex, AI Studio, Fable | Oyuncu şikâyet edebilir, şahit gösterebilir, malının yeniden tartılmasını isteyebilir, kadıya itiraz edebilir. Muhtesip geldiğinde oyuncu seyirci kalmaz. |

## 2. Taslağıma gelen itirazlar

| # | İtiraz | Kim | Uzlaşma önerisi |
|---|---|---|---|
| 1 | **Kod bugün taslağın tersini yapıyor.** `_muhtesip` bütün fırın ve değirmenlerin fiyatını doğrudan okuyor ve narhı kadı olmadan kendisi ilan ediyor (`dunya.py` 368–386). Yürüyen muhtesip eklenip bu bölüm kalırsa şehirde iki muhtesip olur | Fable | İlk dilimde narh **kadıya** bağlanır (kadı kıtlık ilan eder, ancak sonra tavan gelir). Kadı da şimdilik bir bot makamıdır ve buğday fiyatını (köyden gelen, herkesin bildiği) görür. Bu ekonomiyi değiştirir; 10 yıllık ölçüm şart. |
| 2 | **Şikâyet sayısıyla azil, örgütlü oyunculara dürüst muhtesibi düşürme yolu açar**; dürüst muhtesip en çok şikâyet edilen kişi olabilir | Codex (Gemini, Grok, AI Studio eşik istedi) | Şikâyet **soruşturma** başlatır; azil delile bağlıdır: şikâyetlerin birbirinden bağımsızlığı, kayıtlı kararlar, tahsilat tutarsızlığı (Codex). Kanıtlanmış rüşvet azil getirir. |
| 3 | **Arif 12. yüzyıl Suriye kaynağından; 1211 için erken olabilir.** Dört fırınlı şehirde fırıncıların arifi rakiplerinin muhbiri olur; arif görünmez bir sistem fonksiyonu olursa "görmediğini cezalandıramaz" kuralı kâğıtta kalır | Fable, AI Studio (Grok: arif varsa yalan söyleyebilmeli, rüşvet alabilmeli; Mistral: sistemde olmalı) | **İlk dilimde arif yok.** Haber muhtesibin kendi turundan ve şikâyet eden komşudan gelir. Arif ileride, tarih doğrularsa, gerçek bir hane olarak gelir; o zaman yalan söyleyebilir ve rüşvet alabilir. |
| 4 | **Pişirmeyen fırına kendiliğinden uyarı yanlış:** un bulamamış, fırını bozuk, hasta olabilir ya da kıtlıkta mal saklıyor olabilir. Muhtesip tezgâhtan bakarak fırının içindeki un stoğunu göremez | Codex, AI Studio | Pişirmeme **inceleme sebebi** olur, ceza sebebi değil. Muhtesibin `teftiş` komutu dükkânın içine bakar (un stoğu, fırının durumu); ayırt ettiği nedene göre davranır. **Bu, senin 17:15 kararını ("tekrarında muhtesip uyarır") yumuşatır; onayın gerekiyor.** |
| 5 | **Rüşvet defterde tam görünmeli, oyuncuların bilgisinde gizli kalmalı;** bu ayrım yazılmazsa ya muhasebe delinir ya gizlilik | Fable, Gemini | Rüşvet `Defter.aktar` ile geçen gerçek bir işlemdir (korunum bozulmaz); kimin bildiği ise G11'e (gören ve duyan) bağlıdır. |
| 6 | **Kapsam şişmesi:** rüşvet, azil, kadı ve insanın yükselmesi tek dalgaya sıkışırsa yeni çökme yüzeyi açılır | Gemini | Sıra: (1) makam + bot + tur + kayıt + kademeli uyarı/ceza; (2) kadı + kıtlık ilanı + şikâyet + itiraz; (3) rüşvet + soruşturma + azil; (4) insanın makama yükselmesi. |
| 7 | **Bot ve insan "aynı komut" demek yetmez;** bot muhtesibin rutini ile insanın tur bütçesi ayrı şemadaysa determinizm sapar | Gemini | Bot muhtesip de aynı komutlarla (tur, teftiş, uyar, ceza kes, kadıya götür) ve aynı tur bütçesiyle plan yazar; bot yalnız planı kendisi seçer. |

## 3. Muhtesibi asıl güzelleştirecek olan: ölçülebilir hile

Fable, AI Studio ve Codex aynı yere işaret ediyor: muhtesibin ilk işi fiyat değil, **ölçü ve nitelik**. Oyunda hile yapılamıyorsa muhtesip boş kalır. Bunun için mala bir nitelik boyutu gerekir:
- somunun gramajı (eksik tartmak),
- una başka un karıştırmak (Şeyzerî'nin saydığı burçak, bakla, nohut),
- bayat ekmeği taze diye satmak,
- tezgâhın altında stok saklamak.

Hile oyuncuya gerçek bir seçenek olur (daha çok kâr), yakalanmak gerçek bir risk olur. "Gözden kaçırma" zarla değil, muhtesibin o gün nerede olduğundan ve kimin şikâyet ettiğinden doğar (Gemini, Grok, AI Studio). Grok'un istediği de bu: muhtesip korkulan ama pazarlık da edilen biri olsun.

## 4. Tarih: araştırılacaklar (rollerin listesi birleşik)

1. 1211 Temmuz'unda Kayseri'de muhtesibi kim atardı? **Fable'ın hatırladığı, doğrulanmamış:** I. Gıyâseddin Keyhusrev 1211'de öldü ve taht için kardeşler arasında Kayseri çevresinde bir mücadele yaşandı. Doğruysa oyunun başlangıç ayı tam o karışıklığa düşüyor. Birincil kaynakla doğrulanmadan kullanılmaz.
2. 13. yüzyıl başında Rum Selçuklu şehirlerinde muhtesip fiilen var mıydı, yoksa iş kadı ya da şahne eliyle mi yürüyordu? Elimizdeki atama belgeleri 14. yüzyıldan.
3. Ceza parası kime giderdi: muhtesibe, hazineye, mültezime? İltizamın süresi ve bedeli; azil nasıl olurdu?
4. Arif 13. yüzyıl Anadolu'sunda belgeli mi?
5. Fırın için günlük pişirme yükümlülüğü ve gramaj denetimi Anadolu'da belgeli mi, yoksa yalnız Suriye el kitabında mı?
6. Muhtesip dükkân, depo ve eve hangi şartlarda girebilirdi?
7. Kadı kıtlık ilanını hangi ölçütle verirdi?
8. Gayrimüslim esnaf (oyunda Vartan, Mihran, Bedros) muhtesibin denetiminde nasıl yer alıyordu?

Rollerin andığı, henüz görülmemiş metinler: Mâverdî, *el-Ahkâmü's-sultâniyye* (hisbe bölümü); Nizâmülmülk, *Siyâsetnâme*; İbn Bîbî, *el-Evâmirü'l-Alâiyye* (Rum Selçuklu kroniği); Konevî, *Tekârîrü'l-Menâsıb*; İbnü'l-Uhuvve, *Meâlimü'l-kurbe* (14. yüzyıl Mısır, yalnız kıyas).

Codex'in önerisi kabul edilmeli: her tarihsel mekaniğin kaynak derecesi kaydedilsin: **yerel kanıt**, **karşılaştırmalı kanıt**, **normatif kaynak**, **tasarım varsayımı**. Yeni belge bulununca hangi mekaniğin yeniden ele alınacağı böyle bilinir. (Bu, parametre sicilindeki "tarih, kıyas, tahmin, tasarım" ayrımının mekaniklere genişletilmesidir.)

## 5. Tasarımcının kararını bekleyen

1. **Pişirmeme:** 17:15'te "tekrarında muhtesip uyarır" dedin. Codex ve AI Studio bunun haksız olabileceğini gösterdi (un yoksa, fırın bozuksa). Öneri: pişirmeme inceleme sebebi olsun; muhtesip teftişle nedenini ayırt etsin, ancak kasıt (istif) bulursa uyarsın.
2. **İlk dilimde arif olmasın mı?** Öneri: olmasın; haber tur ve komşu şikâyetinden gelsin.

## Ek: rollerin cevapları, tam metin

### Codex (ChatGPT) — oyun tasarımı ve sistem bütünlüğü

Temel önerim, muhtesibin çarşıdaki ekonomik hayatın bir parçası olmasıdır. Kendi geçimi, bilgisi, ilişkileri, yetkileri ve kaybedecek bir makamı bulunmalı. Başarısız bir muhtesip de mümkün olmalı.

**A. Bağımsız fikrim**

1. **Denetim de bir meslek olsun.** Muhtesibin sınırlı zamanı, bütçesi ve insan gücü bulunsun. Bugün fırınları denetlerse deri çarşısındaki hileyi kaçırabilsin. Denetleyeceği yeri seçmek başlı başına bir oyun kararı olsun.
2. **Çarşıda iki ayrı gerçeklik yaşasın.** Oyunun kaydettiği gerçek ile muhtesibin öğrenebildiği gerçek birbirinden ayrılsın. Bir fırıncı gerçekten hile yapabilir, hakkında asılsız şikâyet de bulunabilir. Muhtesip araştırmak zorunda kalsın.
3. **Esnafın hukuk karşısında hareket alanı olsun.** Oyuncu şikâyet edebilsin, şahit gösterebilsin, malının yeniden tartılmasını isteyebilsin, kendini savunabilsin ve kadıya başvurabilsin. Böylece muhtesip geldiğinde oyuncu sonuç bekleyen seyirciye dönüşmez.
4. **Denetim ekonomik davranışları değiştirsin.** Sürekli eksik tartılan bir çarşıda müşteriler tanıdık satıcılara yönelsin. Güvenilir denetim, yabancı satıcılardan alışveriş yapmayı kolaylaştırsın. Haksız denetim ise esnafın satıştan çekilmesine yol açabilsin.
5. **Muhtesibin başarısı kendi aleyhine de işleyebilsin.** Dün kendisini destekleyen zengin bir tüccarın bugün istifçilik yaptığını öğrenebilsin. Görevini yaparsa desteğini, göz yumarsa itibarını riske atsın. Oyunun en ilginç tarafı bu tür çıkar çatışmaları olacaktır.

**B. Bot mu, şahıs mı?**

İlk günden itibaren şahıs; başlangıçta bot tarafından yönetilen bir şahıs. Üç ayrı kavram tanımlanmalı:
- **Makam:** Yetkiler, sorumluluklar, gelirler ve görev kayıtları.
- **Kişi:** Bilgisi, ahlakı, ilişkileri, serveti ve geçmişi bulunan görevli.
- **Yönetici:** O kişiyi oynayan bot veya gerçek oyuncu.

Muhtesip ölürse makam devam eder. Azledilirse eski ilişkileri ve geçmişte yaptıkları hayatını etkilemeye devam eder. Oyuncu görevden ayrıldıktan sonra da aynı dünyada yaşayabilmelidir.

Gerçek oyuncunun yaratabileceği istismarlar:

| İstismar | Önerilen sınır |
|---|---|
| Rakip tüccarı sürekli denetleyerek yıldırmak | Tekrarlanan denetimler zaman harcar ve gerekçeleri kayda geçer. |
| Akrabasının hilesini örtmek | Akrabalık ve ticari ortaklık, soruşturulabilir çıkar ilişkisi oluşturur. |
| Arkadaşlarına rakiplerin stok bilgisini aktarmak | Denetim yalnız görev kapsamında erişilebilen bilgiyi açar, bilgi sızdırma şikâyet konusu olabilir. |
| Gelir kazanmak için ceza yağdırmak | Ceza gerekçesi, yetki sınırı, tahsilat kaydı ve itiraz hakkı bulunur. |
| Birden fazla oyuncuyla örgütlü iftira atmak | Aynı olay hakkındaki şikâyetlerin kaynakları ve bağımsızlığı incelenir. |
| Oyuna gelmeyerek çarşıyı denetimsiz bırakmak | Vekâlet veya geçici kâhya düzeni işler, uzun yokluk makamın yeniden atanmasına yol açabilir. |

Burada önemli ayrım şu: Rüşvet, kayırma ve görev ihmali dünyanın içinde mümkün olabilir. Oyuncunun teknik yetkilerini kullanarak kanıtsız servet silmesi veya başka bir oyuncunun oyununu keyfî biçimde kilitlemesi engellenmelidir.

**C. Yetkinlik ve seçilme**

Taslağın üç unsuruna katılıyorum, ancak üçünün de niteliği farklı olmalı.

| Unsur | Görüşüm | Nasıl çalışmalı? |
|---|---|---|
| İlim | Katılıyorum | Hukuk, ölçü-tartı, ticaret ve meslek bilgisi görev sırasında kullanılabilmeli. |
| Ün | Koşullu katılıyorum | Tek bir ün puanı yerine şahitlik, dürüstlük, ticari geçmiş ve farklı çevrelerin kanaatleri değerlendirilmeli. |
| Para ve kefil | Koşullu katılıyorum | İltizam uygulanıyorsa mali yeterlilik aranmalı. Kefalet, varlıklı olmayan ehil adaylara da yol açmalı. |

Önerdiğim yükselme yolları:
- **İlim yolu:** Eğitim → hukuk bilgisi → görev tecrübesi → adaylık.
- **Meslek yolu:** Ustalık → esnafın güveni → ariflik → muhtesip yardımcılığı → adaylık.
- **İdare yolu:** Kâtiplik veya tahsilat görevi → kamu hizmeti tecrübesi → adaylık.

Bunlar oyun tasarımı önerileridir. 1211 Kayseri'sinde belgelenmiş kariyer basamakları olarak sunulmamalıdır.

Atamayı sultanın yetkili temsilcisi yapmalı. Esnafın kanaati, kadının değerlendirmesi ve kefillerin desteği kararı etkileyebilmeli. En yüksek teklifi verenin otomatik kazanmasına karşıyım. Ayrıca hane sermayeyi, eğitimi ve ilişkileri sağlayabilir ama yeterlilik kişiye ait olmalıdır. Muhtesibin oğlu babası öldüğünde makamı kendiliğinden devralmamalıdır.

**D. Taslağa üç itiraz**

**1. Madde 4 — Muhtesibin cezalardan pay alması tarihsel olarak doğrulanmadan uygulanmamalı.** Kanıt: Sunulan kaynak özeti esnaftan alınan harçlar ve iltizam hakkında bilgi veriyor. Ladik belgesi de ihlal başına para cezasından söz ediyor. Ancak bu iki bilgi, cezanın belirli bir payının muhtesibin şahsi kesesine girdiğini göstermiyor. Bu kural doğrudan oyuncunun mali çıkarını ceza sayısına bağlar. Sonuçta oyuncu, piyasadaki hilelerin tamamen bitmesini istemeyebilir. İlk sürümde harç, ceza, görev gideri ve şahsi gelir ayrı kaydedilmeli. Ceza gelirinin kime ait olduğu araştırma sonucuna göre belirlenmeli.

**2. Madde 3 — Fırının tekrar pişirmemesini otomatik uyarıya bağlamak yanlış.** Kanıt: İlk iki günlük oyunda fırıncının un tedariki görünmüyordu, değirmenle ilişkisi oyuncunun kontrolünde değildi. Dolayısıyla üretimsizliğin sebebi her zaman fırıncının tercihi olmayabilir. Ayrıca Şeyzerî'nin Suriye için yazdığı günlük üretim yükümlülüğünün 1211 Kayseri'sinde aynen uygulandığı henüz gösterilmedi.

| Durum | Muhtesibin olası tepkisi |
|---|---|
| Un bulamadı | Tedarik sorununu araştırır. |
| Fırını hasarlı | Durumu kaydeder, gerekirse güvenlik tedbiri alır. |
| Zarar ettiği için üretmedi | Şartları ve varsa yükümlülüğünü inceler. |
| Hastalandı | Mazereti değerlendirir. |
| Kıtlıkta mal saklayarak fiyat yükseltmeye çalışıyor | İstifçilik soruşturması açabilir. |

Tekrarlanan üretimsizlik inceleme sebebi olsun. Suçun ve yaptırımın belirlenmesi ayrı bir karar gerektirsin.

**3. Madde 5 — Şikâyet sayısıyla azil, örgütlü oyunculara makamı ele geçirme imkânı verir.** Kanıt: Ortak dünyada yalnız sekiz gerçek oyuncunun bile birlikte hareket etmesi, yaklaşık kırk hanelik bir şehirde ciddi bir baskı yaratabilir. Üstelik dürüst bir muhtesip çok sayıda hileciyi cezalandırdığı için en fazla şikâyet edilen kişi olabilir. Şikâyetler soruşturma başlatsın. Azil kararı verilirken şu unsurlar değerlendirilsin:
- Şikâyetlerin birbirinden bağımsızlığı.
- İddiaları destekleyen deliller.
- Muhtesibin geçmiş kararları ve yetki aşımı.
- Tahsilat kayıtlarındaki tutarsızlıklar.
- Atama makamının siyasi ve mali çıkarları.

Haksız yere azledilen dürüst bir muhtesip de tarihsel açıdan anlamlı bir oyun hikâyesi olabilir. Ancak bunun anlaşılabilir bir sebebi bulunmalıdır.

**E. Tarihsel araştırma**

1211 Kayseri'sine doğrudan ait, muhtesibin görev ve yetkilerini gösteren birincil belge künyesi bilmiyorum. Birincil eser olarak bildiğim, ekte de anılan araştırma başlangıcı: Abdurrahman b. Nasr eş-Şeyzerî, *Nihâyetü'r-rütbe fî talebi'l-hisbe*. İngilizce çevirisi R. P. Buckley, *The Book of the Islamic Market Inspector*, Oxford University Press, 1999. Bu eser normatif bir hisbe metnidir. Kayseri'deki fiilî uygulamayı tek başına kanıtlamaz. Bu yanıtta eserin metnini ayrıca incelemedim.

Öncelikli araştırma soruları:

| Öncelik | Araştırma sorusu | Etkileyeceği oyun kararı |
|---|---|---|
| 1 | Muhtesiplik geliri, harçlar ve para cezaları kimlere aitti? | Makamın ekonomisi ve yolsuzluk teşvikleri |
| 2 | Muhtesip hangi ihlallerde doğrudan yaptırım uygulayabiliyordu? | Oyuncunun yetki sınırları |
| 3 | Kadının kıtlık ilanı ve fiyat müdahalesi hangi şartlara bağlıydı? | Narhın doğması ve kaldırılması |
| 4 | Fırınların günlük üretim yükümlülüğü Anadolu'da var mıydı? | Üretmeme hakkı ve soruşturma |
| 5 | Muhtesip dükkân, depo ve konutlara hangi şartlarda girebiliyordu? | Bilgi edinme ve mahremiyet |
| 6 | Arifler nasıl belirleniyor, kime karşı sorumlu tutuluyordu? | Esnafın temsil ve haber ağı |
| 7 | Atama süresi, kefalet, görevden alma ve vekâlet nasıl işliyordu? | Oyuncunun mesleki yükselişi |
| 8 | Şikâyet, şahitlik ve haksız cezaya itiraz nasıl gerçekleşiyordu? | Hukuki mücadele ve oyuncu güvencesi |

Her tarihsel mekanik için geliştirme kayıtlarında kaynak derecesi tutulmasını öneriyorum:
- **Yerel kanıt:** İlgili dönem ve bölgeye ait doğrudan belge.
- **Karşılaştırmalı kanıt:** Başka şehirden veya yakın dönemden uygulama.
- **Normatif kaynak:** Dönemin nasıl olması gerektiğini anlatan eser.
- **Tasarım varsayımı:** Oynanabilirlik için geçici olarak kabul edilen kural.

Böylece ileride yeni bir belge bulunduğunda hangi mekaniklerin yeniden değerlendirilmesi gerektiği bilinir.

**F. Tek cümle**

"Bu çarşıda kimin malına güveneceğimi, kimin beni kolladığını, kimin hakkımı yiyebileceğini ve hakkımı aramak için kimin kapısını çalmam gerektiğini bir haftada kendi yaşadıklarımdan öğrendim."

### Gemini — mimari ve kapsam hakemi

**A. Bağımsız fikir**

1. **Makam + ajan sözleşmesi:** Muhtesip, görünmez bir if/else kuralı yerine kendi kesesi, tur bütçesi ve `olaylar_defteri` kaydı olan ayrı bir aktör olarak çalışmalı.
2. **Eksik ve gecikmeli gözlem:** Denetim yalnızca çarşı/tezgâh turu ve arif raporlarıyla beslenmeli; oyuncunun hilesi ancak raporlandığında veya yakalandığında görünür olmalı.
3. **Çıkar ve teşvik gerilimi:** İltizam/harç baskısı ile şikâyet/azil riski karşı karşıya gelmeli; "gözden kaçırma" rastgele zar yerine mali/siyasi bedel seçimi olmalı.
4. **Kadıyla sınır ayrımı:** Hızlı esnaf yaptırımı muhtesipliğin, hüküm/kıtlık ilanı kadının alanına ayrılmalı; tek bir makam her şeye hükmetmemeli.
5. **En güzel kılan şey:** Oyuncunun "kuralı kandırdım mı, yoksa çarşıda düşman mı kazandım?" ikilemini ancak ertesi günlerin dedikodu ve defter izlerinden anlaması.

**B. Bot mu, şahıs mı?**

Görüş: Başlangıçta ve varsayılan olarak bot/ajan, ileride açık kurallarla şahıs (gerçek oyuncu) devralabilmeli; çekirdek motor ikisini de aynı komut/olay arayüzünden beslemeli.

Gerekçe: Tek bir koltuğun 7/24 insan oyuncuya bağlı olması, oyuncunun yokluğunda tüm çarşı denetimini ya dondurur ya da kapsam dışı özel yollara iter.

Olası istismarlar ve sınırlar:
- **Keyfi ceza / seçici körlük:** Üst/alt ceza bandı, ihlal kaydı zorunluluğu ve defterde iz bırakma.
- **Kendi hanesini/müttefiklerini kollama:** Çıkar çatışması bayrağı ve esnaf şikâyetiyle azil eşiği.
- **Rüşvet/iltizam döngüsüyle sınırsız servet:** Harç/ceza payına tavan ve kadı denetimi.

**C. Yetkinlik ve seçilme**

Nasıl yetkin olmalı / kim seçmeli: Görünür ölçütlerle (kayıtlı geçmiş, kefil/kasa yeterliliği, açık şikâyet/ceza oranı) bir "kabul" adayı olmalı; atama deterministik/denetlenebilir bir makam (sultan/divan temsili) kuralıyla yapılmalı.

Üç yola (ilim, ün, para-kefil) yaklaşım: Mimari olarak katılıyorum, ama tek bir eşik olarak değil; nesiller boyu süren "ilim" erken haftalarda erişilemez bir duvar olursa oyuncu rolünü kilitler, bu yüzden vekâlet/kefalet veya kayıtlı dürüstlükle yedeklenmeli.

**D. Taslağa itiraz**

1. **Madde 1 ve Madde 6'nın çelişkisi (kapsam/parite):** "Bot ile insan aynı komutları kullanır" iddiası, bot muhtesibin günlük rutini ile insan oyuncunun komut/tur bütçesi ayrı şemalardaysa test ve determinizm sapması yaratır.
2. **Madde 4'teki "cezalardan pay + rüşvet" muhasebe riski:** Ceza gelirinin doğrudan muhtesibe akması, `Defter.aktar` ve denetim katmanında sahte ihlal üretme (istismar) teşviki doğurur; ceza/harç akışı önce divan/kasa havuzuna girip paylaştırılmalı.
3. **Madde 7'deki sıra ve kapsam şişmesi:** "Rüşvet + azil + kadı kıtlık ilanı + insanın makama yükselmesi" tek bir çekirdek dalgaya sıkışırsa H1–H7/B1–B6 düzeltmelerinin üstüne yeni çökme/yarış yüzeyi açar; önce gözlem + kademeli uyarı/ceza + defter oturmalı.

**E. Tarih**

Araştırılması gereken sorular:
- 13. yüzyıl Rum Selçuklu Kayseri'sinde hisbe/muhtesip yetkisinin fiili sınırı ve iltizam/mukataa sözleşmesinin süresi neydi?
- Fırın gramajı, un karışımı ve stok denetiminde ariflerin seçimi/sorumluluğu nasıldı?
- Kadı kıtlık ilanı olmadan narh/tavan fiyat uygulanmasının istisnaları var mıydı?

Birincil kaynak: Bilmiyorum (verilen özette yalnızca ikincil/çeviri atıflar var; birincil metni doğrulayamadım).

**F. Tek cümle**

Muhtesip oyuna girdikten sonra bir oyuncu yedinci gün, "Çarşıda hile yapmanın bedeli zarla değil, kimin gördüğüne ve deftere ne düştüğüne bağlı" diyebilmeli.

### AI Studio — kural, sahte-yeşil test ve muhasebe denetimi

**A. Bağımsız fikir (muhtesibi oyunun en güzel parçası yapacak 5 şey)**

1. **Gerçek hile ve ölçülebilir ihlal olmadan muhtesip boş kalır:** Oyunda yalnız fiyat değil; eksik gramaj, bayat/karışık un kullanımı veya tezgâhta gizlenen stok gibi ölçülebilir hile seçenekleri olursa "kâr için riske girme vs. dürüst kalma" gerilimi doğar.
2. **İlan edilmiş kural, tutanaklı ceza (sıfır sürpriz):** Kıtlık narhı ve zorunlu üretim eşiği varsa çarşıda açıkça ilan edilmeli; muhtesip cezayı ancak o gün tezgâhta bizzat yakaladığı veya kayıtlı şikâyetle belgelediği ihlale kesebilmelidir.
3. **Çift yönlü makam bütçesi:** Muhtesip harç toplayıp gözcü maaşı ve makam kirası (iltizam) öderse, "adil ama kesesi daralan denetçi" ile "sertleşip tepki çeken denetçi" arasında kendiliğinden dramatik bir ekonomik denge oluşur.
4. **Kademeli yaptırım ve şikâyet/itiraz kanalı:** İlk hatada dükkân batıran ceza yerine uyarı → ihlal başı para cezası → zorla satış → kadıya sevk merdiveni olmalı; haksız veya seçici ceza yiyen esnaf kadıya şikâyet kaydı bırakabilmelidir.
5. **Kıtlıkta değişen çarşı atmosferi:** Normal günlerde serbest ticaret akarken, kadı kıtlık ilan edip narh koyduğu gün çarşıdaki herkes "bugün denetim kuralı değişti" hissini açıkça yaşamalıdır.

**B. Bot mu, şahıs mı?**

Görüş ve gerekçe: Önce kural tabanlı bot olarak girmeli; gerçek oyuncuya ancak yetkinlik, muhasebe sınırları ve şikâyet/azil mekanizması 7 günlük testlerde doğrulandıktan sonra açılmalıdır. Tek koltuklu bir infaz makamı, ekonomi kuralları tam oturmadan insana verilirse tek oyuncunun keyfîliği bütün şehrin arzını kilitleyebilir.

Gerçek oyuncu muhtesip olursa doğabilecek istismarlar ve sınırları:
1. **Seçici denetim ve rakip ezme** (dost haneye göz yumup rakip fırıncıyı her gün cezalamak). Sınır: Cezalar yalnızca o gün tezgâhta/teftişte tespit edilmiş somut ihlal kaydına bağlanır; kanıtsız ceza kesilemez, tek bir esnafa kanıtsız/orantısız yüklenme doğrudan şikâyet eşiğini şişirir.
2. **Ceza avcılığı** (iltizam açığını kapatmak için gereksiz ceza kesmek). Sınır: Muhtesip kendi başına narh koyamaz (narh yalnız kadının kıtlık ilanıyla açılır); ceza tutarları ihlal başına sabit üst sınırlıdır ve kesilen cezanın önemli payı muhtesibe değil divan/hazine hesabına gider.
3. **Rüşvetle dokunulmazlık satmak ve görevi süresiz tutmak.** Sınır: İltizam süresi sınırlıdır (ör. belirli gün/dönem); kesilen her ceza ve reddedilen şikâyet defterde iz bırakır, kanıtlanan rüşvet veya şikâyet eşiği azli tetikler ve azledilen hane yeniden aday olamaz.

**C. Yetkinlik ve seçilme**

Kim seçmeli: Uygunluğu ve fıkıh/sicil denetimini kadı yapar, atamayı sultanın temsilcisi (divan/subaşı) açık puan ve kefil şartıyla gerçekleştirir; gizli zar atılmaz.

Taslaktaki üç yola değerlendirme:
- **Ün ve para-kefil** yollarına katılıyorum; ikisi doğrudan Defter kayıtlarından (borç/söz tutma/ceza sicili ve teminat) nesnel olarak ölçülebilir.
- **İlim** ("nesiller süren medrese yatırımı") şartına koşullu itiraz ediyorum: 7–30 günlük test ve canlı oyun temposunda gerçek bir oyuncunun nesillerce medrese bitirmesini beklemek, pratikte insan oyuncuları makamdan fiilen dışlar ve koltuğu sadece başlangıçta ilimli doğmuş ayrıcalıklı bir sınıfa kilitler. Bunun yerine erişilebilir bir temel fıkıh/eğitim eşiği (ör. belirli tur/gün süren öğrenim veya şehirde kayıtlı bilginlik şartı) konulmalıdır.

**D. Taslağa itiraz (en çok 3 sorun)**

1. **Madde 4'teki "cezalardan pay alır" kuralı tehlikeli bir çıkar çatışması ve muhasebe bozukluğudur.** Kanıt: Madde 4 "cezalardan pay alır... kesesi sıkışan muhtesip ceza kesmeye meyleder" diyor. İltizamı zaten esnaf harcından kazanan bir makamın üstüne bir de kesilen para cezasından doğrudan pay alması, özellikle ileride insan oyuncu koltuğa oturduğunda meşru hile bulunmasa bile ceza avcılığına prim verir; ayrıca hazine payı/gideri tanımlanmadan cezanın muhtesip kesesine akması şehir para dengesini bozar. Tarihte iltizamın ana geliri harçtır; ceza geliri hazineye gitmeli ya da muhtesip payı çok sıkı denetlenmelidir.
2. **Madde 2'deki arif mekanizmasının kimliği belirsizdir ve sahte-yeşil riski taşır.** Kanıt: Tarih notunun kendisi "1211 için Ahi teşkilatını kurulu saymak erken olabilir" diyor; buna karşın Taslak 2'de henüz oyunda aktör olarak bulunmayan arifler muhtesibin "gözü" sayılıyor. Bu arifler gerçek/bot esnaf hanelerinden mi seçilecek, yoksa çarşıdaki her hileyi kusursuz bildiren görünmez bir sistem fonksiyonu mu olacak? Eğer görünmez bir sistem fonksiyonuysa, Madde 2'deki "görmediği hileyi cezalandıramaz" kuralı kâğıt üstünde kalır.
3. **K-0032'deki "pişirmemeyi seçebilir ama tekrarında uyarılır" kuralı ile Madde 2'nin "görmediğini cezalandıramaz" kuralı çakışıyor.** Kanıt: Şeyzerî notunda fırınlara günlük üretim zorunluluğu yazıyor, K-0032 tekrarında muhtesip uyarır diyor; fakat Taslak 1–7'de muhtesibin "unu olmadığı için pişiremeyen fırıncı" ile "unu saklayıp kasıtlı pişirmeyen (ihtikâr) fırıncıyı" nasıl ayıracağı yok. Muhtesip tezgâhtan bakarak fırın içindeki un stoğunu göremez; dükkân içi teftiş mekaniği konmazsa ya dürüst fırıncı haksız ceza yer ya da istifçi cezasız kalır.

**E. Tarih (araştırılması gereken sorular)**

1211 Kayseri'sine veya Anadolu Selçuklu hisba uygulamasına ait doğrudan incelediğim bir birincil kaynak künyesi bilmiyorum (verilen nottaki İklil Selçuk ve Şeyzerî/Buckley aktarımları dışında birincil metnim yok; uydurma künye yazmıyorum). Araştırılması gereken somut sorular:
- 1211 dönemi Anadolu Selçuklu Kayseri'sinde her esnaf kolu içinde muhtesibe bilgi taşıyan arif görevi fiilen var mıydı, yoksa arif daha çok Suriye/Mısır (Şeyzerî) pratiğine özgü bir model miydi? (Bilmiyorum; araştırılmalı.)
- Selçuklu mukataa/iltizam sisteminde muhtesibin topladığı para cezalarının ne kadarı kendi kesesine, ne kadarı sultanın hazinesine ya da kadı divanına aktarılırdı? (Bilmiyorum; araştırılmalı.)
- Hammadde (un) yokluğundan fırını yakamayan usta ile kasıtlı üretim durduran usta hisba teftişinde nasıl ayırt edilirdi? (Bilmiyorum; araştırılmalı.)
- Kadı "kıtlık ve narh" ilanını hangi somut ölçütle verirdi ve normal günlerde ekmek fiyatına gerçekten hiç sınır konulmaz mıydı? (Bilmiyorum; araştırılmalı.)

**F. Tek cümle**

Muhtesip oyuna girdikten sonra yedinci gün çarşıdaki bir oyuncu, normal günde fiyatını özgürce kurabildiğini ama hileye, eksik ölçüye ya da kıtlık ilanındaki narhı çiğnemeye kalkarsa —muhtesip veya gözcüsü tezgâha uğradığı takdirde— cezasının kuruşuna kadar kesildiğini ve bunu kör bir zara değil kendi seçtiği riske borçlu olduğunu söyleyebilmelidir.

### Grok — serbest oyuncu (sıkıcılık ve istismar)

**A. Bağımsız fikir**

1. Muhtesip korkulacak ama aynı zamanda pazarlık edilecek bir figür olsun; sadece ceza makinesi değil.
2. Gözü sınırlı olsun: her şeyi görmesin, oyuncu "acaba bugün tur atıyor mu?" diye hesap yapsın.
3. Rüşvet ve göz yumma gerçekten işlesin; yakalanınca ağır bedeli olsun, yakalanmazsa kârlı olsun.
4. Esnafın arifleri ve dedikodusu üzerinden çalışsın; bilgi akışı gizli ve kırılgan kalsın.
5. Makamın geliri ve masrafı net görünsün ki muhtesip de batabilsin, para için sertleşebilsin.

**B. Bot mu, şahıs mı?**

Önce bot, sonra gerçek oyuncu olabilir. Gerçek oyuncu muhtesip olursa en büyük istismar: kendi mesleğini veya müttefiklerini sürekli korumak, rakiplerine fahiş ceza kesmek, rüşveti sistematik hale getirmek. Sınırlama: ceza ve harç kayıtları olay defterine düşsün, belli eşik aşılınca otomatik şikâyet ve azil süreci başlasın; kendi hanesine veya yakınlarına uyguladığı muamele ayrı denetime tabi olsun.

**C. Yetkinlik ve seçilme**

Üç yol (ilim, ün, para-kefil) mantıklı. Ama "ilim" çok yavaş ve soyut kalmasın; pratikte "daha önce ariflik veya yardımcı olarak çalışmış olmak" gibi görünür tecrübe de sayılsın. Seçimi gizli zarla değil, görünür ölçütlerle (ün skoru + kefil + önceki sicil) yapsın. Sultanın temsilcisi bot olsa bile ölçütler açık olsun.

**D. Taslağa itiraz**

1. **Madde 4 (kesenin sıkışması ceza kesmeye meylettiriyor) tehlikeli.** Para ihtiyacı yüzünden sürekli ceza kesen muhtesip, oyunu "vergi toplayıcı"ya çevirir; esnaf sürekli avlanır, keyif kaçar. Ceza geliri yüksek tutulmamalı, ana gelir harçtan gelmeli.
2. **Madde 2 (yalnız gördükleri + arif haberleri) doğru ama yetersiz.** Ariflerin sadakati ve yalan söyleme ihtimali yoksa sistem fazla temiz kalır. Arif de rüşvet alabilmeli veya yanlış bildirebilmeli.
3. **Madde 6 (ilim yolu) pratikte çok yavaş.** Medrese yılları nesiller ister; kısa vadede kimse yetkin olamaz. İlim tek başına yeterli sayılmamalı, yoksa makam fiilen sadece zengin + ünlüye kalır.

**E. Tarih**

Araştırılması gerekenler:
- 13. yüzyıl başı Anadolu'sunda (özellikle Kayseri veya Konya) muhtesip atama ve iltizam belgesi var mı?
- Muhtesip yardımcısı ve ariflerin nasıl seçildiği, ücretlerinin kimden çıktığı.
- Fırın ve ekmek denetiminde fiilî ceza örnekleri (para mı, değnek mi, kapatma mı).
- İstifçilik ve spekülasyon davalarının kadıya mı yoksa muhtesibe mi gittiği.

Birincil kaynak bilmiyorum; elimizdeki her şey ikincil.

**F. Tek cümle**

"Bugün muhtesip tur attı, iki kişiye ceza kesti, birine göz yumdu; rüşvet teklif etsem mi yoksa arifine mi yaklaşsam diye düşündüm."

### Mistral — anlaşılırlık ve tutarlılık

**A. Bağımsız fikir (taslağı okumadan önce)**

1. **Muhtesip, "göz" ve "kulağın" simgesi olmalı.** Ne: Muhtesip, çarşıda dolaşan ve hem görerek hem de arifler aracılığıyla duyduklarını kaydeden bir "gözlemci" rolünde olmalı. Oyuncular, muhtesibin neleri görüp neleri görmediğini anlamalı. Neden: Bu, oyuncuların hile yapma ya da kuralları çiğneme riskini hesaba katmasını sağlar. "Muhtesip bugün odun pazarında değildi" gibi bildirimler, stratejik kararları etkiler.
2. **Ceza sistemi "ölçülü" ve "görünür" olmalı.** Ne: Muhtesip, cezaları sadece para cezasıyla değil, aynı zamanda "ününe zarar" gibi dolaylı sonuçlarla da uygulayabilmeli. Örneğin, bir fırıncı aşırı fiyat koyarsa, muhtesip "Bu fırıncı dün de uyarılmıştı" şeklinde bir kayıt bırakır. Neden: Bu, cezaların sadece maddi değil, aynı zamanda sosyal bir yaptırım olduğunu vurgular.
3. **Muhtesip, "bilgi dağıtıcısı" olarak da rol almalı.** Ne: Muhtesip, çarşıda dolaşırken gördüğü fiyatları, mal kalitesini ya da hileleri oyunculara "duyurabilmeli". Örneğin, "Bugün peynirde sahte yağ kullanıldığına dair şikâyetler var" gibi. Neden: Bu, oyuncuların piyasa hakkında daha fazla bilgiye sahip olmasını sağlar ve rekabeti artırır.
4. **Muhtesip, "adil hakem" imajını korumalı.** Ne: Muhtesip, cezaları verirken adil ve tutarlı olmalı. Örneğin, aynı ihlali yapan iki fırıncıya aynı ceza verilmeli. Neden: Bu, oyuncuların muhtesibe güven duymasını sağlar ve sistemi adil kılar.
5. **Muhtesip, "sistemdeki boşlukları" ortaya çıkarabilmeli.** Ne: Muhtesip, örneğin istifçilik ya da sahte mal gibi sistemdeki zayıflıkları tespit edip, bunları kadıya ya da olay defterine bildirebilmeli. Neden: Bu, oyunun dinamiklerini zenginleştirir ve oyuncuların sistemle etkileşimini artırır.

**B. Bot mu, şahıs mı?**

Görüş: Muhtesip öncelikle bir bot olmalı, ancak ileride gerçek bir oyuncuya geçebilmeli.

Gerekçe:
- Bot olarak başlamak, sistemi test etmek ve oyunculara muhtesibin rolünü anlamaları için zaman tanımak açısından önemlidir.
- Gerçek oyuncuya geçiş, oyunun tarihsel ve sosyal derinliğini artırır. Gerçek bir oyuncu muhtesip olduğunda, sistemdeki çıkar çatışmaları, rüşvet ve rekabet gibi unsurlar daha gerçekçi hale gelir.
- Botun avantajları: Sürekli olarak çarşıda tur atabilir, şikâyetleri kaydedebilir ve cezaları uygulayabilir. Bu, sistemin tutarlılığını sağlar.

Gerçek oyuncu muhtesip olursa doğabilecek istismarlar ve sınırlamalar:
1. **Rüşvet ve çıkar çatışmaları.** İstismar: Bir oyuncu muhtesip olarak, yakınlarına ya da kendisine avantaj sağlayabilir. Sınırlama: Muhtesibin kesesi ve şikâyet defteri sürekli olarak izlenmeli. Aşırı rüşvet ya da çıkar çatışması durumunda, muhtesip azledilmeli.
2. **Kendi çıkarları için ceza uygulamak.** İstismar: Muhtesip, rakip fırıncıları cezalandırarak kendi fırınını koruyabilir. Sınırlama: Ceza uygulamaları, olay defterine kaydedilmeli ve diğer oyuncular tarafından sorgulanabilmeli.
3. **Bilgi tekeline yol açmak.** İstismar: Muhtesip, piyasa bilgilerini saklayarak rekabeti bozabilir. Sınırlama: Muhtesip, gördüğü ve duyduğu her şeyi "Bildiklerin"de paylaşmalı ve gizli bilgiler saklamamalı.

**C. Yetkinlik ve seçilme**

Katılıyorum: Taslaktaki üç yol (ilim, ün, para-kefil) mantıklı, ancak ün ve para-kefilin ağırlığı daha fazla olmalı.

- **İlim (medrese yılları).** Katılıyorum: Fıkıh bilgisi, muhtesibin görevlerini yerine getirmesi için önemlidir. Ancak, bu uzun bir süreçtir ve 1211 Kayseri'sinde herkesin medrese eğitimi alması mümkün değildir. Öneri: İlim, yetkinlik için bir avantaj olmalı, ancak tek başına yeterli olmamalı.
- **Ün (geçmiş başarılar ve güvenilirlik).** Katılıyorum: Ün, muhtesibin toplum tarafından ne kadar güvenilir ve adil olarak görüldüğünü gösterir. Bu, yetkinlik için en önemli faktör olmalı. Öneri: Ün, olay defterindeki kayıtlar ve şikâyetler aracılığıyla ölçülmeli. Örneğin, "Geçmişte 10 kez adil ceza uygulamış, 2 kez rüşvet teklifini reddetmiş" gibi.
- **Para ve kefil (iltizam bedeli ve güvenilirliği).** Katılıyorum: Muhtesibin, iltizam bedelini karşılayacak kadar parası ve kefili olmalı. Bu, makamın ciddiyetini ve sorumluluğunu gösterir. Öneri: Para ve kefil, yetkinlik için bir gereklilik olmalı, ancak ün ve ilim kadar ağırlığı olmamalı.

Seçilme süreci:
- Sultanın temsilcisi (örneğin, kadı ya da vali), adaylar arasından seçim yapmalı.
- Seçim kriterleri, ilim, ün ve para-kefilin yanı sıra, adayın geçmişteki davranışları ve toplumdaki itibarı da dikkate alınmalı.
- Gizli oylama ya da açık tartışma, seçim sürecini daha adil ve şeffaf hale getirebilir.

**D. Taslağa itiraz**

1. **Madde 1 (Muhtesip bir makamdır, bir sistem değil) — Eksik:** Muhtesip, sadece bir makam değil, aynı zamanda bir "sistem" olarak da düşünülmeli. Örneğin, muhtesibin yardımcılarını (arifler) ve onların rolünü de içermeli. Kanıt: Tarihsel kaynaklarda, muhtesibin yardımcılar aracılığıyla çalıştığı belirtiliyor. Bu, taslakta yer almalı.
2. **Madde 4 (Kese – iltizam sistemi) — Tehlikeli:** Muhtesibin kesesi, cezaların adil bir şekilde uygulanmasını engelleyebilir. Örneğin, muhtesip, ceza kesmek yerine para toplamak için ceza uygulayabilir. Kanıt: Taslakta, "kesesi sıkışan muhtesip ceza kesmeye meyleder" ifadesi yer alıyor. Bu, sistemin istismar edilmesine yol açabilir. Öneri: Muhtesibin kesesi, cezaların bir kısmını almalı, ancak cezaların ağırlığı ve adilliği, olay defteri ve şikâyetler tarafından denetlenmeli.
3. **Madde 6 (Yetkinlik yolları) — Eksik:** Yetkinlik yollarına, toplumsal destek de eklenmeli. Örneğin, bir adayın, toplum tarafından ne kadar desteklendiği ve güvenilir bulunduğu da dikkate alınmalı. Kanıt: Tarihsel kaynaklarda, muhtesibin toplum tarafından güvenilir ve adil bulunması önemlidir. Bu, yetkinlik için bir kriter olmalı.

**E. Tarih: araştırılması gereken sorular**

- 1211 Kayseri'sinde muhtesip var mıydı? Bilmiyorum. 1211'e ait birincil kaynaklar bulunamadı. Konya ve Sivas'taki muhtesip atama belgeleri 14. yüzyıldan itibaren mevcut.
- Muhtesibin atanma süreci nasıldı? Bilmiyorum. Kaynaklar, muhtesibin sultanın fermanıyla atandığını ve iltizam usulüyle ücretini topladığını belirtiyor, ancak detaylar net değil.
- Muhtesibin yardımcılarını (arifler) nasıl seçerdi? Bilmiyorum. Kaynaklar, muhtesibin yardımcılarını esnafın içinden seçtiğini belirtiyor, ancak seçim süreci hakkında detay yok.
- Muhtesibin ceza uygulamalarında kadının rolü neydi? Bilmiyorum. Kaynaklar, muhtesibin cezalarını kadının hükmünü uygulayarak verdiğini belirtiyor, ancak kadının müdahale ettiği durumlar hakkında detay yok.
- İstifçilik ve spekülasyonun cezaları nelerdi? Bilmiyorum. Kaynaklar, istifçiliğin cezalandırıldığını belirtiyor, ancak cezaların ağırlığı ve uygulanma şekli hakkında detay yok.

**F. Tek cümle**

Yedinci gün bir oyuncu, muhtesip oyuna girdikten sonra çarşı hakkında şunu söyleyebilmeli: "Bugün çarşıda fiyatların adil olduğunu, istifçiliğe karşı uyarılar olduğunu ve muhtesibin adil bir şekilde ceza uyguladığını gördüm; artık hangi fırıncıya güvenebileceğimi biliyorum."

### Fable — denetçi

Okuduklarım: `raporlar/2026-12-22-muhtesip-tartisma.md`; önceki turda okuduğum `kararlar/K-0009-piyasa-ve-dayanak.md`, `kararlar/K-0032-fiyat-saticinin-karari.md` ve `cekirdek/dunya.py` 337–351, 368–386. `piyasa.py`'yi (`narh_gerekli_mi`, `narh_tavani`) okumadım. Hiçbir dosya yazmadım. Bu oturumda hiçbir birincil tarih metni görmedim; aşağıdaki tarih bilgisi ya dosyadaki ikincil aktarımdır ya da açıkça "hatırladığım, doğrulanmamış" diye işaretlidir.

**A. Bağımsız fikrim (5 madde)**

1. **Muhtesip çarşıda yürüyen bir kişi olsun.** Oyuncu onu tezgâhının önünde görsün; bilgisi yalnız gördüğü ve kendisine getirilen haberdir. Bugün kodda bir kişi değil: kayıtları aktör `-1` ile yazıyor (`dunya.py` 372, 379, 386).
2. **İlk işi fiyat değil, ölçü ve nitelik olsun.** Somunun ağırlığı, una karıştırılan şey, tartı. Bunun için mala "nitelik" boyutu gerekir. K-0009 somun ağırlığını zaten not etmişti (satır 120). Asıl güzel parça burada: hile oyuncuya gerçek bir seçenek olur, yakalanmak da gerçek bir risk.
3. **Her müdahale adlı bir olay olsun.** Kim, neyi gördü, hangi gerekçeyle, ne yaptı. Oyuncu bunu "Dün"de okur ve kadıya itiraz edebilir. Zarla "gözden kaçırma" olmaz.
4. **Haber getiren kişi (arif ya da komşu) bir ilişki oyunudur.** Meslektaşını ele vermek ya da korumak oyuncunun kararıdır ve sonradan hatırlanır.
5. **Makamın parası defterde izlenir.** Harç, ceza, yardımcı ücreti `Defter.aktar` ile geçer; her pulun nereden gelip nereye gittiği denetlenebilir.

**B. Bot mu, şahıs mı?**

Görüşüm: Makam şimdiden bir hanenin tuttuğu koltuk olarak kurulsun, uzun süre bot otursun, insan en son gelsin. Gerekçe: makamın kuralları (göz, el, kese, hesap verme) botla ölçülmeden insana açılırsa istismar ile tasarım hatası ayırt edilemez.

Gerçek oyuncu muhtesip olursa doğacak istismarlar ve sınırları:
- Rakibini cezayla batırmak. Sınır: ceza yalnız kayıtlı bir gözleme ya da habere dayanır; ihlal başına üst sınır; her ceza kadıya götürülebilir.
- Kendi hanesine ve yakınına göz yummak (aynı hanede birden çok gerçek oyuncu olabilecek, K-0030 madde 7). Sınır: kendi hanesi ve işyeri hakkındaki işlem ayrı kayda düşer ve şikâyete açıktır.
- Harç ve cezayı sağmak. Sınır: cezadan pay alıyorsa bu teşvik açıkça yazılır ve şikâyet sayısıyla azle bağlanır.
- Esnafla fiyat ya da rüşvet karteli; sunucu dışı anlaşma. Kodla tümüyle önlenemez; yalnız süreli görev ve azil sınırlar.
- Yokluk. Gelmeyen muhtesibin yerine kâhya oturursa (K-0030 madde 6) şehir bir süre denetimsiz ya da bot denetiminde kalır; bu durum kararda yazılmalı.

**C. Yetkinlik ve seçilme**

- **Kim seçer:** Dosyadaki bilgiye göre sultanın fermanı (satır 15). Buna uyun; esnafın oylaması için dosyada dayanak yok, oylama eklemeyin.
- **Para ve kefil:** Katılıyorum. İltizam dosyadaki tek belgeli yol (satır 15), ama belgeler 14. yüzyıldan; 1211'e taşınması "kıyas" diye etiketlenmeli.
- **Ün:** Koşullu katılıyorum. Tek bir sayı olmamalı; adayın olaylar defterindeki görünür kayıtlarından okunmalı.
- **İlim:** Koşullu. Dosya fıkıh bilgisini nitelik sayıyor (satır 16), ama kaynak 12. yüzyıl Suriye'sinden normatif bir el kitabı. Oyunda medrese ve eğitim motoru yok; "nesiller süren yatırım" ilk sunucularda hiçbir oyuncunun yetkin olamayacağı anlamına gelir. İlim şimdilik adayın bir özelliği olarak kayda girsin, eşik olarak dayatılmasın.

**D. Taslağa itiraz (3)**

1. **Kod bugün taslağın 1–3. maddelerinin tersini yapıyor ve taslak bunu söylemiyor.**
   - `_muhtesip` bütün değirmenlerin ve fırınların gerçek fiyatını doğrudan okuyor (374 ve 381); "yalnız gördüğü" diye bir sınır yok.
   - Narhı kendisi ilan ediyor ve yeniliyor (375–379, 382–386); kadı yok. Dosya ise fiyat sınırının ancak kadının kıtlık ilanıyla mümkün olduğunu aktarıyor (satır 21).
   - Taslağın sırası "önce makam + bot + göz". Bu fonksiyon olduğu gibi kalırsa şehirde iki muhtesip olur: biri yürüyen kişi, biri her şeyi bilen kod. İlk dilimde narh ilanı ya makamın gördüklerine bağlanmalı ya da açıkça "geçici, her şeyi bilen" diye işaretlenmeli.
   - Ayrıca iki karar dosyası çelişiyor: K-0009 ekmek fiyatının harmanda buğdaya bağlandığını dayanak gösteriyor (satır 44–45), bu dosya düzenli narhı geç Osmanlı'ya bırakıyor (satır 21). İkisi de ikincil; hangisinin 1211 için geçerli olduğu görülmeden narh mekanizmasına "tarih" denmemeli.
2. **Madde 4'teki "cezadan pay" ve "gizli rüşvet" dayanaksız ve denetimi tanımsız.**
   - Dosya muhtesibin ücretini harçtan aldığını söylüyor (satır 15). Cezadan pay aldığına dair bir satır yok; bu "tasarım" diye etiketlenmeli.
   - "Kesesi sıkışan muhtesip ceza kesmeye meyleder" bot için bir davranış kuralıdır. Kural açık yazılmazsa gizli bir eğilim sayısına döner.
   - "Ayrı, gizli işlem": para yalnız `Defter.aktar` ile geçer. Rüşvet defterde tam görünür, oyuncuların bilgisinde gizli olmalı. Bu iki katmanın ayrımı kararda yazılmalı; yoksa ya muhasebe delinir ya gizlilik.
3. **Arif ve yardımcılar bu ölçekte ve bu tarihte sorunlu (madde 2).**
   - Arif bilgisi 12. yüzyıl Suriye el kitabından (satır 17). Dosyanın kendisi 1211'de kurulu esnaf teşkilatını varsaymanın erken olabileceğini söylüyor (satır 22). Kolu olmayan esnafın arifi kimdir?
   - Şehirde dört fırın var. Fırıncıların arifi, üç rakibinin muhbiri olur; çıkar çatışması yapısaldır.
   - 35–40 hanelik dilimde muhtesip, yardımcıları, arifler ve kadı eklenince kaç hanenin memur olacağı sayılmalı. Öneri: ilk dilimde arif yok; haber, şikâyet eden komşudan ve muhtesibin kendi turundan gelsin.

**E. Tarih**

Araştırılacak sorular:
- 1211 Temmuz'unda Kayseri'de muhtesibi atayacak merkez kimdi? Hatırladığım kadarıyla I. Gıyâseddin Keyhusrev 1211'de öldü ve taht için kardeşler arasında Kayseri çevresinde bir mücadele yaşandı. Ayını ve ayrıntısını doğrulamadım; kaynak göstermeden kullanılmamalı. Doğruysa oyunun başlangıç ayını doğrudan etkiler.
- Rum Selçuklu şehirlerinde 13. yüzyılın başında muhtesip gerçekten var mıydı, yoksa görev kadı ya da şahne eliyle mi yürüyordu? Dosyadaki belgeler 14. yüzyıldan.
- Cezanın parası kime gidiyordu: muhtesibe, hazineye, mültezime?
- İltizamın süresi ve bedeli; azil nasıl oluyordu?
- Arif 13. yüzyıl Anadolu'sunda belgeli mi?
- Fırın için günlük pişirme zorunluluğu ve gramaj denetimi Anadolu'da belgeli mi, yoksa yalnız Suriye el kitabında mı?
- Gayrimüslim esnaf (oyunda Vartan, Mihran, Bedros gibi adlar var) muhtesibin denetiminde nasıl yer alıyordu?

Varlığını bildiğim, bu oturumda görmediğim metinler (sayfa veremem; içerikleri doğrulanmalı):
- Şeyzerî, *Nihâyetü'r-rütbe fî talebi'l-hisbe*; dosyanın andığı Buckley çevirisi.
- İbnü'l-Uhuvve, *Meâlimü'l-kurbe fî ahkâmi'l-hisbe*; 14. yüzyıl Mısır'ı, yani dönem ve coğrafya dışı, yalnız kıyas olur.
- Mâverdî, *el-Ahkâmü's-sultâniyye*; hisbe bölümü olduğunu hatırlıyorum (11. yüzyıl, normatif).
- Nizâmülmülk, *Siyâsetnâme*; muhtesipten söz eden bir bahsi olduğunu hatırlıyorum (Büyük Selçuklu, 11. yüzyıl).
- İbn Bîbî, *el-Evâmirü'l-Alâiyye*; Rum Selçuklu kroniği. Kayseri muhtesibinden söz edip etmediğini bilmiyorum.
- Konevî, *Tekârîrü'l-Menâsıb*; dosya anıyor, ben görmedim.

1211 Kayseri'sine özgü bir muhtesip belgesi bilmiyorum.

**F. Tek cümle**

"Çarşıda kimin tartısına güvenileceğini, muhtesibin bu hafta kimi neden uyardığını ya da cezalandırdığını ve kimi görmediğini biliyorum; çünkü hepsini ya kendim gördüm ya birinden duydum."
