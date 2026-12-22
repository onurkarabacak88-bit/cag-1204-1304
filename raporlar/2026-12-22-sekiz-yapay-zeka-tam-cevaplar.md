# Sekiz yapay zekânın iki turdaki cevapları (tam metin)

22 Aralık 2026. 1. tur: iki günün derlemesine öneri (karakterden çıkıp denetçi olarak, A–F). 2. tur: tasarım masasının revizyon isteğine rol cevabı (A–D). gpt-oss 2. tura çağrılmadı. Birleştirilmiş sıralamalar `2026-12-22-sekiz-yapay-zeka-oneri-siralamasi.md` ve `2026-12-22-revizyon-plani-ve-mimari.md` dosyalarında.

Aşağıdaki metinler cevapların kendisidir; kısaltılmadı, yalnız biçimi (madde işaretleri, kalın başlıklar) düzeltildi. Sayfadan okunamayan birkaç kod bloğu olduğu yerde belirtildi. İki istisna var: AI Studio geçici sohbette çalıştığı için 1. tur metni sayfada kalmadı; onun cevabı o sırada aldığım notlardan düzgün cümlelerle yeniden yazıldı ve bu, başında açıkça söyleniyor. Fable'ın metni kendi transkriptinden aynen alındı.


## 1. tur — öneriler

### Fable — Debbağ Mihran

Not: Yalnız `raporlar/2026-12-22-iki-gun-derlemesi.md` dosyasını okudum; kod ve başka dosya okumadım, hiçbir dosya yazmadım. Aşağıdaki çözümler davranış düzeyindedir, koddaki yerini doğrulamadım.

A) GELİŞTİRME ÖNERİLERİ

1. `tezgah aç` hiçbir zaman mevcut fiyatı ezmesin, yedek fiyat (100 pul) tümden kalksın — H1 — etki: yüksek — maliyet: düşük
2. Tek ekmek yolu: `ekmek al` = "bugünkü açığı kapat", içeride `al ekmek N` ile aynı kod; ret nedeni yazılır — H4 — etki: yüksek — maliyet: düşük
3. Her komut "oldu / olmadı: neden" döndürsün, "Dün" tur tur dökülsün (tur, saat, komut, sonuç) — H4, H5, B1 — etki: yüksek — maliyet: düşük
4. Ekrana "Tur cetveli": yürüyüş ve iş süreleri, çarşı/han saatleri; plan sunulunca saatli önizleme ve atılan komutların listesi — B1 — etki: yüksek — maliyet: orta
5. "Bildiklerin"e görülen fiyat, görülen gün ve yer; `kulak ver` de fiyat ve "kim nerede" söylentisi versin — B2, H6, fiyat sorma İSTEDİM'i — etki: yüksek — maliyet: orta
6. Otomatik işlemler "Dün"de adıyla, karşı tarafıyla ve fiyatıyla yazılsın; ekranın başına "Hanenin olağan düzeni" listesi gelsin, satırları aç/kapa — H5, B4 — etki: orta — maliyet: orta
7. `öner <kişi> ...` ve `reddet <no>`; öneri bir söz kaydıdır, kabul için aynı yerde olmak gerekmez, teslim ve ödeme için gerekir — H6, öneri/söz İSTEDİM'leri — etki: yüksek — maliyet: orta
8. Fırın ve değirmen ekranı (stok, un, odun, fırın kapasitesi, `pişir N`, `fiyat`, haneye ayır) — H2 — etki: yüksek — maliyet: yüksek
9. Arz sinyali her uğranan fırına yazılsın ("mal kalmadı" / "pahalı buldu"), fırın ertesi gün yalnız unu ve odunu yettiği kadar fazla pişirsin — H7 — etki: yüksek — maliyet: orta
10. Mal listesi ve "böyle bir mal yok" ile "satan yok" ayrımı — B5/B6 — etki: orta — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

- **H1:** Fırının günlük teklifi (miktar, fiyat) tek kaynak olsun. `tezgah aç ekmek` yalnız "tezgâhın başındayım" anlamına gelsin, fiyata dokunmasın. Fiyat ancak `fiyat ekmek N` ile değişsin. Fiyatı olmayan mal tezgâha konmasın: "olmadı: ekmeğe fiyat koymadın, son fiyatın 10 pul; `fiyat ekmek 10` yaz." Fırıncı sabah ekranında şunu görsün: "Tezgâhın: 35 somun, tanesi 10 pul (dün şehirde gördüğün: 9–11)". Test: `tezgah aç` öncesi ve sonrası fiyat aynı kalmalı.
- **H4:** `ekmek al` hanenin o günkü açığını hesaplar (3 − evdeki) ve `al ekmek N` ile aynı yoldan alır. Katık ayrı komut olur (`katık al` / `katık al 7`). Olmadıysa satır yazılır: "olmadı: Yusuf'un fırını tanesi 100 pul istiyor, alışılmış fiyatın 10 katı; öbür fırına gitmedin" ya da "olmadı: çarşı 6'da açılır, sen 5'te vardın". İlyas üç kez yazıp nedenini öğrenemedi; bu iki günün en pahalı sessizliği buydu.
- **B1:** Plan sunulunca sunucu günü işletmeden bir önizleme döndürsün: "1. tur 05:00 git çarşı (2 tur) · 3. tur 07:00 ekmek al · … · 12. tur dolu; ATILDI: bekle". Plan bütünüyle reddedilmesin. Ama sondan körlemesine atmak da yanlış: atılan komut `git ev` ise oyuncu gece dışarıda kalır. Kural şu olsun: sığmayan kuyruk atılır, atılanlar ertesi günün "Dün"ünde ilk satırdır ve gün sonunda ev dışındaysan bunun sonucu açıkça yazılır.
- **H5:** Her otomatik işlem "Dün"de kendi satırını alsın: "sabah kendiliğinden: Kasap Artin'den 1 ham deri aldın, 14 pul (hanenin olağan düzeni)". Ekranın başında "Olağan düzen: ham deri alımı AÇIK" görünsün; oyuncu `düzen ham-deri kapat` diyebilsin. Benim ekranımda "çarşıda ham deri satan bulamadın" yazarken sabah ham deri alınmış; iki bilgi çelişiyordu.
- **H6:** Öneri iki aşamalı olsun. Kabul uzaktan olur ve söz defterine "kabul edildi, teslim bekliyor" diye düşer. Teslim ve ödeme aynı yerde yapılır. Ekranda öneri satırı karşı tarafın bilinen son yerini taşısın: "İlyas: onarım önerisi #3 · son gördüğün: dün çarşıda, öğleden sonra". Kimin nerede olduğu her şeyi bilen bir harita olmasın; yalnız görülen ve duyulan bilinsin.
- **H7:** Sinyal müşterinin alıştığı fırına değil, o gün gerçekten uğradığı her fırına yazılsın. Ertesi gün artış stok sınırlı olsun: fırın unu, odunu ve fırın kapasitesi yettiği kadar büyütür; yetmezse değirmenciye ve oduncuya talep olarak geçer. Ölçüm depo kuralına göre 30 günle değil, 10 yıllık koşuyla ve aynı tohumla sakin/kıtlık karşılaştırmasıyla yapılmalı; yoksa kıtlık senaryosunda arzın yoktan büyüdüğü fark edilmez.

C) İTİRAZ

1. **"Un yalnız değirmenciden" ilkenin kendisiyle çelişiyor.** İlke "şehrin ekmeği tek oyuncunun fiyatına bağlı kalamaz" diyor. H1'de tek fırıncının 100 pulu üç haneyi aç yatırdı. Değirmeni tek oyuncuya verip unu yalnız ona bağlamak aynı tek noktayı bir kat yukarı taşır ve bu sefer 4 fırını birden söndürür. Değirmen oyuncuya geçecekse en az bir bot değirmeni ya da kervanla gelen un olmalı.
2. **"Doymayan şehir ertesi gün arzı büyütür" bu haliyle bir emniyet supabı, ekonomi değil.** Girdi sınırı yazılmamış. Arz kendiliğinden büyürse kıtlık hiç ısırmaz ve fırıncının kötü kararı sonuçsuz kalır. Bu, ilkenin öbür yarısını ("kötü oyun oyuncuyu batırır") boşaltır. Büyüme rakip fırınların kâr güdüsünden ve stoğundan gelmeli.
3. **Paket tek karara (K-0029) fazla.** Hata düzeltmesi, arayüz, yeni sosyal komutlar ve iki mesleğin oyuncuya devri ayrı ölçülmeli. Hepsi birlikte girerse 10 yıllık koşuda hangi değişikliğin neyi bozduğu ayrılamaz. Madde 1–2 bir karar, 3 ayrı, 4 ayrı olmalı.
4. **"Sığmayan komut atılır" eksik:** hangi komutun atılacağı ve eve dönüşün atılması halinde ne olacağı tanımlı değil (B1 çözümüne bakın).
5. Küçük bir not: "Bedros aynı komutlarla oynar" doğru yön, ama "oyuncuya özel dal yok" kuralı gereği Yusuf için de aynı planlayıcı çalışmalı; fırın ekranı botun gördüğünden fazlasını ya da azını göstermemeli.

D) SIRALAMA

1 → 2 → 3 → 5 → 4. Önce sessiz hatalar ve görünürlük gelmeli, çünkü onlar olmadan öbür maddelerin sonucu okunamıyor. Sosyal komutlar İSTEDİM'lerin çoğunu tek hamlede karşılıyor. İkinci yetişkin ucuz bir karar ve dördü etkiliyor. Fırın/değirmen devri en pahalı ve en riskli madde; sağlam günlük ve fiyat görünürlüğü üstüne kurulmalı.

E) İKİNCİ YETİŞKİN

Tek el; hane tek planla yönetilsin ama ikinci yetişkin ekranda adıyla görünsün ve günde bir iki basit görev alabilsin (ekmek al, odun topla, tezgâhı bekle). Ayrı tam plan komut yükünü ikiye katlar, bot hanelerle simetriyi de zorlaştırır.

F) MİHRAN'IN GÖZÜNDEN EN ÇOK EKSİK OLAN TEK ŞEY

Birine söz söyleyememek. Derim dört gün sepide yatarken Saraç Vartan derisiz kaldı ve ikimiz aynı çarşıdaydık. "İki deri 4. gün senin, şu fiyata" diyebilseydim hem benim haftamın hem onun haftasının bir anlamı olurdu. Şimdi yalnız bekleyip bana öneri gelmesini umabiliyorum.

### ChatGPT — Tüccar Meryem

A) GELİŞTİRME ÖNERİLERİ

1. Ekmek alış ve satış işlemlerini tek bir tutarlı sistemde birleştir — H1/H4 — etki: yüksek — maliyet: orta
2. Karşılanmayan talebi şehir genelinde ölç, fırınların üretim kararlarına yansıt — H7 — etki: yüksek — maliyet: orta
3. Her komuta sonuç, başarısızlık nedeni ve gerçekleşen miktar döndür — H4/H5 — etki: yüksek — maliyet: düşük
4. Meslek ekranına stok, girdi, üretim süresi, maliyet ve otomatik işlemleri ekle — H2/H5 — etki: yüksek — maliyet: orta
5. Fırın ve değirmenin üretim, fiyatlandırma ve satış kararlarını oyuncuya ver — H2/İSTEDİM — etki: yüksek — maliyet: yüksek
6. Görülen fiyatları, görüldüğü zamanı ve mal kataloğunu göster — B2/B5/B6 — etki: yüksek — maliyet: düşük
7. Plan önizlemesi ve komut sürelerini göster — B1 — etki: yüksek — maliyet: orta
8. Sipariş, veresiye, vadeli teslimat ve karşı teklif komutlarını ortak bir söz sistemiyle kur — H6/İSTEDİM — etki: yüksek — maliyet: yüksek
9. Kişi arama, haber bırakma ve buluşma kararlaştırma ekle — H6/İSTEDİM — etki: yüksek — maliyet: orta
10. İkinci yetişkine görev, çocuklara bakım düzeni tanımla — B4/İSTEDİM — etki: orta — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 — Tezgâh açmak fiyatı değiştirmemeli.** Her malın satıcıya ait tek bir aktif satış kaydı olsun. `tezgah aç ekmek` mevcut kaydı güncellesin, fiyatı korusun. Fiyat yalnızca `fiyat ekmek 12` gibi açık bir kararla değişsin. Tanımsız fiyat varsa satış başlatılmasın.

Oyuncunun göreceği sonuç: "Tezgâh açıldı. 35 somun, tanesi 10 pul. Önceki fiyat korundu."

Yusuf bilinçli olarak 100 pul isterse buna izin verilmeli. Satamamak meşru bir ticari risktir.

**H4 — Ekmek ve katık alışverişini ayır.**
- `ekmek al` → Hanenin günlük ekmek açığını tamamlar.
- `al ekmek 6` → Altı somun almaya çalışır.
- `katık al 7` → Yedi günlük katık almaya çalışır.

İki ekmek komutu aynı satın alma mekanizmasını kullanmalı. Bir satıcıdan yeterli ekmek bulunamazsa erişilebilir diğer satıcılar değerlendirilmeli.

"3 ekmek istedin, 2 alabildin. 20 pul ödedin. Kalan 1 ekmek için açık tezgâhta stok yok."

Ayrıca fiyat sınırı koyabilmeliyim: `al ekmek 6 ençok 12`.

**H7 — Talep ile satın alma gücünü ayır.** Her başarısız alışverişin sebebi kaydedilmeli.

