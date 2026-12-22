# K-0029 · Kötü oyun oyuncuyu batırır, oyunu çökertmez (fırın ve değirmen oyuncuya geçer)

Tarih: 2026-12-22 · Durum: kabul (tasarımcı, 22 Aralık; rollerin düzeltmeleriyle)

## Sorun
Sekiz yapay zekânın canlı haftasının ilk iki günü (raporlar/2026-12-22-sekiz-yapay-zeka-bir-hafta.md):
- Fırıncı Yusuf'un tek komutu (`tezgah aç ekmek`) fırının ekmek teklifini ezdi, fiyat yedek değere (100 pul) düştü.
  Bedelini Yusuf değil şehir ödedi: üç hane ekmeğin dibinde aç yattı. Yusuf'un kendisi de aç yattı (H1).
- Mal adı taşımayan bir kayıt sunucuyu düşürdü; Yakub'un ekranı açılmadı (H3).
- Fırın ve değirmen kendi kendine işliyor; fırıncının ve değirmencinin kolu yok. Yusuf ve Yakub seyirci kaldı.

Tasarımcı (2026-12-22): "Oyunu çökertmemeli, onu batırmalı." Rekabet için ikinci bir fırıncı istedi.

## Seçenekler
1. Yalnız hataları yamamak. Kolsuz fırıncı seyirci kalır; rekabet yine olmaz.
2. Fırını ve değirmeni katalog mesleğine taşımak; oyuncuya pişirme, fiyat, un alımı kollarını vermek; kötü kararın
   bedelini yalnız o haneye yüklemek; rakip fırıncıyı aynı komutlarla oynatmak.

## Karar
Seçenek 2. Üç ilke:
1. **Sınırlama ilkesi:** Bir oyuncu kararı yalnız kendi hanesinin kesesini, stoğunu, sözünü ve ününü bozabilir.
   Şehrin ekmek arzı tek bir oyuncunun fiyatına bağlı kalamaz. Pahalı ya da kapalı fırının müşterisi rakibe gider.
2. **Sunucu düşmez:** Bir komut ya da kayıt ekranı ve günü düşüremez. Hata olursa gün geri alınır (K-0028) ve
   oyuncuya "olmadı: neden" diye söylenir. Sessiz boş dönüş de yoktur (H4).
3. **Batmanın yolu açıktır:** Kese biter → veresiye ve borç → vadesi geçen söz kredi sınırını düşürür → girdi
   alınamaz → fırın söner. Sönen fırın kapatılır, satılır ya da kiraya verilir; fırıncı gündelikçiye düşer. Hane
   ölmez, iş batar.

**Doymayan şehir arzı büyütür (tasarımcı, 2026-12-22):** Şehir doymadıysa öbür fırınlar ertesi gün daha çok
pişirir. Mekanizma yarı yarıya var: fırın yarınki miktarı `satıldı + eli boş dönen` ortalamasından kuruyor ve
büyümeye yarı yolda gidiyor (`piyasa.pisirilecek`). Ama "eli boş döndü" sinyali yalnız müşterinin **alıştığı** fırına
gidiyor ve yalnız o fırının tezgâhı boşsa. 1. günde alışılan fırın Yusuf'tu; tezgâhı 100 pullük ekmekle doluydu, bu
yüzden hiçbir fırın sinyal almadı ve kimse ertesi gün fazla pişirmedi. Düzeltme: müşterinin uğrayıp boş bulduğu her
fırın "mal kalmadı" kaydeder; pahalı bulduğu fırın "pahalı buldu" kaydeder (fiyatını düşürmek onun kararı). Böylece
pahalı fırının müşterisi ucuz rakibin yarınki hamuruna yazılır.

Kollar (taslak): `pişir N`, `fiyat <mal> N`, un yalnız değirmenciden alınır, hanesine kendi ekmeğinden ayırır,
rakibin fiyatı yalnız görüldüyse ya da duyulduysa bilinir (G11). Değirmenci kime kaça un satacağını seçer.
Rakip fırıncı (Bedros, ikinci halka): oyuncu yoksa bot aynı komutlarla oynar (M5, oyuncuya özel dal yok).

## Rollerin düzeltmeleri (22 Aralık 2026, kabul)
- Un tek kaynağa bağlanmaz: birden çok değirmen (bot taban) ve pahalı kervan unu (Fable, Codex, Kimi, Gemini, AI Studio).
- Ertesi gün büyüme un, odun, işyeri kapasitesi ve kredi ile sınırlıdır; karşılıksız mal doğmaz (Fable, Codex, AI Studio).
- Talep defteri üç nedeni ayırır: mal kalmadı, pahalı buldu, ödeyemedi; aynı ihtiyaç bir kez sayılır (Codex).
- "Haksız açlık": hanenin bulunduğu yerde ya da erişebildiği çarşıda, kesesinin yettiği fiyattan ekmek varken aç yatması.
- Doymayan şehir testi ikiye bölünür: girdi yeterliyse açlık sıfıra döner; yetersizse un açığıyla orantılı kalır.
- Paket dört karara bölünür: K-0031 (kayıt sözleşmesi ve sessiz başarısızlık yasağı), görünürlük, talep defteri, işyeri/tarif.

## Neden
Tasarımcının deneyim tanımı ("yapamıyorsa fırını batırmalı") ve canlı haftanın kanıtı. Şehrin dört fırını zaten
var; eksik olan rakip sayısı değil, fırıncının elindeki koldur.

## Ölçüt
- `test_kotu_fiyat_yalniz_firinciyi_batirir`: bir fırın fiyatı 10 katına çıkarınca şehrin haksız açlığı artmaz,
  o fırının kesesi düşer.
- `test_rastgele_hafta_sessiz_eylem_yok_ve_ekran_dusmez` (K-0031): bütün komutlar × bütün hayatlar, bir hafta rastgele planla; ekran ve gün düşmez.
- `test_ekmek_al_sonucu_kaydedilir_ve_nedeni_yazilir` (K-0031).
- `test_iki_firin_fiyatla_musteri_paylasir`.
- `test_doymayan_sehir_yarin_fazla_pisirtir`: bir fırın pahalıya kaçınca ertesi gün öbür fırınların pişirdiği artar,
  üçüncü gün haksız açlık sıfıra döner.
- 10 yıllık sakin/kıtlık karşılaştırması, aynı tohum (piyasa değişikliği).

## İtirazlar
- (Claude) İkinci fırıncı istendi; itirazım: şehirde zaten dört fırın var, kolsuz bir beşinci rekabet getirmez.
  Cevap: önce kollar, sonra rakip. Rakip, yeni bir fırın yerine kataloğa geçen fırınlardan biri olur.
- Açık soru: rakip fırıncıyı bot mu oynasın, dokuzuncu bir yapay zekâ mı? Tasarımcı karar verecek.
