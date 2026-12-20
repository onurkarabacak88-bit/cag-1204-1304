# K-0012 · Dilim 3c: sınırlı dış dünya (köy, kervan, odun, lüks)

Tarih: 2026-12-20 · Durum: kabul (uygulandı; AI Studio denetimi bekliyor, Y4)

## Sorun
10 yıllık koşu (raporlar/2026-12-20-uzun-kosu.md): şehrin kesesi 10 yılda 47 katına çıkıyor. Bir yıllık ölçüm:
- **Giren:** kervana mal satışı 2.704 G, kervan gündeliği 2.247 G, odun 736 G.
- **Çıkan:** buğday 2.535 G, ham mal 514 G, katık 361 G.
- **Net:** her yıl +2.277 G.

Üç alıcının (kervan, odun alıcısı, köy) bütçesi yok; para "dış" denen tek bir kuyudan sebepsiz geliyor. Ayrıca zanaatkâr ham malı 30 pula alıp 110 pula satıyor, günde en çok 80 pul kazanıyor. Bu, hamalın gündeliğinin (100) altında; zanaatkârlar 60 günde batıyor.

Uzlaşmalar (K-0009, `UZLASMALAR.md`):
- Dördü de dış dünyanın sınırlı olmasını istedi.
- Fable: köy de alıcı olmalı.
- Codex: kervanın kesesi açıklamasız yenilenmemeli; taşıma kapasitesi, kalış süresi olmalı.
- Gemini: Kayseri mevsimlik bir kavşak.
- Fable ve Codex: gündelik ve mal alımı ayrı bütçeler.

## Seçenekler
- A) Tek "dış" hesabı, günlük alım sınırıyla. Basit, ama para yine sebepsiz gelir ve gider; dış ticaret hesabı tutulamaz.
- B) **Dış dünya gerçek hesaplarla** (önerilen). Köy bir hesaptır: şehre buğday, katık, ham mal ve odun satar, kazandığıyla şehirden mal alır. Her kervan geldiğinde açılan bir hesaptır: getirdiği para kayıtlı girer, harcadığı şehirde kalır, kalanıyla gider. "Dış" yalnız kervanın geliş ve gidişinde görünür.

