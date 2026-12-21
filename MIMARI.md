# Çağ 1204–1304 · Mimari ve yapım sırası

Bu belge, prototipi Fable ve Codex'e ölene kadar oynattıktan sonra Claude, Fable, Codex ve Gemini'nin
analizlerinden çıktı (`raporlar/`). Son revizyon: K-0002. Tasarımcının fikirleri de yapay zekâların
önerileri de "doğru" kabul edilmez; her madde denetlenir, mantıklıysa geliştirilir, mantıksızsa itiraz edilir.

## Teşhis: prototip neden 15. günde sıkıyor?

- Sistemler var ama oyuncuya dokunmuyor. Aleyhine şahitlik edilen adam ertesi gün sıcak selam veriyor.
  Kök neden: metin katmanı durumu okumuyor; aynı kişi için iki ayrı kod yolu birbirinden habersiz cümle üretiyor (Fable).
- Arayüz sürtünmesi haksız ölüm üretiyor: kesede para varken ekmeksiz kalmak, pazarlıkta yuvarlama.
- Baskı yok: kuşatmada hamal her gün iş buluyor. Hedef kıtlıktan doğar; baskı olmadan "dükkân açmak" süs kalır.
- İpuçları (sikke, gedik, surdaki işaretçi) yarım kalıyor; 10. günden sonra içerik bitiyor.
- 220 KB'lık tek dosya, tek dev `act()` dağıtıcısı, 137 gömülü metin, oyuncuya özel alanlar (`P.steady`, `P.promise`, `P.patron`).

## Çekirdek ilkeler (Evvel'den)

1. **Tek defter.** Her para ve mal hareketi iki hesap arasında bir aktarımdır. Para tam sayı pul (1 G = 100 pul).
   Korunum testle değil yapıyla sağlanır; sapma her zaman 0.
2. **Çekirdek hiçbir modülü ve arayüzü import etmez.** Modüller yalnız birbirinin dışa açık işlevlerini kullanır;
   toplayıcılar modülleri tanımaz, modüller kendini kayıt defterine bırakır.
3. **Oyuncu ile bot arasında tek fark niyetin kimden geldiği.** Oyuncuya özel alan yok. Oyuncu o gün girmezse
   hanesini kendi bıraktığı talimat ve bot politikası yürütür.
4. **Tohum + niyet listesi = dünya.** Simülasyonda `Math.random` yok. Kayıt dosyası budur; yeniden oynatma budur.
5. **Anlatım saf işlevdir.** Aktörün gördüğü olaylar ve inançlarından metin üretir, durumu asla değiştirmez.
   Durumda karşılığı olmayan cümle yazılmaz.

## Katalog ve genel mekanizmalar (K-0026)

Çekirdek iki kısımdır:
- **Katalog (`cekirdek/katalog.py`), *ne*:** meslekler, mallar, ihtiyaç katmanları, binalar ve konutlar, eylemler. Her kayıt kaynak türü taşır.
- **Genel mekanizmalar, *nasıl*:** piyasa, üretim, emek pazarı, ihtiyaç ve tüketim, konut, yükümlülük, bilgi, planlayıcı. Bunlar meslek adı bilmez, kayıt okur.

Yeni bir şey eklemenin üç yolu var:
1. **Var olan mekanizmayla anlatılabiliyorsa:** yalnız kayıt. Örnek: seyyar satıcı, sabit yeri olmayan bir satıcıdır.
2. **Yeni bir davranış gerekiyorsa:** önce o davranışı genel biçimde yazan bir karar gelir. Örnek: konut büyütme.
3. **Tarihî bir olaysa:** `tarih/` altında veri olarak durur (M8).

Çekirdekte meslek adıyla dal yazılmaz (M9). Bu kural cırcırla, yani sayı yalnız azalacak biçimde ölçülür.

### K-0028'de ne kuruldu

- `cekirdek/katalog.py`: `Meslek` ve `Hayat` kayıtları. Sayısal alanlar sicildeki parametrenin adıdır (P1).
  Sekiz başlangıç hayatı burada; yeni bir hayat kod değil kayıttır (`test_ikinci_halka_kodsuz_eklenir`).
- `cekirdek/hayat.py`: meslek adı bilmeyen genel mekanizmalar.
  - Yükümlülük: kısmi ifa, vade, gecikme.
  - Emanet; üretim partisi (girdi kilitli); onarım.
  - Bakım emeği.
  - Kredi: kanaatten türer, tek sayı yok (G5).
  - Tezgâh ve veresiye, aracı ve avans, doğal üretim ve alet yıpranması.
  - Kulak verme (söylenti).
  - İsteyen bot: vadesi gelen söz yarınki plana muhatabıyla girer.
