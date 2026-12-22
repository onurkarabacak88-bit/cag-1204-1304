# Fırıncı tartışması: cevaplar, tarih ve uzlaşma önerisi (22 Aralık 2026)

Girdi: `raporlar/2026-12-22-firinci-tartisma.md` (T10–T14 ve tasarım masasının 1–6 numaralı uygulaması). Cevap veren yedi rol: Codex (ChatGPT), Kimi, Gemini, AI Studio, Grok, Mistral, Fable. Her birinin cevabı bu dosyanın sonunda tam metin olarak duruyor. Ardından tasarımcı bir şey daha ekledi (17:08): "Gerçek bir oyun deneyimi istiyoruz… Kurallar var; o dönem Kayseri'sinde fırın var mı, varsa fırına kurallar nasıl belirleniyor, bunlar tarihi gerçeklikle ilişkili." Bu yüzden 2. bölüm tarih araştırmasının ilk bulgularıdır.

## 1. Rollerin T10–T14 duruşu

| Söz | Katılan | Koşullu | Karşı | Koşulun özü |
|---|---|---|---|---|
| T10 fiyat dayatılmasın | Codex, Kimi, Gemini, Grok, Mistral, Fable | AI Studio | — | Narh yürürlükteyse tavanı aşmanın sonucu baştan açık olmalı. |
| T11 oyun şehir fiyatı vermesin | — | **yedisi de** | — | Öneri fiyatı ve şehir ortalaması verilmesin; ama ustanın kendi hafızası (tarifi, kendi alış fiyatları, dünkü satışı) görünsün. Bunu gizlemek gerçeklik değil, yapay körlük (H2'nin geri dönüşü). İlan edilmiş narh da gizlenmesin. |
| T12 eldeki hammaddeyle üretsin | yedisi de | — | — | Fable: bugün fırın aldığı bütün unu aynı sabah pişiriyor (`dunya.py` 710–711), `_yakit` bütün odunu yakıyor (648–649); bunlar değişmeden "eldeki hammadde" diye bir şey yok. |
| T13 bütçe ve risk onun | Codex, Grok, Mistral, AI Studio | Kimi, Gemini, Fable | — | Batmanın her basamağı görünür olmalı. Fable: bugünkü iflas kuralı borca değil "bugün pişirmedi" sayacına bağlı (714–720); kesesi dolu fırıncı pişirmediği için dükkânını kaybeder. |
| T14 un stoklansın | — | **yedisi de** | — | Stok serbest; bozulma, depo sınırı ve istifçilik kaydıyla. Kod stoku kendiliğinden yasaklamasın; hüküm muhtesip ve kadıya kalsın. |

Tasarım masasının iki itirazı (T11'de usta hafızası, T14'te bozulma ve depo) yedi rolün yedisi tarafından da desteklendi.

## 2. Tarih: 1211 Kayseri'sinde fırıncıya kim, hangi kuralı koyuyordu? (ilk bulgular)

Kaynak türü dürüst yazılmıştır. Hiçbiri henüz parametre siciline girmedi; AI Studio denetimi bekliyor (K-0005).

**Kayseri'de fırın vardı.** Vakfiyelerden, Sivas'ın mahallelerinde ve Kayseri ile Kırşehir gibi büyük şehirlerde ekmek pişirip satan fırınlar ya da ekmekçi dükkânları bulunduğu anlaşılıyor. Fırıncıya *habbâz* deniyor. (Özgüdenli ve Uzunağaç, "Selçuklu Anadolusu'nda Ekmek", *Marmara Türkiyat Araştırmaları Dergisi* 1/1, 2014, s. 49, 52 dn. 66. İkincil kaynak; vakfiyeye dayanıyor. Kayseri için ayrıntı yok.)

**Ama pek çok aile ekmeğini evde pişiriyordu.** Evlerde tandır ve ocak vardı (aynı makale, s. 50, 52). Oranına dair veri yok. Oyun için anlamı büyük: fırın, şehrin tek ekmek kaynağı değil.

**Selçuklu dönemine özgü muhtesip kaydı yok denecek kadar az.** Makale, fırıncı denetimine dair kuralları Selçuklu Anadolu'sundan değil, 12. yüzyıl sonunda Suriye'de (Taberiye) yazılmış genel bir muhtesip el kitabından, Şeyzerî'nin *Nihâyetü'r-rütbe fî talebi'l-hisbe* eserinden aldığını açıkça söylüyor (s. 50–51). Konya'da "muhtesib üs-sultani" unvanlı bir görevli biliniyor (Baykara, *Belleten*). Kayseri'ye ait bir muhtesip belgesi henüz bulunamadı.

**Şeyzerî'nin el kitabı ne diyor** (Buckley çevirisi, *The Book of the Islamic Market Inspector*, Oxford 1999; normatif metin, yani "nasıl olmalı" der, Kayseri'de nasıl uygulandığını değil):
- **Muhtesip fiyat koymaz.** Malın fiyatını sahibinin başına dikemez, zorla sabit fiyat koyamaz; Peygamber'in fiyat koymayı reddettiği aktarılıyor (s. 37). → **T10'u doğrudan destekliyor.**
- **İstifçilik haram.** Ucuzken alıp pahalanınca satmak için bekleyen istifçi satmaya zorlanır; tekelcilik yasaktır (s. 37). Tahıl istifçiliği haramdır (s. 46). → **T14 serbest ama sınırlı; tarihsel yaptırım "zorla sattırma".**
- **Muhtesip değirmenlerden fırınlara günlük un dağıtımını gözetir** (s. 46).
- **Her fırın günde belirli bir miktar pişirmek zorundadır; pişirmeyi reddeden zorlanır** (s. 48). → **T13 ile gerilim:** fırıncı fiyatını seçer, ama "bugün pişirmeyeyim" diyemez.
- **Ekmeğin ağırlığı ve kalitesi denetlenir.** Rastgele ekmek tartılır; gramajı eksik olan fırıncı işinden men edilir ve fırına ağır para cezası kesilir (Özgüdenli ve Uzunağaç s. 51, Şeyzerî'den). Una burçak, bakla, nohut, pirinç unu karıştırmak yasaktır; ekmek mayalanmadan pişirilmez, tuzu eksik olmaz (Buckley s. 47–48).
- **Fırıncı ile "fırıncı ustası" ayrıdır.** Ayrı bir bölüm (s. 49), halkın evde yoğurduğu hamuru ücret karşılığı pişiren fırınları anlatıyor; ücret hamurdan alınır, her kabın ekmeği karışmasın diye işaretlenir. → Evde yoğrulup çarşı fırınında ücretle pişirilen ekmek, oyunda yepyeni bir ilişki ve iş kolu demek.

**Fiyat için bir iz.** Eflâkî'ye göre 1240'lar dolayında Konya'da bir dirheme 120 pul düşüyordu ve beyaz, güzel bir ekmek bir pula satılıyordu (Özgüdenli ve Uzunağaç s. 62). Ekmeğin ağırlığı belirtilmediği için makale kesin sonuç çıkarmıyor; oyundaki pul ölçeğiyle karşılaştırılmamalı.

**Hâlâ cevapsız sorular** (rollerin listesiyle birleşik):
1. 1211 Kayseri'sinde fiilen muhtesip var mıydı, kim atardı, yetkisi neydi? Kadı hangi aşamada devreye girerdi?
2. Narh (fiyat tavanı) Anadolu Selçuklu'sunda kıtlıkta uygulanıyor muydu? Şeyzerî'nin "muhtesip fiyat koymaz" ilkesiyle K-0009'daki narh nasıl bağdaşır?
3. Fırıncı un mu alırdı, yoksa buğday alıp değirmende ücretle mi öğüttürürdü?
4. Unun ve buğdayın dönem koşullarında dayanma süresi; fırının depo büyüklüğü.
5. Ekmeğin standart ağırlığı ve ölçü birimleri; gramaj cezası nasıl kesilirdi?
6. Evde pişirme ile fırından alma oranı; ücretli fırınların yaygınlığı.

## 3. Uygulamaya gelen itirazlar ve uzlaşma önerisi

| # | İtiraz | Kim | Uzlaşma önerisi |
|---|---|---|---|
| 1 | "Planını yazan fırıncıda olağan düzen bütünüyle kapanır" hep ya da hiçtir ve örtüktür; `rutin` ile karışınca kimin neyi yönettiği belirsizleşir | Fable, Codex, AI Studio, Kimi | **Kalem kalem devralma:** fiyat, un alımı, pişirme ayrı ayrı. `fiyat` yazan yalnız fiyatı devralır, `pişir` yazan pişirmeyi. Ekranın başında hangisinin kimde olduğu yazar. `rutin` yalnız boş turları doldurur, oyuncunun kararını ezmez. Geri vermek için `fiyat ekmek olağan` gibi açık komut. |
| 2 | "Fiyat koymadıysa malı tezgâha çıkmaz" çok sert; unutan günü kaybeder | Grok, Gemini | Fiyat bir kez konunca kalıcıdır ve her sabah ekranda görünür (unutulmuş eski fiyat takılı kalmasın). İlk gün için karakterin hafızası: "dün kaça satıyordun" (Kimi, Fable, Codex destekliyor). Zorunlu bir fiyat değil, bir anı. |
| 3 | **Narh asimetrisi bir istismar yolu:** oyuncunun fahiş fiyatı narhı tetikler, sonra bot fırınlar tavana kesilirken oyuncu muaf kalır | Fable, AI Studio, Gemini | Narh herkese eşit uygulanmalı. Hangi biçimde olacağı tasarımcının kararı (4. bölüm). Narh çarşıda ilan edilir ve görünür. |
| 4 | İflas kuralı "bugün pişirmedi" sayacına bağlı; kesesi dolu fırıncı bilerek pişirmeyince dükkânını kaybeder | Fable, Codex | İflas borca ve girdi alamamaya bağlansın: fırının sönmesi ile mülkiyetin kaybı ayrı olaylar. Şeyzerî'deki "her fırın günde belirli miktar pişirir" ilkesi ise iflas değil, muhtesibin uyarısı olarak gelebilir (4. bölüm). Bu bot ekonomisini değiştirebilir; 10 yıllık sakin/kıtlık koşusuyla ölçülmeli. |
| 5 | "Bot dünyası 365 gün birebir aynı kalmalı" şartı eski hatalı davranışı altın standart yapar (sahte yeşil) | AI Studio, Gemini, Codex | Birebir aynılık yalnız "fiyat komutu kullanılmazsa hiçbir şey değişmedi" sınaması olarak kalır. Asıl ölçüt korunum (kaynaksız pul ya da ekmek yok) ve Codex'in dört senaryosu: Yusuf hiç pişirmez; sürekli 100 pula satar; erişilebilir unun çoğunu alır; Yusuf ve bir bot fırın aynı gün durur. |
| 6 | Tur harcamayan fiyat komutu ucuz bir istismar: rakibi gözetleyip son turda fiyatı uçurmak | Grok, Codex | Fiyat sabah verilir ve gün boyu tektir. Gün içinde değiştirmek tezgâhın başında bir tur ister ve yalnız sonraki satışlara uygulanır; yapılmış satış yeniden fiyatlanmaz. |
| 7 | 1/20 yük odun kesirli muhasebe açığı yaratır | AI Studio | Odun tam sayı alt birimle tutulur (1 yük = 20 kucak gibi); kesir kalmaz. |
| 8 | `eve ayır N` unutulmuş; Yusuf'un kendi sofrası hâlâ açık | AI Studio | Pişmiş ekmekten haneye ayırma komutu eklenir. |
| 9 | Rakip fiyatı yalnız görülünce bilinirse bilgi piyangoya döner | Kimi, Grok, Mistral | G11 korunur (görülen ve duyulan bilinir). Çarşıdaki fırıncı tezgâhların önünden geçerken fiyatı görür; bu zaten "Bildiklerin" kuralı. Görünürlük maddesinde (revizyonun 5. maddesi) ele alınır. |

## 4. Tasarımcının kararını bekleyen üç soru

1. **Narh:** Şeyzerî "muhtesip fiyat koymaz" diyor; K-0009 ise kıtlıkta narh koyuyor. Seçenekler: (a) narh kıtlıkta herkese eşit kesilir (bot da oyuncu da tavanı aşamaz); (b) narh kimseyi kesmez, tavanı aşan herkes kayda geçer ve muhtesip hükmü gelir; (c) araştırma bitene kadar narh tümden kapalı.
2. **Günlük pişirme yükümlülüğü:** Şeyzerî'ye göre fırıncı pişirmeyi bırakamaz, muhtesip zorlar. Oyunda fırıncı "bugün pişirmiyorum" diyebilsin mi? Seçenekler: serbest olsun, sonucu yalnız piyasa (müşteri kaybı) olsun; ya da serbest olsun ama muhtesip uyarısı ve tekrarında ceza gelsin.
3. **Ev ekmeği ve ücretli fırın:** Kaynak, pek çok ailenin ekmeğini evde pişirdiğini söylüyor. Bunu oyuna ileride (ayrı bir iş olarak) almak istiyor musun? Hamal Hasan un alıp evde pişirebilir ya da hamurunu çarşı fırınına ücretle verebilir.

## Ek: rollerin cevapları, tam metin

### Codex (ChatGPT) — oyun tasarımı ve sistem bütünlüğü

**A. T10–T14 değerlendirmesi**

- **T10 — Katılıyorum.** Fiyat belirleme yetkisi oyuncuda olmalı, narhı ihlal etmenin hukuki ve ticari sonuçları bulunmalıdır.
- **T11 — Koşullu katılıyorum.** Şehir ortalaması ve önerilen fiyat gösterilmemeli, ancak H2'de gördüğümüz üzere oyuncunun kendi mesleki bilgisini gizlemek karar verme imkânını elinden alıyor.
- **T12 — Katılıyorum.** Üretimi eldeki hammadde, fırın kapasitesi, emek ve zaman sınırlamalı, miktarı oyuncu belirlemelidir.
- **T13 — Katılıyorum.** Sermayeyi ne zaman harcayacağına karar veremeyen oyuncu ticari fırsatları değerlendiremez ve aldığı riskin sorumluluğunu taşıyamaz.
- **T14 — Koşullu katılıyorum.** Stok yapılabilmeli, fakat depolamanın fiziksel maliyetleri ile istifçiliğin hukuki değerlendirmesi ayrı mekanizmalar olmalıdır.

**B. Uygulamadaki üç önemli sorun**

**1. `rutin` komutunun yetki sınırı belirsiz (1–3).** Oyuncu `fiyat ekmek 12; al un 30; rutin` yazarsa ne olacak? Bot fiyatı değiştirecek mi, yeniden un alacak mı, sabah geçmiş olmasına rağmen sabah işlemlerini çalıştıracak mı?

Önerim: Açık oyuncu kararı öncelikli olsun. `rutin` yalnızca kalan zamanın ve henüz kararlaştırılmamış işlerin yönetimini devralsın. Kalıcı fiyatı tekrar otomatiğe bağlamak için `fiyat ekmek otomatik` gibi ayrı bir komut bulunsun. Oyuncu herhangi bir günlük plan yazdığında sabah otomasyonunun kapanacağı plan önizlemesinde açıkça belirtilmeli.

**2. Tur harcamayan fiyat komutunun yürürlük anı tanımsız (1 ve 5).** Aynı gün birden fazla fiyat komutu verilirse eşzamanlı alışverişlerin hangi fiyat üzerinden gerçekleşeceği belirlenmeli.

Önerim:
- Plan başındaki fiyat açılıştan itibaren geçerli olsun.
- Gün içindeki fiyat değişikliği, planda bulunduğu noktadan sonraki satışlara uygulansın.
- Gerçekleşmiş satışlar yeniden fiyatlandırılmasın.
- Narhı aşan fiyat girildiğinde oyuncu yürürlükteki narhı biliyorsa uyarı görsün.
- Fiyat koymak, satışa sunmak ve gerçekten narh üstünde satış yapmak ayrı olaylar olarak kaydedilsin.

Muhtesibin hangisini cezalandıracağı tarihsel araştırmaya bağlıdır.

**3. Botların 365 günlük sonuçlarının değişmemesi yeterli güvence sağlamıyor (6).** Eski sonuçları korumak yararlı bir geriye dönük uyumluluk testidir. Ancak botların aynı ekonomik ve fiziksel sınırlara tabi olması da sınanmalı. Özellikle "Diğer üç fırın şehri besler" henüz kanıtlanmış bir sonuç değildir. H7 kapsamında diğer fırınların karşılanmamış talebe verdiği tepkinin yetersiz olduğunu zaten gördük.

Şu dört senaryoyu ayrıca çalıştırırdım:
- Yusuf yedi gün boyunca hiç üretmez.
- Yusuf sürekli 100 pula ekmek satar.
- Yusuf piyasadaki erişilebilir unun büyük bölümünü satın alır.
- Yusuf ve bir bot fırın aynı gün üretimi durdurur.

Şehrin aç kalması bazı koşullarda geçerli bir sonuçtur. Testin amacı açlığın ekonomik sebeplerini ve alternatif tedarik yollarının gerçekten çalışıp çalışmadığını doğrulamaktır.

**C. Stok ve istifçilik**

Oyun mekanizması:

| Mekanizma | Önerim |
|---|---|
| Depolama | Her fırının fiziksel un kapasitesi bulunsun. Ek depo kiralanabilsin. |
| Parti kaydı | Unun alınma günü, miktarı, birim alış fiyatı ve kaynağı saklansın. |
| Bozulma | Saklama koşullarına ve geçen zamana bağlı kayıp oluşsun. Parametreler araştırılana kadar açıkça tahmin sayılsın. |
| Tüketim | Varsayılan olarak en eski kullanılabilir un önce işlensin. |
| Sermaye | Stoktaki un kesedeki nakitten ayrı gösterilsin. Borç vadesinde stok kendiliğinden paraya dönüşmesin. |
| İstifçilik | Şikâyet, soruşturma, delil ve hüküm ayrı aşamalarda gerçekleşsin. |

En önemli ayrım, stok miktarının tek başına suç oluşturmamasıdır. Yusuf üç günlük un biriktirerek üretiminin sürekliliğini sağlayabilir. Başka bir fırıncı kıtlık sırasında yüklü alım yapıp üretimi durdurarak fiyatların yükselmesini bekleyebilir. Bu iki davranışın ekonomik etkisi farklıdır.

Muhtesibin inceleyebileceği bilgiler şunlar olabilir:
- Son günlerde yapılan olağandışı büyüklükteki alımlar.
- Şehirde karşılanmamış ekmek ihtiyacı.
- Fırının geçmiş üretimi ve mevcut üretim imkânı.
- Satıştan çekilen mallar.
- Şahitler ve şikâyetler.

Bunlar soruşturma gerekçesi oluşturabilir. Otomatik mahkûmiyet doğurmamalı. Muhtesip de yalnızca erişebildiği bilgilerle hareket etmeli.

Tarihsel araştırma soruları. 1211 Kayseri'sindeki uygulamayı doğrudan doğrulayan birincil kaynak künyesini bilmiyorum. Araştırılması gerekenler:
- İhtikâr hükümleri buğday, un ve pişmiş ekmeğin hangilerini kapsıyordu?
- Kendi üretimi için stok tutan zanaatkâr ile yeniden satmak için mal biriktiren tüccar arasında hukuki ayrım var mıydı?
- Kıtlık, süre, miktar veya piyasaya verilen zarar bakımından hangi şartlar aranıyordu?
- Muhtesibin inceleme, zorunlu satış, fiyat müdahalesi ve ceza yetkileri nelerdi? Kadı hangi aşamada devreye giriyordu?
- Kayseri'de fırınların olağan depo kapasitesi, un saklama yöntemi ve mevsimsel kayıpları nasıldı?
- Genel fıkıh hükümleri ile Anadolu Selçuklu şehirlerindeki fiilî uygulama arasında ne tür farklar vardı?

Araştırma tamamlanana kadar ekonomik stok mekanizmasını açar, kesin hukuki eşikleri ve cezaları ertelerdim.

**D. Bütçe ve risk**

**1. Sermaye ile günlük kazanç ayrı görünsün.** Fırıncı aşağıdaki gibi kendi hesabını okuyabilmeli. Rakamlar temsilidir.

```
Kese                 620 pul
Un                    80 somunluk
Un için ödenen       320 pul
Odun                   3 yük
Odun için ödenen      60 pul
Yarın ödenecek borç  400 pul

Dün pişen             40 somun
Dün satılan           31 somun
Dünkü satış bedeli   310 pul
Elde kalan             9 somun
```

Oyun önerilen satış fiyatını ve beklenen kazancı hesaplamasın. Oyuncuya kendi hesabını yapabileceği eksiksiz veriyi versin.

**2. Batış aşamalı, anlaşılır ve geri dönüş ihtimali taşıyan bir süreç olsun.** Nakit sıkışıklığı → veresiye → vade ihlali → güven kaybı → tedarik güçlüğü → üretimin durması → işletmenin el değiştirmesi veya kapanması. Her aşamada oyuncunun önünde gerçek seçenekler bulunmalı. Stok satmak, alacak istemek, borcu yeniden görüşmek, ortak almak, fırını kiralamak veya gündelik çalışmak mümkün olmalı. Bir gün üretim yapamamak doğrudan iflas anlamına gelmemeli. Fırının sönmesi ile mülkiyetin kaybedilmesi ayrı olaylardır.

**3. Fırsatlar keşfedilebilir, sonuçları belirsiz olsun.** Fırıncı rakibinin kapandığını duyabilir, kendi tezgâhında müşterilerin arttığını görebilir veya değirmenciden ucuz un teklifi alabilir. Fakat yarın kaç müşterinin geleceğini kesin olarak bilmemeli. Üstelik rakibin müşterileri kendiliğinden Yusuf'a yazılmamalı. Fiyat, erişim, veresiye ilişkisi, alışkanlık ve stok tercihi etkileyebilmeli. Böylece fazla üretmek de az üretmek de anlamlı bir ticari bahis olur.

**E. Tek cümle**

"Yedinci gün fırınımın neden kazandığını ya da battığını, hangi fırsatı değerlendirdiğimi, hangi müşteriyi kaybettiğimi ve yeniden başlasam hangi kararımı değiştireceğimi kendi hesabımdan anlatabiliyorum."

### Kimi — yapısal eleştirmen (bağımsız taslak)

**A) T10–T14 duruşlarım**

