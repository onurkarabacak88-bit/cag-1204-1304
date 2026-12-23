# K-0033 · Muhtesip ve çarşı düzeni: insanlar arasında geçen bir denetim oyunu

Tarih: 2026-12-23 · Durum: kabul (tasarımcı 23 Aralık 00:33: "kurguyu kodla"); A–E dilimleri ve F'nin denetim kısmı kodlandı

Her maddenin başında kime ait olduğu yazar: **[T]** tasarımcının kararı (22–23 Aralık), **[R]** rollerin uzlaşması, **[Ö]** Claude'un önerisi, tasarımcının onayını bekler.

## Sorun
Bugün muhtesip bir kişi değil, bir hesap satırıdır: `_muhtesip` her şeyi bilir ve narhı kendisi ilan eder. Oyuncunun ne hile yapma, ne yakalanma, ne rüşvet verme, ne şikâyet etme, ne de çarşıyı yönetme imkânı var. Şehirde de tek bir `çarşı` olduğu için "öbür pazarları ihmal etmek" diye bir şey yok.

Altı rolün bağımsız teşhisi (raporlar/2026-12-22-muhtesip-sikicilik-sonuc.md): muhtesip oyuncu tekdüze turdan sıkılır, dürüst esnaf ise muhtesiple hiçbir hikâye yaşamaz.

Tasarımcı (23 Aralık): yakalanan esnaf rüşvet teklif edebilmeli ya da dostluğuna güvenmeli; haksız kararlar da çıkabilmeli ve huzuru bozmalı; oyun sinyal vermemeli, çünkü sinyal bulmacayı bozar; turlar asla otomatik olmamalı; işini kötü yapan muhtesibi merkez uyarmalı ve sonunda cezalandırmalı.

## Seçenekler
1. **Kuralı kod uygular:** hile yakalanınca ceza kesilir, kanıtsız ceza verilemez, haksızlık mümkün değildir. Adildir ama kimsenin kararı yoktur.
2. **Kural hukuktur, kod değil:** muhtesip yanılabilir, kayırabilir, rüşvet alabilir, haksız ceza kesebilir. Kod bunu engellemez, kaydeder. Bedelini insanlar ödetir: şikâyet eden, şahit, kadı, sultanın temsilcisi. Tek sınır, haksızlığın bir oyuncuyu geri dönülmez biçimde yok edememesidir.
3. **Oyun yol gösterir:** şüpheli tezgâh işaretlenir. Anlaması kolaydır ama bulmacayı oyun çözmüş olur.

## Karar
Seçenek 2. K-0029 ("kötü oyun batırır, çökertmez") ve K-0032 ("narh kesmez, kaydedilir") ile aynı ilke.

### 1. Esnafın işi: hile bir ustalık ve bir risktir
| Hile | Kazancı | Dünyada bıraktığı iz | Kim fark edebilir | Masum açıklaması |
|---|---|---|---|---|
| Eksik gramaj | Aynı undan fazla somun | Somunun ağırlığı | Tartan herkes; sofrası yetmeyen hane | Terazi bozuk; un nemliydi |
| Ucuz un karıştırmak | Düşük maliyet | Karışık un partisi, çuval, hamur | Değirmenci, ucuz unu satan, dükkânda çalışan | Has un bulunmadı, karışık diye açıkça satıldı |
| Bayatı taze satmak | Dünün malı kurtulur | Partinin yaşı | Alan müşteri, dün kaç somun kaldığını gören komşu | Karıştı; bayat diye ucuza verdi |
| Mal saklamak | Yarının yüksek fiyatı | Depodaki parti | Taşıyan hamal, malı satan, komşu | Kışlık ihtiyat, sipariş malı |

- [R] Her malın **nitelik** alanı olur: ağırlık, karışım, yaş. Hile, bu alanın söylenenden farklı olmasıdır. Ayrı bir "hileli" işareti tutulmaz; satıcının sözü ile malın gerçeği karşılaştırılır.
- [R] Masum açıklamalar gerçekten olur. Bozuk terazi, nemli un ve şaşıran çırak dünyada vardır. Böyle olmasa her iz suç demek olur ve bulmaca kalmaz.
- [R] Hile yapmayan esnafın da işi vardır: müşterinin önünde tartmak, malının kusurunu söyleyip ucuza vermek, terazisini bakımda tutmak. Bunları gören müşteri hatırlar.