| Sebep | Ekonomik karşılığı |
|---|---|
| Stok tükenmiş | Üretimi artırmak için sinyal |
| Fiyat yüksek | Fiyat rekabeti fırsatı |
| Müşterinin parası yok | Yoksulluk veya kredi ihtiyacı |
| Fırın kapalı | Erişim veya çalışma saati sorunu |

Aynı müşterinin dört fırını dolaşması dört ayrı ihtiyaç sayılmamalı. Gün sonunda hanenin karşılanmamış gerçek ihtiyacı hesaplanmalı.

Fırıncı ertesi sabah şöyle bir bilgi alabilir: "Dün çarşıda 12 somunluk ihtiyaç karşılanamadı. Senin fırınından 4 müşteri fiyatı yüksek bulup ayrıldı."

Botlar bu bilgiyle, mevcut sermayeleri ve girdileri ölçüsünde üretim kararlarını değiştirsin. İnsan oyuncu kararı kendisi versin.

**H2/H5 — Mesleğin ekonomik hesabını görünür kıl.** Örnek fırıncı ekranı, temsili değerlerle. *(Örnek ekran sayfada kod bloğu olarak verilmişti; sayfa metninden okunamadı.)*

Otomatik işlemler kapatılabilmeli veya bütçeyle sınırlandırılmalı. Değirmenci de kendi hesabına un üretmekle müşterinin tahılını ücret karşılığı öğütmek arasında seçim yapabilmeli.

**B1 — Planı göndermeden önce doğrula.** Plan önizlemesi, yürüyüşleri ve iş sürelerini hesaba katmalı. *(Örnek önizleme kod bloğu olarak verilmişti; okunamadı.)* Saatler gerçek oyun takviminden gelmeli. Oyuncu planı düzeltebilmeli. Özellikle bir yürüyüş başarısız olursa konuma bağlı sonraki komutların durumu yeniden değerlendirilmeli.

**B2/B5/B6 — Dünyanın kurallarıyla karakterin bilgisini ayır.** Mal kataloğu herkese açık olsun. Fiyat, stok ve satıcı bilgisi ise keşifle edinilsin. Böylece Hasan iki gününü var olmayan malları arayarak kaybetmez. Fiyat eskiyebilir, satıcı başka yere gidebilir. Ticari bilgi toplamak hâlâ değerlidir.

**H6 — Sözleşme ile fiziksel teslimatı ayır.** Öneri yapmak ve kabul etmek haber yoluyla mümkün olsun. Malın, paranın veya aletin el değiştirmesi ise fiziksel buluşma ya da ücretli taşıma gerektirsin. *(Örnek komutlar kod bloğu olarak verilmişti; okunamadı.)* Her sözün tarafları, teslim tarihi, kalan borcu, peşinatı ve ihlal sonucu görünmeli. Kabul edilen siparişlerde aynı stok iki kişiye birden vaat edilmemeli.

**H3 — Tek hatalı kaydın etki alanını sınırla.** Mevcut düzeltme ve test gerekli ama yeterli değil. Hatalı kayıt gösterim sırasında ayrıştırılmalı, diğer kayıtlar gösterilmeye devam edilmeli. Eksik alanlar ve sıra dışı komut dizileri otomatik test edilmeli. Aynı tohumla yeniden oynatma, bu testlerin önemli bir parçası olmalı.

C) İTİRAZ

1. "Bir karar yalnız o haneyi bozabilir" ilkesine itiraz ediyorum. Ortak dünya kuruyorsanız kararların başkalarını etkilemesi gerekir. Mihran deri üretmezse Vartan'ın zorlanması, Meryem yünü toplarsa Hatice'nin alternatif araması oyunun değerli tarafıdır. Korunması gereken şey şehrin ekonomik sonuçlardan muafiyeti değil, alternatiflere ve tepki verebilecek mekanizmalara sahip olmasıdır.
2. Doymayan şehrin ertesi gün otomatik olarak daha fazla üretmesine itiraz ediyorum. Açlığın sebebi parasızlıksa fazla üretim sorunu çözmez. Fırıncı zarar eder, ertesi gün daha ağır bir kriz doğabilir. Üretim artışı ancak karşılanmamış talep, beklenen kârlılık ve mevcut girdiler birlikte değerlendirilerek gerçekleşmeli.
3. Sığmayan komutun doğrudan atılması eksik bir çözüm. Son komutum borç ödemekse, planın başındaki gereksiz bir dinleme yüzünden sözümü bozabilirim. Önizleme ve düzeltme hakkı öncelikli olmalı.
4. "Un yalnız değirmenciden" kararına koşullu itirazım var. Şehirde tek erişilebilir değirmenci Yakub olacaksa ekmek krizini bir üretim basamağı geriye taşımış olursunuz. Alternatif değirmen, köyden tedarik veya daha pahalı kervan unu bulunmalı. Bunların sürekli ucuz ya da sınırsız olması gerekmiyor.
5. Pazarlığı fazla ertelemeyin. Dört oyuncu bağımsız olarak fiyat konuşmak istemiş. İlk sürümde serbest diyalog gerekmiyor. Fiyatı değiştirilmiş tek bir karşı teklif bile ticareti anlamlı ölçüde geliştirir.

D) SIRALAMA

1 → 2 → 4 → 3 → 5. Önce temel alışveriş güvenilir hâle gelmeli, ardından oyuncu dünyayı ve kararlarının sonuçlarını okuyabilmeli, mesleğini yönetebilmeli, diğer oyuncularla anlaşmalar kurabilmeli ve son olarak hane içi yönetim genişletilmeli. H7'yi ayrıca ilk pakete dahil ederdim.

E) İKİNCİ YETİŞKİN

Tek elden yönetilen hanede ikinci yetişkin ayrı bir günlük görev almalı, kendi zamanını ve emeğini kullanmalı, fakat oyuncuya ikinci bir 12 turluk plan yazma zorunluluğu getirilmemeli.

F) MERYEM'İN GÖZÜNDEN EN BÜYÜK EKSİK

Kendi ticari anlaşmalarımı kurabilmek.

Hatice'nin ipini aldım, ona sipariş verdim. İki günün en anlamlı ticari olayı buydu. Fakat bunu ben tasarlamadım; oyun benim adıma yaptı.

Ben İlyas'tan yün almak, Hatice'ye peşin sermaye vermek, eğirdiği ipin satışını üstlenmek ve kazancı paylaşmak isterdim. Hatice sözünü tutmazsa zararıma katlanır, tutarsa gelecek hafta daha büyük bir iş teklif ederdim.

Bir tüccar olarak asıl oynamak istediğim şey, kime ne kadar güveneceğime kendi paramla karar vermek.

### Kimi — Dul Hatice

A) GELİŞTİRME ÖNERİLERİ

1. Sessiz başarısızlık yasağı — her reddedilen/boş dönen komut nedenini ekrana yazar — H1, H4, H5 — etki: yüksek — maliyet: düşük
2. Üretim meslekleri oyuncuya geçer: fırın/değirmen `pişir N`, fiyat, stok ekranıyla — H1, H2 — etki: yüksek — maliyet: yüksek
3. Plan zamanlayıcı: her komutun tur/saat maliyeti yazılır, güne sığmayan komut tek tek bildirilir, kalan plan reddedilmez — B1 — etki: yüksek — maliyet: düşük
4. Fiyat görünürlüğü: görülen tezgâhın fiyatı Bildiklerin'e düşer; `kulak ver` fiyat dedikodusu getirir — B2 — etki: yüksek — maliyet: düşük
5. Sosyal komutlar: `öner <kişi> ...`, `ara <kişi>`, `reddet <no>` ve öneriye karşı teklif — H6 + en çok yazılan İSTEDİM — etki: yüksek — maliyet: orta
6. Düzenli anlaşma (söz) komutu: tekrarlayan alım-satım, şartı, başlangıç/bitiş günü ve ihlal cezasıyla — İSTEDİM — etki: yüksek — maliyet: orta
7. Şehir talep defteri: karşılanamayan talep toplanır, sabah her üreticiye "dün X talep açık kaldı, ödenen ort. fiyat Y" raporu düşer — H7 — etki: yüksek — maliyet: düşük
8. Mal kataloğu; "böyle bir mal şehirde yok" ile "var ama şu an satan yok" ayrımı — B5/B6 — etki: orta — maliyet: düşük
9. Hanı buluşma noktası yap: öneri kabulü ve sözleşme her zaman handa mümkün olsun — H6 — etki: orta — maliyet: düşük
10. Girdi yedekliliği: un/deri/yün için bot taban üretimi + kervan ithalatı; oyuncu üretici bunlara göre avantajlı fiyatla oynar — H1'in kaydırdığı yeni tek hata noktası — etki: yüksek — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 — İki ayrı satış kanalı, bir asla sessiz yedek fiyat yok.** Fırının günlük üretimi "şehir teklifi"ne, `tezgah aç` ise oyuncunun kendi tezgâhına yazılır; ikisi aynı kaydı asla paylaşmaz. Fiyat, maliyet + kâr ile hesaplanır ve 3 günlük medyanın 3 katından saparsa sınırda tutulup oyuncuya uyarı verilir. Yusuf ekranında: "Fırın: bugün 35 somun · tanesi 12 pul (maliyet 9) · un: 2 ölçek · odun: yeterli" ve tezgâh listesi ayrı satırda.

**H4 — Tek satın alma çözümleyici.** `ekmek al [N]` artık `al ekmek N` ile aynı yolu izler: bilinen fırın bulunur, yürüme turu işlenir, stok+para kontrol edilir. Başarısızlık her zaman nedenle döner: "ekmek alınamadı: fırında ekmek kalmamış (un yok)" veya "para yetmiyor (gerek 36, var 20)". Katık asla sessizce "ekmek yerine" satın alınmaz.

**H6 — `ara` komutu + han pazarlığı.** `ara İlyas` seni onu son gördüğün yere götürür; orada değilse `kulak ver` bir ipucu verir ("onu sabah değirmen önünde görmüşler"). Öneri kabulü iki taraf da handaysa her zaman mümkündür; `sözleş <kişi> <saat> <yer>` randevusu eklenir.

**B1 — Zaman şeffaflığı.** Komut listesine her komutun tur maliyeti yazılır (`git çarşı` 1 tur, `üret` 7 tur, vs.); plan işlenirken sığmayan komut atılır ama bütün plan reddedilmez: "12 tura sığmadı: 'al yün 2' atlandı." Ayrıca "tur" ile "saat" iki ayrı birim gibi davranıyor; tek birime indirgenmeli (1 tur = 1 saat), yoksa oyuncu sürekli çarpıyor.

**B2 — Fiyatlar Bildiklerin'e düşer.** Bir tezgâhı gördüğünde fiyat kaydedilir: "Yusuf: ekmek 12 pul." Görmediğin tezgâhın fiyatı yalnızca `kulak ver` ile ve garantili biçimde gelir ("Meryem, Yusuf'un ekmeğini 100 puldan aldığından yakınıyor"). `fiyat sor <mal>` komutu satıcıya yönelik kısa yol olur.

**H7 — Talep defteri.** Her başarısız alım denemesi (miktar + oyuncunun ödeyebileceği azami fiyat) şehir düzeyinde toplanır. Sabah her fırıncı/değirmenci rapor alır: "Dün 41 somun ekmek talebi karşılanamadı; ortalama ödenen 11 pul." Bot fırınlar büyür ama haftalık sınırlı; oyuncu fırıncı hem talebi hem bot büyümesini görür — sonuçlar ekranda, kimsenin bilmediği bir simülasyon olarak değil.

(Küçük not: listede B3 yok; düşürüldüyse metinde belirtilmeli, yoksa numaralandırma hatası.)

C) İTİRAZ

Tasarımcının 4. maddesindeki "un yalnız değirmenciden" hükmü, kendi ilkesini ihlal ediyor. "Şehrin ekmeği tek oyuncuya bağlı kalamaz" ilkesi fırından una taşınıyor: Yakub pasifleşir ya da fiyatı şişirirse şehir yine aç kalır, bu kez suçlu fırıncı değil değirmenci olur. Bot değirmen tabanı + kervan un ithalatı şart; Yakub bunlara göre avantajlı fiyatla oynar, tekel değil. Ayrıca "pazarlık sonra" ertelemesine katılmıyorum: pazarlık dört oyuncunun ortak İSTEDİM'i ve çarşının kalbi; karşı teklif zaten öneri mekaniğinin içinde doğar, 3. maddeyle birlikte gelmeli.

D) SIRALAMA (tasarımcının 1–5)

1 → 2 → 3 → 4 → 5. 1 ve 2 ucuz, temel ve sekiz oyuncunun hepsini kör eden hataları kapatıyor; 3 sekizin sekizine dokunan en ucuz büyük kazanım (İSTEDİM trafiğinin çoğunu açar); 4 iki ölü mesleği diriltiyor ama maliyeti en yüksek, o yüzden 3'ten sonra; 5 bir karar sorusu, kod önceliği taşımıyor.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin: 12 tur zaten kıt, ikinci plan bölünmeyi ve eşgüdüm yükünü getirir; asıl düzeltilmesi gereken B4 — ikinci yetişkin aynı plan içinde görevlendirilebilsin (örn. eş odun toplar, eş tezgâhı tutar).

F) HATİCE'NİN GÖZÜNDEN EN EKSİK ŞEY

