# K-0026 · "Kayseri'de Bir Hafta" ve genişleyebilir çekirdek (katalog)

Tarih: 2026-12-21 · Durum: kabul (tasarımcı: "yeniden bağla")

## Sorun
**1. Oyun sığ.** Beş yapay zekânın oyun yapısı tartışması (`raporlar/2026-12-21-oyun-yapisi-tartisma.md`):
- Ortalama puanlar: vizyon 8,7 · şimdiki derinlik 4,6 · teknik 7,6 · eğlence 7,0.
- Beşi de aynı teşhiste: "Ekonomi derin, hayat sığ." Bot hiçbir şey istemiyor. Çekirdek oynanamıyor. En büyük tehlike, oynanmayan bir simülasyon.

**2. Çekirdek genişlemeye kapalı.** Tasarımcı:
> "Sürekli ekleme olacak; bu yüzden kodun yazımında bir düzenleme gelmeli. İleride diyeceğiz ki seyyar satıcı yok ya da asker yok; ya da bina inşası, şehir büyümesi; bir sınır olsa da zenginleştikçe ev büyüt, lüks artar... Bu eklemelerin gelebileceği şekilde ayarlamalar yapılmalı ki oyun gelişebilsin."

Bugün çekirdekte meslek adıyla yazılmış 40 sabit ya da dal var:
- `dunya.py`: 38
- `piyasa.py`: 1
- `planlayici.py`: 1

Yeni bir meslek, kod dallarını çoğaltarak eklenebiliyor.

## Seçenekler
**Yön:**
- (a) Bugünkü iş sırası: önce ekonomi, hukuk 13. sırada.
- (b) "Kayseri'de Bir Hafta": oynanabilir kısa dilim kabul ölçütü olur, 100 yıl iskelet olarak yanında yürür. Beşinin ortak paydası; Codex ve Fable'ın sıralaması.

**Genişleme:**
- (a) Her yeni şey yeni bir kod dalı. Bugünkü durum; büyüdükçe bakımı imkânsızlaşır.
- (b) Katalog: meslek, mal, bina, ihtiyaç katmanı ve eylem veri kaydıdır. Genel mekanizmalar (motorlar) kayıtları okur.
- (c) Eklenti sistemi: her meslek ayrı bir sınıf. (b)'den esnek, ama oyuncu ile bot için ayrı yollar açma riski taşır (M5).

## Karar
**Yön (b) ve genişleme (b).**

### Yeni kural M9 (genişleyebilirlik)
- Meslek, mal, bina, ihtiyaç katmanı ve eylem `cekirdek/katalog.py` içinde veridir.
- Çekirdekte meslek ya da mal adıyla dal yazılmaz.
- Meslek adı geçen sabit sayısı yalnız azalabilir (cırcır, `test_meslek_dali_artmaz`). İş 0 bitince 0 olur.

### Katalogun taşıyacakları
Hepsi kaynak türüyle; çoğu tahmin.
- **Meslek:** girdi, çıktı, işyeri türü, çalışma saatleri, beceri, açılış hane sayısı ve kesesi.
  - Bir meslek, iki genel mekanizmanın bileşimidir:
    - **üretici:** girdiyi dönüştürür;
    - **satıcı:** tezgâh ve fiyat kararı verir.
  - Hamal ise **emek satıcısıdır**.
  - Örnekler: seyyar satıcı, sabit yeri olmayan bir satıcıdır. Asker, emek satıcısıdır; işvereni kale, ücreti gündeliktir.
- **Mal:** birim, bozulma (ekmek yaşı gibi), yığılma sınırı, hangi ihtiyacı karşıladığı.
- **İhtiyaç katmanları:** ekmek → katık → yakacak → barınma → giysi → itibar/lüks.
  - Her katmanın kişi başı miktarı ve önceliği var.
  - Yoksul hane önce alttakini karşılar; zenginleşen hane üst katmanlara harcar. Tasarımcının "lüks artar" isteği budur.
  - Yeni bir katman (ör. eğitim, hamam) bir kayıttır.
- **Bina ve konut:** sahip, oturan haneler, kapasite, kira, durum, mahalle, arsa.
  - Sur içi arsa sınırlıdır; sınır dolunca kira yükselir ya da varoş doğar. Tasarımcının "bir sınır olsa da" dediği budur.
  - Zenginleşen hane evini büyütür: yapı ustasına iş, malzemeye talep, hamala yük.
- **Eylem:** ad, yer, süre, ön koşul.
  - `yapabilir_mi` katalogdan okur.
  - Metin arayüzü kullanılabilir eylemleri buradan listeler.

### Genel mekanizmalar (motorlar)
Bunlar meslek bilmez, kayıt okur:
- piyasa (teklif ve fiyat),
- üretim (dönüşüm),
- emek pazarı,
- ihtiyaç ve tüketim,
- konut,
- yükümlülük,
- bilgi,
- planlayıcı.