- **T10: Katılıyorum.** Kanıt: iki gün boyunca Yusuf'un ekranında fırın bile yoktu (H2); fiyat dayatılmış olsa da fırıncı seyirci kalırdı, fark etmeyecekti bile.
- **T11: Koşullu katılıyorum.** Oyun öneri fiyatı vermemeli, doğru; ama karakterin kendi hafızası (tarif, aldığı unun fiyatı, dünkü satış fiyatı) görünür olmalı — bunu gizlemek gerçeklik değil yapay körleştirme olur. "İlk gün hafızası" başlangıç fiyatı olarak sunulmamalı, karakterin geçmiş bilgisi olarak sunulmalı; zorunlu fiyat değil.
- **T12: Katılıyorum.** Hammaddeye göre üretim oyunun zaten işleyen parçası (Hatice yünle ip eğiriyor); fırıncıda olmaması çifte standart olur.
- **T13: Koşullu katılıyorum.** Risk oyuncuda olmalı, ama batmanın her basamağı görünür olmalı: kanıt, birinci haftadaki açlıkların hiçbiri oyuncu kararından değil sessiz hatalardan (H1, H4) çıktı — gerçek risk gizli olmamalı.
- **T14: Koşullu katılıyorum.** Stok serbest ama bozulma + depo sınırı + istifçilik kaydıyla birlikte. İhtikâr yasağı tarihsel olarak bilinir; 1211 Kayseri'de nasıl uygulandığını bilmiyorum.