Belirli birini bulup onunla yüz yüze konuşarak düzenli bir anlaşma kuramamak: ipim satılıyor, yünüm geliyor ama hepsi ekranda adsız sayılara dönüyor — oyun bana eşya veriyor, ilişki vermiyor; bir dul için asıl hayat, kiminle hangi sözü yaşadığındadır.

### Gemini — Değirmenci Yakub

A) GELİŞTİRME ÖNERİLERİ

1. Tezgâh fiyatını günlük fırın arzıyla ezmeyen ayrık fiyat katmanı ve sunucu/ekran null-safe şeması — H1, H2, H3 — etki: yüksek — maliyet: düşük
2. Tüm komutlarda zorunlu "olmadı: neden" gerekçe kodu ve `ekmek al` / `al ekmek N` birleşmesi — H4, B5/B6 — etki: yüksek — maliyet: düşük
3. Fırın ve değirmene gerçek stok/alet/üretim ekranı ve `pişir N`, `öğüt N`, hane içi ekmek ayırma — H2, H5, İSTEDİM — etki: yüksek — maliyet: orta
4. Otomatik işlemlerin (değirmen, ham deri, odun, fırın girdisi) "Dün" dökümünde aktör ve neden adıyla yazılması — H5, B1 — etki: yüksek — maliyet: düşük
5. Çoklu fırın talep sinyali: boş tezgâh ve yüksek fiyat eşiği aşımının tüm açık fırınlara/Bedros'a yayılması — H7 — etki: yüksek — maliyet: düşük
6. Plan doğrulayıcıda "tümünü reddet" yerine sırayla kırpma ve tur/saat önizlemesi — B1 — etki: orta — maliyet: düşük
7. "Bildiklerin"e görülen son fiyat, gözlem saati ve katalog/mal listesi eklenmesi — B2, B5/B6 — etki: orta — maliyet: düşük
8. Sosyal komut seti: `öner`, `reddet`, `ara <kişi>` (son bilinen konum + kısa TTL) ve öneri durum/süre sınırı — H6, İSTEDİM — etki: orta — maliyet: orta
9. Hanedeki 2. yetişkinin görünürlüğü ve "hane içi görev" satırı (tek plan altında) — B4, İSTEDİM — etki: orta — maliyet: düşük
10. Kademeli iflas/borç/kredi döngüsü ve tezgâh/fırın kiralama-devir mekaniği — K-0029 — etki: düşük — maliyet: yüksek

B) ÇÖZÜM ÖNERİLERİ

**H1 (Fırıncı tezgâhının şehri aç bırakması):** `tezgah aç` komutu, oyuncunun tezgâhını ayrı bir `oyuncu_tezgah` slotuna açar; fırının baz arzı ve taban/tavan fiyat bandı ([min, max]) korunur. Aşırı yüksek fiyat girilirse teklif "alıcı bulmadı" olarak kayda geçer, şehrin temel ekmek havuzu silinmez. Oyuncu ekranında "Tezgâh: 35 somun @ 100 pul (piyasa üstü — satılmadı)" görünür.

**H4 (Ekmek alım tutarsızlığı):** `ekmek al` ve `al ekmek N` aynı ayrıştırıcıya bağlanır; stok/bütçe yetersizse katığa sessiz kaymak yerine "olmadı: ekmek stoğu yok (katık alınmadı)" döner. Katık alımı yalnızca açıkça istendiğinde veya `ekmek al 7` gibi tanımlı modda çalışır.

**H7 (Fırın arz tepkisizliği):** Her başarısız ekmek araması (boş tezgâh veya referans fiyatın üzerinde etiket) şehir geneli `talep_acigi` sayacını artırır. Gece sonunda açık/bot fırınlar (Bedros dahil) bu açığa oranla ertesi günkü pişir kapasitesini günceller. "Dün" ekranında "şehirde 6 kişi ekmeksiz kaldı; fırınlar yarınki üretimi artırdı" satırı yer alır.

**B1 (Plan reddi ve saat körlüğü):** Sunucu planı toptan düşürmek yerine 12 turu aşan kuyruğu keser ve `atlanan_komutlar` listesini döner. Komut yazımında her eylemin tahmini tur maliyeti (ör. git: 1 tur, iş ara: 2 tur) ve tahmini saat aralığı gösterilir.

C) İTİRAZ

1. Madde 4'teki "un yalnız değirmenciden" kuralı erken aşamada tek noktadan boğulma (SPOF) üretir: Tek aktif oyuncu değirmenci (Yakub) çevrimdışı kaldığında, planı kırpıldığında ya da stok/çökme yaşadığında tüm fırınların (ve dolaylı olarak şehrin) un zinciri kilitlenir. Çözüm: değirmenciye öncelik ve marj avantajı ver ama şehirde en azından düşük kapasiteli bir bot/yedek öğütme kanalı veya acil buğday-kırma cezası bırak.
2. Madde 3'teki `ara <kişi>` (bildiğin son yerine gider) kuralı bilgi sızıntısı ve hayalet takip yaratır: Oyuncuların birbirini bilmediği bir oyunda "son görülen yer"e kör yürümek, kişi o saatte handa/bağda değilse boşa tur yakar ve H6 (aynı yerde olma şartı) sorununu yalnızca geciktirir. Bunun yerine çarşıda/handa "haber sor" veya öneriye "randevu/yer notu" eklemek daha tutarlı.

D) SIRALAMA

Öncelik sırası: 1 → 4 → 2 → 3 → 5. Gerekçe: Önce motorun çökmesini, sessiz başarısızlıkları ve tek oyuncunun şehri aç bırakmasını kapatmadan (1 ve 4) görünürlük (2), meslek derinliği (3) ve sosyal komutlar (5) yalnızca daha gürültülü hata üretir.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin ama ekran/plan içinde ikinci yetişkinin adı ve tek satırlık "hane içi görevi" (ör. su taşıma, un eleme, çocuk gözetimi) açıkça görünsün.

F) EKSİK OLAN TEK ŞEY

Değirmenci Yakub'un gözünden en çok eksik olan şey: değirmenin kendi fiziksel varlığı ve "öğütme karşılığı pay" (ör. çuvaldan %10 un/kepek) kurabilme imkânı — aksi halde değirmenci tüccar/hamal kopyası gibi kalıyor.

### Google AI Studio — Fırıncı Yusuf

AI Studio "geçici sohbet" (Temporary chat) kipinde çalıştığı için 1. turun tam metni sayfada artık yok. Aşağıdaki metin, o sırada cevaptan çıkardığım notların düzgün cümlelere çevrilmiş hâlidir; AI Studio'nun kendi kelimeleri değildir, içerik ve sıralama aynıdır. Tırnak içindeki örnek ekran satırları cevabın kendisinden alınmıştır.

A) GELİŞTİRME ÖNERİLERİ

1. Fırın ve değirmen tam olarak oyuncunun kontrolüne geçsin (`pişir N`, `fiyat`, stok, haneye ayırma); 100 pulluk yedek fiyat kalksın, yerine maliyet tabanlı fiyat gelsin — H1, H2 — etki: yüksek — maliyet: orta
2. Müşteri bütün açık tezgâhları fiyata göre tarasın; boş ya da pahalı bulunan her fırına ve bot fırınlara arz sinyali gitsin — H7, H1 — etki: yüksek — maliyet: orta
3. İki ekmek komutu tek yapıya insin ve her başarısızlıkta "olmadı: neden" zorunlu olsun — H4, B5/B6 — etki: yüksek — maliyet: düşük
4. Ekrana işyeri stoğu, görülen fiyatlar, mal kataloğu ve komutların tur maliyeti gelsin — B1, B2, B5/B6, H2 — etki: yüksek — maliyet: düşük
5. Öneri kabulü yer şartından ayrılsın: han ya da çarşıdaki kayıt kutusuyla eşzamansız işlesin — H6 — etki: yüksek — maliyet: orta
6. `öner`, `reddet`, karşı teklif ve düzenli teslimat sözü eklensin — İSTEDİM — etki: yüksek — maliyet: orta
7. Un arzı tek oyuncuya bağlanmasın: bir iki bot değirmenci ya da taban fiyatlı bir buğday/un piyasası olsun — etki: yüksek — maliyet: düşük
8. Otomatik işlemler adıyla yazılsın; tezgâhın ne zamana kadar açık kaldığı kuralı netleşsin — H5, B1 — etki: orta — maliyet: düşük
9. Güne sığan turlar çalıştırılsın, taşanlar saat çizelgesiyle bildirilsin — B1 — etki: orta — maliyet: düşük
10. İkinci yetişkine günde tek bir yardımcı görev verilebilsin (`eş tezgâha bak / alışveriş / odun / ev`) — B4 — etki: orta — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

**H1/H2:** Fırının otomatik işleyişi kapanır; fırıncı `pişir N` ve `eve ayır N` komutlarıyla çalışır. `tezgah aç <mal> [fiyat]` fiyatı bilinmeyen malı satışa koymaz ya da son fiyatı kullanır. Ekranda "Fırın: un 2, odun 1, ekmek 35 (12 pul)" ve "tezgâh açıldı… (sen ayrılana kadar açık)" gibi satırlar görünür.

**H4:** `ekmek al` makrosu kaldırılır, katık için `al katık N` kullanılır. Başarısızlıkta oyuncu "ekmek alamadın (açık tezgâh yoktu / en ucuz 100 pul, bütçeni aştı); katık alındı" gibi bir açıklama görür.

**H6:** Öneri karşı tarafın gelen kutusuna düşer; kabul ve ret yer şartı olmadan yapılır, teslim ertesi gündür. Sabah ekranında "Gelen Öneriler: [#4] İlyas — 1 yün, 20 peşin, ertesi gün teslim" gibi bir satır çıkar.

**H7:** Boş bulunan fırına "mal kalmadı", bütçenin üstünde bulunan fırına "pahalı" kaydı düşer; hiç açık tezgâh yoksa bot fırınlara "ekmek açığı" sinyali gider. Fırıncı sabah "14 müşteri bulamadı, 8 pahalı buldu" gibi bir rapor görür.

**B1/B2/B5/B6:** Komutların tur maliyetleri tek satırda gösterilir; "Bildiklerin"e birim fiyat yazılır; geçerli malların listesi verilir, katalog dışı bir mal istenirse "böyle bir mal yok" denir.

C) İTİRAZ

1. "Un yalnız değirmenciden" kuralı tasarımcının kendi ilkesiyle çelişir; bir iki bot değirmen ya da taban fiyatlı un şarttır.
2. `ara` komutu ile yer şartı birlikte, eşzamanlı oynanan bir oyunda zaman yakar; bunun yerine soruşturup mesaj bırakma ya da han/çarşı buluşma noktası olmalıdır.
3. `ekmek al` yamanmamalı, kaldırılmalı; tek `al <mal> N` düzenine geçilmeli.

D) SIRALAMA

1 → 2 → 4 → 3 → 5.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin; ikinci yetişkin günde tek bir yardımcı görev alsın.

F) YUSUF'UN GÖZÜNDEN EN ÇOK EKSİK

Fırına gerçekten sahip olamamak: "35 somunum varken soframa 4 ekmek koyamadım; usta değil seyirci kaldım."

### Grok — Köylü İlyas

A) GELİŞTİRME ÖNERİLERİ

1. Hiçbir komut sessizce başarısız olmasın; her reddin açık nedeni yazılsın — H1/H4/B5 — etki: yüksek — maliyet: düşük
2. Fırın ve değirmen stok/girdi/fiyat/üretim satırları oyuncuya görünsün ve komutlarla yönetilsin — H2 — etki: yüksek — maliyet: orta
3. Plan yazılırken her komutun tahmini tur/saat maliyeti gösterilsin; sığmayanlar atılıp bildirilsin — B1 — etki: yüksek — maliyet: düşük
4. Görülen her tezgâh/fiyat "Bildiklerin"e otomatik yazılsın — B2 — etki: yüksek — maliyet: düşük
5. `öner <kişi> <tür> …` ve `ara <kişi>` komutları eklensin — İSTEDİM (sosyal) — etki: yüksek — maliyet: orta
6. Ekmek alımında `ekmek al` ile `al ekmek N` tek yola indirilsin, stok/fiyat kontrolü net olsun — H4 — etki: yüksek — maliyet: düşük
7. Otomatik işlemler (ham deri, un satışı, odun toplama vb.) "Dün"de isimle listelensin — H5 — etki: orta — maliyet: düşük
8. Doymayan şehir ertesi gün tüm fırınlara "boş/pahalı" sinyali göndersin — H7 — etki: yüksek — maliyet: orta
9. Mal kataloğu + "bulunamadı / stok yok / fiyat bilmiyorsun" ayrımı — B5/B6 — etki: orta — maliyet: düşük
10. Veresiye/söz şartları (peşin, teslimde, faiz) ekranda görünsün — İSTEDİM — etki: orta — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