- `cekirdek/goc.py`: kayıt göçleri dunya.py'den ayrıldı.
- `Dunya.akis(ad)`: her mekanizmanın kendi zar akışı. Bir başlangıç koşulu ilgisiz mekanizmanın zarını kaydırmaz.
- `arayuz/oturum.py`: bir hanenin gözünden metin ekranı (saf) ve komutların niyete çevrilmesi. `arayuz/sunucu.py`: aynı dünyada sekiz oturum.

## Modüller (K-0002 ile güncellendi)

| Modül | Görev |
|---|---|
| 1. Saat ve günlük | Mantıksal zaman adımı, tohumlu zar, eklemeli olay günlüğü, kayıt ve yükleme. Gerçek zaman eşlemesi sunucu politikasıdır |
| 2. Mekân | `yapabilir_mi(aktor, yer, eylem, an)`: konum, yol, kapı, açık saat, kapasite. Her niyetin tek ön koşul kapısı |
| 3. Varlıklar | Kişi, hane, işletme (sahibinden uzun yaşar), mülk, kurum. Meslek saklanmaz; varlık + beceri + işyeri + sözleşmeden türetilir; birden çok iş tutulabilir. Soy şimdilik ebeveyn kimliği (motoru dilim 8) |
| 4. Defter | Para ve mal; her hareketin kimliği ve neden kodu; sahiplik parti düzeyinde. Dilim 2'de aktarım, tüketim, dönüşüm; doğal üretim ve hak değişimi dilim 3–4 |
| 5. Sözleşme | Gündelik, kira (dilim 2); borç, rehin, kefalet, ortaklık, çıraklık, vekâlet, fidye (dilim 3–4); teklif nesnesi |
| 6. Bilgi ve ilişki | Olgu / duyulma / inanılma ayrı; her aktörün inancı ayrı; mağdur yalnız tanıdığı faili hatırlar |
| 7. Planlayıcı | Oyuncu rutini ve bot kararı aynı planlayıcı: `karar(aktor, gorunum)` — dünyayı değil görünümü alır. Başarısızlıkta yedek plan |
| 8. Tarih omurgası | Tarihli koşullar veri olarak |
| 10. Parametre sicili (K-0008) | Bütün ayarlanabilir sayılar `cekirdek/parametreler.py`'de: birim, aralık, kaynak (tarih / ölçüm / tahmin / tasarım). Dünya bir parametre kümesiyle kurulur, küme kayda girer. 100 yıl boyunca parametreler yalnız tarih kaydıyla dönem değeri alır (dilim 6). Fiyatlar uzun vadede parametre değil, piyasadan doğan durum olur; parametre başlangıç ve sınırdır (dilim 3) |
| 9. Anlatım | Saf işlev; şablon okuduğu durum alanlarını bildirir; anlatım ve karar aynı inanç kaydından okur |

Akış: niyet → yetki (D3) → `yapabilir_mi` (G10) → işlem (D4) → olay → defter ve sözleşme → bilgi yayılımı → görünüm → anlatım.

Ortak dünya: sunucu adımı işletir, istemciler niyet yollar; oyuncu çevrimdışıyken hane talimatı çalışır.
Çözünürlük (ilke; uygulama dilim 7): olay zamanı korunur, uzak olay ertelenmez; çözünürlük değişirken para, nüfus, stok ve sözleşme korunur.

## Yapım sırası (dilimler) ve "bitti" ölçütleri

Oranlar kota değil bozukluk bandıdır (KURALLAR O1). Bütün sayılar `esikler.toml`'da.

Güncel iş sırası: `IS_SIRASI.md` (K-0014).