**B) Uygulamada yanlış/eksik/tehlikeli (3 şey)**

1. **Madde 2'nin `rutin` varsayımı tehlikeli.** İlk haftada sekizin beşi planı sığdıramadı (B1); sığdıramayan yarın rutine döner ve fiyatını kuralın koyduğunu bilmeyerek "ben oynuyorum" sanır. `rutin` verildiğinde ekranda "bugünkü fiyatını kural koydu" yazılmalı ya da rutin gününde fiyat koyulmadıysa tezgâh açılmamalı.
2. **Madde 3'ün sabit tarifi T11 ile çelişiyor.** "Kaç un gittiğini kendisi hesaplamalı" denirken 1 somunluk un + 1/20 yük odun sabit verilirse oyuncu hiçbir şey öğrenmez. Tarif ilk gün usta bilgisi olarak bilinir; varsa kalite sapması gözlemle günler içinde öğrenilebilir olmalı — haftalarca gizli kalan denetlenemez parametre istemiyorum (G5'in gizli sayısına itirazım burada da geçerli).
3. **Madde 4'ün bilgi asimetrisi kader olabilir.** Rakip fiyatı yalnızca "görüldüyse ya da duyulduysa" biliniyor; `kulak ver` ise rastgele dönüyor. Çarşıya çıkamayan ya da şansı yaver gitmeyen fırıncı piyasanın dışında kalır. Fiyat dedikodusu garantili dökülmeli; yoksa bilgi körü değil piyango olur.