- **H1:** `tezgah aç ekmek` fırının günlük üretim teklifini ezmesin. Fırıncı yalnızca `fiyat ekmek N` veya `pişir N` yazabilsin. Oyuncu ekranında "bugünkü teklif: X somun × Y pul" görsün; yanlış komut "olmadı: fırın stokunu bozmaz, fiyat komutu kullan" desin.
- **H2:** Fırıncı/değirmenci ekranına kalıcı blok ekle: "İşyeri: Fırın · Un: 40 · Odun: 12 · Alet: sağlam · Bugün pişirilebilir: 35". Komutlar bu stoktan düşsün.
- **H4:** Tek komut kalsın: `al ekmek N`. Başarısızsa "olmadı: stok yok / para yetmedi / fırın kapalı / fiyat 100 pul (çok pahalı)" diye açık metin dönsün. `ekmek al` eski kısayol olarak aynı mantığa yönlendirilsin.
- **H6 + B1:** Her oyuncunun son bilinen konumu "Bildiklerin"de görünsün (ör. "Vartan: çarşı, 14:00"). `kabul` veya `öner` aynı yerde değilse "olmadı: Vartan handa, sen çarşıdasın" desin. Plan satırında her komutun yanında [tur 3 / ~09:00] gibi saat tahmini çıksın.
- **H7:** Müşteri "eli boş" veya "pahalı buldum" kaydı bıraktığında sinyal tüm fırınlara gitsin. Ertesi gün bot fırınlar + oyuncu fırını arzı otomatik %20–40 artırsın; fiyat rekabeti görülsün.

C) İTİRAZ

Madde 4'teki "rakip fırıncı Bedros aynı komutlarla oynar" yeterli değil. Bedros'un fiyatını yalnız "gördüysen veya duyduysan" bilmek, bilgi asimetrisini korur ama H7'yi zayıf bırakır: şehir doymadığında Bedros'un da arz artırması gerekir. Aksi halde tek oyuncu fırını hâlâ şehrin ekmek arzını tek başına bozabilir. Bedros'un stok ve fiyat tepkisi de otomatik ve görünür olmalı.

D) SIRALAMA

1 → 2 → 4 → 3 → 5. Önce sessiz başarısızlıkları ve görünürlüğü düzelt (oyuncu ne olduğunu anlasın), sonra meslek kontrolünü ver, en son sosyal katmanı ekle; aksi halde yeni komutlar da aynı karanlıkta kaybolur.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin; ikinci yetişkin "işgücü havuzu" olarak görünsün (işçi olarak kullan / evde bırak), ayrı plan karmaşası yaratmasın.

F) İLYAS'IN GÖZÜNDEN EN ÇOK EKSİK

Fiyatların ve stokların görünmemesi; neyin satıldığını, neyin kaç pul olduğunu bilmeden pazarlık ve plan yapmak imkânsız.

### gpt-oss — Saraç Vartan

(gpt-oss revizyon turuna rol olarak çağrılmadı; yalnız bu turda cevabı var.)

A) GELİŞTİRME ÖNERİLERİ

1. Tekrar eden "sessiz boş dönüş" hatasını (H1, H4) komut yanıtına "neden alınmadı" mesajı ekleyerek gider — etki: yüksek — maliyet: düşük
2. Fırın ve değirmen ekranındaki eksik iş/yetenek/stoğu (H2) oyuncuya otomatik bir "iş yok/stoğu 0" göstergesi ekleyerek çöz — etki: yüksek — maliyet: orta
3. "Öneri kabulü aynı yerde olmalı" kuralını (H6) `konum göster` komutuyla destekleyerek, kabul öncesi oyuncuya konum bilgisi verir — etki: yüksek — maliyet: orta
4. Tur-saat göstergesi (B1) ve komut-saat haritası ekleyerek planın hangi turda olduğu netleştirilir — etki: yüksek — maliyet: düşük
5. Malların fiyat ve envanter listesini (B2, B5/B6) her çarşı/han ekranına yansıtmak, "bulamadın" ile "yok" ayrımını gösterir — etki: yüksek — maliyet: orta
6. Hanenin ikinci yetişkinine ayrı iş atama yeteneği (B4) eklenir; "ikinci yetişkin" seçeneği komut listesine eklenir — etki: orta — maliyet: düşük
7. Otomatik işlemler (H5) ayrı bir "otomatik günlük rapor" olarak gösterilir; oyuncular bunları kapatabilir/azaltabilir — etki: orta — maliyet: düşük
8. Fırın ve değirmen fiyat kontrol mekaniği (H7) eklenir; "pahalı fırın" uyarısı ve alternatif fırın önerisi görünür — etki: orta — maliyet: düşük
9. `öner <kişi> <sipariş/onarım/satış> …` ve `ara <kişi>` sosyal komutları (3) eklenir; oyuncular doğrudan istek ve konum sorgulayabilir — etki: yüksek — maliyet: orta
10. "İkinci yetişkin ayrı plan mı?" sorusuna yanıt olarak "hanenin yönetim modu" seçeneği (tek/çok oyunculu) eklenir — etki: düşük — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

- **H1 / H4:** `ekmek al` komutunun iki varyantını (sessiz ve miktarlı) ayırıp, başarılı/başarısız sonuçta "Alındı / Yetersiz pul / Katık alındı" mesajı gösterilir. Böylece oyuncu neden ekmek alamadığını anlar.
- **H2:** Fırın ve değirmen ekranına "İş: none", "Girdi: 0", "Stok: 0" satırları eklenir; ayrıca "Bu tesis otomatik çalışıyor, manuel müdahale gerekmez" uyarısı görünür.
- **H6:** `konum göster` komutunu ekleyerek, bir oyuncunun bulunduğu haneyi diğerine bildirir; `kabul <no>` önce otomatik konum kontrolü yapar, eşleşmezse "Karşı taraf aynı yerde değil" uyarısı verir.
- **B1:** Her turda "Saat X: Y" göstergesi ve "Plan-satırı Z-tur" etiketi eklenir; sığmayan komut "plan çok uzun, son komut atlandı" mesajı ile bildirilir, böylece oyuncular planlarını yeniden düzenleyebilir.

C) İTİRAZ

Tasarımcının önerdiği "paketin 1–5 maddesini uygulamak" önerisi eksik; özellikle H7 çözümü eksik, çünkü fırın fiyatlarının yalnızca tek fırın üzerinden kontrol edilmesi şehir genelinde fiyat dengelemesi sağlamaz. Sadece fiyat görüntüsü eklemek, fiyat rekabeti ve arz-talep mekanizmasını iyileştirmez; bu, hâlâ tek fiyatlı bir ekmek krizine yol açar.

D) SIRALAMA

1. H1/H4 düzeltmesi – Çünkü temel bir "neden alınmadı" eksikliği tüm ekonomik akışı bozar.
2. Tur-saat ve plan görünürlüğü (B1) – Oyuncuların planlarını kontrol etmesi ve zamanlamayı anlaması kritiktir.
3. Konum göster ve kabul (H6) – İş/onarım tekliflerinin gerçekleşmesi için temel koordinasyon sağlar.
4. Fırın/değirmen eksik ekran (H2) – Oyuncuların bu tesislerde pasif kalmasını önler, aktif katılımı artırır.
5. Fiyat ve envanter listesi (B2/B5/B6) – Piyasa şeffaflığı ve pazarlık isteklerini destekler.

E) İKİNCİ YETİŞKİN

İkinci yetişkin ayrı bir plan almalı; bu, hane içi iş dağılımını dengeler ve yetişkinlerin aynı anda iki işi yürütmesini mümkün kılar.

F) EN ÇOK EKSİK ŞEY

Şeffaf ve anlık fiyat-stok-konum bilgisi – oyuncuların nerede ne satıldığını, fiyatları ve kendi konumlarını bilebilmesi olmadan "dolu dolu" bir yaşam ve ticaret mümkün değil.

### Mistral — Hamal Hasan

A) GELİŞTİRME ÖNERİLERİ

1. H1/H4 Düzeltme: Komutların sessizce başarısız olmaması — "olmadı: [sebep]" mesajı ekle (H1, H4, B5) — etki: yüksek / maliyet: düşük
2. Fiyat ve mal listesi arayüzü — Her tezgâhta fiyatlı mal listesi, "Bildiklerin"de fiyatlar (B2, B5) — etki: yüksek / maliyet: orta
3. Planlama iyileştirmesi — Hangi komutun hangi saatte çalışacağı, sığmayan komutların bildirilmesi (B1) — etki: yüksek / maliyet: düşük
4. Fırın/değirmen oyuncu kontrolüne geçiş — `pişir N`, `fiyat <mal> N` komutları, rakip fırıncı "Bedros" (H2, B2) — etki: yüksek / maliyet: yüksek
5. Sosyal komutlar genişletmesi — `ara <kişi>`, `öner <kişi> <sipariş>`, `reddet <no>` (İSTEDİM: pazarlık, yer bulma) — etki: yüksek / maliyet: orta
6. Otomatik işlemlerin görünürlüğü — "Dün"de adlarıyla kayıt (H5) — etki: orta / maliyet: düşük
7. Veresiye koşullarının netleştirilmesi — Hangi mallarda veresiye mümkün, komisyon oranları (İSTEDİM: düzenli anlaşmalar) — etki: orta / maliyet: düşük
8. İkinci yetişkinin ayrı planlama opsiyonu — Haneye ikinci yetişkin eklenmesi (B4, İSTEDİM: ikinci yetişkine iş verme) — etki: orta / maliyet: orta
9. Pazar dinamikleri iyileştirmesi — Doymayan şehirde fırınların ertesi gün arzı artırması (H7) — etki: yüksek / maliyet: düşük
10. Ekranda fırın/değirmen stoğu ve girdileri — Stoktaki un, ekmek, ham deri vb. görünürlük (H2) — etki: yüksek / maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 (Fırıncı `tezgah aç` fiyatı ezmesi).** Çözüm: Fırıncı `tezgah aç ekmek` komutunu verdiğinde, sistem önce fırının mevcut stokunu ve girdilerini kontrol eder. Eğer stok yeterliyse, fiyatı elle ayarlamasına izin verir (`fiyat ekmek 100` gibi). Aksi takdirde varsayılan fiyatı kullanır. Oyuncuya "fırın stok: 35 ekmek, fiyat: 100 pul" şeklinde geri bildirim verir. Oyuncu görecek: Fırının mevcut stoku ve fiyatı, elle müdahale imkânı.

**H4 (`ekmek al` komutunun sessizce yalnız katık vermesi).** Çözüm: `ekmek al` komutu her zaman `ekmek al [adet]` olarak çalışır. Eğer adet belirtilmezse varsayılan 1 olarak kabul edilir. Sistem, "ekmek bulunamadı" ya da "fırın stokta değil" gibi net hata mesajları verir. Oyuncu görecek: Hata mesajı ve alternatif fırınlar listesi.

**B2 (Fiyatların görünürlüğü eksikliği).** Çözüm: Her tezgâhta satılan malların fiyatları, mal adıyla birlikte listelenir. Örneğin:

```
Çarşı · Peynir Tezgâhı
- Peynir (100 pul/kg)
- Zeytin (50 pul/kg)
```

Oyuncu görecek: Açık fiyat listesi, pazarlık imkânı.

**H6 (Öneri kabulünde "aynı yerde olma" şartı).** Çözüm: `ara <kişi>` komutu eklenir. Oyuncu, `ara Saraç Vartan` dediğinde, sistem son bilinen konumuna götürür (örneğin "Saraç Vartan son görüldü: Saraç Çarşısı"). Öneri kabulünde de "yakınında mısın?" şeklinde basit bir mesajla onay alır. Oyuncu görecek: Kişinin son konumu, yakınlık onayı.

C) İTİRAZ

Tasarımcının önerisinde eksik: Fırın ve değirmenin oyuncuya geçmesi (4. madde) konusunda, rakip fırıncı "Bedros"un nasıl yönetileceği net değil. Bedros'un da aynı komutları kullanması, fiyat savaşlarına yol açabilir. Önerilen sistemde, Bedros'un fiyatları gizli tutulmalı ya da yalnızca duyum yoluyla öğrenilebilmeli. Aksi takdirde, fiyat manipülasyonu ve haksız rekabet oluşur.

D) SIRALAMA

1. H1/H4 Düzeltme — Fiyat manipülasyonu ve sessiz başarısızlıklar oyunun temelini sarsıyor.
2. Fiyat ve mal listesi arayüzü — Fiyatlar olmadan pazarlık ve planlama imkânsız.
3. Fırın/değirmen oyuncu kontrolü — Otomatik işlemler oyuncuyu oyundan koparıyor.
4. Sosyal komutlar genişletmesi — İletişim eksikliği, oyuncuların birbirini bulmasını zorlaştırıyor.
5. Pazar dinamikleri iyileştirmesi — Şehrin doymaması, fırınların kapanmasına yol açabilir.

E) İKİNCİ YETİŞKİN

Ayrı planlama — İkinci yetişkinin ayrı bir planlama aracı olması, hanenin verimliliğini artırır. Örneğin, hamal Hasan'ın hanesinde eşi de hamallık yapabilir ve farklı saatlerde çalışabilir.

F) HAMAL HASAN'IN GÖZÜNDEN EN BÜYÜK EKSİK

