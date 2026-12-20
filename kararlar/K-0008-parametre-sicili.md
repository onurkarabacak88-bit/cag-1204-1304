# K-0008 · Parametre sicili, hayatın gerçekliği ve kayıt göçü

Tarih: 2026-12-20 · Durum: kabul (Google AI Studio denetledi, Y4)

## Sorun
Tasarımcı: "Bu uzun soluklu, birçok parametresi olan bir oyun olacak. Derdim 100 yıllık bir simülasyonu gerçekten yaşamak. Gerçek yaşam zorlukları, gerçek zenginleşme yolları; gerçekten yaşanan bir dünya gibi düşün."

Durum:
- Ekonominin bütün sayıları (gündelik, un, buğday, ekmek fiyatı, nüfus, keseler, saatler, olasılıklar) `dunya.py`, `mekan.py`, `planlayici.py` içine gömülüydü. Birimi, aralığı ve dayanağı hiçbir yerde yazmıyordu.
- D2 ihlali (Claude'un kendi hatası): kayıt sürümü 3'ten 4'e, sonra 5'e çıkarıldı, ama kural "ilk şema değişikliğinden itibaren göç zorunlu" dediği hâlde göç yazılmadı. Test bunu yakalamıyordu.
- 100 yıl boyunca fiyatlar ve koşullar değişecek (kıtlık, 1243 Kösedağ, yol kesilmesi). Sabit sayı bunu taşıyamaz.

## Seçenekler
- A) Sayıları bir TOML dosyasına taşımak. Çekirdek dosya okuyamaz (M1). Bunun için ya M1 delinir ya da yükleyici çekirdek dışında kalır ve testler her yerde iki yol taşır.
- B) Çekirdek içinde yalnız veri olan bir sicil (`cekirdek/parametreler.py`): her sayı kimliğiyle (birim, aralık, kaynak, atıf, açıklama). Dosya okumaz, M1 korunur. Değişiklik S1 gereği karar ister.
- C) Sayıları yerinde bırakıp yorumla belgelemek. Denetlenemez, reddedildi.

## Karar
B seçildi:
- `Parametreler` değişmez bir nesnedir. Dünya, mekân ve planlayıcı (görünümdeki `aliskanlik` alanıyla) sayıları ondan okur. Değişen değerler kayda girer (kayıt sürümü 6).
- Yapısal sabitler sicilde adlandırıldı: BINDE, PUL_G, GUN_SAAT, SONSUZ_AN, IZ_UZUNLUK, KAYIT_SURUMU, EN_ESKI_KAYIT. Zar algoritmasının sabitleri `Zar` ve `alt_zar` içinde, açık istisna olarak kaldı.
- Göç: `goc()` ile v3 → v4 → v5 → v6. Eski kayıt örnekleri eski commit'lerde üretilip `testler/veri/` altına kondu. v5 örneği göçten sonra, v5 koduyla birebir aynı izi sürdürüyor.
- `araclar/duyarlilik.py`: her parametre yarıya ve iki katına çekilir; açlık oranı, hamal kesesi, haksız açlık ve en zengin onda birin payı ölçülür.
- KURALLAR'a G bölümü eklendi: P1–P6 ve H1 (hayatın gerçekliği bantları). D2'nin denetimi güçlendirildi.
- Davranış değişmedi: 12 tohum × 30 gün, sicilden önceki ve sonraki durum izleri birebir aynı.

## Neden
Uzun soluklu simülasyonları kod değil, dayanağı unutulmuş sayılar bozar. "Gerçekçi" iddiası iki şeye dayanmalı: tek tek sayıların kaynağına (P2: tarih / tahmin ayrımı açık) ve sonuçların gerçekliğine (H1: yükselme, düşme ve servetin el değiştirmesi ölçülür). Bugün 48 parametreden hiçbiri "tarih" kaynaklı değil. Bu dürüstçe yazıldı ve ilk kaynak taraması ayrı bir iş.

## Ölçüt
- `test_cekirdekte_ciplak_sayi_yok`
- `test_parametre_kimlikleri_tam`
- `test_parametre_kullaniliyor`
- `test_parametre_dogrulama`
- `test_parametre_etkili_ve_kayitta`
- `test_bilinmeyen_parametre_tanimi_reddedilir`
- `test_eski_kayit_goc_eder`
- Bekleyenler:
  - `test_donem_parametresi_tarihten_gelir` (dilim 6)
  - `test_gerceklik_bantlari` (dilim 8)
  - `test_haksiz_aclik_her_gecerli_parametrede` (dilim 2)
- Bozma denemeleri: çıplak sayı eklemek, ölü parametre eklemek, atıfsız "tarih" yazmak ve bir göç adımını silmek denendi. Dördü de yakalandı.