**C) Stok ve istifçilik**

Oyunda şöyle çalışmalı: un stoklanabilir, her birimin yaşı izlenir; süresi geçen un pişirme sonucunu düşürür veya çöpe gider, neden ekrana yazılır. Depo kapasitesi hane mülküne bağlı, ek depo kiralanabilir — bu da bana yeni bir kira ilişkisi ve söz defteri kaydı kazandırır. Şehir açken un stoku tutan fırıncıya muhtesip şikâyetiyle ihtikâr kaydı düşer; ilk kayıt uyarı, tekrarı cezaya gider, hüküm kadıya kalır. Kod stoku kendiliğinden yasaklamasın, kaydı versin.

Tarihsel olarak araştırılması gerekenler: 1211 Kayseri'de muhtesibin un ve ekmek üzerindeki fiilî yetkisi (kaynak bilmiyorum; elde birincil muhtesip kaydı var mı emin değilim); Selçuklu Kayseri'sinde narhın hangi mallara uygulandığı ve ölçü birimleri (bilmiyorum); unun raf ömrü ve dönemin depolama biçimi (bilmiyorum); hane mülkünde depo kiralama adetleri (bilmiyorum).

**D) Bütçe ve riskin görünürlüğü (3 madde)**

1. **Batma merdiveni ekranın sabit köşesinde:** borç tutarı ve kredi notu her gün görünür; girdi alamama "un 2 gündür yok, fırın soğuyor" gibi önceden yazılı sinyalle gelir — sönme sürpriz değil sonuç olur.
2. **Fırsat gözlemle bulunur, duyulmayı beklemez:** rakip fırının kapanması ya da kervanın ucuz un getirmesi çarşıdaki tezgâh durumundan okunur ("Bedros'un fırını kapalı" Bildiklerin'e düşer); fırsat boşluk olarak görünmeli.
3. **Borç yüzle birlikte düşer:** veresiye aldığı unun borcu ertesi gün kapısına dayanır, veren hane bunu bilir; batan fırıncı yalnız kesesini değil söz defterini de yakar. Bedel o hanede derin, şehirde sınırlı kalmalı (T1'e bağlıyorum).

**E) Tek cümle**

Yedinci gün Yusuf şunu diyebilmeli: "Unu 38'e aldım, 12'ye satıyorum; Bedros kapandı, önümde kuyruk var — ama stokum iki günlük ve veresiye borcum yarın ödemede."

### Gemini — mimari ve kapsam hakemi

**A. T10–T14 değerlendirmesi**

- **T10: Katılıyorum** — sabit/zorunlu fiyat, ekonomik tercih ve piyasa tepkisini ortadan kaldırarak oyuncuyu tek tip davranışa kilitler.
- **T11: Koşullu** — "şehir ortalaması/öneri fiyat vermeme" mimari olarak doğru ama kendi alış/pişirme geçmişini ekranından silmek H2'nin geri dönüşüdür (kanıt: ilk iki günde Yusuf'un kendi işini/fiyatını görmemesi nedeniyle hatayı teşhis edip yine aynı tezgâhı açması).
- **T12: Katılıyorum** — girdi-çıktı ilişkisinin oyuncu kararına bağlanması, üretim zincirini deterministik ve denetlenebilir kılar.
- **T13: Koşullu** — bütçe ve risk oyuncuda olmalı; ancak bunun sunucuyu veya ortak gıda havuzunu bozmayan sınırlandırılmış (borç/kredi/kapsam) bir sözleşmeye oturması gerekir.
- **T14: Koşullu** — stoklama ve bozulma/kapasite sınırları motor parametresi olarak mümkün, fakat kaynaklanmamış hukuki/denetim kuralları çekirdek koda erken gömülmemeli (kanıt: K-0031 öncesi kırılganlıklar ve açık kalan `narh_ihlali` yargı katmanı).

**B. 1–6 uygulamasındaki yanlış, eksik veya tehlikeli şeyler**

1. **Madde 1 ve Madde 6'nın çelişkisi (fiyat/davranış katmanı):** "Her satıcı için aynı" fiyat kuralı ile "botların fırın düzeni değişmez / 365 günlük sonuç birebir aynı kalmalı" şartı aynı simülasyon çekirdeğinde iki ayrı kural seti dayatır; zamanla regresyon ve parite sapması (drift) üretir.
2. **Madde 2'deki "fiyat koymadıysa çıkmaz" + akşam indirimi etkileşimi:** İlk gün planında fiyat unutulduğunda sessiz bloklanma riski sürüyor; ayrıca "verildiği günden başlayarak bir sonraki fiyat komutuna kadar geçerli" kuralı, çok günlük oyunlarda unutulmuş eski/fahiş fiyatların kalıcı takılmasına yol açar.
3. **Madde 5'teki kesilmeyen `narh_ihlali` kaydı:** Fiyatı tavanın üstünde tutan kayıt için henüz tüketici/piyasa sönümlemesi (talep düşüşü, ceza tetiği veya süre sınırı) tanımlanmamış; denetimsiz birikim log şişmesi ve dengesiz kâr birikimi yaratabilir.

**C. Stok ve istifçilik (T14)**

