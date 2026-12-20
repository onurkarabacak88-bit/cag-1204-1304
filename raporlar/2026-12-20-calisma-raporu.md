# Çağ 1204–1304: 20 Aralık çalışma raporu

Dec 20, 2026 · @onur

## Kısa özet

Bugün oyunun çekirdeği yedi karar (K-0005–K-0011) ile değişti. Bütün değişiklikler GitHub’da ve CI yeşil: 91 test geçiyor, 9 test kendi dilimini bekliyor.

- **Mal defteri** (K-0005, K-0006, K-0007). Para gibi mal da artık tek bir defterde: buğdaydan ekmeğe her somunun nereden gelip nereye gittiği kayıtlı. Ortaklık ve haciz gerçek hukuka uygun.
- **Parametre sicili** (K-0008). Oyunda gömülü sayı kalmadı. Her sayının birimi, sınırı ve kaynağı var: “tarih”, “kıyas” ya da açıkça “tahmin”.
- **Sayıların dayanağı** (K-0009). Somun birimi Kayseri yakınındaki Karatay Hanı vakfiyesine (1240’lar), ücret ve geçim oranları Pamuk ve Shatzmiller ile Morrisson ve Cheynet’e bağlandı.
- **Saati bilen planlayıcı** (K-0010). “Parası olan aç kalmaz” kuralı artık her geçerli parametrede tutuyor.
- **Piyasa** (K-0011). Fiyatı fırıncı, değirmenci ve bakkal kendisi belirliyor. Müşteri fırın seçiyor, muhtesip yalnız kıtlıkta ve suistimalde narh koyuyor, batan fırıncı gündelikçiliğe düşüyor. Ekmeğin yanına katık geldi.

**En önemli bulgu.** 90 günde piyasa doğru davranıyor ama 10 yılda davranmıyor. Şehrin parası 50 kat büyüyor, fırınlar tekelleşiyor, açlık %29’a çıkıyor. Çaresi dış dünyayı sınırlamak (dilim 3c) ve batanın yerine yeni dükkân açılabilmesi (dilim 4).

## Kim ne dedi

Dört yapay zekâ üç ayrı turda çalıştı. Kural gereği (Y1) hiçbirinin sözü doğru kabul edilmedi: her öneri ya ölçüldü ya da kaynağıyla denetlendi.

### Tur 1: Mal defteri yarışması (K-0005)

Google AI Studio ve Claude aynı görevi ayrı ayrı yazdı. Fable, Codex ve Gemini hakem oldu.

| Kim | Ne dedi | Sonuç |
| --- | --- | --- |
| Google AI Studio | Kodu teslim etti. Kendi zayıflıklarını ayrı bir başlıkta açıkça yazdı. | Kodu hiç çalışmadı: dünya dosyası projede olmayan işlevleri çağırıyordu. Kendi açıklaması: “Fonksiyon adlarını satır satır doğrulamadım, emin olmadığım yerleri tahminle doldurdum.” |
| Fable | Claude’un adayını temel seçti (6,5/10, AI Studio 4/10). Tekrarlı hacizde ortağın payının eridiğini buldu. | Düzeltildi (K-0006). |
| Codex | “Claude birinci, ama ikisi de bu hâliyle birleştirilmesin.” Aynı haciz hatasını bağımsız deneyle buldu; ekmeğin mal defteri dışında kaldığını yazdı. | İkisi de düzeltildi (K-0006, K-0007). |
| Gemini | Claude’un adayını temel seçti (7,5/10, AI Studio 2,5/10). Tarihsel haciz sırası: önce nakit, sonra mal satılır. | Haciz sırası buna göre yazıldı. |
| Tasarımcı | “Google Studio bu işi daha iyi yaparsa onu kurgularız.” | Ölçüldü: AI Studio uygulayıcı olarak değil, **denetçi** olarak güvenilir çıktı. |

### Tur 2: Parametre sicili denetimi (K-0008)