### 2. Oyun sinyal vermez [T]
**Oyun yalnız karakterin duyularını yazar, yorumu yazmaz.** Yorum oyuncunundur.

| Yazılmaz | Yazılır |
|---|---|
| "Bu tezgâh şüpheli" | (hiçbir şey) |
| "Aldığın ekmek hafif geldi" | "Dört somun yediniz, sofradan doymadan kalkıldı." |
| "Yusuf un karıştırıyor" | Değirmende: "Yakub'un kapısında Yusuf'un hamalı arpa unu yüklüyordu." |
| "Hakkında dedikodu var" | Ancak biri gelip söylerse: "Hatice: senin ekmeği konuşuyorlar." |

- Aynı cümle dürüst bir günde de çıkabilir: misafir gelmiştir, çocuk büyümüştür. Bu yüzden cümle ipucudur, işaret değildir.
- Kesin bilgi ancak bir eylemle gelir: `tart`, `teftiş`, `sor`. Her biri tur harcar.
- **Seçim de yorumdur** (Fable): oyun yalnız hile olduğunda "Yusuf'un hamalı arpa unu yüklüyordu" yazarsa bu bir işarettir. Kural: aynı yerde olana aynı tür gözlem, hile olsun olmasın, her zaman yazılır. Dürüst günlerde ne sıklıkla çıktığı ölçülür.
- **Bot da malın gerçeğini okuyamaz:** bot muhtesip ve bot müşteri yalnız kendi gördüğünü, tarttığını ve duyduğunu kullanır.
- Rolleri düzeltiyor: AI Studio'nun "un kokusu tuhaftı" izlenimi ve Grok'un "şüpheli tezgâh sinyali" bu maddeye uymaz.

### 3. Sır kimin ağzından çıkar?
Tasarımcının sorusu: hileci sırrını açığa çıkarmak ister mi, yoksa başkasının ağzından mı gelmeli?

Cevap: **hileci sırrını kendiliğinden söylemez. Sır, onu gerçekten görmüş birinin ağzından çıkar.**
- Her hilenin **bilenleri** vardır (1. maddedeki "kim fark edebilir" sütunu). Bilen kişi, o anda orada olduğu için bilir (G11). Kimse görmediyse sır sırdır.
- Bilen kişi konuşup konuşmayacağına kendi çıkarı ve ilişkisiyle karar verir: ücretini alamayan hamal konuşur, borçlu komşu susar, rakip abartır.
- Söz ağızdan ağıza geçerken **bozulabilir ve eskir**. Duyan, yalnız kendisine söyleyeni bilir: "Hatice'den duydum." İzini süren `sor Hatice` der; o da "hamamda Meryem söyledi" der. Araştırma budur.
- Söylenti **kanıt değildir**, muhtesibi doğru kapıya götürür. Aynı ağızdan çıkan iki söylenti iki kanıt sayılmaz (dilim 5 ölçütü).
- Hilecinin üç istisnası vardır ve üçü de kendi kararıdır: güvendiği birine açılmak, rüşvet teklif ederken kendini ele vermek, yakalanmadan önce itiraf edip hafif ceza ummak.
- Oyun bir oyuncunun sırrını başka oyuncuya hiçbir zaman kendi sesiyle söylemez.

### 4. Muhtesibin günü: düzeni oyuncu kurar, tur asla kendiliğinden atılmaz
- [T] **Otomatik tur yok.** Önceki rapordaki "tek komutla tur" ve "rutin tur" önerisi geri çekildi.
- [T] Muhtesip kendine bir **düzen** yazabilir: `düzen salı un pazarı, çarşamba çarşı`. Düzen bir niyettir, icra değildir. Sabah önüne gelir; o gün gidip gitmeyeceğine kendisi karar verir ve planını kendisi verir.
- [Ö] Plan verilmeyen gün tur atılmamış sayılır, yerine kimse gezmez. Uzun yoklukta makama vekil atanır (10. madde).
- Zaman bütün pazarlara yetmez. Her durak tur harcar: `gez <pazar>` yalnız gözle görüleni verir; `tart`, `teftiş <kişi>`, `sor <kişi>`, `dinle` ayrı ayrı tur ister.
- [Ö] **Gözcü:** muhtesip kendi kesesinden gündelikle birini tutar. Gözcü gerçek bir hanedir: yalnız gittiği yeri görür, yanılabilir, satın alınabilir, gördüğünü saklayabilir. Şeyzerî'de yardımcı ve gözcü vardır (Buckley s. 23, 34).
- [R] Teftiş dürüst esnafın turunu yemez. Tur ancak esnaf itiraz ederse ya da yeniden tarttırırsa harcanır.
- [Ö] Bot muhtesip aynı komutları kullanır. Düzeni vardır ve gözleyen öğrenir; ama şikâyet gelince ve arada bir de kendiliğinden (tohumlu `Zar`, açıkça yazılı) düzenini bozar. Böylece "çarşambadan sonra hile bedava" olmaz. Zar yalnız nereye gideceğini etkiler, hükmü asla.