Oyunda nasıl çalışmalı: Un ve diğer girdiler ayrı bir `depo_lotu` (miktar, giriş günü, bozulma/raf ömrü, birim maliyet) olarak tutulur; depo kapasitesi aşıldığında yeni alım reddedilir. Stoklamak doğrudan hata veya ceza üretmez; yalnızca bozulma/fire ve kasa bağlaması (nakit sıkışması) üzerinden maliyet doğurur. Muhtesip/kadı tepkisi varsa, ayrı bir olay defteri kaydı olarak (ör. `yuksek_stok_gozlemi`) ilerideki yargı katmanına bağlanır.

Araştırılması gereken tarihsel sorular:
- 13. yüzyıl Anadolu/Selçuklu şehirlerinde (özellikle Kayseri ölçeğinde) un ve hububat için hisbe/muhtesip denetiminin fiili sınırları nelerdi? (Kaynak bilmiyorum)
- Vakıf, imaret veya kamu ambarları dışında özel hanelerde un depolamanın üst sınırı ya da vergi/resim karşılığı var mıydı? (Kaynak bilmiyorum)
- Narh ihlalinde ilk yaptırım para cezası/müsadere miydi, yoksa teşhir/kapatma mıydı? (Kaynak bilmiyorum)

**D. Bütçe ve risk görünürlüğü (T13)**

1. **Batma yolu:** Tek bir "Sağlık/Risk" satırı yerine K-0029 adımlarını yansıtan net eşikler: Kese → Açık/Borç → Kredi Limiti → Girdi Kilitlenmesi (hangi kalemin neden alınamadığı).
2. **Fırsat yolu:** "Dün" ekranında yalnızca toplam kasa değil, birim alış ile birim satış farkı ve kapanan/boşalan rakip tezgâh sayısı (piyasa boşluğu sinyali).
3. **Sönme ve devir sinyali:** Üretim yapılamayan günlerde "fırın sönük (N. gün)" sayacı ve kira/devir/gündelikçiye geçiş seçeneğinin tek bakışta görünmesi.

**E. Tek cümle**

Yedinci günde fırıncıyı oynayan biri, "Kendi unumun ve odunumun hesabını ben yaptım, fiyatımın bedelini de kârını da kendi defterimde gördüm, ama şehri tek başıma açlığa mahkûm etmedim" diyebilmeli.

### AI Studio — kural, sahte-yeşil test ve muhasebe denetimi

(İlk cevap B bölümünün başında kesildi; B–E ikinci mesajla istendi. İki parça aşağıda birleşik.)

**A. T10–T14 değerlendirmesi**

- **T10 — Koşullu katılıyorum:** Oyun motoru satıcının fiyatını gizlice ezmemeli (H1 kanıtlı), ancak K-0009'daki narh kuralı yürürlükteyse tavan fiyatın üzerinde satış yapmanın hangi hukuki kuralı tetikleyeceği en baştan açık ve deterministik olmalıdır.
- **T11 — Koşullu katılıyorum:** Şehir ortalaması veya öneri fiyatı gizlenebilir, fakat oyuncunun "kendi hesabını" yapabilmesi için muhasebe gerçeği olan birim tarif (1 un + 1/20 odun), kendi alış/satış geçmişi ve varsa vergi/kesintiler ekranda açık durmalıdır (ilk iki günkü B2 karanlığı kanıtlı).
- **T12 — Katılıyorum:** Üretimin eldeki gerçek un ve odun bakiyesine bağlanması, ilk iki günde yaşanan görünmez kese eksilmesi ve hayalet üretim sorununu (H2/H5) kapatıp girdi–çıktı korunumunu kurar.
- **T13 — Katılıyorum:** Sermaye, stok ve fiyat riskinin oyuncuya bırakılması T1'deki batma/büyüme döngüsünün gereğidir; yeter ki her gelir, gider, borç ve fire kaydı tek Defter'de kuruşu kuruşuna işlensin.
- **T14 — Koşullu katılıyorum:** Un depolamak envanter ve muhasebe açısından serbest olmalı, ancak bozulma (fire) ve istifçilik (ihtikâr) yaptırımları kadı/muhtesip kuralları tanımlanmadan yarım veya belirsiz bir ceza olarak kodlanmamalıdır.

**B. Tasarım masasının 1–6 uygulamasındaki 3 kritik sorun**

1. **Madde 3'te kesirli odun muhasebesi, eksik `eve ayır` ve `al un N` kural çelişkisi.** Tarif 1/20 yük odun bırakılırsa `pişir 7` komutu eldeki tam sayıyı 0,65 yük gibi kesirli kalıntıya çevirir; yarım yükün satılıp satılamayacağı ya da yuvarlama kaybının nereye yazılacağı muhasebe açığı üretir (1 yük = 20 odun tam sayı alt birimi gerekir). İlk iki günde oyuncunun `al un 4` komutu çarşıda başarısız olurken botların un alabildiği görüldü; `al un N` "bildiği değirmenden ve bot yolundan" çalışacaksa saat/konum kuralını mı deliyor, değirmenci Yakub tezgâh açmadığında nasıl davranıyor belirsiz. Ayrıca 7/8 oyla istenen pişmiş ekmek stoğu ve `eve ayır N` maddesi 1–6'da eksik; Yusuf'un kendi ekmeğini sofrasına koyma sorunu hâlâ açıkta kalıyor.
2. **Madde 2'de `rutin` karışımı istismar ve çakışma yaratır.** "Kendi planını yazan satıcıya fiyat verilmez, `rutin` yazan günü olağan düzene bırakır" kuralı, oyuncunun ilk turları elle yazıp sona `rutin` koyduğu karma planlarda çelişir: tek bir `rutin` komutu o gün konmuş fiyatı ezip bot fiyatına mı döner, yoksa yalnız boş turları mı doldurur? `rutin` yalnızca kalan boş turları dolduruyorsa oyuncunun fiyat/üretim modunu bozmamalıdır.
3. **Madde 5 ve 6'da yaptırımsız `narh_ihlali` ve "365 gün birebir aynı sonuç" sahte-yeşil tuzağı.** Madde 5: `narh_ihlali` yalnız log satırı kalıp yaptırım ertelenirse, 7 günlük testte tavan fiyatı yok saymak risksiz ve en kârlı hamle olur; ayrıca narh varsa çarşıda ilan edilen tavan olarak oyuncuya görünmelidir (gizli tuzak olmamalı). Madde 6: H7 (şehir aç kalınca arz tepkisi) ve muhasebe/fiyat düzeltmeleri yapılırken "bot dünyasında 365 günlük sonuç birebir aynı kalmalı" şartı, eski hatalı bot davranışını altın standart testi yapıp hataları örten klasik bir sahte-yeşil kilidi oluşturur. Birebir aynı sayısal sonuç değil, korunum ve aç kalmama değişmezleri test edilmelidir.

**C. Stok ve istifçilik (T14)**

Oyunda nasıl çalışmalı:
- **Depo sınırı:** Her fırının sabit bir depo kapasitesi olur (ör. un + odun üst sınırı). Kapasite dolunca `al` komutu "olmadı: depon dolu" diye reddedilir.
- **Bozulma / fire:** Depodaki un parti yaşıyla tutulur; belirli günü aşan un bozulur ve fire kaydı gün sonu Defter'e fire kalemi olarak düşer (sessiz silinmez). Parti yaşı ekranda görünür, böylece ucuz un yığmanın doğal maliyet riski doğar.
- **İstifçilik (ihtikâr):** Normal günde stok serbesttir. İhtikâr yalnızca şehirde kıtlık/narh ilan edilmişken ve fırın makul günlük tüketim katının üzerinde un tutup piyasaya ekmek çıkarmıyorsa `ihtikar_ihlali` olarak işlenir; muhtesip/kadı hükmü yazılana dek cezasız log olarak bırakılmamalı, ya yalnız depo + fire ile dengelenmeli ya da net kurala (uyarı → zorunlu satış / para cezası) bağlanmalıdır.