### Yeni iş sırası
`IS_SIRASI.md` "Kayseri'de Bir Hafta" olarak yeniden yazıldı:

| Sıra | İş |
|---|---|
| 0 | Katalog |
| 1 | Metin arayüzü |
| 2 | İsteyen bot (ihtiyaç katmanları ve uzun hedef) |
| 3 | Söz, yükümlülük, kişiyi bulmak ve ince hukuk |
| 4 | Saraç zinciri |
| 5 | Hafta testi |
| 6 | Kaba 100 yıl iskeleti (doğum, ölüm, miras, hane kurma ve bölünme, konut ve kira) |

### Bakım ve hata düzeltme
Tasarımcı: "bakımı, işleyişi, ilerde kodda hatanın düzeltimi".
- **Küçük parçalar.** `dunya.py` bugün 1.201 satır; her şey içinde. H0 ile genel mekanizmalar `motorlar/` altına ayrı dosyalara taşınır.
  - Her motor kendi klasöründe dört parçayı taşır (M7): `KURAL.md`, veri, değişmez testleri, ölçüm.
  - Bir hata çıktığında hangi dosyaya bakılacağı belli olur.
- **Boyut cırcırı.** `dunya.py` artık büyüyemez (`test_dunya_buyumez`, en çok 1.201 satır); yalnız küçülür. Yeni iş yeni bir motor dosyasına yazılır.
- **Her hata önce bir testle yakalanır.** Önce test, sonra kod (S3). Düzeltilen her hata bir test olarak kalır. Böylece aynı hata 100 yıl boyunca geri gelemez. Bugün 128 test bu görevi görüyor.
- **İz sürülebilirlik.** Her para ve mal hareketi neden koduyla defterde, her olay günlükte. "Kesem neden azaldı?" sorusunun cevabı defterden okunur; tahmin edilmez. Grok'un prototipte yakaladığı "açıklamasız para" hatası çekirdekte yapısal olarak imkânsızdır (G8).
- **Kayıt göçleri.** Kayıt biçimi değişince eski kayıtlar göç adımıyla yeni biçime taşınır (D2). Oyuncunun eski oyunu bozulmaz.

### Süreç (Fable'ın "süreç ağırlığı" eleştirisi)
- Yön kararlarına bütün yapay zekâlar katılır.
- Uygulama denetiminde tek denetçi yeter; Codex ve Fable sırayla.
- Keşif ölçümü 5 tohumla, onay ölçümü 20 tohumla yapılır.

## Neden
- **Katalog:** Tasarımcının listesi (seyyar satıcı, asker, inşaat, büyüme, lüks) beş ayrı kod dalı değil, beş kayıt artı iki mekanizma (konut, ihtiyaç katmanı) olur. 100 yıl boyunca eklenecek her yeni şeyin maliyeti düşer, ve bot ile oyuncu aynı kaydı okur (M5).
- **Önce katalog:** Önce metin arayüzü yapılırsa, arayüzün eylem listesi bugünkü sabit dallara bağlanır ve katalogdan sonra yeniden yazılır.
- **Hafta testi kabul ölçütü:** Beş yapay zekânın da uyardığı tehlike, yani oynanmayan simülasyon, ancak insanın ve başka bir yapay zekânın gerçekten oynamasıyla ölçülür.

## Ölçüt
- **Hemen yeşil:** `test_meslek_dali_artmaz`, `test_dunya_buyumez`.
- **Dilim 4'te yeşile dönecekler (strict xfail):**
  - `test_cekirdekte_meslek_dali_yok`
  - `test_yeni_meslek_kodsuz_eklenir` (seyyar satıcı yalnız kayıtla yaşar)
  - `test_ihtiyac_katmanlari_servetle_genisler`
  - `test_konut_buyutulur_ve_kira_dogar`
  - `test_hafta_testi`
- **İş 0'ın kabulü:** katalog öncesi ve sonrası aynı tohumla aynı dünya izi. Davranış değişmeden yapı değişir.

## İtirazlar
- **Fable:** "esnaf kethüdası" ve ahilik 1211 için doğrulanmadı. Cevap: katalogdaki kurum adları kaynak türü taşır; birincil metin görülmeden "tarih" yazılmaz.
- **Codex:** 35 haneyi 100 yıl sabit tutmak büyük hata. Cevap: kabul. Hane kurma ve bölünme 6. işte. Konut varlığı katalogda olduğu için hane sayısı artık sabit değil.
- **AI Studio ve Gemini:** önce prototipteki çarşı düzelsin. Cevap: prototip donmuş, yerini çekirdek alacak. Yatırım çekirdeğe gider. Oyuncuyu yanıltan prototip hataları yalnız `[prototip-hata]` ile.
- **Claude, kendine:** Katalog bir "her şeyi veri yap" tuzağına dönebilir. Sınır: veri, *ne* olduğunu söyler; *nasıl* işlediği motorun kodudur. Bir kayıt yeni bir davranış istiyorsa, önce o davranışı genel bir mekanizma olarak yazan bir karar gerekir.