## Duyarlılık ölçümünün bulguları (raporlar/2026-12-20-duyarlilik.md, 20 tohum × 30 gün)
1. **G3 yalnız varsayılan sayılarda tutuyor.** Gün başı 2'de, sofra saati 10'da, tur sayısı 4'te, çarşı kapanışı 10'da, fırıncı beklemesi 2 ya da 10 olunca binlerce haksız açlık çıkıyor. Kök neden: planlayıcı saatleri bilmiyor, sabit bir niyet listesi veriyor; listeyle açık saatler çakışınca ekmek varken alınamıyor. Bekleyen test yazıldı. Ayrıca takvim parametreleri arasında tutarlılık kuralı gerekiyor (ör. sofra ≥ gün başı + tur sayısı).
2. **Fiyat piyasadan doğmuyor.** Un fiyatı yarıya inince açlık %10'dan %69'a fırlıyor. Değirmenci buğdayı 3 pula alıp unu 2 pula satıyor, her somunda zarar ediyor ve fiyatını değiştiremiyor. Ekmek fiyatı yarıya inince de aynı şey oluyor. Gerçek bir dünyada değirmenci fiyatı yükseltir ya da işi bırakır. Fiyatlar sabit parametre değil, stok, maliyet ve talepten doğan durum olmalı. Parametre ancak başlangıç ve sınır olabilir. Bu, gerçek zenginleşme ve gerçek yoksullaşma için şart; dilim 3'e (yaşayan işletme) yazıldı.
3. **Etkisiz 12 parametre:**
   - Hırsızlık parametreleri: botlar hiç çalmıyor, yalnız dışarıdan verilen niyetle çalışıyorlar.
   - Evde kalan ekmek payı: haneler artırmıyor.
   - Yedi saat parametresi: olayların yalnız etiketi, davranışa girmiyor.
   - Han ve bağ kapanışı: kimse o saate kadar kalmıyor.
   Kararlar: Hırsızlık parametreleri G7 (mağdurun hafızası) testi için kalır, bot davranışı dilim 5'te gelecek. Saat etiketleri, mekân ve çözünürlük motoru onları kullanana kadar "tasarim" olarak kalır. Hiçbiri silinmedi, gerekçesi bu dosyada.
4. **Güçlü parametreler:** kişi başı ekmek, hane büyüklüğü, gündelik, un/buğday/ekmek fiyat zinciri. Kaynak taraması bunlardan başlamalı.

## İtirazlar
- **Claude, kendi önerisine: "Her parametre kaynaklı olmalı."** Bugün olamıyor; 1211 Kayseri için fiyat listesi yok. Cevap: kaynak alanı "tahmin" değerini açıkça kabul ediyor. Sahte "tarih" yazmak P2 testiyle engelleniyor (atıf zorunlu).
- **Tasarımcıya karşı: "Çok parametre zenginlik değildir."** Etkisiz parametre birikimi, oyunu anlaşılmaz yapar. P3 ve P5 bunu sınırlıyor. 12 etkisiz parametre bu dosyada gerekçelendirildi; bir sonraki ölçümde hâlâ etkisizse silinir.
- **"Takvim saatlerini parametre yapmak gereksiz, sabit kalsın."** Kısmen kabul. Saat parametreleri `tasarim` kaynaklı ve dar aralıklı olmalı; ölçüm, geniş aralıkların G3'ü kırdığını gösterdi. Aralık daraltma ve parametreler arası tutarlılık kuralı, planlayıcı düzeltmesiyle birlikte yapılacak.
- **Google AI Studio denetimi (Y4, 2026-12-20).** 6 dosyayı okudu; okumadığı planlayici.py ve mekan.py için "belirsiz" dedi. Bulgular ve karşılıkları:
  1. *P1 istisnası ada göre:* `motorlar/` altında `class Zar` yazarak çıplak sayı kaçırılabiliyor. **Doğrulandı, düzeltildi:** istisna artık dosya + ad; sabitlerden sayı üretme (`1+1`) de yakalanıyor.
  2. *P3 sahte yeşil:* yorumda geçen ad testi geçiriyordu; `*_kapanis` hiç okunmasa da geçiyordu. **İkisi de doğrulandı, düzeltildi:** test AST tabanlı, docstring sayılmıyor, dinamik okuma yalnız `getattr(p, f"...")`. Düzeltirken bir açık daha çıktı: `f"h{id}"` hesap kalıbı her "h…" adını aklıyordu, o da kapatıldı.
  3. *Parametreler arası tutarlılık yok.* **Kabul:** `TUTARLILIK` eklendi (aralıklar, gün planı sırası, sabit fiyat döneminde değirmen ve fırın marjı); `test_parametreler_arasi_tutarlilik`.
  4. *Parametre tanımı için göç yok.* **Kabul:** `TANIM_GOCLERI` (ad eşlemesiyle); şimdilik boş.
  5. *Kurulum parametreleri (hane, kese) ile dönemlik akış parametreleri (fiyat, kervan) aynı nesnede.* **Kabul, dilim 6'ya:** dönem değerleri yalnız akış parametrelerine uygulanacak; kurulum parametreleri dünyanın doğuşunda bir kez okunur.
  6. *Kıtlıkta para yığılıyor:* ekmek yokken hamal harcayamıyor, kesesi 8 G'den 24 G'ye çıkıyor. Raporda atlanmıştı. **Kabul:** bu, fiyatın piyasadan doğmamasının ikinci yüzü; gerçek kıtlıkta para değer kaybeder, ekmek pahalanır. Dilim 3 fiyat motorunun ölçütüne yazıldı.
  7. *`han_kapanis` ve `bag_kapanis` hiç sınanamıyor:* son tur saat 16'da bitiyor. **Kabul:** "etkisiz" gerekçesi bu; aralıkları planlayıcı düzeltmesiyle birlikte gözden geçirilecek.
  8. *`firinci_bekleme=10` iken de haksız açlık:* kök neden yalnız "planlayıcı saati bilmiyor" olmayabilir; teklif ve kapanış saatleri çakışıyor olabilir. **Açık:** bekleyen testte bu küme duruyor; kök neden düzeltmede ayrıca yazılacak.
  9. *H1 için tarihsel nicel seri yok* (İbn Bîbî, Aksarâyî ve vakfiyeler çerçeve veriyor, sayı vermiyor). Bantlar erken Osmanlı tahrir ve narh kıyaslarıyla, açıkça "tahmin" olarak konmalı. **Kabul.** Önerdiği ek ölçütler (kuşaklar arası servet sıralaması değişimi, üst %10 payı, kıtlıkta sınıflar arası açlık farkı, fırın ve değirmen yoğunlaşması) H1 aday listesine alındı.