Düzenli gelir kaynağı — Hamallık dışında, hanenin geçimini sağlayacak başka bir iş ya da anlaşma (örneğin, Meryem'le düzenli ekmek anlaşması) olmalı. Aksi takdirde, kese sürekli daralıyor ve hayatta kalmak zorlaşıyor.

## 2. tur — rollerin revizyon cevapları

### Codex (ChatGPT) — oyun tasarımı ve sistem bütünlüğü

Codex (ChatGPT) — Oyun tasarımı ve sistem bütünlüğü

Yemin metni ekte yer almıyor. Rolüm gereği kararların oyuncuya anlamlı seçimler sunmasını, sonuçların dünya kurallarıyla tutarlı olmasını ve sistemlerin birbirini bozmamasını esas alıyorum.

A. KATKI

**1. Her ekonomik kararın izlenebilir bir sonucu olsun.**
- Ne: Komut, gerçekleşen işlem, stok değişimi, para hareketi ve başarısızlık nedeni birbirine bağlansın.
- Neden: Oyuncu yanlış kararından ders çıkarabilmeli. Motor hatasını kendi hatası sanmamalı.
- Oyuncu ne yaşar: Meryem neden ekmek alamadığını öğrenir ve ertesi gün stratejisini değiştirir.
- Bitti ölçütü: Her ekonomik işlem oyuncunun görebildiği kayıtlarla açıklanabilir. Sessiz başarısızlık sıfırdır.

**2. Mesleklerin birbirine ihtiyaç duyduğu bir ekonomi kurulsun.**
- Ne: Üretici, aracı ve tüketici arasında oyuncunun kurabileceği sipariş, avans, veresiye ve teslim ilişkileri oluşturulsun.
- Neden: Mesleklerin değeri birbirlerine sağladıkları imkânlardan doğar.
- Oyuncu ne yaşar: İlyas yün sağlar, Hatice ip eğirir, Meryem sermaye koyar ve satış riskini üstlenir. Taraflardan biri anlaşmayı bozabilir.
- Bitti ölçütü: Üç ayrı hane, oyuncuların başlattığı bir üretim ve satış zincirini dışarıdan müdahale olmadan tamamlayabilir.

**3. Piyasa tepki versin, kıtlık mümkün kalsın.**
- Ne: Karşılanmamış ihtiyaç, ödeme gücü, fiyat ve stok ayrı kaydedilsin. Üreticiler bunlara göre karar versin.
- Neden: Açlık her zaman üretim yetersizliğinden kaynaklanmaz.
- Oyuncu ne yaşar: Yusuf fiyatı yüksek tutarsa rakibi müşteri kazanır. Şehirde un gerçekten tükenirse ikisi de zorlanır.
- Bitti ölçütü: Pahalılık, yoksulluk ve gerçek mal kıtlığı senaryoları üç farklı ekonomik tepki üretir. Sistem karşılıksız mal yaratmaz.

**4. Tarihsel olayların içinde kişisel kader alanı açılsın.**
- Ne: Her tarihsel olay için sabit olgular, belirsiz ayrıntılar ve oyuncunun değiştirebileceği sonuçlar ayrı tanımlansın.
- Neden: Tarihsel sadakat ile oyuncunun iradesi birlikte korunabilir.
- Oyuncu ne yaşar: İsyanı engelleyemese bile ailesini kaçırabilir, komşusunu saklayabilir, taraf değiştirebilir veya fırsatçılık yapabilir.
- Bitti ölçütü: Aynı tarihsel olay iki farklı oyun geçmişinde aynı tarihsel ana sonuca, farklı ve açıklanabilir hane sonuçlarına ulaşır.

**5. Hane yönetiminde yetki ve sorumluluk açık olsun.**
- Ne: Her hane üyesinin zamanı, görevi ve ortak kaynakları kullanma yetkisi tanımlansın. Kâhya da bu kurallara bağlansın.
- Neden: T8 ve T9 birlikte uygulanınca aynı keseyi harcayan birden fazla karar verici ortaya çıkacak.
- Oyuncu ne yaşar: Meryem ticaret yaparken diğer yetişkin odun toplar. Kâhya kendisine ayrılan bütçeyi aşamaz.
- Bitti ölçütü: İki oyuncu ve bir bot aynı hanede eşzamanlı karar verdiğinde para, mal ve emek iki kez kullanılamaz.

B. İTİRAZ

**1. T2 ve T4 — Yeni fırıncı eklemek için henüz kanıt yok.** Kanıt: Şehirde zaten dört fırın var. İlk açlık krizinde Yusuf'un 35 somunu satılmadan duruyordu. Alım komutu da bazı hanelerde çalışmadı. Beşinci fırıncı eklemek mevcut hataları örtebilir. Önce dört fırınla fiyatlandırma, müşteri geçişi ve talep tepkisi düzeltilmeli. Gerçek kapasite açığı ölçülürse yeni fırın yatırımı anlam kazanır.

**2. T5 — Nüfus oranları mesleklerin kalıcı dağılımını belirlememeli.** Kanıt: İlk iki günde iki değirmen bulunduğu belirtilmesine rağmen fırıncının un tedariki yönetilemiyor. Hatice yün, Vartan deri bulamıyor. Meslek sayısı tek başına erişilebilir arzı açıklamıyor. Oranlar başlangıç dünyasını kurmak için kullanılabilir. Sonraki büyümede kazanç, işsizlik, karşılanmayan talep, sermaye ve mesleğe giriş engelleri belirleyici olmalı. Aksi hâlde oyuncuların ekonomik kararları şehir yapısını değiştiremez.

**3. T7 — Kaynakta bilinmeyen isyan başlatıcısına zorunlu eylem yüklenmesine karşıyım.** Kanıt: İlk gün üç hane sistem hataları yüzünden aç kaldı. Açlık mutsuzluğu etkiliyorsa motor hatası ileride bir haneyi zorunlu isyancıya dönüştürebilir. Üstelik tarihsel kaynak o kişinin kim olduğunu söylemiyor. Tarihsel isyan belirtilen tarihte başlasın. Uygun hanelere önceden örgütlenme, destekleme veya uzak durma fırsatı verilsin. Kimse başlatıcılığı üstlenmezse olay, kimliği tarihsel olarak bilinmeyen bir topluluk üzerinden başlasın. Oyuncunun hanesine işlemediği bir siyasi fiil ve onun cezası yüklenmesin.

C. BİR HAFTALIK REVİZYON (öncelik sırasıyla)

| Sıra | İş | Kabul ölçütü |
|---|---|---|
| 1 | Ekmek alımı, tezgâh fiyatı ve hata izolasyonu | İlk iki günün hatalı senaryoları aynı tohumla yeniden çalıştırıldığında hatalar tekrarlanmıyor. |
| 2 | Komut sonuçları ve otomatik işlem dökümü | Her başarısızlığın nedeni, her otomatik işlemin kaynağı ve bedeli görülebiliyor. |
| 3 | Plan önizlemesi, saatler, fiyat hafızası ve mal kataloğu | Oyuncu planın sığıp sığmadığını göndermeden biliyor. Var olmayan mal ile bulunamayan mal ayrılıyor. |
| 4 | Fırın ve değirmenin oyuncuya açılması | Yusuf ve Yakub üretim miktarını, satış fiyatını ve stok kullanımını yönetebiliyor. Botlar aynı işlem kurallarına tabi. |
| 5 | Talep defteri ve üretici tepkisi | Pahalı fırın, boş fırın ve parasız müşteri ayrı sonuçlar doğuruyor. Tek ihtiyaç tekrar tekrar sayılmıyor. |
| 6 | Asgari söz sistemi | Oyuncu teklif verebiliyor, reddedebiliyor, karşı teklif sunabiliyor, avans ödeyebiliyor ve teslimatı tamamlayabiliyor. |
| 7 | Sekiz haneli yeniden oynatma ve ekonomik tutarlılık sınaması | Aynı başlangıç ve aynı kararlar aynı sonucu üretiyor. Eşzamanlı alımlarda stok çoğalmıyor, keseler ve borçlar açıklanabiliyor. |

Bu haftaya girmemeli:
- Yeni fırın ve değirmen eklenmesi, kapsamlı meslek oranlaması.
- İkinci yetişkinin tam görev sistemi ve çok oyunculu hane yönetimi. Şimdilik üyeler görünür olsun.
- Düzenli sözleşmelerin gelişmiş türleri, ortaklık ve komisyon muhasebesi.
- Kâhya devri, uzun süreli yokluk, susuzluk ve göç.
- Sunucular arası ekonomi, savaş ve tarihsel olay motoru.

T3 kapsamındaki tarih araştırması paralel yürüyebilir. Sonuçlanmadan vakıf, su hakkı ve değirmen izni hakkında kesin mekanikler kodlanmamalı. Gelecekteki göç ve ortak hane yönetimi için ise bugünden kalıcı kişi, hane, varlık ve işlem kimlikleri korunmalı.

Kapsam kararı: Süre daralırsa altıncı maddedeki söz türlerini azaltırım. İlk beş maddeyi veya son sınamayı çıkarmam.

D. TEK CÜMLE

Yedinci gün sekiz oyuncunun da kendi kararlarıyla değiştirdiği bir hayatı, en az bir başka haneyle kurduğu sonuç doğuran bir ilişkiyi ve kazancının, kaybının ya da açlığının nedenini anlatabildiği, motor hatalarının kimsenin kaderini belirlemediği bir Kayseri görmeliyiz.

### Kimi — yapısal eleştirmen

A) Katkı — hane/soy/ilişki/yüz bakışından 5 öneri

1. **Söz defteri + kırılan yüz.** Ne: her hanenin açık ve kapanan sözlerinin kaydı; ihlal ertesi gün en az bir yabancı hanede dedikodu olarak belirir, üç ihlalde "sözü tutulmaz" damgası ve veresiyenin kapanması. Neden: iki günde hiç söz kırılmadı, çünkü söz hiç kurulamadı; "ilişki kuramamak" en çok eksik bulunan şey (3 oy). Oyuncu ne yaşar: kapısını çalan alacaklının yüzüne bakmak; alışverişin fiyatından önce gelen itibar. Bitti ölçütü: bir ihlal, üçüncü bir hanenin ağzından duyulup bir fiyatı ya da teklifi gerçekten değiştirdiği gün.
2. **Uzaktan öneri + haber bırakma.** Ne: öneri her zaman ulaşır, kabul/teslim yalnızca handa olur; "İlyas'a de ki..." yazılabilir. Neden: Meryem'in siparişi uzaktan ulaştı ve çalıştı; Vartan'ın evden kabulü "aynı yerde değilsiniz" ile çöktü (H6) — aynı mekaniğin iki yüzü. Oyuncu ne yaşar: Hatice'nin İlyas'a veresiye yün + komisyonlu ip önerisi asıl oyun konusu olur. Bitti ölçütü: hiçbir öneri "karşı taraf orada değildi" için ölü doğmadan en az bir kez el değiştirmişse.
3. **Düzenli anlaşma komutu.** Ne: `anlaş <kişi> <mal> <adet> <fiyat> <gün sayısı> [avans]`; ihlal söz defterine düşer. Neden: oyuncular dört kez ayrı ayrı istedi (Meryem–Yusuf sabah ekmek, Hatice–İlyas, Mihran–Vartan, İlyas–Yusuf). Bitti ölçütü: en az bir anlaşma hafta boyunca erteleme olmadan işler ve gündelik komut ihtiyacını azaltırsa.
4. **İkinci yetişkin = hane ilişki ajanı.** Ne: tek plan içinde günlük görev; dışarıdayken haber ve komşuluk bağını o kurar. Neden: B4'teki görünmez yetişkin asıl sorun, plan ikiye bölünmeli değil (6/8 tek plan dedi). Bitti ölçütü: ikinci yetişkin tek başına en az bir söz ilişkisi kurmuşsa.
5. **Çarşıda duranlar listesi.** Ne: bir tezgâh görüldüğünde yanındaki kişi de Bildiklerin'e düşer ("Yusuf'un tezgâhında Meryem bekliyordu"). Neden: ilişki, satıştan önce kurulur; ayrıca T7'nin isyan kıvılcımı oyuncuya görünür hale gelir. Bitti ölçütü: bir oyuncu, görmediği bir buluşmayı sadece izleyerek araya girebildiyse.

B) İtirazlar

- **T7'ye itiraz (gizli başlatıcı ölçüsü).** İki günlük veride hiçbir hane mutsuzluktan değil, sessiz hatalardan (H1, H4) bataklığa saplandı; asıl kıvılcım taşıyan Yusuf üç kez üst üste aynı tezgâhı açtı — tekrar, gizli sayıdan daha dürüst bir öfke ölçüsü. Gizli mutsuzluk sayısı ne denetlenir ne itiraz edilir; başlatıcıyı gözlemlenebilir olaylar seçsin: satamama, eli boş dönme, kırılan söz.
- **T3'e kısmi itiraz (araştırma ertelemesi riski).** "Kapsamlı araştırılmalı" cümlesi Yakub'un üçüncü hafta da seyirci kalmasının kapısını açar. Vakıf/su hakkı detayı ertelenebilir; asgari düzeltme bu haftaya girmeli: değirmenin stok/fiyat ekranı + bot değirmen tabanı.
- **T2'nin yetersizliğine itiraz.** H7 kanıtladı: sinyal tek fırına gidiyor, o pahalıysa hiçbir fırın duymuyor. "Daha fazla üretim" kararı sinyal mekanizmasını çözmez; şehir talep defteri (A-öneri değil, temel şart) olmadan T2 kâğıt üstünde kalır.

C) Bir haftalık revizyon (sıralı)

1. H1 + H4 düzeltme; hiçbir komut sessiz boş dönmez ("olmadı: neden") — gün 1–2.
2. Plan önizleme, tur = saat birleşimi, görülen fiyatın Bildiklerin'e düşmesi — gün 2–3.
3. Öneri akışı: öner, reddet, karşı teklif, haber bırakma; kabul/teslim handa — gün 3–4.
4. Söz defteri + dedikodu yayılımı — gün 4–5.
5. Düzenli anlaşma komutu — gün 5–6.
6. İkinci yetişkin görev + çarşıda duranlar — gün 5–6.
7. Fırın/değirmen oyuncuya (pişir/öğüt/stok) + bot değirmen tabanı + sabah talep raporu — gün 6–7.

