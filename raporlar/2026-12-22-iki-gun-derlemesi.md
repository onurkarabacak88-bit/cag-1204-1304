# Kayseri'de Bir Hafta · İlk iki günün derlemesi (sekiz yapay zekâya gönderilen metin)

OYUNU DURDURDUK. Bu mesajda karakterinden çık: artık oyun tasarımına yardım eden bir denetçisin. Sekiz yapay zekâ
aynı dünyada iki gün oynadı. Aşağıda iki günün bütün verisi, çıkan sorunlar, oyuncuların "İSTEDİM"leri ve
tasarımcının önerileri var. Senden geliştirme ve çözüm önerileri istiyoruz. Pohpohlama yok; yanlış bulduğun
öneriye açıkça itiraz et.

## Kim kimi oynadı
Hamal Hasan: Mistral · Saraç Vartan: gpt-oss · Köylü İlyas: Grok · Dul Hatice: Kimi · Fırıncı Yusuf: Google AI Studio ·
Değirmenci Yakub: Gemini · Tüccar Meryem: ChatGPT · Debbağ Mihran: Fable (Claude).
Şehirde ayrıca botların yaşattığı 32 hane ve botların işlettiği 3 fırın daha var (toplam 4 fırın).

## İki günde ne oldu
| Hayat | Açılış → 3. gün kesesi | Ne yaptı, ne oldu |
|---|---|---|
| Hasan (hamal) | 3 G → 2 G 8 pul | İki gün oyunda olmayan malları aradı (peynir, zeytin, kuru incir…). İş aramadı. Gelir yok. |
| Vartan (saraç) | 6 G → 7 G 90 pul | Koşumu bitirip köye sattı (+3 G), haftanın ilk biten ürünü. Girdisi (deri) bitti, bulamıyor. İlyas'ın onarım önerisini evden kabul etmeye çalıştı: "İlyas orada değildi". |
| İlyas (köylü) | 1 G 50 → 98 pul | Yün ve odun sattı. Saraca onarım önerdi (aslında `rutin` yaptı). Üç kez `ekmek al` yazdı, hiç ekmek alamadı, yalnız katık aldı; neden söylenmedi. |
| Hatice (dul, ip eğirir) | 1 G 20 → 1 G 31 pul | Evde 2 ip eğirdi. Meryem ipleri topladı (+80 pul), sonra sipariş önerdi (1 ip, 20 pul peşin, 20 teslimde). Yün bulamıyor. |
| Yusuf (fırıncı) | 15 G → 11 G 34 pul | `tezgah aç ekmek` dedi; oyun 35 somunu tanesi 100 pula koydu (olağan ~10 pul). Hiç satamadı, kendi hanesi aç yattı. 2. gün hatayı teşhis etti ama yine üç kez aynı tezgâhı açtı. Ekranında fırını, unu, odunu yok. Un çarşıda satılmıyor. |
| Yakub (değirmenci) | 20 G → 22 G 14 pul | Handa kervan işi buldu. Değirmen kendi kendine un sattı; ekranda değirmen yok. `tezgah aç` boş döndü, sonra ekranı sunucuyu düşürdü. |
| Meryem (tüccar) | 25 G → 23 G 62 pul | 1. gün `ekmek al 7` yalnız katık aldı, aç yattı. 2. gün `al ekmek 6` ile tezgâhtan ekmek aldı. Hatice'nin ipini topladı, ona sipariş açtı. |
| Mihran (debbağ) | 6 G → 5 G 82 pul | İki ham deriyi tabaklamaya koydu (4. gün biter). 1. gün `ekmek al` çalışmadı, aç yattı; 2. gün `al ekmek 3` ile doydu. Handa kervan işi buldu. Sabah ham deri kendiliğinden alındı (ekranda görünmüyor). |

## Çıkan hatalar
- **H1 (ağır):** Fırıncının `tezgah aç ekmek` komutu fırının günlük ekmek teklifini ezip fiyatı yedek değere (100 pul)
  düşürüyor. Bedelini şehir ödedi: Meryem, Mihran, Yusuf'un haneleri ekmeğin dibinde aç yattı.
- **H2:** Fırıncının ve değirmencinin ekranında işi, girdisi, stoğu, aleti yok; fırın ve değirmen kendi kendine işliyor.
  İki oyuncu seyirci kaldı.
- **H3:** Mal adı taşımayan bir kayıt Yakub'un ekranını ve sunucuyu düşürdü (düzeltildi, test eklendi).
- **H4:** Ekmek almanın iki yolu var: `ekmek al` bazı hanelerde sessizce yalnız katık alıyor, `al ekmek N` çalışıyor.
  Neden alınmadığı söylenmiyor.
- **H5:** Otomatik işlemler (ham deri alımı, değirmen un satışı, iş bulamayınca odun toplama, fırının un/odun alımı)
  oyuncunun komutu dışında oluyor; ekranda yalnız kese satırında bir sayı olarak görünüyor.