| Kim | Ne dedi | Sonuç |
| --- | --- | --- |
| Google AI Studio (denetçi) | Testlerimde üç açık buldu: gömülü sayı yasağı bir sınıf adıyla atlatılabiliyordu, yorumda geçen bir ad “kullanılıyor” sayılıyordu, kapanış saatleri hiç okunmasa da test geçiyordu. | Üçünü de kendim denedim, üçü de gerçekti; kapattım. Ayrıca kıtlıkta hamalın kesesinin şiştiğini ve parametreler arası tutarlılık kuralı gerektiğini gösterdi. İkisi kabul edildi. |
| Google AI Studio | “1204–1304 Kayseri için fiyat ve ücret dizisi yok; kaynaklar kurumları anlatıyor, sayı vermiyor.” | Kabul: yeni kaynak türü “kıyas”. |

### Tur 3: Piyasa tartışması (K-0009)

Dördü de “fiyatı satıcı belirlesin, dış dünya sınırlı olsun” dedi. Hiçbiri ilk fiyat formülümü bu hâliyle kabul etmedi.

| Kim | Ne dedi | Ne yapıldı |
| --- | --- | --- |
| Fable | Müşteri fırın seçmeli; dört fırın aynı kuralla eşzamanlı salınır (düşünce deneyi: 12 günde 9’dan 28 pula). Miktar satışa, fiyat kuyruğa bağlanmalı. Tam sayı fiyat kilitlenir. Una da narh gerekir. Narh yenileme kuralı şart. Köye para sızıntısı 100 yılda deflasyon getirir. 1,4 somun hesabım yanlış (1,12 olmalı). En tehlikeli varsayım: miyop kuralların 36.500 gün dengede kalacağı. | Hepsi uygulandı ya da kayda geçti. Salınım, sürü ve narh yenileme uyarıları uygulamada **aynen gerçekleşti** ve onun önerdiği çarelerle çözüldü. 10 yıllık koşu “en tehlikeli varsayım” uyarısını doğruladı (yalnız sızıntı ters yönde çıktı). |
| Codex | Eli boş dönmek ile pahalı bulmak iki ayrı sinyaldir. Zararına satış yasak olmasın, gerekçeli olsun. Narh somun ağırlığını da kapsasın. 10× bir tavan değil, inceleme eşiğidir. Kervanın kesesi açıklamasız yenilenmesin. Hırsızlığı duyarlılık testi geçsin diye eklemeyin. Sakin ve kıtlık koşusu aynı tohumla karşılaştırılsın. | İki sinyal ayrıldı; zararına satış gerekçeli kaydediliyor; kıtlık için eşleşik koşu testi yazıldı. Ağırlık standardı ve kervan hesabı açık iş. |
| Gemini | Narh sabit fiyat değil, denetim ve ceza riski olsun. Kayseri mevsimlik bir kervan kavşağıdır; dış talep mevsimle dalgalanır. En tehlikeli varsayım: katsayıların birleşik etkisi test edilmedi. | Narh yalnız kıtlıkta ve suistimalde geliyor. Mevsimlik kervan dilim 3c’de. |
| Google AI Studio | Sürekli narh yerine kıtlıkta müdahale (Sabra 2003). Selçuklu muhtesibi için künyeler verdi (Turan 1958, Lange 2011). Karatay vakfiyesinde “24 müd buğday ≈ 200 dirhem” hesabı olduğunu söyledi. | Narh kararı buna göre. **Uyarı:** bu yanıtta depoda olmayan test adları ve önerimde olmayan sayılar da uydurdu. Künyeleri birincil metinle doğrulanmadan kullanılmayacak. |

### Tasarımcının kararları

- “Sayıların dayanağını mümkün mertebe neyse yapalım.” Kaynak taraması yapıldı (aşağıda).
- “12 parametrenin de bazı etkileri olmalı.” Uzlaşma: etki yalnız gerçek bir mekanizmadan gelirse kabul edilir. Codex ve Fable’ın “sahte etki eklemeyin” itirazı da böylece karşılanıyor.
- **Katık şimdi eklensin:** eklendi.
- **Hırsızlık dilim 5’te, kadıyla gelsin:** ertelendi.
- **Narh yalnız kıtlıkta ve suistimalde:** öyle yapıldı.

## Neler değişti ve nasıl

Her değişiklik önce bir karar dosyası, önce kırmızı yazılan testler, sonra kod sırasıyla yapıldı. Her biri CI’dan geçmeden ana dala girmedi.