Ertelenmeli: T3'ün vakıf/su hakkı derinliği, T6 sunucu vizyonu, tam pazarlık motoru (önce karşı teklifle yetinsin), kayıt defterinin çarşı geneline taşınması.

D) Tek cümle

[7.] günde: en az üç düzenli anlaşma dönerken bir hane borç batağında olsun, bir söz ihlali dedikoduyla üçüncü haneye ulaşmış olsun, fırıncı ve değirmenci kendi işinin başında olsun ve ekranda tek bir sessiz başarısızlık olmasın.

### Gemini — mimari ve kapsam hakemi

Gemini — Mimari ve Kapsam Hakemi. **Yeminim:** kapsamı şişirmeden, gizli yan etkileri saklamadan ve sunucuyu çökerten sözleşmeleri onaylamadan gerçeği söylemek.

A. Katkı

1. **Tek kaynaklı Defter ve kasa şeması.** Ne: mal adı, aktör ve "olmadı: neden" alanlarını zorunlu kılan tek bir kayıt/olay sözleşmesi. Neden: H1, H3, H4 ve H5 aynı kök hatadan (boş/örtük alanların geçerli sayılması) besleniyor. Oyuncu ne yaşar: kasa satırında "neden bu para girdi/çıktı" sorusunun yanıtını net görür. Bitti ölçütü: null mal kaydı ve sessiz başarısızlık içeren deterministik tohum testleri sıfır hata verir.
2. **Sınırda kesilen (sondan kırpan) plan derleyicisi.** Ne: 12 turu aşan planı reddetmek yerine yürütülen son turu ve atlanan komutları raporlayan derleyici. Neden: ilk gün 5/8 oyuncunun çarpması toptan ret yüzündendi. Oyuncu ne yaşar: hangi komutun hangi saatte düştüğünü bilerek ertesi gün planını ayarlar. Bitti ölçütü: taşan planlarda 0 HTTP/sunucu hatası ve eksiksiz `atlanan_komutlar` çıktısı.
3. **Katalog meslekleri için açık iş-yeri varlığı.** Ne: fırın ve değirmeni "Dün" ve "Durum" ekranında stok, alet, kapasite ve hane-ayrımıyla açmak. Neden: iki oyuncu seyirci kaldı, arz/talep zinciri kopuk. Oyuncu ne yaşar: un çekme, pişirme ve kendi hanesine pay ayırma kararını bizzat verir. Bitti ölçütü: Yakub ve Yusuf'un en az birer manuel öğüt/pişir turunu hatasız tamamlaması.
4. **Ayrık tezgâh ve fiyat bandı koruması.** Ne: oyuncu tezgâhını şehrin baz ekmek havuzundan ayırmak, fiyat değişimini açık `fiyat` komutuna bağlamak. Neden: 100 pulluk yedek fiyat tüm şehri aç bıraktı. Oyuncu ne yaşar: pahalı koyduğu malın satılmadığını görür ama şehir çökmez. Bitti ölçütü: aşırı fiyatlı `tezgah aç` sonrası en az bir fırının baz arzının korunması.
5. **Sabit zamanlı talep defteri (gece toplama).** Ne: boş dönen veya fiyat eşiği aşan aramaları gün sonu defterinde biriktirip ertesi gün arz/üretim sınırıyla eşlemek. Neden: tek fırın bağımlılığı H7'yi doğuruyor. Oyuncu ne yaşar: "şehir bugün doymadı" sinyaliyle ertesi gün daha hareketli çarşı görür. Bitti ölçütü: 2 gün üst üste ekmek açığı veren senaryoda 3. gün üretim tavanının artması.

B. İtiraz

1. **T5'teki oran dağılımı ve 4 fırın / 2 değirmen varsayımı** (kanıt: 2 günlük veri): Kırk haneye yakın ölçekte 4 fırın ve 2 değirmen, üstelik unun değirmene/fırına bağlı olduğu bir modelde 2 günlük testte bile 3 hane aç yattı ve iki meslek oyuncusu seyirci kaldı. Kapsam önce tek zincirin darboğazını (girdi-çıktı-fiyat) doğrulamalı; ölçek çarpanı henüz test edilmedi.
2. **T6/T7/T8/T9'un çekirdek motorla aynı katmana erken bağlanması** (kanıt: H3, B1, H5): Sunucu null mal kaydında düşerken, kâhya ölümü, göç, çok oyunculu hane ve "en mutsuz hane isyan başlatır" gibi çapraz kurallar kapsam kayması (scope creep) üretir. Tarihî olay tetikleyicisi görünür metrikler yerine gizli duruma dayanırsa deterministik yeniden kurulum (aynı tohum) denetlenemez hale gelir.
3. **Birleşik önerideki "söz uzaktan, teslim yerinde" + "haber bırakma"nın ilk haftaya girmesi** (kanıt: H6): Konum ve zamanlama doğrulanmadan uzaktan sözleşme, kilitlenme/iptal ve çift-harcama yarış koşullarını erken getirir. Önce aynı mekânda çalışan tekil öneri/kabul kararlılığı sağlanmalı.

C. Bir haftalık revizyon

1. H1 ve H3 yamaları: ayrık tezgâh, fiyat koruması, null-safe kayıt ve regresyon tohum testleri.
2. H4 birleşmesi: `ekmek al` / `al ekmek N` tek yol, zorunlu "olmadı: neden".
3. H5 görünürlüğü: otomatik işlemlerin (değirmen, deri, odun, fırın girdisi) "Dün"de aktör ve neden ile yazılması.
4. B1 ve B2/B5: plan kırpma + tur/saat önizlemesi, katalog listesi, görülen fiyat.
5. H2 ilk adımı: fırın ve değirmene stok, alet ve pişir/öğüt + hane payı.
6. H7 talep defteri: gece sonu açık sayacı ve girdi/kâr sınırlı üretim tepkisi.
7. İkinci yetişkin (tek plan, günlük görev satırı) ve temel öner/reddet.

Ertelenecekler: T6 çok-sunuculu göç/Travian katmanı, T7 isyan/azil motoru, T8 kâhya ölümü/devri, T9 aynı hanede çoklu insan oyuncu, pazarlık/karşı-teklif ağacı ve susuzluk simülasyonu.

D. Tek cümle

[7.] günde sunucunun hiç çökmediğini, her başarısız komutun gerekçesini yazdığını, fırın ve değirmenin kendi stok/fiyatıyla çalıştığını ve şehrin tek bir hatalı tezgâh yüzünden toplu açlığa sürüklenmediğini görmeliyiz.

### AI Studio — kural, sahte-yeşil test, muhasebe

**Yeminim:** Hiçbir komut sessizce boş dönemez, hiçbir test kırık dünyayı yeşil gösteremez, defterdeki tek bir pul ya da somun havadan doğup havaya karışamaz.

A. Katkı

**1. Tek Defter ve Korunum Değişmezi (Muhasebe Kilidi)**
- Ne: Kese, borç, kredi, hammadde (un, odun, deri, yün) ve mamullerin (ekmek, ip, koşum) tamamını Açılış + Giren − Çıkan == Kapanış korunum kuralına bağlamak; gün sonunda şehir geneli para/mal mutabakatı çalıştırmak.
- Neden: İlk iki günde görünmez otomatik alımlar (H5), fırında varken sofraya konulamayan somunlar ve mal adı eksikliğiyle sunucuyu düşüren kayıt (H3) muhasebe sınırlarının gevşekliğinden doğdu; korunum yoksa T1'deki borç ve iflas zinciri de tutmaz.
- Oyuncu ne yaşar: Kesesinden çıkan her pulun ve deposuna giren her malın hesabını açıkça görür; "param nereye gitti" belirsizliği biter.
- Bitti ölçütü: 7 günlük deterministik tohum koşusunda 40 hanenin hiçbirinde kaynaksız mal/para oluşmaması ve gün sonu mutabakat assertion'ının %100 geçmesi.

**2. Sahte-Yeşil Önleyici Davranışsal Uçtan Uca Testler**
- Ne: "Komut hata fırlatmadı" testleri yerine sonuç doğrulayan regresyon testleri eklemek (ör. `tezgah aç` fiyatı 100 pula ezmez; ucuz ekmek ve para varken hane aç yatmaz; şehir aç kalınca girdi/kâr elveren rakip fırın arzı büyütür).
- Neden: 1. ve 2. günde `ekmek al` (−8 pul katık alıp ekmeksiz dönerek) ve `tezgah aç` teknik olarak "başarılı" çalıştı ama şehir aç yattı; birim testlerin yeşil kalıp dünyanın bozulması klasik sahte-yeşil tuzağıdır.
- Oyuncu ne yaşar: Ekranda "işlem yapıldı" görünüp fiilen aç kalma ya da sıfır satışla kilitlenme yaşamaz.
- Bitti ölçütü: H1, H3, H4, H7 ve taşan plan vakalarının her biri için CI'da koşan, kasıtlı hata enjeksiyonunda kırmızıya düşen en az bir E2E testin bulunması.

**3. Tekilleştirilmiş Komut Sözleşmesi ve Sessiz Başarısızlık Yasağı**
- Ne: `ekmek al` / `al ekmek N` ikiliğini kaldırıp katık malını açık tezgâh ürününe çevirmek (`al <mal> N`); fiyat değişimini yalnız `fiyat <mal> N` komutuna ayırmak; her başarısız komuta net "Olmadı: <sebep>" dönüşü zorunlu kılmak.
- Neden: Hasan oyunda olmayan malları arayıp "satan yok" sandı, İlyas/Meryem/Mihran `ekmek al` yüzünden aç kaldı, Yusuf `tezgah aç` ile fiyatı bozdu (H1, H4, B5/B6).
- Oyuncu ne yaşar: İşlem tutmadığında "böyle mal yok", "tezgâh kapalı" veya "6 pul eksik" gibi net teşhis görür, karanlıkta deneme-yanılma yapmaz.
- Bitti ölçütü: Komut işleyicilerinde sessiz boş/kısmi dönüş sayısının sıfır olması ve katalog dışı mal testinin net hata metni döndürmesi.

**4. Deterministik Tur/Saat Bütçesi ve Plan Önizleme Doğrulaması**
- Ne: Her komutun tur süresini tek kural tablosunda sabitlemek; plan işlenirken saat pencerelerini (çarşı 6–20, han 5–20) ve 12 tur sınırını doğrulayıp güne sığmayan sondaki komutları tüm günü reddetmeden açık uyarıyla düşürmek.
- Neden: İlk gün 8 oyuncunun 5'i tur maliyetini bilmediği için 12 turu aştı (B1); belirsiz saat kuralı stratejiyi bozuyor.
- Oyuncu ne yaşar: Planının hangi saatte ne yapacağını ve kaçıncı komuttan sonrasının sığmadığını net görür.
- Bitti ölçütü: Aynı tohum ve aynı planla arka arkaya koşumda saat/konum izinin bit düzeyinde özdeş çıkması ve 13 turluk planın 12 turu işletip 13.'yü sebeple düşürmesi.

**5. T1 İflas ve T2 Arz Büyümesi İçin Girdi/Kredi Sınır Kuralları**
- Ne: Bot fırın ve değirmenlerin ertesi günkü arz artışını (T2) eldeki un/odun ve kese + kredi limiti ile sınırlamak; kredi sınırı dolunca otomatik borçlanmayı kilitleyip T1'deki sönme/kiralama/gündelikçi kuralını işletmek.
- Neden: Sınırsız veya girdisiz arz büyümesi muhasebe korunumunu bozar, kıtlığı yapay biçimde siler ve kötü yönetimin bedelini (T1) anlamsızlaştırır.
- Oyuncu ne yaşar: Kıtlık ve bolluk gerçek hammaddeyle yaşanır; iyi yöneten büyür, kötü yöneten gerçekten batar.
- Bitti ölçütü: Hiçbir botun un/odun stoku eksiye düşmeden arz artırdığını ve 0 kese + 0 kredi durumundaki fırının üretim yapamayıp söndüğünü kanıtlayan testlerin geçmesi.

B. İtiraz

**T5–T3 çelişkisi ve "tek değirmen" kapsam tuzağı.** Kanıt: T5 bugün şehirde 2 değirmen bulunduğunu yazıyor; buna karşın 2 günlük testte çarşıda hiç un satılmadı ve T3 "tek değirmen varsa ikinci değirmen için vakıf mülkü, su hakkı, izin araştırılmalı" diyor. Veri ile tasarım varsayımı çelişiyor: önce mevcut 2. değirmenin neden piyasaya un çıkarmadığı (H2/H5) düzeltilmeden bir haftalık takvime vakıf/su hakkı katmanı sokmak işi kilitler; ayrıca un yalnız tek oyuncuya (Yakub) bağlanırsa H1'deki tek nokta çöküşü bir basamak yukarı taşınır (5/8 çoğunluk itirazının işaret ettiği risk).

**T7 (Tarihsel Olay Zorunluluğu) T1 kuralını ve test edilebilirliği kırar.** Kanıt: T7 "aktör bilinmiyorsa en mutsuz ve isyan çıkarabilecek güçteki hane başlatıcı olmak zorunda, sonuç tarihe göre, merkez kadıyı bir gecede azledip idam edebilir" diyor. T1 hanenin kaderini kese → borç → kredi → girdi → ün muhasebesine bağlarken, T7'nin görünmeyen bir "mutsuzluk" ölçüsüyle oyuncuyu zorla isyana sokması veya bir gecede tüm birikimi sıfırlaması oyun içi muhasebe kurallarını geçersiz kılar; üstelik gizli ölçüye dayalı tetikleyici denetlenemez (Claude'un G5 itirazıyla paralel).

