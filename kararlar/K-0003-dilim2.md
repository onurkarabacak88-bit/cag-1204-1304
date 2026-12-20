# K-0003 · Dilim 2: tek sokak, gerçek geçim (başlangıç)

Tarih: 2026-12-20 · Durum: kabul, uygulama sürüyor

## Sorun
K-0002 dilim 2'yi tanımladı. Oyun testlerindeki kök sorunlar (mağdurun hafızası, görünen ≠ gerçek fiyat, mekân, rutinin eski işyerine
gitmesi) en küçük hâlleriyle bu dilimde kapanmalı; yoksa sonraki dilimler bunların üstüne kurulur.

## Seçenekler
1. Prototipteki 220 KB kodu modüllere bölmek. Reddedildi (K-0002 tuzaklar: kozmetik bölme).
2. Yeni çekirdekte mekân, teklif ve planlayıcıyı ayrı modül olarak yazıp dünyayı eşzamanlı turlara geçirmek. Seçildi.

## Karar
- `cekirdek/mekan.py`: `yapabilir_mi`, konum (tek değer), kapılar, açık saatler, eylemin yeri.
- `cekirdek/teklif.py`: teklif nesnesi ve `kabul` (görünen = gerçek, en büyük karşılanabilir miktar, süre, asgari, çifte satış yok).
- `cekirdek/planlayici.py`: `karar(aktor, gorunum)`; hamal, işveren, fırıncı, esnaf planları; iş bulamayınca `yedek` (bağlardan odun).
- `cekirdek/dunya.py`: gün eşzamanlı turlarla işler; işçi pazarı tur sonunda kapanır; işveren ve işçi aynı yerde olmalı;
  ekmek yalnız tezgâhtaki teklif nesnesinden alınır; `cebe_el` eylemi ve mağdurun inanç kaydı; işveren bildiği faili almaz.
- Kayıt şeması 2. sürüm (mekân, inanç, işyeri); 1. sürüm henüz yayımlanmadığı için göç gerekmedi (D2).
- Bu dilimde henüz yapılmayanlar, `xfail` olarak bekliyor: mal defteri ve parti sahipliği, kira sözleşmesi, O2 ölçümü.

## Neden
Fable, Codex ve Gemini'nin dilim 2 ölçütleri birleştirildi; en çok can yakan üç hata (mağdur, fiyat, mekân) önce kapatıldı.

## Ölçüt
- Kapananlar: `test_bot_karar_gorunum_alir`, `test_teklif_nesnesi`, `test_kapasite`, `test_mekan_tutarliligi`,
  `test_rutin_guncel_isyeri`, `test_magdur_ikiz_tohum`; dilim 1 kapıları (`test_para_sapmasi_sifir`, `test_haksiz_aclik_yok`,
  `test_kaydet_yukle_ayni_iz`) yeşil kalmalı.
- Bekleyenler (dilim 2 kapanmadan kapanmalı): `test_mal_parti_sahipligi`, `test_kira_sozlesmesi`, `test_o2_olcum`.
- Dilim 2'nin kapanış ölçütleri (MIMARI.md ve Fable'ın on maddesi): 200 tohumda açıklanmayan pul ve mal 0; kaydet-yükle aynı iz;
  oyuncu hanesi bota çevrilince kod yolu değişmez; bulunmayanla işlem 0; teklif aynen icra; ikiz tohum mağdur; rutin güncel işyeri;
  para pompası 0; bozukluk bantları (`esikler.toml`).

## İtirazlar
- **Claude'un kendi itirazı:** dünyayı turlara geçirmek dilim 1'in ekonomi dengesini değiştirdi (fırıncı ve değirmenci 30 günde
  60–80 G biriktiriyor, zanaatkâr 1 G'ye düşüyor). Denge bu dilimde ölçülmedi; O1 gereği 200 koşulu ölçüm, mal defteri ve kira geldikten sonra yapılacak.
  Bu sayılar bugün oyun dengesi olarak okunmamalı.
- **Codex (K-0002 incelemesinden):** dilim 2'nin başarısı oyuncunun hayatta kalmasıyla değil, bir açlığın hangi kararlardan, stoklardan,
  fiyatlardan ve insanlardan doğduğunun eksiksiz açıklanabilmesiyle ölçülmeli. Karşılık: `gunluk_kayit` her eylemin sonucunu ve sebebini
  tutuyor; açıklama katmanı (anlatım) dilim 4'te bu kayıttan beslenecek.