| Karar | Sorun | Ne yapıldı | Nasıl doğrulandı |
| --- | --- | --- | --- |
| K-0005 | Mal defteri için hangi yapay zekânın kodu alınsın? | İki aday aynı testlerle yarıştı; üç hakem değerlendirdi. Claude’un adayı temel, AI Studio’nun iyi fikirleri ondan alındı. | Hakem raporları `raporlar/` altında. |
| K-0006 | Hakemlerin bulduğu açıklar: tekrarlı haciz ortağın payını eritiyor, hatalı işlem yarım kalıyor, bilinmeyen hesap para kaybettiriyor. | Haciz önce nakde, sonra malı satıp bedeline gider; ortağın hakkı küsuratına kadar korunur. Her işlem önce doğrular, sonra yazar. | 11 yeni test. |
| K-0007 | Ekmek mal defterinin dışındaydı (ayrı sayaçlar). | Buğday → un → ekmek zincirinin her adımı defterde. Teklifle alımda para ve ekmek aynı anda el değiştiriyor. | 40 dünya × 30 gün: davranış birebir aynı (4.906 açlık olayı, öncesi ve sonrası). |
| K-0008 | Sayılar koda gömülüydü; dayanakları yoktu. Kayıt sürümü göçsüz artırılmıştı (benim hatam). | 48 (şimdi 62) parametrelik sicil. Gömülü sayıyı, kullanılmayan parametreyi ve çelişen parametre kümesini testler yakalıyor. Eski kayıtlar (sürüm 3–7) yeni sürüme göç ediyor. | 12 tohum × 30 gün: durum izleri birebir aynı. AI Studio denetimi. |
| K-0009 | Fiyatlar sabit. Değirmenci zararına satıp batıyordu; kıtlıkta ekmek pahalanmıyordu. | Tasarım, dört yapay zekâyla tartışıldı. Kaynak taraması yapıldı. Tasarımcı üç karar verdi. | Tartışma tutanağı karar dosyasında. |
| K-0010 | Haneler saatten habersiz sabit adımlar izliyordu. Gün planı biraz değişince binlerce haksız açlık çıkıyordu. | Planlayıcı günün saat çizelgesini ve dükkânların açık saatlerini görüyor. Herkes çarşının son açık turunda bir “son çağrı” alışverişi yapıyor. Yedek plan sonraki adımları kaydırmıyor. | Sicilin izin verdiği 60 rastgele parametre kümesinde haksız açlık 0. |
| K-0011 | Piyasa yoktu; katık yoktu. | Kişi başı ekmek 1,12 somun, katık ayrı mal. Fırın, değirmen ve bakkal fiyatını ve miktarını kendi belirliyor. Müşteri alıştığı satıcıya gidiyor; bağlılığı kişiden kişiye değişiyor. Muhtesip yalnız kıtlıkta ve suistimalde narh koyuyor, maliyet tavanı aşınca narhı yeniliyor. Değirmenci buğdayı kendi sermayesiyle alıyor. Batan fırıncı gündelikçiliğe düşüyor. | 8 tohum × 90 gün karşılaştırması, kıtlık şoku, 10 yıllık koşu, duyarlılık ölçümü (aşağıda). |

K-0011 yazılırken iki kez durup ölçmem gerekti. İlk dört düzeltmeyi sezgiyle yaptım ve hiçbiri kök nedeni bulmadı; bu, kuralların yasakladığı “yama” yoluydu. Sonra günlük arz, talep, satış ve eli boş dönen müşteri tablosunu kurunca beş kök neden ortaya çıktı:

1. Ekmeği başka fırından alan müşteri de “mal kalmadı” sayılıyordu (sahte kıtlık sinyali).
2. Bütün müşterilerin bağlılığı aynıydı; fiyat %11 farklı olunca fırın bütün müşterisini bir günde kaybediyordu.
3. Alışveriş döngüsü müşterinin alıştığı fırını her uğradığı yerde değiştiriyordu (kod hatası).
4. Değirmencinin sermayesi hesaba katılmıyordu, sipariş sessizce reddediliyordu.
5. Narh yenilenmiyordu; kıtlıkta değirmenciler zarar edip batıyordu.

## Ölçümler

Kısa vadede piyasa gerçekçi davranıyor; 10 yılda davranmıyor. Para ve mal defteri bütün koşularda sıfır sapmayla tuttu.

**90 gün, 8 tohum: sabit fiyata karşı piyasa**