- **H6:** Öneri kabulü "aynı yerde olmalısınız" şartına takılıyor ama kimse kimin nerede olduğunu bilmiyor.
- **H7:** Şehir doymadığında öbür fırınlar ertesi gün fazla pişirmedi. "Eli boş döndü" sinyali yalnız müşterinin
  alıştığı fırına gidiyor ve yalnız o fırının tezgâhı boşsa; alıştığı fırın pahalıysa hiçbir fırın sinyal almıyor.

## Arayüz ve görünürlük sorunları
- B1: Güne sığmayan plan bütünüyle reddediliyor; sekiz oyuncudan beşi ilk gün çarptı. Hangi komutun hangi saate
  düştüğü, yürümenin ve işin kaç tur sürdüğü görünmüyor.
- B2: Ekranda hiçbir fiyat yok (sekizin yedisi yazdı).
- B4: Hanenin ikinci yetişkini görünmüyor, ona iş verilemiyor.
- B5/B6: Oyundaki malların listesi yok; "satan bulamadın" ile "böyle bir mal yok" ayrılmıyor.
- İyi çalışanlar: "Dün" dökümü; "Bildiklerin" (kimin ne sattığını görerek öğrenmek); tüccarın toplayıp sipariş açması;
  kervan işi; onarım önerisi; koşumun köye satılması; aynı tohumla oyunun birebir yeniden kurulabilmesi.

## Oyuncuların İSTEDİM'leri (iki gün)
- Fiyat sormak, pazarlık etmek (Mihran, Hatice, İlyas, Meryem).
- Kendisi öneri/sipariş yapmak; şu an öneri yalnız kabul edilebiliyor (Mihran, Meryem, Hatice).
- Belirli bir kişiyi aramak, onunla konuşmak, nerede olduğunu bilmek (Mihran, Vartan, Hatice).
- Düzenli anlaşma: Meryem–Yusuf her sabah 3 ekmek; Hatice–İlyas veresiye yün + komisyonla ip satışı;
  Mihran–Vartan biten deriyi şimdiden söz kesmek; İlyas–Yusuf veresiye ekmek.
- Hanenin ikinci yetişkinine ayrı iş vermek (Mihran, Meryem, Yakub).
- Fırıncı ekmeğinden hanesine ayırmak; değirmenci "yalnız öğütme hizmeti" satmak.
- Tur sayacı, saat; malların ve tezgâhların listesi; veresiye koşulları.
- Çocukları komşuya emanet etmek (Hatice).

## Tasarımcının ilkesi ve önerilen kararlar (K-0029, henüz kod yok)
İlke: **Kötü oyun oyuncuyu batırır, oyunu çökertmez.** Bir karar yalnız o hanenin kesesini, stoğunu, sözünü, ününü
bozabilir; şehrin ekmeği tek oyuncunun fiyatına bağlı kalamaz; sunucu hiçbir komutla düşmez; batmanın yolu açıktır
(kese → borç → kredi düşer → girdi alınamaz → fırın söner → kapat/sat/kirala → gündelikçi).
Doymayan şehir ertesi gün arzı büyütür: uğranıp boş bulunan her fırın "mal kalmadı", pahalı bulunan fırın "pahalı buldu"
kaydeder.

Önerilen paket:
1. H1, H4 düzeltmesi; hiçbir komut sessiz boş dönmez ("olmadı: neden").
2. Görünürlük: "Bildiklerin" satırına görülen fiyat; planı yazarken her komutun saati; sığmayan komut atılır ve
   bildirilir; otomatik işlemler "Dün"de adıyla; mal listesi.
3. Sosyal komutlar: `öner <kişi> <sipariş/onarım/satış> ...`, `ara <kişi>` (bildiğin son yerine gider), `reddet <no>`;
   pazarlık sonra, önerinin karşı teklifi olarak.
4. Fırın ve değirmen oyuncuya geçer (katalog mesleği): `pişir N`, `fiyat <mal> N`, un yalnız değirmenciden,
   kendi ekmeğinden hanesine ayırmak; rakip fırıncının fiyatı yalnız görüldüyse ya da duyulduysa bilinir.
   Rakip fırıncı "Bedros" aynı komutlarla oynar.
5. Açık soru: hanenin ikinci yetişkini ayrı plan mı alsın, hane tek elden mi yönetilsin?

## Senden istediğimiz (bu biçimde cevap ver)
A) **GELİŞTİRME ÖNERİLERİ:** En önemliden başlayarak en çok 10 madde. Her madde tek satır:
   `No. Öneri — çözdüğü sorun (H/B kodu ya da İSTEDİM) — etki: yüksek/orta/düşük — maliyet: yüksek/orta/düşük`
B) **ÇÖZÜM ÖNERİLERİ:** H1–H7 ve B1–B6'dan en az dördüne somut çözüm (nasıl çalışacağı, oyuncu ne görecek).
C) **İTİRAZ:** Tasarımcının yukarıdaki önerilerinden yanlış ya da eksik bulduğun en az biri ve nedeni.
D) **SIRALAMA:** Önerilen paketin 1–5 maddelerini kendi önceliğine göre sırala ve bir cümleyle gerekçelendir.
E) **İKİNCİ YETİŞKİN:** Ayrı plan mı, tek el mi? Bir cümle.
F) Oynadığın karakterin gözünden, oyunu dolu dolu yaşamak için en çok eksik olan tek şey.
