# K-0034 · Tarih çizgisi: dünya sabit, şehrin hikâyesi sunucuya ait

Tarih: 2026-12-23 · Durum: kabul (tasarımcı, 23 Aralık)

## Sorun
Tasarımcı (23 Aralık): "Sultan, savaş, ganimet, kuşatma, hastalık, sel, deprem olsun; ama farklı bir tarih çizgisi de çıkmalı mı?" Anayasa M8 "tarih sabittir" diyor. Çarşısı iyi yönetilen şehir zenginleşecekse (K-0033, 9. madde) o şehir artık tarihteki Kayseri ile birebir aynı değildir. İkisi nerede ayrılır?

## Seçenekler
1. **Her şey sabit:** şehir ne yaparsa yapsın aynı sona gider. Tarih korunur, oyuncunun emeği anlamsızlaşır.
2. **Her şey açık:** oyuncular savaşı kazanır, sultanı değiştirir. Heyecanlıdır, ama birkaç yıl sonra oyun 13. yüzyıl Anadolu'su olmaktan çıkar; sonraki hiçbir olay (1243, Moğol dönemi) yerine oturmaz.
3. **Üç halka:** dünya sabit, olayın şehre etkisi değişken, şehrin içi serbest.

## Karar
Seçenek 3. M8 değişmez.

| Halka | Ne | Kim belirler |
|---|---|---|
| Dış | Sultanlar, savaşlar, kuşatmalar, belgeli deprem ve salgınlar | Tarih. Günü ve sonucu değişmez |
| Orta | Bu olayların şehre ne yaptığı: kim aç kaldı, kim zengin oldu, kaç hane göçtü | Şehrin hazırlığı |
| İç | Çarşı, makamlar, haneler, dostluklar, servet, yapılar | Oyuncular ve botlar |

- **Farklı tarih çizgisi buradadır:** her sunucunun kendi Kayseri'si olur. Aynı kuşatma iki sunucuda aynı gün gelir. Birinde ambar doludur, halk dayanır; ötekinde muhtesip istifçiden rüşvet almıştır, halk aç kalır.
- **Örnek:** 1211'de I. Gıyâseddin Keyhusrev'in ölümünden sonra Kayseri kuşatıldı. Belleten'deki bir makaleye göre kuşatma uzadı, iki taraftan çok kişi öldü, halk sıkıntıya düştü (belleten.gov.tr/tam-metin/488). Oyuncu kuşatmayı önleyemez; şehrin o günlere nasıl girdiğini belirler. Makalenin künyesi, kuşatmanın ayı ve ayrıntısı birincil metinle doğrulanacak; o zamana kadar sicile "tarih" diye girmez. Oyun Temmuz 1211'de başladığı için ay önemlidir: kuşatma ilk haftalara düşebilir.
- **Alt sınır (Fable):** hazırlık sıkıntıyı azaltır, yok etmez. Kaynak "halk sıkıntıya düştü" diyorsa en hazırlıklı şehir de sıkıntı yaşar.
- **Belgesiz olaylar:** küçük sel, yangın, mahalle hastalığı kaynakta geçmez ama yaşanmış olmalıdır. Bunlar `Zar` ile gelir, sıklığı parametredir, kaynağı "tahmin" yazılır ve tarihî olay gibi gösterilmez.
- **Şehrin zenginliği tarihi iptal etmez:** büyüyen şehir de 1243'teki Moğol istilasını yaşar. Farkı kaç hanenin hayatta kaldığı ve ne kadar çabuk toparlandığıdır.
- **"Ya şöyle olsaydı" sunucusu** ayrı bir oyun türü olarak ileride konuşulur. Ana oyun oturmadan yapılmaz ve adıyla ayrılır.

## Neden
- Oyuncunun değiştirebildiği şey, uğraştığı şey olmalı: çarşısı, komşusu, şehri.
- Dış halkanın sabit olması sunucuları karşılaştırılabilir kılar; ileride sunucular arası göç ancak ortak bir takvimle mümkündür.
- K-0030 ile uyumlu: olay sabittir, içinde kimin hangi rolü oynadığı değişir.

## Ölçüt
beklemede: dilim 6 (kuşatma dilimi). Planlanan testler:
- test_tarihi_olay_gunu_sehir_durumundan_bagimsiz: zengin ve yoksul iki şehirde aynı olay aynı gün olur.
- test_hazirlik_sonucu_degistirir: aynı tohumda ambarı dolu şehirde açlık daha azdır.

## İtirazlar
- **Fable (K-0030 tartışması):** Tarih sabit ve herkese açıksa oyuncular geleceği bilerek oynar. Cevap: Bilgi hazırlık yapmayı sağlar, olayı önlemeyi değil. Herkes stok yaparsa fiyat bugünden yükselir ve muhtesibin istif sorunu başlar; bilginin bedeli piyasadan doğar. Bu, tehlikeyi azaltır ama bitirmez; açık kalıyor.
- **Claude, tasarımcıya:** Sultanın oyuncu eliyle değişmesi kısa vadede heyecanlı olur, ama 100 yıllık hedefi bozar. Bu yüzden dış halkayı açmayı önermiyorum. **Tasarımcı kararı (23 Aralık 00:29):** sultan oyuncu eliyle değişmez; sultanlık oyun içinde bir makam olarak işler (K-0033, 7b).