Tarihsel olarak araştırılması gereken sorular. 1211 Anadolu Selçuklu Kayseri'sine ait birincil kaynak künyelerini bilmiyorum; uydurma referans vermeden şu soruların araştırılması gerekir:
- 1211 Kayseri'sinde fırıncıların elinde tutabileceği azami tahıl/un stoğu (ör. birkaç günlük veya aylık erzak) lonca ya da muhtesipçe sınırlandırılmış mıydı? (Bilmiyorum; araştırılmalı.)
- Hasat vaktinde ucuz un/buğday alıp saklamak meşru ticaret mi sayılırdı, yoksa ihtikâr suçu yalnız kıtlıkta malı piyasadan çekip fiyat yükseltince mi doğardı? (Bilmiyorum; araştırılmalı.)
- Narh ihlali ve ihtikâr tespitinde muhtesibin doğrudan kestiği cezalar (para cezası, narhtan zorla satış, teşhir, dükkân kapama) ile kadının hükmüne giden sınırlar nelerdi? (Bilmiyorum; araştırılmalı.)
- Fırıncılar unu hazır mal olarak mı alırdı, yoksa buğdayı pazardan alıp değirmenciye öğütme payı karşılığında mı çektirirdi? (Bilmiyorum; araştırılmalı.)

**D. Bütçe ve risk görünürlüğü (T13)**

1. **Maliyet, kasa, kredi ve sönme eşiği panosu:** Ekranda son alışlara göre 1 somun maliyeti, günlük hane ihtiyacı, vadesi gelen borç ve kalan kredi limiti görünmelidir; kese + kredi sınırı hammaddeye yetmediği anda yeni borç kilitlenip "fırın sönme tehlikesi" uyarısı vermelidir.
2. **Rakip ve talep kayması sinyali:** Rakip bir fırın söndüğünde, kapandığında veya yüksek fiyat yüzünden müşteri kaçırdığında ertesi gün fırıncının "Dün" dökümünde "fazladan müşteri geldi / X müşteri ekmek kalmadığı için döndü" bilgisi açıkça yazmalıdır ki oyuncu fırsatı görüp üretimi artırabilsin.
3. **Gerçek maliyetli kâr/zarar ve fire dökümü:** Ucuzken stoklanan undan çıkan ekmeğin kârı, satılmayıp elde kalan somunun zararı ve bozulan unun firesi "Dün" satırında kuruşu kuruşuna ayrı görünmelidir; yoksa oyuncu kâr mı ettiğini sermayesini mi erittiğini seçemez.

**E. Tek cümle**

Yedinci günün sonunda fırıncıyı oynayan biri, unu ve odunu kaça alıp kaça somun çıkardığını, kendi sofrasına ekmeğini koyup koyamadığını, koyduğu fiyatın müşteriyi doyurup kazandırıp kazandırmadığını ve kârla büyüdüyse neden büyüdüğünü, kredisini tüketip fırını söndürdüyse hangi hatalı kararla battığını defterdeki her kaleme bakarak kuruşu kuruşuna anlatabilmelidir.

### Grok — serbest oyuncu (sıkıcılık ve istismar)

**A. T10–T14**

- **T10: Katılıyorum.** Fiyat dayatılırsa oyuncu seyirci kalır, sıkılır.
- **T11: Koşullu katılıyorum.** Oyun şehir fiyatı vermesin doğru; ama karakterin kendi dünkü satışını ve kendi maliyetini bilmemesi yapay zorluk yaratır, sıkıcılık doğurur.
- **T12: Katılıyorum.** Hammaddesi varken üretememek oyunu felç eder.
- **T13: Katılıyorum.** Risk ve bütçe kendi elinde değilse fırsat da yok, istismar da yok, sadece sıkıntı var.
- **T14: Koşullu katılıyorum.** Stok fırsattır ve istismar edilebilir olmalı; ama bozulma ve depo sınırı olmadan sonsuz istifçilik de sıkıcı ve dengesiz olur.

**B. Uygulamadaki sorunlar (en fazla 3)**

1. **Fiyat komutu tur harcamıyor, tehlikeli.** Bedelsiz fiyat değiştirmek, rakibi gözetleyip son turda uçurmayı çok ucuz ve güvenli hale getirir; istismar eğlenceli olmaktan çıkar, ucuzlaşır.
2. **"Fiyat koymadıysa mal tezgâha çıkmaz" çok sert.** İlk gün veya unuttuğu gün tamamen sıfır satış demek; oyuncu bir kere unutunca günü çöpe atar, canı sıkılır. `rutin`'e düşmek yerine "dünkü fiyatını kullan, uyarı yaz" daha az cezalandırıcı olur.
3. **Ekranda sadece kendi bildikleri doğru yönde ama yetersiz.** Rakip fiyatını "gördüysen" diye gizlemek, bilgiyi çok kırılgan yapar; bir tur kaçıranın piyasa körü kalması sıkıcıdır. En azından "çarşıda duyulan en düşük/en yüksek" gibi zayıf bir sinyal olsun.

**C. Stok ve istifçilik**

Stok serbest olsun. Un bozulsun (örneğin 5–7 gün sonra bozulma başlasın, depo kapasitesi sınırlı olsun). İstifçilik şikâyeti olay defterine düşsün, muhtesip/kadı hükmü ayrı çalışsın; kod kendiliğinden yasaklamasın.

Tarihsel olarak araştırılması gerekenler:
- 13. yüzyıl Anadolu'sunda (özellikle Kayseri/Selçuklu) un ve buğday istifçiliğine dair kadı sicili veya muhtesip kaydı var mı?
- Unun normal bozulma süresi ve depolama şartları nedir?
- Vakıf fırınlarında veya şehir fırınlarında stok tutma yasağı/uygulaması var mıydı?

Bunları bilmiyorum; birincil kaynak görmedim.

**D. Bütçe ve risk görünürlüğü**

1. Her sabah "bugünkü maliyetin (un+odun) / dünkü satışın / kredi limitin" üç satır net görünsün; oyuncu batacağını önceden hesaplayabilsin.
2. Borç ve kredi düşüşü anında ve isimle yazılsın ("kredi düştü: 2 G → 1 G, neden: 3 gündür ödeme yok").
3. Rakip fırın kapandığında veya kıtlık olduğunda "müşteri sizin tezgâha yöneldi" sinyali çıksın; fırsat görünür olsun.

**E. Tek cümle**

"Bugün kendi hesapladığım fiyattan sattım, stok tuttum, neredeyse battım ama rakip kapanınca toparladım; sistem beni seyirci bırakmadı."

### Mistral — anlaşılırlık ve tutarlılık

**A. T10–T14 değerlendirmesi**

- **T10 (Fırıncıya fiyat dayatmak uygun değil): Katılıyorum.** Fırıncıya fiyat dayatmak, oyuncunun işini yapmasını engeller ve oyunu seyirciye dönüştürür.
- **T11 (Oyun şehir fiyatını vermesin, oyuncu hesaplasın): Koşullu katılıyorum.** Oyuncuya kendi maliyetlerini ve kâr marjını hesaplama imkânı verilmeli, ancak tarif ve geçmiş fiyatlar gibi temel bilgiler gizlenmemeli. Bu, hem gerçekçilik hem de oyunun anlaşılırlığı için önemlidir.
- **T12 (Fırıncı elindeki hammaddeye göre ekmek üretebilmeli): Katılıyorum.** Hammaddeye göre üretim yapabilmek, fırıncının işini yönetmesini sağlar ve piyasa dinamiklerine uyumunu kolaylaştırır.
- **T13 (Bütçesini ve riskini kendisi belirlemeli): Katılıyorum.** Oyuncunun kendi bütçesini ve riskini yönetmesi, oyunun stratejik derinliğini artırır ve piyasa fırsatlarını kullanmasını sağlar.
- **T14 (Unu depolayabilmeli, stoklayabilmeli): Koşullu katılıyorum.** Stok yapabilmek gerçekçidir, ancak istifçiliğin (ihtikâr) tarihsel ve dini sınırlamaları dikkate alınmalıdır. Bu nedenle, stoklama serbest olmalı ancak bozulma, depo kapasitesi ve istifçilik şikâyetleri gibi parametreler eklenmelidir.

