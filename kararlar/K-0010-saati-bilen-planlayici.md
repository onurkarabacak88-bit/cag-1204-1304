# K-0010 · Saati bilen planlayıcı

Tarih: 2026-12-20 · Durum: kabul

## Sorun
K-0008 duyarlılık ölçümüne göre "parası olan aç kalmaz" kuralı (G3) yalnız varsayılan sayılarda tutuyordu. Gün planı biraz değişince binlerce haksız açlık çıkıyordu. Kök nedenler:
1. Planlayıcı sabit bir adım listesi veriyordu (git → iş → git çarşı → ekmek al). Liste saatlere bakmıyordu.
2. Fırıncının listesi `bekle × firinci_bekleme` adımı içeriyordu. Bekleme 10 olunca "ekmek al" adımı gün bittikten sonraya düşüyor, fırıncının ailesi hiç ekmek almıyordu. Bekleme 2 olunca fırıncı erken eve dönüyor, tezgâhta ekmek kalıyor, sonradan gelen müşteri alamıyordu.
3. İş bulamayan hamala verilen yedek plan (bağdan odun) listeye **ekleniyordu.** Sonraki adımlar kayıyor, "ekmek al" çarşı kapandıktan sonraya düşüyordu.
4. Gün turları saat saat ilerliyordu (5, 6, 7 … 16); 17'den sonra hiçbir şey olmuyordu. Han ve bağ kapanış saatleri bu yüzden hiç sınanmıyordu (AI Studio).

## Seçenekler
- A) Eksik ekmeği gün sonunda dünyanın kendisi alsın ("otomatik çarşı"). M5 ve S7'ye aykırı: karar dünyaya geçer, oyuncu ile bot ayrışır.
- B) Planlayıcı saat çizelgesini görünümden okusun ve adımları saate yerleştirsin (önerilen).

## Karar
B seçildi:
- **Gün çizelgesi:** turlar gün başından sofraya kadar eşit yayılır, saat = gün başı + tur × (sofra − gün başı) / tur sayısı. Varsayılan çizelge: 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18. Han ve bağ kapanışları artık sınanır.
- **Görünüm:** aktör tur saatlerini ve yerlerin açık saatlerini görür (`saatler`, `acik`). Bunlar herkesin bildiği şeylerdir; S7 korunur.
- **Planlayıcı sabit uzunlukta bir çizelge döner;** boş turlar "bekle"dir.
  - Fırıncı tezgâhı çarşının ilk açık turunda kurar ve çarşının son açık turuna kadar tezgâhta kalır.
  - Herkes ekmeği işinden sonraki ilk açık çarşı turunda almaya çalışır, çarşının son açık turunda da bir kez daha dener ("son çağrı"). Eksiği yoksa bu adım hiçbir şey yapmaz.
- **Yer gerektiren eylem kendi yerine kendisi gider:** ekmek al ve tezgâh → çarşı; iş ara ve işçi al → han; odun → bağ. Bu, mekân kapısından (`yapabilir_mi`) geçer; kapılar kapalıysa gidilemez.
- **Tur içinde önce tezgâhlar kurulur, sonra alışveriş yapılır.** Böylece aynı turda gelen müşteri tezgâhı kaçırmaz.
- **Yedek plan artık listeye eklenmez,** sonraki boş turlara yazılır. Son çağrının yerine yazılamaz.
- **Parametre tanımı P2:**
  - `firinci_bekleme` silindi; fırıncı artık çarşı kapanana kadar kalır.
  - `mal_satis_saati` silindi (K-0009: kervanın varlığı kapıdır, satış zanaatın işleme saatinde olur).
  - Eski kayıtlar `TANIM_GOCLERI` ile P1'den P2'ye geçer.
- Kayıt şeması değişmedi; parametre tanımı göçü kayıt yüklenirken yapılır.

## Neden
Planlayıcı saat bilmeden G3 ancak sayıların şansına kalır. 100 yıl boyunca gün düzeni değişecek: kış, ramazan, kuşatma, sokağa çıkma yasağı. Hepsi açık saatleri değiştirir. Kural her geçerli parametrede tutmalı.

## Ölçüt
- `test_haksiz_aclik_her_gecerli_parametrede` (K-0008'den bekliyordu; bu dilimde yeşile döner)
- `test_planlayici_saat_cizelgesi`
- `test_yedek_son_cagriyi_ezmez`
- `test_rastgele_gecerli_takvimde_haksiz_aclik_yok`
- `test_eski_parametre_tanimi_goc_eder`
- Yeni tutarlılık kuralı: çarşı ve han en az bir turda açık olmalı (rastgele denemede bulunan delik: gün 1'de başlayıp çarşı 6–7 açıkken hiçbir tur çarşıya denk gelmiyordu).
- Mevcut bütün testler. Durum izleri değişir, çünkü davranış değişti; kaydet-yükle eşitliği sürer.

## İtirazlar
- **Codex (K-0009):** "Yapay 1,5 saatlik turlar yerine gerçek eylem süreleri." Kısmen kabul. Turlar artık saate yayılıyor, ama her eylemin kendi süresi (ör. ekmek pişirmek 3 saat) dilim 3a'da kapasiteyle birlikte gelecek.
- **Fable (K-0009):** "Kapanış ve dönüş saatlerinin etkisizliği günün 17'de bitmesinden; turları 20'ye yaymak yeter." Kabul; tam olarak bu yapıldı.
- **"Son çağrı" botları gereksiz yere çarşıya yürütür mü?** Eksik ekmeği yoksa adım hiçbir şey yapmaz ve yer değiştirmez.