| Ölçü | Sabit fiyat (K-0010) | Piyasa (K-0011) |
| --- | --- | --- |
| Açlık (hane-gün başına) | %23,4 | %14,1 |
| Haksız açlık | 0 | 0 |
| Hamalın ortalama kesesi | 15,0 G | 23,6 G |
| Katıksız gün (hane-gün başına) | (katık yoktu) | %12,9 |
| İflas eden fırın | 0 | 5 |
| Son ekmek fiyatı | 9 pul (sabit) | 8,2–10,8 pul |

**Kıtlık şoku** (köy buğdayı 30 gün 2 katına). Muhtesip narh koyuyor ve maliyet tavanı aşınca narhı yeniliyor. Ekmek 10 puldan 22 pulun üstüne çıkıyor, şok bitince 10–11 pula iniyor. Değirmenciler ve fırınların çoğu ayakta kalıyor. Şoktan sonra açlık bir süre yüksek kalıyor: insanlar birikimini kıtlıkta harcıyor.

**Duyarlılık** (62 parametre, her biri yarıya ve iki katına, 20 tohum × 30 gün). Hiçbir değişkede haksız açlık yok. 30 günde 14 parametre etkisiz görünüyor. Bunların bir kısmı (iflas süresi, narh süresi, akşam indirimi) ancak kıtlıkta ya da iflasta devreye giriyor; Codex’in önerdiği gibi o senaryolarda ölçülmeli. Üç hırsızlık parametresi tasarımcı kararıyla dilim 5’i bekliyor.

**10 yıl, 2 tohum.**

*Chart: Şehrin toplam kesesi 10 yılda büyüyor: dış dünya sınırsız alıcı (raporlar/2026-12-20-uzun-kosu.md · tohum 0, 10 yıl (tohum 1 neredeyse aynı))*

Şehre dışarıdan sürekli para giriyor (kervan ve odun alıcıları sınırsız). İlk yıl içinde fırınların biri dışında hepsi batıyor, yerlerine yenisi açılmıyor. Aç kalanların parası yok (haksız açlık 0); para birkaç elde birikiyor.

## Benim hatalarım

Bugün yedi hata yaptım. Hepsi bulundu ve düzeltildi; çoğunu başka biri ya da otomatik bir kontrol yakaladı.

| Hata | Kim ya da ne yakaladı | Düzeltme |
| --- | --- | --- |
| AI Studio’yu “haciz testini kendi lehine gevşetti” diye suçladım. Oysa aldığı test zaten gevşekti; ben onu, onun itirazı üzerine, teslimden sonra sıkılaştırmıştım. | AI Studio’nun kendi cevabı | Karar dosyasına düzeltme yazıldı. |
| Kayıt sürümünü üç kez artırdım ama eski kayıtları yeni sürüme çeviren kodu yazmadım. Kural (D2) bunu açıkça istiyordu. | Kendim fark ettim | Göç zinciri ve eski kayıt örnekleriyle test. |
| Parametre testlerimden üçü sahte yeşil veriyordu: hatalı kod da geçebiliyordu. | AI Studio denetimi | AST tabanlı testler; bozma denemeleriyle doğrulandı. |
| Kişi başı 1,4 somun hesabında ekmeği bütün yiyecek sepetiyle karıştırdım. | Fable | 1,12 somun + ayrı katık. |
| İki test kırmızıyken yükleme yaptım. | CI | Sistem kırmızı sürümü yayına almadı; testler düzeltildi. |
| K-0011’de ilk dört düzeltmeyi ölçmeden, sezgiyle yaptım (yama). | Kendim fark ettim | Durdum, günlük teşhis tablosu kurdum, kök nedenleri ölçerek buldum. |
| Bir testte olayın yanlış alanını okuyordum (`o.hane`); test bu yüzden hiçbir şey sınamadan geçiyordu. | Teşhis sırasında | Düzeltildi (`o.aktor`). |

## Açık işler ve önerilen sıra

100 yıl için ilk iki iş şart; 10 yıllık koşu bunlar olmadan ekonominin ayakta durmadığını gösterdi.