**B. Tasarım masasının uygulama önerilerinde yanlış/eksik/teyit edilmesi gerekenler**

1. **Madde 1 (`fiyat <mal> <pul>` komutu) — Eksik:** Fiyat komutunun tur harcamaması ve bir sonraki fiyat komutuna kadar geçerli olması mantıklı, ancak fiyatın ne kadar süre geçerli kalacağı konusunda net bir sınırlama olmalı. Örneğin, `fiyat ekmek 10` komutunu veren bir fırıncı, ertesi gün fiyatı unuttuğunda otomatik olarak bot fiyatına mı geçecek? Bu durumda, fiyatın geçerlilik süresi net bir şekilde tanımlanmalı.
2. **Madde 3 (Kendi planını yazan fırıncıda olağan düzen kapanır) — Tehlikeli:** Fırıncıya `al un N`, `al odun N` ve `pişir N` komutları verilirken, bu komutların nasıl çalışacağı ve hammadde maliyetlerinin nasıl hesaplanacağı net değil. Örneğin, "1 somunluk un ve 1/20 yük odun bir somun eder" tarifinin sabit mi yoksa değişken mi olacağı belirtilmeli. Ayrıca, un ve odun fiyatlarının nasıl belirleneceği ve bu fiyatların oyuncuya nasıl gösterileceği netleştirilmeli.
3. **Madde 4 (Ekranda yalnız kendi bildikleri olur) — Eksik:** Fırıncının kendi fiyatını koyması durumunda, rakiplerin fiyatlarını görmesi engelleniyor. Ancak, rakiplerin fiyatlarını görmek, rekabeti anlamak ve strateji geliştirmek için önemlidir. Bu nedenle, rakiplerin fiyatlarını yalnızca "Bildiklerin"de görmek yerine, fırıncının rakiplerin fiyatlarını gizlice öğrenebilmesi için bir mekanizma eklenmeli.

**C. Stok ve istifçilik (T14)**

Oyunda nasıl çalışmalı:
- Stok yapabilme serbest olmalı, ancak unun bozulma süresi ve depo kapasitesi gibi parametreler eklenmeli.
- Bozulma süresi: Unun 3–6 ay içinde bozulduğu varsayılabilir. Bu süre, depo koşullarına göre (örneğin, rutubetli bir depo) kısalabilir.
- Depo kapasitesi: Fırıncının deposunun büyüklüğü, hanenin büyüklüğüne ve servetine göre belirlenebilir. Örneğin, 100 kg un depolayabilen bir fırıncı, 50 kg un depolayabilen birinden daha fazla stok yapabilir.
- İstifçilik şikâyeti: Eğer bir fırıncı çok fazla stok yaparsa ve fiyatları yükseltirse, muhtesip ve kadı tarafından uyarılabilir. Bu uyarılar, olay defterine kaydedilir ve ileride ceza veya yaptırımlara yol açabilir.

Tarihsel olarak araştırılması gereken sorular:
- 1211 Kayseri'sinde istifçilik (ihtikâr) nasıl tanımlanıyordu? İslam hukukunda ihtikâr, temel gıda maddelerini stoklayarak fiyatları yükseltmek olarak tanımlanır. Ancak, bu tanımın 13. yüzyıl Anadolu'sunda nasıl uygulandığına dair net kaynaklar bulunmamaktadır.
- Muhtesibin istifçiliğe karşı yetkileri nelerdi? Muhtesibin, istifçiliği tespit etmek ve cezalandırmak için hangi yöntemleri kullandığına dair kaynaklar araştırılmalıdır.
- Depo koşulları ve unun bozulma süresi nasıldı? 13. yüzyılda unun ne kadar süre saklanabildiği ve depolama koşullarının nasıl olduğu araştırılmalıdır.

**D. Bütçe ve risk (T13)**

1. **Borç ve kredi sistemi net bir şekilde görünür olmalı.** Fırıncının borç aldığı miktar, faiz oranı ve geri ödeme planı ekranda net bir şekilde gösterilmeli. Örneğin, "50 pul borç aldın, 10 pul faizle 30 günde ödeyeceksin." Borç ödenmezse, kredi puanı düşer ve gelecekte kredi alması zorlaşır.
2. **Fırsat yolları (ucuz alıp pahalı satmak, rakip fırın kapanınca müşteri kazanmak) net bir şekilde takip edilebilmeli.** Fırıncının geçmişteki alış ve satış fiyatları, kâr marjı ve rakiplerin fiyatlarıyla karşılaştırmalı olarak gösterilmeli. Örneğin, "Geçen hafta un 50 pul/kg iken, bu hafta 40 pul/kg. 10 somun ekmek pişirip 80 pula sattın, kârın 30 pul."
3. **Fırıncının batma riski (sönme) net bir şekilde uyarı olarak gösterilmeli.** Fırıncının kese durumu, borç miktarı ve stok seviyesi gibi faktörlere göre batma riski hesaplanmalı ve ekranda uyarı olarak gösterilmeli. Örneğin, "Kesen 10 pul, borcun 20 pul. Borcunu ödeyemezsen fırın sönme riski var."

**E. Tek cümle**

Yedinci gün fırıncıyı oynayan biri şunu söyleyebilmeli: "Yedinci günde fırınımın kârını, stok durumumu ve rakiplerimin fiyatlarını net bir şekilde görebiliyor, borçlarımı yönetebiliyor ve gelecek hafta için stratejimi belirleyebiliyorum."

### Fable — denetçi

Okuduklarım: `raporlar/2026-12-22-firinci-tartisma.md`, `kararlar/K-0032-fiyat-saticinin-karari.md`, `kararlar/K-0009-piyasa-ve-dayanak.md` ve `cekirdek/dunya.py`'nin 333–402, 480–489, 633–735, 975–994. satırları. `cekirdek/piyasa.py`'yi, parametre sicilini ve testleri okumadım; `yeni_fiyat`, `narh_gerekli_mi`, `pisirilecek` içine dair iddiam yok. Hiçbir dosya yazmadım, hiçbir şey çalıştırmadım.

**A. T10–T14**

- **T10 (fiyat dayatılmasın): katılıyorum.** Kod bugün fiyatı herkes adına kuruyor: sabah `_fiyat_guncelle` fiyatı `piyasa.yeni_fiyat` ile yazıyor (`dunya.py` 341–346), akşam indirimi her ekmek satıcısının teklifini ayrım yapmadan düşürüyor (482–487).
- **T11 (oyun şehir fiyatı vermesin): koşullu.** Öneri fiyatı ve şehir ortalaması gösterilmesin. Ama ustanın kendi hafızası (tarif, kendi alış fiyatları, dünkü satışı, eve kalan bayat) ve ilan edilmiş narh gizlenmemeli. Narh muhtesibin ilanıdır (K-0009 satır 45), "oyunun verdiği fiyat" değildir.
- **T12 (eldeki hammaddeye göre pişirsin): katılıyorum, kod değişikliği şartıyla.** Bugün fırın aldığı unun tamamını aynı sabah ekmeğe çeviriyor (710–711) ve `_yakit` fırının hesabındaki bütün odunu yakıyor, gerekeni değil (648–649). Bu iki satır değişmeden "eldeki hammadde" diye bir şey kalmıyor.
- **T13 (bütçe ve risk onun): koşullu.** Bugünkü iflas kuralı borca ya da keseye değil, "bugün pişirmedi" sayacına bağlı (714–720). Kesesi dolu ama bilerek pişirmeyen fırıncı `iflas_gun` sonunda dükkânını kaybeder. Bu kural değişmeden risk fırıncının kararı olmaz.
- **T14 (un stoklanabilsin, izin araştırılsın): koşullu.** Kod stoku kendiliğinden yasaklamasın, bozulma ve kapasite parametreyle girsin. K-0009 ihtikârı zenginleşme yolu ve ambarı gerçek maliyetli stok olarak zaten kabul etmiş (satır 52 ve 126). 1211 Kayseri'sinde fırıncının un stokuna nasıl bakıldığını bilmiyorum.