## Karar
B seçildi:
- **Köy** (`koy` hesabı, açılış kesesi parametre):
  - Değirmenin buğdayı, bakkalın katığı, zanaatkârın ham malı ve fırının eksik odunu köyden alınır; para köye gider.
  - Köy her gün kesesinin küçük bir payıyla şehirden zanaat malı alır.
  - Böylece şehirden köye giden para kendiliğinden geri döner (Fable'ın sızıntı uyarısı).
- **Kervan:**
  - Geliş olasılığı mevsime bağlıdır (yazın çok, kışın az); oyun Temmuz 1211'de başlar.
  - Her kervanın bütçesi, kalış süresi ve günlük hamal işi (zarla, parametre aralığında) vardır.
  - Geliş: dışarıdan bütçe kadar para girer (`kervan_gelisi`); getirdiği lüks mal aynı anda mal defterine girer.
  - Bütçe ikiye ayrılır (Fable, Codex): iş payı (hamal gündeliği) ve mal payı (zanaat ve ticaret malı). Biri öbürünü yiyemez.
  - Gidiş: kalan para dışarı çıkar (`kervan_gidisi`). Kese açıklamasız yenilenmez.
- **Lüks:** kesesi bir eşiği aşan her hane (yalnız tüccar değil; ölçümde servet değirmenciye birikti), eşik üstünün küçük bir payıyla şehirdeki kervandan lüks mal alır. Şehirdeki fazla paranın gerçek çıkış yolu budur: ithalat. Lüks tüketilir; itibar etkisi dilim 5'te.
- **Zanaat ve ticaret malı stoklanır,** hemen dışarı satılmaz. Köy ve kervan stoktan alır. Stok sınırı dolunca ham mal alınmaz (Fable: bedava depolanan stok açığı).
- **Odun şehrin içinde:**
  - Fırın somun başına odun yakar. Odunu önce hamalların stoğundan, kalanını köyden alır.
  - Hamalın odunu artık sınırsız dış alıcıya değil, fırının ihtiyacına satılır.
  - Ekmeğin maliyeti un ve odundan oluşur (Codex: emek ve odun).
- **Zanaat satış fiyatı 110'dan 180 pula çıkarıldı:** beceri primi gündeliğin 1,5 katı. Kaynak türü **tahmin**; beceri primi için kaynak taraması açık iş.
- **İşçi yalnız gerekince tutulur ve bir birim üretir** (`isci_gerekli`). Ölçümde bulundu: dilim 2'den beri esnaf her gün işe yaramayan bir işçiye gündelik ödüyordu; zanaatkârlar bu yüzden batıyordu.
- **Odun birikmez:** hamal elinde `odun_stok_siniri` kadar satılmamış odun varken yenisini toplamaz; planlayıcı bunu görünümden bilir (S7).
- **Değirmen de batar:** un satamayan ve buğday alamayan değirmen `iflas_gun` gün sonra kapanır, hane gündelikçi olur; şehrin son değirmeni kapanmaz (fırındaki kuralın aynısı). Ölçümde bulundu: batmış değirmenci yıllarca her gün aç kalıyordu.
- **Son çağrı tekrarı:** çarşının son turunda önce müşteriler, sonra dükkâncılar alışveriş yapar; aynı turda eline para geçen biri bir kez daha dener. Ölçümde bulundu: bakkal son çağrıdan sonra katık satıp sofraya parayla, ekmeksiz oturuyordu (haksız açlık).
- `odun_satisi`, `mal_satisi`, `kervan_gundelik` artık dışarıyla değil, köy ve kervan hesaplarıyla yapılır. Kayıt sürümü 8, göç `_goc_7_8` (köy kesesiz açılır, kervan yok).

## Neden
100 yıllık bir dünyada para ancak açıklanabilir yollardan girip çıkabilir. Kervanın getirdiği ile götürdüğü arasındaki fark gerçek dış ticaret dengesidir. Köy ile şehir arasındaki döngü gerçek kır-kent ilişkisidir. İkisi de defterde görünür; "dış" bir sebepsiz para kuyusu olmaktan çıkar.

## Ölçüt
- `test_dis_dunya_sinirli`: kervansız gün dışarıya mal satışı yok; dış para yalnız kervan geliş ve gidişinde akar.
- `test_dis_ticaret_hesabi`: kervan kesesi açıklamasız yenilenmez; köy şehirden alır.
- `test_para_stogu_uzun_kosu`: 10 yıl, 5 tohum; hiçbir yıl açılışın altına düşmez (deflasyon yok) ve ilk yılın sonundaki kesenin yarısı ile iki katı arasında kalır (ölçütün değişmesi için İtirazlar'a bak).
- `test_dis_akisi_mal_karsiligi` (K-0005): her dış ödemenin mal karşılığı var; kervan gelişinde lüks mal girer.
- Bütün eski testler.
- 10 yıllık koşu ve sakin/kıtlık karşılaştırması raporda.

## İtirazlar
- **Claude, Fable'ın ölçütüne:** "açılışın yarısı ile iki katı" ölçütü tutmuyor, ama sorun sızıntı değil açılış. 5 tohumda şehir kesesi ilk yılda 523 G'den 2.260–2.660 G'ye çıkıyor, sonra 9 yıl boyunca 2.780–3.400 G arasında düz kalıyor. K-0012'den önce ise 10 yılda 47 katına çıkıyordu. Yani dış dünya kapandı, açılış keseleri (tahmin) dengenin altıda biri. Ölçüt ilk yılı ısınma sayacak şekilde değişti, deflasyon koşulu eklendi. **Açık karar:** açılış keselerini dengeye mi çekmeli, yoksa 1211 Kayseri'si gerçekten mi bu kadar yoksul başlıyor? Kaynakla karar verilecek; Fable ve AI Studio denetlesin.
- **Ölçülen ama çözülmeyen:** sakin yıllarda son yıl açlığı %9–20; çoğu kışın işsiz kalan hamallar (kervan yok, odun sınırlı). Gerçekçi bir mevsim yükü mü, yoksa eksik iş mi (kış işleri, ambar)? Dilim 3b'de ölçülecek.
- **"Zengin" hane artık zengin değil:** tüccarın yıllık kazancı yaklaşık 80 G; katıkta tek bakkal tekel oldu. Tüccarın sermayesi, kredisi ve uzak ticareti yok. Dilim 4 (dükkân açma, ortaklık) ile birlikte ele alınmalı.
- **Köyün kendisi de bir ekonomidir** (hasat, vergi, nüfus); burada yalnız bir kese ve harcama payı. Hasat dilim 3b'de köye bağlanacak.
- **Lüks bir çıkış yolu olarak tasarlandı,** gerçek ithalat sepeti (kumaş, baharat, tuz) kaynakla kurulmalı.
- **Vergi** (bac, öşür, Moğol haracı 1243 sonrası) en büyük gerçek çıkış yollarından biri; dönem parametresi olarak dilim 6'da.
- **Zanaat fiyatı hâlâ sabit;** piyasa kuralı (K-0011) zanaat malına da uygulanmalı. Bu karar yalnız alıcıyı sınırlıyor.