### 5. Yakalanma anı: iki tarafın hamleleri [T]
Oyun eşzamanlı planla işlediği için yüzleşme iki adımdır. Muhtesip bulduğunu söyler ve dosya **açık** kalır; esnaf cevabını bir sonraki planında verir; muhtesip ondan sonra karar verir.

| Esnafın hamlesi | Ne olur |
|---|---|
| Kabul et, düzelt | Süre ister; söz yükümlülük olur, tutulmazsa ağırlaşır |
| İtiraz et, yeniden tarttır, şahit göster | Tur harcar; haklıysa dosya kapanır ve muhtesibin kaydına geçer |
| **Rüşvet teklif et** (para, mal, borç silme) | Gizli bir tekliftir. Muhtesip alır, reddeder ya da teklifi suça ekler |
| **Hatırına güven** | Teklif yoktur: "aramızdaki hukuka bakıver." Bedeli paradan değil dostluktan çıkar |
| Başkasını göster | "Asıl Bedros'a bak." Doğru ya da iftira olabilir; söyleyen sözünün sahibidir |
| Tehdit et | "Seni kadıya veririm", "senin aldığını da bilirim" |

| Muhtesibin hamlesi | Sonucu |
|---|---|
| Öğüt, uyarı, süre verme | Söz tutuldu mu, kendisi bakar |
| Para cezası | Hazineye gider |
| Zorla sattırma (istifte), kadıya sevk | Ağır işler |
| **Göz yumma** (rüşvetle ya da hatırla) | Dosya "bir şey bulunmadı" diye kapanır; gerçeği iki taraf ve varsa gören bilir |
| **Haksız ceza** | Dayanağı boş ya da yalan yazılır; kod engellemez |