**B. Uygulamada yanlış, eksik ya da tehlikeli üç şey**

1. **Narh muafiyeti tersine çalışır (madde 5, K-0032 satır 23–24 ve 45).**
   - Suistimal narhını tetikleyen liste, dün pişiren bütün fırınların fiyatıdır (381–382). Oyuncunun fahiş fiyatı da bu listededir.
   - Narh başlayınca bot fırınların fiyatı tavana kesilmeye devam eder (347–349). Kendi fiyatını koyan oyuncu ise kesilmez ve hüküm kararı gelene kadar ceza görmez.
   - Sonuç: narhı tetikleyen muaf kalır, sıkışmayı rakipleri taşır. Bu bir istismar yoludur. `narh_gerekli_mi`'nin listeyi nasıl değerlendirdiğini okumadım; tetiklenme eşiğini bilmiyorum, ama asimetri eşikten bağımsızdır.
   - Önerim: ya asgari hüküm (ihlalin oyuncunun ekranında ve olaylar defterinde görünmesi, basit bir ceza) aynı dilimde gelsin, ya da K-0032 "hüküm kararı gelene kadar" yeniden oynanan haftada narhın tetiklenmediğini test etsin.
   - Yan not: `narh_ihlali` kaydı kodda zaten var (989–990), ama 347–349'daki kesme yüzünden bugün ulaşılamaz görünüyor.
2. **İflas kuralı yeni düzenle çelişir (madde 3).**
   - 714–720: pişirmeyen fırının sayacı artar, `iflas_gun`'de `f.firin, f.isyeri = None` olur. Geri dönüş, satış ya da kiralama yok. K-0029 ise "kapatılır, satılır ya da kiraya verilir" diyordu (K-0029 satır 26).
   - Olağan düzeni kapatan oyuncu `pişir` yazmayı unutur ya da un fiyatının düşmesini beklerse, kesesi dolu olduğu halde fırını silinir.
   - Düzeltme oyuncuya özel dal olamaz. Kural her hane için "vadesi geçmiş borç ve girdi alamama"ya bağlanmalı; bu da bot dünyasının 365 günlük sonucunu değiştirebilir. Madde 6'daki "birebir aynı kalmalı" şartıyla birlikte ölçülmeli.
3. **"Kendi planını yazan fırıncıda olağan düzen kapanır" hep ya da hiç ve örtük (madde 2 ve 3).**
   - İlk hafta denemesinde sekiz oyuncunun beşi planını güne sığdıramadı (`iki-gun-derlemesi.md`, B1). Aynı oyuncu şimdi tek satır plan yazınca un alımını, odun alımını, pişirmeyi ve fiyatı birden devralmış sayılacak.
   - Önerim: dört kalem ayrı ayrı devralınsın (fiyat, un alımı, odun alımı, pişirme). `fiyat` yazan yalnız fiyatı, `pişir` yazan yalnız pişirmeyi devralır; ekranın başında hangisinin kimde olduğu yazar. Böylece `rutin`'in "o gün fiyatı kural koyar" istisnasına da gerek kalmaz.
   - Stok için ayrıca 648–649 (bütün odunu yakma) ve 710–711 (bütün unu pişirme) değişmeli; yoksa `al un N` ile `pişir N` arasındaki fark kâğıtta kalır.

**C. Stok ve istifçilik**

Oyunda nasıl çalışmalı:
- Un fırıncının hesabında parti olarak durur; her partinin alış günü ve alış fiyatı ekranda görünür.
- Depo kapasitesi ve unun bozulma süresi parametre olur, kaynak türü "tahmin" yazılır. Bozulan un mal defterinden kayıp olarak düşer.
- Stok alımı değirmenin o günkü satışına yazılır (bugün her alım `satildi`'ya ekleniyor, 705), yani stoklayan fırıncı un talebini görünür biçimde büyütür.
- Başkası stoğu ancak gördüyse ya da duyduysa bilir. Şikâyet olaylar defterine düşer; hüküm muhtesip ve kadı kararını bekler. Kod stoku yasaklamaz.
- Narh yürürlükteyken stok tutmak ayrı bir olay kaydı olur; sonucu yine hüküm kararına kalır.

Araştırılacak sorular (hiçbirinin cevabını birincil kaynakta görmedim):
- İhtikâr yasağı 13. yüzyıl Anadolu'sunda una ve fırıncıya mı, yoksa buğday tutan tüccara ve ambar sahibine mi uygulanıyordu?
- Fırıncı un mu alırdı, yoksa buğday alıp değirmende ücretle mi öğüttürürdü? Bu, T3'teki öğütme ücreti sorusuyla aynı soru ve stokun un mu buğday mı olacağını belirler.
- Kayseri'de 1211 dolayında muhtesip ya da kadının fırın denetimine dair belge var mı? K-0009 Konya için bir atıf anıyor (satır 44); Kayseri için bir şey görmedim.
- Unun ve buğdayın dönem koşullarında dayanma süresi neydi? Unun buğdaydan çabuk bozulduğu genel bilgidir; dönem kaynağı bilmiyorum.
- Fırıncıya asgari stok tutma yükümlülüğü var mıydı? Sonraki Osmanlı dönemi için böyle bir uygulama hatırlıyorum, ama künye veremem ve 1211'e taşınamaz; doğrulanmalı.
- K-0009'un "doğrulanacak" listesindeki eserleri (Şeyzerî, Lange, Sabra, Turan; satır 150–156) ben görmedim; bu sorulara cevap verip vermediklerini bilmiyorum.

**D. Bütçe ve risk nasıl görünür olmalı**

1. **Fırın defteri.** Her gün için: alınan un ve odun (miktar, fiyat), pişen, satılan, eve kalan bayat (bugün "bayat_eve" kaydı var, 676–677), günün kârı ya da zararı. Hepsi kendi kayıtlarından hesaplanır; oyun fiyat önermez.
2. **Batma yolu uyarıyla.** "Vadesi geçen sözün: … · bu gidişle N gün sonra dükkân kapanır" satırı. Bugün kapanış habersiz geliyor (716–719). Kapanınca seçenekler (kapat, sat, kirala) ekranda sayılır.
3. **Fırsat yalnız görülen ve duyulandan.** Kendi tezgâhının "mal kalmadı" ve "pahalı buldu" sayıları (kayıt anahtarları 342'de mevcut), değirmende ödediği un fiyatının geçmişi, rakip fırının kapandığı haberi (iflas kaydı 718–719) çarşıda görülerek ya da `kulak ver` ile öğrenilir.

**E. Tek cümle**

"Bu hafta şu kadar un aldım, şu fiyata şu kadar ekmek sattım, şu kadar kazandım ya da kaybettim; fiyatı da riski de ben seçtim ve nedenini defterimden gösterebilirim."