| Dilim | İçerik | Bitti ölçütü |
|---|---|---|
| 1 | Saat, defter, yeniden oynatma | **Kapandı.** Aynı tohum aynı iz; kaydet-yükle aynı iz; sapma 0; haksız açlık 0 |
| 2 | Tek sokak, gerçek geçim: kişi/hane/işletme, mekân, mal defteri, işçi pazarı, fırın, gündelik ve kira sözleşmesi, teklif nesnesi, planlayıcı, gün sonu hesabı, mağdurun en küçük hafızası | K-0003'teki on ölçüt; `test_dilim2_bekleyen.py` tamamen yeşil |
| 3a0 | Birimler ve kaynaklı değerler, katık (K-0011) | **Kapandı.** `test_kaynak_kiyas_atifli` |
| 3a | Fiyat satıcının kararı, müşteri seçimi, yalnız kıtlıkta ve suistimalde narh, iflas (K-0009, K-0011) | **Kapandı (kısa vade).** Kıtlıkta fiyat yükselir, şok sonrası iner, haksız açlık 0. Açık: `test_sok_sonumlenir_ve_geri_doner`, narhta ağırlık standardı |
| 3c | Sınırlı dış dünya: köy ve kervan gerçek hesaplar, mevsim, ayrı iş ve mal bütçesi, odun şehir içinde, lüks çıkışı (K-0012) | **Kapandı.** `test_para_stogu_uzun_kosu`, `test_dis_ticaret_hesabi`, `test_dis_dunya_sinirli`. Şehir kesesi 10 yıl boyunca düz (raporlar/2026-12-20-k0012-olcum.md). Açık: açılış keseleri, kış açlığı |
| 3b | Ambar ve hasat, ihtikâr maliyetleri; yaşayan işletme: araç, stok, çalışan, sahip ve kiracı ayrımı | Hasat şoku dışarıdan verilmez, hasattan doğar; ambar kaybı ve bağlı sermaye defterde |
| 4 | **Öncelik 2: yeni dükkân açma ve devralma** (10 yıllık koşuda şehir ilk yıl tek fırına iniyor). Anlatım modülü (Y2 yarışması: Google AI Studio, Claude, Codex aynı testlerle) ve meslek değişimi ve sözleşmeler: hamal → çırak → kalfa → kiracı usta → işveren, sonra düşüş; borç, rehin, kefalet, ortaklık, vekâlet | Eski ve yeni işyeri doğru; eski malların akıbeti belli; bot aynı yükselişi yapabiliyor; iflas eden yeniden geçim arıyor |
| 5 | İlişki, bilgi, hukuk: tanıklık, kaynaklı haber, husumet, arabuluculuk, kadı; fırsat sinyalleri (bir hanenin dara düşmesi, ortak araması, botların yükselip düşmesi görünüme dedikodu ve pazar sinyali olarak sızar) | Görmediği ve duymadığı olaya tepki 0; aynı halkadan gelen dedikodu bağımsız kanıt sayılmaz; iki tarafla dostluk mümkün; 60 günde oyuncunun duyduğu yükseliş/düşüş haberi > 0 |
| 6 | Kuşatma ve sonrası | Kapı kapanınca dışarıdaki içeride belirmez; fiyat stok, talep, korku ve narhtan doğar; tarih sabit, kişisel sonuç değişir. Kuşatma sonrası baskı döngüsü: vadesi gelen borç ve kefaletler, kira yenileme, narh denetimi, mevsimlik kervan şokları (AI Studio: oyuncular 35–40. günde bırakıyor) |
| 7 | 35 hane, 200 tohum, oyuncu paneli | Açıklanmayan para ve mal 0; aşırı zenginleşen her hanenin servet kaynağı incelenebilir; O2 ölçüleri |
| 8 | İkinci nesil: miras, vasi, hane bölünmesi, kurucusuz işletme | 20 yıllık hızlı koşuda nüfus ve ekonomi teknik nedenle çökmez; hayatın gerçekliği bantları (H1) içinde |
| 9 | 100 yıl: çözünürlük (oyuncunun sokağı saat saat, şehir gün gün, köyler ay ay; para ve mal korunur), dönem parametreleri, kuşaklar | 100 yıllık koşu bir makinede makul sürede biter; çözünürlük değişiminde sapma 0; H1 bantları 100 yıl boyunca |

Uzlaşmaların durumu: `UZLASMALAR.md`. Sonra (ölçütleri henüz bağlayıcı değil): Sivas ve şehirler arası ticaret; ortak dünya ve 100 yıl.

## Tuzaklar

- Hepsini birden yeniden yazmak. Prototip oynanır kalır; dilim dilim taşınır.
- Dosyayı bölüp aynı ortak değişkenlerle bırakmak (kozmetik ayrım).
- Durumda karşılığı olmayan cümle; durumdan türemeyen fırsat (herkesin karısının bileziği).
- Tek itibar sayısı (`rep`).
- Sohbetin oyuncu adına karar vermesi.
- 12 koşuyla denge kurmak; yapay zekâ oyuncuyu tek ölçü yapmak.
- Hikâye ipliklerini oyuncuya özel görev zinciri olarak yazmak: iplik bir botun kendi planıdır, oyuncu ona rastlar.
- Yeni içerikle yapısal sorunu örtmek; oyuncu zenginleşsin diye para üretmek; zengine gizli ceza; herkesi her şeyden haberdar etmek;
  ihtiyaç çubukları; her güne zorla karar sıkıştırmak; ölüm ya da servet oranını hedef yapmak (Codex).
- Kuralları erken gevşetmek ("ileride lazım olur") ve henüz olmayan davranışa sahte yeşil test yazmak (Fable).

## Prototipten taşınacaklar / atılacaklar

Taşınır: ekonomi kuralları ve sayıları, yer ve hane verisi, tarih omurgası, olay ve dava tabloları, sosyal modelin
kavramları (kesinlik, kanallar, iki taraflı hikâye, budama), ortaklık, yeniden oynatma, iyi metin satırları.

Atılır: dev `act()`, oyuncuya özel alanlar, gömülü metinler, çizimle iç içe durum, tek itibar sayısı, iş kabul eden
sohbet akışları, yoktan fırsat üreteci, sabit adımlı rutinler (yerine hane talimatı).