Yüzleşmenin kuralları (Fable'ın bulduğu delikleri kapatır):
- **Delil kaybolmaz:** ilk tartının sonucu dosyaya yazılır. Yeniden tartı yalnız aynı parti için yapılır; parti satılıp bittiyse ilk tartı geçerlidir.
- **Cevapsız dosya sürüncemede kalmaz:** süresi dolunca muhtesip karar verir; o da vermezse dosya düşer ve temsilcinin gördüğü deftere "sonuçsuz" yazılır (G12).
- **Rüşvet eşiği denenerek bulunamaz:** dosya başına tek teklif yapılır. Reddedilen teklif dosyaya eklenir ve cezayı ağırlaştırır.
- Rüşvetin tutarı o dosyanın ceza üst sınırını aşamaz; aşan rüşvet zaten akılsızcadır ve iki hesap arasında gizli para yoluna dönerdi.

- Rüşvet `Defter.aktar` ile, `rusvet` nedeniyle geçer: defter bilir, insanlar bilmez. Oyunculara açık hiçbir kayıtta ya da gün tekrarında görünmez. Taraflar sonradan birbirine karşı koz sahibi olur.
- Hatırla göz yumma da bir borçtur; muhtesip karşılığını isteyebilir. Bot muhtesip hatırı ve parayı, kendi geçimi, korkusu ve ilişkisiyle tartar.
- Her tekliften sonra iki ihtimal vardır ve ikisi de insandan doğar. Zar "yakalandın" demez.

### 6. Haksız karar mümkündür, ama kimseyi yok edemez
- [T] Muhtesip yanılabilir ya da kasten haksızlık edebilir: kanıtsız ceza, yanlış kişi, rakibini ezmek, dostunu korumak.
- [R→Ö] "Kanıtsız ceza yok" kuralı koddan çıkar, **hukuka** geçer. Muhtesip her cezaya bir dayanak yazar: *tarttım, gördüm, şahit var, şikâyet var* ya da boş. Kadı buna bakar.
- [Ö] Koda bağlı üç emniyet kalır, çünkü bir oyuncunun başka bir oyuncuyu oyundan silmesi heyecan değil kayıptır:
  1. **Üst sınır** hem ceza başınadır hem hane başına dönemlik toplamdır. Üstünü tahsil edecek kimse yoktur; her gün küçük ceza keserek de kimse batırılamaz.
  2. **İtiraz edilen ceza hazineye gitmez, emanette bekler.** Haklı çıkan geri alır, haksız çıkanınki hazineye geçer. Böylece itiraz bedava erteleme olmaz. Parası yetmeyen kefil gösterir.
  3. Muhtesip dükkân kapatamaz, mal müsadere edemez; bunlar kadının işidir.
- Kadı haksız bulursa ceza kalkar, tahsil edilmişse `Defter.aktar` ile iade edilir, muhtesibin kaydına "bozulan hüküm" yazılır. **Kadı** da bir kişidir: makamı, kesesi ve sınırlı zamanı vardır, günde ancak birkaç dosyaya bakar, yalnız önüne geleni bilir. İlk aşamada bottur. O da yanılabilir ve bozulabilir; onu 7b maddesindeki sultanın kulağı denetler. Kadının bozulması bu yüzden 7b ile aynı dilimde (F) açılır, daha önce açılmaz.
- [R] Şikâyetin de bedeli vardır: şikâyet eden adını verir, tur harcar; iftirası ortaya çıkarsa o da kayda geçer. Haklı çıkan müşterinin zararını satıcı öder.

### 7. Merkezin gözü: muhtesibi kim denetler? [T]
Sultanın şehirdeki temsilcisi muhtesibin işini izler. **O da her şeyi bilmez** (G11); yoksa oyun yine kendi kendini yönetmiş olur. Temsilcinin gördükleri:
- Muhtesibin kendi yazdığı **makam defteri**: hangi gün hangi pazar, hangi dosya, hangi dayanak. Muhtesip deftere yalan yazabilir.
- Kadının bozduğu hükümler.
- Esnafın ve halkın kendisine getirdiği şikâyetler: "Un pazarına bir aydır uğrayan yok."
- Hazineye giren ceza parası ve toplanan harç.

- Kime kaç dosya açıldığı: hep aynı kişi mi, hiç açılmayan biri mi var?

**Bot haneler de şikâyet eder.** Aldatıldığını tartarak ya da görerek öğrenen bot, ilişkisine ve çıkarına göre kadıya ya da temsilciye gider; yoksa çoğu bot olan şehirde temsilcinin önüne hiçbir şey gelmez.

**Dosyasız rüşvet de iz bırakır:** göz yumulan hafif somun çarşıda satılmaya devam eder. Sonradan tartan biri, makam defterindeki "bir şey bulunmadı" kaydıyla çelişkiyi temsilciye götürebilir. **İspat** iki ayrı şahit ya da defterle dünya arasında gösterilmiş bir çelişkidir.

Yalan, bu kaynaklar birbirini tutmayınca ortaya çıkar: defterde "perşembe un pazarındaydım" yazar, ama un pazarının üç esnafı onu görmemiştir.

| Muhtesibin kusuru | Nasıl duyulur |
|---|---|
| **İhmal:** bir pazara uzun süre gitmemek | O pazardan şikâyet; defterde boşluk |
| **Takıntı:** sorunsuz pazarı durmadan denetlemek | Defterde aynı pazar, sonuçsuz teftişler; esnafın "nefes aldırmıyor" şikâyeti |
| **Haksızlık** | Bozulan hükümler |
| **Kayırma, rüşvet** | Aynı kişide hep "bir şey bulunmadı"; bir şahidin konuşması |
| **Yalan kayıt** | Kaynakların çelişmesi |

Açık bir şikâyet ya da dosya varken aynı pazarda durmak takıntı sayılmaz. Muhtesip sorulunca cevap verebilir: "Orada istif arıyorum."

**Basamaklar:** haber salma ("temsilci un pazarını soruyor") → yazılı uyarı ve süre → huzura çağrılıp hesap verme → harçtan kesinti ya da para cezası → **azil** ve bir süre makamdan men. İspatlanan rüşvet basamak atlatır ve kadıya gider. Uyarı, yanlış teşhisi oyuncuya çözdürmez; neyin şikâyet edildiğini söyler, kimin haklı olduğunu söylemez.

### 7b. Sultanın kulağı: kadıyı ve devlet erkânını kim denetler? [T, 23 Aralık 00:29]
Tasarımcı: sultanlık oyuncuya kapalı bir makamdır. Kadı ya da devlet erkânından biri sürekli hata yapar, dengeyi aşırı bozar, şehirde huzursuzluğa ve zulme sebep olursa bu sultanın kulağına gider; gerçek hayatta da böyledir.

**Zincir:** muhtesip → kadı ve temsilci → sultan. Her makamın üstünde biri vardır; en üstteki oynanmaz.

- **Tek hata değil, süreğen zulüm.** Bir yanlış hüküm sultana gitmez. Ölçü tekrar, ağırlık ve kaç ayrı hanenin zarar gördüğüdür. Dünya kaydı bunu zaten tutar: bozulan hükümler, haksız cezalar, göçen haneler, kapanan tezgâhlar, düşen harç.
- **Haber mutlaka ulaşır, ama yoldan ulaşır.** Zulüm büyüdükçe onu taşıyan kanal çoğalır ve hepsini susturmak imkânsızlaşır:
  1. zulüm görenin dilekçesi ya da huzura kendisinin gitmesi;
  2. başka şehirde konuşan kervancı;
  3. şehirden göçen haneler;
  4. hazineye giren paranın düşmesi. Bunu hiçbir makam gizleyemez.
  Güçlü bir kadı bir iki kişiyi susturabilir; boşalan çarşıyı saklayamaz.
- **Yol zaman alır:** haberin gitmesi ve cevabın gelmesi günler sürer. Kuşatma ve taht değişikliği sırasında sultanın kulağı kapalıdır; zulüm o günlerde büyüyebilir.
- **Önce soruşturma:** sultan bir görevli gönderir. Görevli tanık dinler, defterlere bakar, suçlanan makam sahibi kendini savunur. Böylece birkaç oyuncu birleşip iftirayla kadı düşüremez; toplu iftira ortaya çıkarsa iftiracılar ceza görür.
- **Hüküm basamakları:** ferman ile uyarı → zararın kendi kesesinden ödetilmesi → azil → mala el koyma ya da sürgün. Can cezası K-0030'daki isyan gibi en ağır durumlara kalır ve ayrı karardır.
- Makam gider, oyuncu kalır: azledilen kendi hanesiyle, borcuyla ve düşen itibarıyla şehirde yaşamayı sürdürür.
- **İyi yönetim de duyulur:** adaletli kadı ve muhtesip övgü fermanı alır, görevi uzar.
- Sultana rüşvet verilemez, sultanla pazarlık yapılmaz. Tahttaki isim tarihe göre değişir (K-0034), makamın işi değişmez.
- **Denge ölçümü kurgu dışındadır:** oyunun bakımı için şehir düzeyinde ölçüm tutulur, ama hiçbir ceza doğrudan ölçümden çıkmaz; her ceza yukarıdaki kanallardan gelen bir habere dayanır.

**Tarih (ikincil kaynak, birincil metin görülmedi):** Türkiye Selçuklularında halk üzerindeki baskıları dinleyen Dîvân-ı Mezâlim vardı, başkanı sultandı; I. Gıyâseddin Keyhusrev ve I. Alâeddin Keykubad'ın burada şikâyet dinlediği aktarılır (makale.isam.org.tr, emîr-i dâd makalesi, İbn Bîbî'ye dayanarak). Emîr-i dâdın nâibleri mahallî mezâlim mahkemelerine başkanlık ederdi (TDV İslâm Ansiklopedisi, "Emîr-i Dâd"). Gönderilen görevli bu nâib olabilir. Kadı azlinin usulü ve Kayseri'de nâib bulunup bulunmadığı araştırılacak; basamaklar **tasarımdır**.