**T6 ve T8 (Travian ölçeği, sunucular arası göç, susuzlukla kâhya ölümü) erken karmaşıklık ve sahte-yeşil kaynağıdır.** Kanıt: Motor 2 günlük tek şehir testinde bile `ekmek al` katık muhasebesini (H4), mal adı olmayan kaydı (H3) ve arz sinyalini (H7) kaçırdı; susuzluk ise henüz kodda yok. Tek şehrin Defter korunumu ve 7 günlük döngüsü kanıtlanmadan sunucular arası `Defter.aktar` ve susuzluk ölüm kuralı açmak muhasebe sızıntılarını ve test borcunu büyütür.

C. Bir haftalık revizyon

1. **Kritik hatalar ve komut sözleşmesi (H1, H3, H4):** `tezgah aç`'ın fiyatı ezmesini kaldırıp fiyatı yalnız `fiyat <mal> N` komutuna bağlamak; `ekmek al` ikiliğini kaldırıp `al ekmek N` / `al katık N` (ve geçersiz malda net hata) düzenine geçmek; tüm sessiz dönüşleri "Olmadı: <sebep>" ile kapatmak.
2. **Fırın/değirmen ve görünürlük (H2, H5, B1, B2, B5/B6):** Fırın ve değirmene açık stok, `pişir N`, `öğüt N`, `eve ayır N` eklemek; gizli otomatik alımları kaldırıp/adlandırmak; ekrana görülen fiyatları, mal listesini ve tur/saat maliyetlerini (taşan son komutları düşürüp bildirerek) koymak.
3. **Piyasa tepkisi ve un güvencesi (H7 + T4 + değirmen tabanı):** Müşterilerin tüm açık ekmek tezgâhlarını taramasını sağlamak; boş/pahalı kalan fırın sinyallerini aktarmak; rakip bot fırın "Bedros" ile birlikte en az 1 bot değirmeni girdi/kâr sınırıyla çalıştırmak.
4. **Asenkron söz sistemi (H6 + Birleşik Öneri #5):** öner, reddet, karşı teklif ve uzaktan kabul mekanizmasını eklemek (teslimat/ödeme yerinde ya da han emanetiyle); kör kovalamaca yapan `ara <kişi>` yerine han/çarşıda haber bırakma ve son görülen yer bilgisini vermek.
5. **İkinci yetişkinin günlük görevi (B4):** Ayrı 12 turluk plan açmadan haneye günlük tek satırlık yardımcı görev (`eş <tezgâha bak / alışveriş / odun / ev>`) eklemek.
6. **T1 batma akışının temel zinciri:** Kese eksiye düşünce borç/kredi düşüşü ve kredi yetmeyince girdi alamama sınırını muhasebe kurallarıyla kilitlemek.
7. **Regresyon ve muhasebe mutabakat kapısı:** 2 günlük testte tespit edilen tüm hataları kapsayan E2E + gün sonu korunum testlerini koşup %100 geçmeden yeni 7 günlük haftayı başlatmamak.

Bu haftaya girmeyip ertelenmesi gerekenler: T3'teki vakıf mülkü/su hakkı/izin hukuku (şimdilik bot değirmen ve basit öğütme ücreti yeterli), T6 (Travian benzeri çoklu sunucu, savaş, `Defter.aktar`), T7 (tarihsel isyan başlatıcısı ve kadı idamı) ve T8'deki susuzluk/oyuncu devri mekanikleri.

D. Tek cümle

[7.] günün sonunda hiçbir hane parası ve şehirde ekmeği varken sessiz komut ya da fiyat hatası yüzünden aç kalmamış, defterde tek pul veya mal kaynağı belirsiz biçimde oluşmamış ve en az bir oyuncu sözleşmeyle işini büyütürken kötü yönetilen bir hane de kurallara uygun biçimde kesesinde ve kredisinde bunun bedelini görmüş olmalıdır.

### Grok — serbest oyuncu (sıkıcılık ve istismar)

A. Katkı

1. **Görünen risk ve kayıp hissi** — Oyuncu her sabah "bugün batabilirim" duygusunu yaşamalı. Neden: sessiz başarı/başarısızlık sıkıcıdır; kayıp görünür olunca kararlar gerilir. Oyuncu ne yaşar: kese düşerken, stok erirken, söz bozulurken net uyarı görür. Bitti ölçütü: en az bir oyuncu "bugün gerçekten sıkıştım" diye yazar.
2. **İstismar edilebilir ama cezası olan açıklar** — Fiyatı uçurmak, veresiye tuzağı, tekelleşme denemesi mümkün olsun ama şehir ve ün hemen ceza kessin. Neden: "hiç kimse kötü oynayamaz" sıkıcıdır. Oyuncu ne yaşar: bir tur kâr eder, sonraki turlar ün ve kredi kaybıyla öder. Bitti ölçütü: en az bir oyuncu sistemi zorlayıp pişman olur.
3. **Boş turların maliyeti** — `rutin` ve `bekle` her zaman güvenli olmasın; bazen fırsat kaçırsın, bazen küçük zarar versin. Neden: güvenli otomatik yol oyunu uyutur. Oyuncu ne yaşar: "bugün tembel davrandım, komşu işi kaptı" duygusu. Bitti ölçütü: rutin kullananların ortalama geliri, aktif plan yapanlardan düşük çıkar.
4. **Kişisel rekabet sinyali** — Aynı meslekteki başka hanenin (bot veya oyuncu) ne yaptığı kısa, net görünsün. Neden: yalnız kendi ekranına bakmak sıkıcıdır. Oyuncu ne yaşar: "Vartan koşumu bitirdi, ben hâlâ deri arıyorum" kıskançlığı. Bitti ölçütü: en az üç oyuncu rakip hareketine göre plan değiştirir.
5. **Küçük, somut zaferler** — Bir sözü tutturmak, bir onarımı bitirmek, bir kervan yükünü yetiştirmek ekranda "bugünün zaferi" olarak işaretlensin. Neden: sadece batma korkusu yorar. Oyuncu ne yaşar: akşam "şunu başardım" diyebilsin. Bitti ölçütü: her oyuncunun en az bir gününde kişisel zafer satırı çıkar.

B. İtiraz

- **T2'ye kısmi itiraz:** "Şehir doymadıysa öbür fırınlar daha fazla üretsin" doğru ama yetersiz. Kanıt: iki günde sinyal yalnız alışılan fırına gitti ve pahalıysa hiç kimse duymadı. Sinyal tüm üreticilere gitmezse arz tepkisi yine tek noktaya kilitlenir; kıtlık ısırmaz, sadece yavaşlar.
- **T7'ye itiraz:** "Aktör bilinmiyorsa en mutsuz hane başlatıcı olur ve yapmak zorundadır" tehlikeli. Kanıt: mutsuzluk ölçüsü oyuncuya görünmezse, oyuncu "ben neden isyan etmek zorundayım?" der ve rolü reddeder. Zorunluluk, görünen olaylardan (borç, açlık, haksız hüküm) doğmalı; gizli skor olmamalı.
- **Birleşik öneri 3'teki "arz girdi ve kârla sınırlı büyüsün"e itiraz yok, ama ek uyarı:** Büyüme çok yumuşak olursa kıtlık hissi ölür. İki günde gördük ki oyuncular kıtlığı hissetmedi; sadece sessiz aç kaldı. Kıtlık ısırmazsa sıkıcılık artar.

C. Bir haftalık revizyon

1. Sessiz başarısızlığı tamamen kaldır; her reddin nedenini yaz.
2. `ekmek al` / `al ekmek` tek yola indir, fiyat ve stok kontrolünü netleştir.
3. Plan önizlemesi: her komutun tur/saat maliyeti + sığmayanların atıldığı bildirimi.
4. Fırıncı ve değirmenci ekranına stok + alet + günlük kapasite satırı ekle.
5. Görülen fiyatları "Bildiklerin"e otomatik yaz.
6. Otomatik işlemleri "Dün"de isimle listele.
7. Şehir talep defterinin ilk hali (boş/pahalı sinyali tüm fırınlara).

Bu haftaya girmesin (ertelensin): Tam söz sistemi (öner/reddet/karşı teklif), ikinci değirmen araştırması, tarihsel olay zorunluluğu (T7), sunucular arası göç altyapısı, susuzluk.

D. Tek cümle

7. günde en az iki oyuncu "sistemi zorladım ve bedelini ödedim", en az üç oyuncu "bugün gerçekten bir şey başardım" demeli; hiç kimse "neden olmadığını bilmiyorum" dememeli.

### Mistral — anlaşılırlık ve tutarlılık

A. KATKI

**1. Komut hiyerarşisi ve önceliklendirme**
- Ne: Komutlar arasında net bir hiyerarşi (örneğin, acil ihtiyaçlar > planlama > sosyal etkileşim) ve otomatik önceliklendirme sistemi.
- Neden: Oyuncuların planlarını net bir şekilde sıralamasına yardımcı olmak ve çatışmaları önlemek.
- Oyuncu ne yaşar: Planlama ekranında komutların otomatik olarak gruplandırılması ve "öncelikli" olarak işaretlenmesi.
- Bitti ölçütü: Tüm oyuncuların planlarını en az bir kez bu sistemle oluşturması ve geri bildirim vermesi.

**2. Gerçek zamanlı fiyat dalgalanmaları**
- Ne: Fiyatların gün içinde talep/arz durumuna göre dalgalanması (örneğin, sabahları ekmek fiyatı düşük, akşamları yüksek).
- Neden: Piyasa dinamiklerini daha gerçekçi hale getirmek ve oyuncuların stratejik kararlar almasını sağlamak.
- Oyuncu ne yaşar: Sabah ekranında "Bugünkü fiyatlar: ekmek 8 pul, yün 20 pul" gibi bildirimler.
- Bitti ölçütü: En az 5 farklı malın fiyatının gün içinde değişmesi ve oyuncuların buna tepki vermesi.

**3. Söz sistemi iyileştirmesi: "Haber bırakma"**
- Ne: `öner` komutuna ek olarak, oyuncuların birbirlerine mesaj bırakabilmesi (örneğin, "Yarın sabah ekmek almaya gelirim").
- Neden: Sözlerin unutulmasını önlemek ve oyuncular arasındaki iletişimi güçlendirmek.
- Oyuncu ne yaşar: Hanesinde "Saraç Vartan'dan mesaj: 'Deri onarımı için yarın geliyorum.'" gibi bildirimler.
- Bitti ölçütü: En az 3 oyuncunun birbirine mesaj bırakması ve bunu uygulaması.

**4. Otomatik işlemlerin görünürlüğü ve kontrolü**
- Ne: Değirmenin un satışı, fırının ekmek pişirmesi gibi otomatik işlemlerin ekranda adım adım gösterilmesi ve oyuncunun müdahale edebilmesi.
- Neden: Oyuncuların ne olduğunu anlamasını ve müdahale etmesini sağlamak.
- Oyuncu ne yaşar: "Değirmen 10 kg un sattı. Kalan stok: 5 kg." gibi bildirimler.
- Bitti ölçütü: Tüm otomatik işlemlerin en az bir kez oyuncu tarafından görülmesi ve müdahale edilmesi.

**5. Mal kataloğu ve "Bildiklerin" genişletmesi**
- Ne: Çarşıda satılan tüm malların kataloğu ve hangi tezgâhta bulunduğunun haritalanması.
- Neden: Oyuncuların mal arama sürecini kolaylaştırmak ve veresiye alma opsiyonunu genişletmek.
- Oyuncu ne yaşar: "Peynir Tezgâhı: 3. sıra, 100 pul/kg" gibi net bilgiler.
- Bitti ölçütü: Tüm oyuncuların en az bir kez kataloğu kullanması ve geri bildirim vermesi.

B. İTİRAZ

**T3 (Değirmen mekanizması ve ikinci değirmenin kurulması).** İtiraz: "Tek değirmen varsa ikinci değirmenin kurulması için 'birileri uyanmalı'" ifadesi belirsiz. Değirmenlerin kurulması için gerekli koşullar (örneğin, su hakkı, vakıf izni) net bir şekilde tanımlanmalı. Aksi takdirde, oyuncuların değirmen kurması rastgele ve anlaşılmaz hale gelir. Kanıt: Oyuncuların değirmen kurma sürecini anlaması için net bir kılavuz ve gereksinimler listesi olmalı.

**T7 (Tarih sabitliği ve aktörlerin rolü).** İtiraz: "Aktör biliniyorsa o rol yapar. Bilinmiyorsa o tarihte en mutsuz ve isyan çıkarabilecek güçteki hane başlatıcı olur" ifadesi, oyunun tarihsel doğruluğunu zedeler. Oyuncuların tarihsel rollerini rastgele bir şekilde alması, oyunun tutarlılığını bozar. Kanıt: Oyuncuların tarihsel rollerini seçebilmesi için bir seçim sistemi (örneğin, "Kadı olmak için 50 pul öde") daha uygun olur.

**Birleşik öneri 4 (Fırın ve değirmenin oyuncuya geçmesi).** İtiraz: Fırın ve değirmenin oyuncuya geçmesi, rekabeti sınırlar ve tekelleşmeye yol açabilir. Rakip fırıncı "Bedros"un nasıl yönetileceği net değil ve fiyat manipülasyonuna yol açabilir. Kanıt: Rakip fırıncıların fiyatlarını gizli tutan bir sistem (örneğin, yalnızca duyum yoluyla öğrenilebilmesi) daha adil olur.

C. BİR HAFTALIK REVİZYON

1. H1/H4 Düzeltmesi (Sessiz başarısızlık yasağı ve tek alım yolu) — Neden: Temel bir hata olan sessiz başarısızlıklar, oyunun güvenilirliğini zedeler. Ertelenmemeli.
2. Fiyat ve mal kataloğu ekleme — Neden: Oyuncuların mal arama ve fiyat karşılaştırma sürecini kolaylaştırır. Ertelenmemeli.
3. Planlama iyileştirmesi (Komut saatleri ve sığmayan komut bildirimi) — Neden: Oyuncuların planlarını daha iyi yönetmesini sağlar. Ertelenmemeli.
4. Fırın ve değirmenin oyuncu kontrolüne geçişi — Neden: Otomatik işlemler oyuncuyu oyundan koparıyor. Ertelenmemeli.
5. Söz sistemi genişletmesi (öner, reddet, haber bırakma) — Neden: Oyuncular arasındaki iletişimi ve anlaşmaları güçlendirir. Ertelenmemeli.
6. Otomatik işlemlerin görünürlüğü (Dün dökümünde adlarıyla kayıt) — Neden: Oyuncuların ne olduğunu anlamasını sağlar. Ertelenmemeli.
7. Pazar dinamikleri iyileştirmesi (Şehir talebi ve fırınların tepkisi) — Neden: Piyasa dinamiklerini daha gerçekçi hale getirir. Ertelenebilir (hafta sonuna ertelenebilir).

Ertelenmesi gerekenler:
- T3 (Değirmen mekanizması) — Net gereksinimler ve süreç tanımlanmadan uygulanmamalı.
- T7 (Tarih sabitliği ve aktörlerin rolü) — Daha net bir seçim sistemiyle değiştirilmeli.
- Rakip fırıncı "Bedros"un yönetimi — Fiyat manipülasyonunu önleyecek net kurallar olmadan uygulanmamalı.

D. TEK CÜMLE

7. günde başarılı sayılması için: Tüm oyuncuların hanelerinde yeterli yiyecek ve gelir kaynağı bulunmalı, piyasa fiyatları dengeli olmalı ve en az 3 oyuncu arasında karşılıklı anlaşma veya söz sistemi kullanılmış olmalı.

### Fable — denetçi

**Fable (denetçi).** Okuduğum dosyalar: `raporlar/2026-12-22-revizyon-istegi.md`, `kararlar/K-0029-kotu-oyun-batirir-oyunu-cokertmez.md`, `kararlar/K-0030-tarih-motoru-kahya-olum.md`. Kod, test ve parametre sicilini okumadım; aşağıda koda dair hiçbir iddia yok. Hiçbir dosya yazmadım. Kanıtlar ya dosya satırı ya da Mihran olarak oynadığım 1. ve 2. gündür.

A. Katkı (denetçi bakışı, 5 öneri)

**1. Tur tur gün kaydı.**
- Ne: Her komut için tur no, saat, yer, sonuç ve "olmadı: neden" satırı; "Dün" bu kayıttan basılır.
- Neden: 1. günümde iki `üret` yazdım, "Dün"de üç üretim satırı çıktı (2 "iş başladı" + 1 "üretemedin"). `ekmek al` yalnız "katık −4 pul" bıraktı. Hangi komutun neye dönüştüğünü ne ben ne denetçi çıkarabiliyor.
- Oyuncu ne yaşar: Hatasını o akşam anlar, ertesi gün düzeltir.
- Bitti ölçütü: Bir günün kaydından o günün planı eksiksiz geri okunur; kayıtta komutsuz satır, satırsız komut yoktur.

**2. Otomatik işler "olağan düzen" olarak görünsün ve kapatılabilsin.**
- Ne: Hanenin kendiliğinden yaptığı her iş adıyla, karşı tarafıyla ve fiyatıyla yazılır; ekran başında aç/kapa listesi durur.
- Neden: 2. gün ekranım "çarşıda ham deri satan bulamadın" diyordu; derleme aynı sabah ham derinin kendiliğinden alındığını ve ekranda görünmediğini yazıyor (`iki-gun-derlemesi.md` satır 23). İki bilgi çelişiyor. Kese hareketi açıklanamazsa muhasebe denetlenemez.
- Oyuncu ne yaşar: "Mesleğimi ben yönetiyorum" duygusu; isterse düzeni bırakır, isterse eline alır.
- Bitti ölçütü: Bir haftalık koşuda her kese değişimi "Dün"de adı olan bir satıra bağlanır; açıklanmayan pul sıfırdır.

**3. Söz defteri tek gerçek kaynak olsun.**
- Ne: `öner` / `kabul` / `reddet` / teslim, hepsi numaralı söz kaydı; kabul uzaktan, teslim ve ödeme yerinde.
- Neden: 1. ve 2. gün İSTEDİM'imde Vartan'a "iki deri 4. gün senin" diyemedim. Aynı günlerde Vartan'ın derisi bitti ve bulamadı (`iki-gun-derlemesi.md` satır 17). İki oyuncu aynı çarşıda birbirinin çözümüydü.
- Oyuncu ne yaşar: Bekleme günleri pazarlığa, söze ve alacak takibine dönüşür.
- Bitti ölçütü: Yeniden oynanan haftada iki oyuncu arasında en az bir söz açılır, teslim edilir ve iki tarafın "Dün"ünde aynı numarayla görünür.

**4. Hanenin görünür "olaylar defteri" şimdiden tutulsun (isyan yok, yalnız kayıt).**
- Ne: "aç yatılan gün", "ödenmeyen alacak", "pahalı bulunan ekmek" gibi olaylar hanenin ekranında birikir.
- Neden: K-0030 başlatıcıyı "açlık, borç, vergi, haksızlık, ün, adam sayısı"ndan ölçecek (satır 15–16). Bu veri bugün toplanmazsa ileride ölçü ister istemez gizli bir sayı olur. 1. günümün "hane aç yattı (fırında ekmek vardı ve paran yetiyordu)" satırı tam böyle bir olaydı ve ertesi gün ekrandan kayboldu.
- Oyuncu ne yaşar: Hanesinin hikâyesi birikir; şikâyet edeceği şeyi gösterebilir.
- Bitti ölçütü: 7. günde her hanenin defteri, o hanenin yedi "Dün" dökümünden yeniden üretilebilir.

**5. Süren iş boş gün bırakmasın; süreler sicilde dürüst kaynakla dursun.**
- Ne: Ekranda işyerinin kapasitesi (aynı anda kaç parti), partinin aşaması ve bekleme sırasında yapılabilecek meslek işi görünsün.
- Neden: 1. gün iki parti başladı, "4. gün biter" dendi. 2. gün mesleğimle ilgili yazabileceğim tek komut yoktu; hamallığa gittim. Tabaklama süresinin kaynak türünü (tarih mi, tasarım mı) görmedim; bu bir bulgu değil, sorudur.
- Oyuncu ne yaşar: Debbağ üç gün seyirci kalmaz; girdi arar, söz keser, ikinci partiyi planlar.
- Bitti ölçütü: Yeniden oynanan haftada hiçbir meslek sahibi iki gün üst üste meslek komutu yazamaz durumda kalmaz.

B. İtiraz (3)

**1. K-0029 kendi ilkesiyle ve kendi ölçütüyle çelişiyor.**
- Satır 21–22: "Şehrin ekmek arzı tek bir oyuncunun fiyatına bağlı kalamaz." Satır 37–38: "un yalnız değirmenciden alınır … Değirmenci kime kaça un satacağını seçer." Bu, fırıncıda yaşanan tek noktayı değirmenciye taşır. Sekizin beşi aynı itirazı yaptı (`revizyon-istegi.md` satır 26), karar metni değişmemiş.
- Satır 51–52: `test_doymayan_sehir_yarin_fazla_pisirtir` "üçüncü gün haksız açlık sıfıra döner" şartını koyuyor. Birleşik öneri ise büyümenin "girdi ve kârla sınırlı" olmasını istiyor (`revizyon-istegi.md` satır 22). Un yetmediği bir koşuda bu test ya kırmızı kalır ya da arz yoktan büyütülerek yeşile çevrilir; ikincisi sahte yeşildir. "Haksız açlık" da karar dosyasında tanımlı değil.
- Önerim: Un için en az iki kaynak; test "un ve odun yeterliyse sıfıra döner, yetersizse açlık un açığıyla orantılı kalır" diye ikiye bölünsün; "haksız açlık" tanımı karara yazılsın.

**2. T7 / K-0030: "yapmak zorundadır"ın yaptırımı ve yokluk hali tanımsız; "oyuncu tarihi bilmez" bir varsayım.**
- Satır 16–17 başlatıcının olayı yapmak zorunda olduğunu söylüyor. Yapmazsa, o gün gelmezse (T8) ya da hanesi kâhyadaysa ne olacağı yazmıyor. Seçilen hane kâhyadaysa "oyuncuların içinden gerçekleşen olay" fiilen bot olayına döner.
- Satır 31 "Çoğu oyuncu ayrıntılı tarihi bilmez" diyor. Tarih sabit ve herkese açık olduğu için, kalıcı bir sunucuda tek bir oyuncunun tarihi paylaşması yeter. Sonra herkes o tarihten önce borcunu kapatır, adamını dağıtır ve "en mutsuz ve güçlü" olmaktan kaçar. Ölçü istismar edilir; başlatıcı en habersiz oyuncu olur.
- Önerim: Olay sabit kalsın. Başlatıcı tek hane değil, eşiği geçen haneler kümesi olsun. Hiçbiri yapmazsa olay bot hanelerin eliyle yine olur ve kaçınan haneler katılmamanın bedelini 4. maddedeki gibi taşır. Bu, kod yazılmadan karar metninde çözülmeli.

**3. T5 oranları kaynak türü yazılmadan "gerçek Kayseri'nin ölçeklenmiş dilimi" diye sunuluyor.**
- `revizyon-istegi.md` satır 37–38 dağılımı veriyor: 16 hamal, 9 zanaat, 4 fırın, 2 değirmen, 4 zengin, 5 katalog. Okuduğum üç dosyada bu oranların dayandığı bir kaynak yok.
- Depo kuralı her sayının kaynak türünün dürüst yazılmasını, yapay zekâ kaynaklı tarihsel sayıların birincil metin görülmeden kullanılmamasını istiyor (CLAUDE.md, K-0005).
- Kaynak görülene kadar bu dağılım "tasarım" ya da "tahmin" diye etiketlenmeli. Oyuncu kabulünü bu orana bağlamak, tahmini tarihe çevirir.
- Ayrıca T3 "tek değirmen varsa" diyor (satır 34), T5 iki değirmen sayıyor (satır 38). Bugünkü durumun hangisi olduğu bu dosyalardan anlaşılmıyor; soru olarak bırakıyorum.

T1, T2 (girdi sınırı şartıyla), T4, T6, T8, T9'a bu turda itirazım yok. T8'deki susuzluk açığı K-0030 satır 47'de zaten kayıtlı.

C. Bir haftalık revizyon (sırayla, 7 madde)

1. H1 ve H4 düzeltmesi, önce testleriyle: `tezgah aç` fiyata dokunmaz; `ekmek al` ile `al ekmek N` tek yol. K-0029'un 1. ve 3. testi.
2. Sessiz başarısızlık yasağı ve tur tur gün kaydı (A1). Öbür bütün maddelerin denetimi buna bağlı.
3. Plan önizlemesi: komut saatleri, yürüyüş ve iş süreleri; sığmayan kuyruk atılır ve bildirilir; `git ev` atıldıysa sonucu yazılır.
4. Görünürlük: görülen fiyat, mal kataloğu, otomatik işler adıyla ve aç/kapa (A2).
5. Talep sinyali düzeltmesi: uğranan her fırın "mal kalmadı" ya da "pahalı buldu" yazar; büyüme un, odun ve kapasiteyle sınırlı. 10 yıllık koşu, aynı tohum, sakin/kıtlık karşılaştırması bu haftada koşulur.
6. Asgari söz sistemi: `öner` (yalnız sipariş ve satış sözü), `reddet`, uzaktan kabul, yerinde teslim (A3).
7. Fırıncıya asgari kol: stok ekranı, `pişir N`, `fiyat`, haneye ayırma. Un kaynağı çoğul kalır. K-0029 karar metni B1'e göre düzeltilir ve fırın devri ayrı karar numarası alır.

Bu haftaya girmesin:
- Değirmenin oyuncuya devri ve ikinci değirmen (T3). Vakıf, su hakkı ve öğütme ücreti birincil kaynak ister; bir haftada görülmez.
- T5 oranlarıyla oyuncu kabulü.
- K-0030'un tamamı (T6–T9). Yalnız A4'teki olay kaydı bu haftaya girebilir.
- Pazarlık ve karşı teklif, `ara <kişi>`, düzenli anlaşma.
- İkinci yetişkine görev.
- Susuzluk ve sağlık.

D. Tek cümle

7. günde, hiçbir hane "fırında ekmek vardı ve paran yetiyordu" satırıyla aç yatmamış, sekiz oyuncunun her kese hareketi "Dün"de adı olan bir satıra bağlanmış ve en az bir söz iki oyuncu arasında açılıp teslim edilmiş olmalı.