1. **Dilim 3c: sınırlı dış dünya.** Kervanlar gelir gider; her birinin bütçesi, taşıma kapasitesi ve mevsimi vardır. Köy de şehirden mal alır. Dış ticaret hesabı tutulur. Ücret işçi pazarından doğar. Kabul ölçütü: 10 yılda şehir kesesi bantta kalır (`test_para_stogu_uzun_kosu`).
2. **Dilim 4’ün ilk parçası: yeni dükkân.** Sermayesi olan biri kapanan fırını satın alır, kiralar ya da yenisini açar (yükselme yolu). Batanın dükkânı bir varlık olarak satılır ya da kiralanır. Bu yapılmazsa 100 yıl tek fırınlı bir şehir demek.
3. **Dilim 3b: ambar ve hasat.** Yıllık hasat (iyi, orta, kıtlık) dışarıdan verilen şokun yerini alır. Ambar kapasitesi ve depolama kaybı gelir, ihtikâr gerçek bir zenginleşme yolu olur.
4. **Kira** (dilim 2’den kalan) ve borç, veresiye: iflasın tek yolu “kesesi sıfıra inmek” olmaktan çıkar.
5. **Kaynakların birincil metinden doğrulanması.** Karatay vakfiyesi (Turan 1948), AI Studio’nun verdiği künyeler, ekmek/buğday oranı.
6. **Etkisiz parametrelerin senaryo ölçümü** (Codex), katık alım kararının planlayıcıya taşınması (S7 borcu), narhta somun ağırlık standardı (Codex).

Dondurulmuş prototip (`/prototip`) bu değişikliklerden etkilenmedi. Yeni çekirdek, oynanabilir arayüze dilim 7’de (oyuncu paneli) bağlanacak.

## Kaynaklar ve dosyalar

**Tarih kaynakları** (ayrıntı ve dönüşüm hesapları: `kaynaklar/parametre-dayanaklari.md`)

- O. Turan, “Selçuklu Devri Vakfiyeleri III: Celâleddin Karatay”, *Belleten* XII/45 (1948). İkincil özet: [turkishhan.org, Foundation Deeds](http://www.turkishhan.org/foundationdeeds.htm).
- Ş. Pamuk ve M. Shatzmiller, “Plagues, Wages, and Economic Change in the Islamic Middle East, 700–1500”, *Journal of Economic History* 74/1 (2014). [Cambridge](https://www.cambridge.org/core/journals/journal-of-economic-history/article/plagues-wages-and-economic-change-in-the-islamic-middle-east-7001500/3A99790607F69D1D7802907D21455A54)
- M. Shatzmiller, “The Adoption of Paper in the Middle East, 700–1300”, *JESHO* 61 (2018).
- C. Morrisson ve J.-C. Cheynet, “Prices and Wages in the Byzantine World”, *Economic History of Byzantium* II (2002). [academia.edu](https://www.academia.edu/1431390/Prices_and_wages_in_the_Byzantine_world_in_The_Economic_History_of_Byzantium_A_E_Laiou_ed_Washington_D_C_2002_ISBN_0_88402_288_9_vol_2_p_799_878)
- Ö. L. Barkan ve N. Göyünç (hane katsayısı); E. Balta (narh ve değirmenci payı); T. Baykara (Konya’da muhtesip).
- AI Studio’nun önerdiği, henüz doğrulanmamış künyeler: Turan, *Resmî Vesikalar* (1958); Lange, “Hisba under the Seljuqs” (2011); Sabra, “Prices are in God’s Hands” (2003).

**Depo:** [onurkarabacak88-bit/cag-1204-1304](https://github.com/onurkarabacak88-bit/cag-1204-1304)

| Dosya | İçerik |
| --- | --- |
| `kararlar/K-0005` … `K-0011` | Her kararın sorunu, seçenekleri, gerekçesi, ölçütü ve itirazlar |
| `raporlar/2026-12-20-k0005-hakemler.md` | Mal defteri hakem özetleri |
| `raporlar/2026-12-20-duyarlilik-k0011.md` | 62 parametrenin duyarlılık ölçümü |
| `raporlar/2026-12-20-uzun-kosu.md` | 10 yıllık koşu |
| `cekirdek/parametreler.py` | Parametre sicili |
| `cekirdek/piyasa.py` | Fiyat, miktar ve narh kuralları |
| `KURALLAR.md` | Anayasa; G bölümü (P1–P6, H1) yeni |