### 8. Pazarlar ve çarşının durumu
- [T] Şehirde **birden çok pazar** olur. [Ö] İlk adım üç yer: çarşı (ekmek, katık, zanaat), un ve buğday pazarı, han (kervan malı, deri). Adları ve yerleri 1211 Kayseri araştırmasını bekler; "tasarım" diye yazılır. Pazar bir katalog kaydıdır (M9).
- [Ö] **Bereket ve huzur puanı ekranda yoktur**, çünkü hayatta da yoktur (G5'in ruhu). Oyuncu pazarı gezerek anlar: kaç tezgâh açık, ne erken bitti, kim malını alıp gitti, kervan bu hafta uğradı mı, kavga oldu mu.
- **Huzur** her hanenin kendi gördüğünden ve duyduğundan doğar ve davranışa döner:
  - aldatılan ya da haksızlık gören hane o tezgâhtan, sonra o pazardan uzaklaşır;
  - haksız ceza yiyen esnaf tezgâhını küçültür, başka pazara gider;
  - tartısına güvenilen pazara uzaktan müşteri ve kervan gelir.

### 9. Bereketli ve adaletli çarşı şehri büyütür [T, ileri aşama]
Zenginlik ödül olarak basılmaz (E1, M3); şu gerçek yollardan gelir:
1. Güvenilen pazara daha çok kervan ve köylü uğrar; mal çoğalır, kıtlık hafifler.
2. İş artar; hamal, çırak ve yeni dükkân tutunur.
3. Harç geliri artar. Harç şehrin ortak kesesine de gider; kese su yolu, pazar yeri, sur onarımı ve ambar için harcanır. Bu yapılar gerçekten işe yarar: ambar kıtlığı, su yolu hastalığı, sur kuşatmayı hafifletir.
4. Şehir büyüyünce yeni pazar ve yeni makamlar açılır, yeni oyuncuya yer olur.

Tersi de olur: rüşvetli çarşıdan önce kervan, sonra usta, sonra müşteri gider.

### 10. Makam ve oyuncu
- [R] Önce bot, sonra insan. Makam, kişi ve onu oynayan ayrıdır. Atama sultanın temsilcisinindir, görünür ölçütlerle.
- [R] Gelir: esnaf harcı; ceza parası hazineye.
- [Ö] Harç **açık tezgâhtan** alınır: ezen tezgâh kapattırır, uyuyan pazarı çürütür, ikisi de kesesinde görür. Kaynak türü tasarımdır; tarihî usul araştırılacak.
- [Ö] İnsan muhtesip kendi hanesinin, ortağının ve borçlusunun dosyasına bakabilir, ama bunu defterine yazmak zorundadır; yazmazsa ve duyulursa kayırma sayılır.

- [Ö] **Vekil:** muhtesip birkaç gün plan vermezse temsilci bir bot vekil gönderir. Vekil yalnız açık dosya ve şikâyetlere bakar, rüşvet almaz, harçtan pay alır. Yokluk uzarsa makam boşalır.
- [Ö] **Ceza parasının dönüşü:** hazineye giden ceza ve harç şehirden sessizce çıkarsa uzun koşuda para erir. Bir payı şehir kesesinde kalır ve 9. maddedeki işlere harcanır; pay 10 yıllık koşuyla ölçülür.
- **Çok hesap:** aynı insanın hem muhtesip hem esnaf hesabı açması kodla tümüyle engellenemez. Sunucu kuralı ister; bu karar yalnız izini görünür kılar.
- **Açık tarih sorusu:** muhtesibin ve kadının gayrimüslim esnaf üzerindeki yetkisi bilinmiyor. Vartan ve Mihran'ı ilgilendirir; araştırılmadan özel kural yazılmaz.

## Bir haftanın hikâyesi (tasarımın sınaması)
Yusuf unu pahalıya aldığı için iki gün somunu küçük keser. Hatice'nin sofrasında "dört somun yediniz, doymadan kalkıldı" yazar; misafir de gelmemiştir. Ertesi gün somunu Meryem'inkiyle yan yana tarttırır. Doğrudan şikâyet etmez, Yusuf'a söyler: "Borcumu sil, susarım." Yusuf siler. Ama hamal Hasan da ordadır ve ücreti ödenmemiştir; söz handa dolaşır. Muhtesip çarşıyı çarşamba gezecekti, sırasını bozup pazartesi gelir, tartar, dosya açar. Yusuf o gece rüşvet teklif eder. Muhtesip alır, defterine "tamam" yazar. İki hafta sonra ceza yiyen rakip Bedros kadıya gider: "Beni tarttı, onu tartmadı mı?" Kadı Hasan'ı dinler. Temsilci, un pazarının da bir aydır boş kaldığını öğrenmiştir. Muhtesip huzura çağrılır.

Bu hikâyede oyun bir kez bile "burada bir şey var" demez; her adımı bir insan atar.

## Uygulama sırası
| Dilim | İçerik | İnsan deneyi: oyuncu ne diyebilmeli? |
|---|---|---|
| A | K-0032'nin 1. ve 2. adımı: fiyat, un, odun, `pişir N` | "Kaça satacağımı ben hesapladım." |
| B | Malın niteliği (yalnız ağırlık), `tart`, duyu cümleleri | "Ekmek küçülmüş mü diye tarttırdım." |
| C | Makam ve bot muhtesip, düzen, gez/tart/teftiş, dosya, makam defteri; yalnız öğüt ve uyarı | "Muhtesip çoğu çarşamba gelir, dikkat et." |
| D | Şikâyet, şahit, para cezası, itiraz ve emanet, kadı, iade; haksız karar | "Haksız ceza yedim, kadıda geri aldım." |
| E | Rüşvet, hatır, tehdit, susma payı; sırrın bilenleri; temsilcinin asgari gözü (şikâyet, çelişki, uyarı, azil) | "Hasan'ın ağzını kapatamadım." |
| F | Üç pazar; ihmal ve takıntı; gözcü; bozulabilen kadı ve sultanın kulağı | "Kadı dinlemedi, dilekçemizi kervanla sultana yolladık." |
| G | Karışım, bayat, istif; huzurun kervana ve müşteriye etkisi, şehir kesesi, yapılar | "Bu çarşının tartısı doğru diye Sivas'tan geliyorlar." |
| H | Makama insan oyuncu | "Bugün iki şikâyet var, birine yetişebilirim." |

B'den F'ye kadar olan dilimler bitmeden insan muhtesip olmaz. Para cezası itirazla aynı dilimde, rüşvet de onu yakalayacak gözle aynı dilimde gelir; hiçbir dilimde bedelsiz güç kalmaz. Üç pazar kendi başına bir piyasa değişikliğidir ve kendi 10 yıllık ölçümüyle gelir.

## Neden
- Altı hikâyenin beşinde olayı başlatan bir insandı (dul, rakip, müşteri, şahit). Oyunu oyuncuların birbirine ihtiyacı oynatır.
- Haksızlığın mümkün olması, adaletin değerini doğurur. Kadı ancak yanlış hüküm varsa işe yarar.
- Merkez de sınırlı bilgiyle karar verdiği için muhtesip oyuncu da bir şey saklayabilir ve yakalanabilir.
- Tarih: Şeyzerî muhtesipte rüşvet almama şartını arar (Buckley s. 28–29, 35). Yasağın konması bu tehlikenin bilindiğini düşündürür, ama 1211 Kayseri'sinde olduğunun kanıtı değildir. Atamanın sultan fermanıyla yapıldığı ikincil kaynaktan bilinir (İ. Selçuk s. 63). Uyarı ve azil basamakları **tasarımdır**.

## Ölçüt
Kodlanan bölüm (testler/test_k0033_carsi_duzeni.py):
- Sinyal yok: `test_oyun_supheyi_yazmaz`, `test_doymadan_kalkmanin_masum_nedeni_de_var`, `test_bot_malin_gercegini_okumaz`
- Sır: `test_sir_yalniz_gorenden_yayilir`, `test_borclu_ve_sus_payi_alan_konusmaz`
- Tur otomatik değil: `test_plansiz_gun_tur_atilmaz`, `test_rutin_kimsenin_yerine_karar_vermez`, `test_gelmeyen_oyuncunun_yerine_karar_verilmez`
- Yüzleşme: `test_dosya_basina_tek_teklif_ve_ret_suca_eklenir`, `test_rusvet_defterde_var_gorunumde_yok`, `test_muhtesip_goz_yumabilir_ve_haksiz_ceza_kesebilir`
- Haksızlığın sınırı: `test_haksiz_ceza_itirazla_durur_ve_iade_edilir`, `test_ceza_ust_siniri_asilamaz`
- Hiçbir şey yapmamanın sonucu: `test_hicbir_sey_yapmayan_esnafa_hukum_verilir`, `test_hicbir_sey_yapmayan_muhtesip_gorevden_alinir`, `test_hicbir_sey_yapmayan_kadi_sultanin_kulagina_gider`
- Denetleyenin gözü: `test_temsilci_yalniz_onune_geleni_bilir`, `test_defterle_dunyanin_celismesi_rusveti_ispatlar`, `test_acik_dosya_varken_takinti_sayilmaz`
- Sultan: `test_surekli_zulum_sultana_ulasir_iftira_ulasmaz`, `test_tek_hata_sultana_gitmez`, `test_kapilar_kapaliyken_sultanin_kulagi_kapali`, `test_sultan_makami_niyetle_alinamaz`
- Bütünlük: `test_makamsiz_dunyada_carsi_duzeni_yoktur`, `test_carsi_duzeni_para_basmaz_ve_kayitta_yasar`, `test_her_eylemin_isleyeni_ve_cumlesi_var`

Kodlanmayan (beklemede: dilim 5): üç ayrı pazar, ücretli gözcü, bilerek karıştırılan un, huzurun kervana etkisi, şehir kesesinin harcanması, tehdit ve uzlaştırma, vekil, makama insan oturtma (komutlar hazır, koltuk sunucuda kapalı).

## İtirazlar
- **Fable (denetim, 23 Aralık):** Altı delik gösterdi: delil ertesi güne kalmıyor, itiraz bedava erteleme, rüşvet eşiği denenerek bulunuyor, iki hesap arasında gizli para yolu, dosyasız rüşvet hiç yakalanmıyor, bot öngörülebilir ve vekil tanımsız. Hepsi kabul edildi ve yukarıya işlendi. Ayrıca para cezasını kadıyla, temsilciyi rüşvetle aynı dilime aldırdı, üç pazarı ayrı dilime çıkarttı.
- **Claude, tasarımcıya (bilmece körlüğü):** Hiç sinyal vermemek, oyuncunun ortada bilmece olduğunu fark etmemesi tehlikesini taşır. Hileye uğrayan ve bunu hiç anlamayan oyuncu için hile yoktur. Bu yüzden sinyal kalkıyor, ama duyu kalıyor: sofranın yetmediği yazılır, sebebi yazılmaz. Dilim B'nin insan deneyi bunu ölçer; kimse tartmayı akıl etmezse cümleler güçlendirilir, işaret eklenmez.
- **Claude, tasarımcıya (haksızlığın sınırı):** Sınırsız haksız yetki, insan muhtesip geldiğinde rakibini oyundan silme aracına döner. 6. maddedeki üç emniyet bu yüzden kodda kaldı.
- **Claude, kendine:** Önceki raporda "kanıtsız ceza yok" kuralının kalmasını savunmuştum; Mistral ve Grok gevşetilmesini istemişti. Tasarımcının haksız karar isteği tartışmayı onların lehine çözdü. Kural koddan çıktı, kadının ölçütü oldu.
- **Claude, tasarımcıya (sultanın kulağı):** Oyun mekanizması zulmü ölçüp doğrudan ceza keserse gizli bir puan sistemi doğar ve şikâyet etmenin anlamı kalmaz. Bu yüzden kayıt ölçer, ama haberi insanlar, kervan ve hazine taşır. Ulaşması kesin, zamanı oyuncuların elindedir.
- **Claude, tasarımcıya (kapsam):** Bu sekiz dilimdir. Hepsi birden yazılırsa hiçbiri oynanmaz. Her dilim tek başına oynanır biter, sonra ötekine geçilir.

## Kodlarken değişenler (23 Aralık)
Ölçüm üç kuralı düzeltti. Hepsi "tasarım" etiketlidir:
1. **Müşteri tek eksikte gitmez.** İlk hâlinde eksik tartıyı gören bütün çarşı başka fırına geçti ve dört fırından ikisi bir yılda battı. Şimdi müşteri bir ay içinde beş kez görürse gider; yakalanan hileci bot da 45 gün uslu durur.
2. **Ceza kesenin dörtte birini aşamaz** ve küçük eksik (yüzde 13'ten az) bot muhtesipten uyarı alır. İlk hâlinde hamuru şaşan dürüst usta dört kez ceza yiyip battı. Emniyetlere dördüncüsü eklenmiş oldu.
3. **Harç 6 puldur** ve kadı yalnız hazineden geçinir. Maaşı dışarıdan (divandan) vermeyi denedim; "dış para yalnız kervanla ve mal karşılığı girer" kuralını (K-0012) bozduğu için testler reddetti, geri aldım.
4. **Takıntı** ancak şehirde en az iki dükkân varken kusurdur. İlk hâlinde tek fırın kalan şehirde muhtesip 30 kez azledildi.
- **`test_ilk_halka_haftada_soz_yasar` değişti:** tek tohuma (0) bakıyordu ve şansla geçiyordu. 200 tohumda ölçtüm: haftada söz yaşayan hayat ortalaması çarşı düzeninden önce 2,50, sonra 2,55. Test artık 24 tohuma bakıyor.
- Yeniden tartı ayrı bir eylem olmadı: ilk tartı dosyaya yazıldığı ve aynı parti aynı ağırlıkta olduğu için sonucu değiştirmiyordu.
