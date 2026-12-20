# Çağ 1204–1304 · Mimari ve yapım sırası

Bu belge, prototipi (prototip/index.html) Fable ve Codex'e ölene kadar oynattıktan sonra Claude'un ve Fable'ın
analizlerinden çıktı. Codex'in analizi geldiğinde buraya işlenecek. Tasarımcının fikirleri de yapay zekâların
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

## Yedi modül

| Modül | Görev |
|---|---|
| 1. Saat ve günlük | Tek zaman adımı, tohumlu zar, eklemeli olay günlüğü, ara kayıtlar |
| 2. Defter | Hesaplar arası aktarım; pul; dış dünya hesabı |
| 3. Kontrat | Borç, rehin, kira, gündelik, sabit iş, çıraklık, ortaklık, kefalet, fidye: tek yapı (taraflar, vade, güvence, denetleyen). Rol, sahip olunan varlık ve kontratlardan okunur; rol değişimi bir kontrat ya da varlık değişimidir |
| 4. Eylem kataloğu | Her eylemin ön koşulu (yer, saat, rol, bilgi) ve etkisi veri olarak; düğmeler de bot kararları da aynı listeden |
| 5. Bilgi ve ilişki | Olgular kesinlik değeriyle kanallardan yayılır; her hanenin inancı ayrı; görüş inançtan hesaplanır; fırsat da bir olgudur |
| 6. Tarih omurgası | Tarihli koşullar (kapı kapalı, narh, el koyma, deprem) veri olarak |
| 7. Anlatım | Şablonlar koşullu veri tablosu; tekrar sayacı |

Akış: niyet → kural denetimi → olay → durum (defter, kontrat) → bilgi yayılımı → aktöre özel görünüm → anlatım.

Ortak dünya (çok oyunculu): sunucu adımı işletir, istemciler niyet yollar. 100 yıl için: hane yerine soy,
odak şehir günlük ve komşu şehirler aylık, hafıza budanır, oyuncuya gelen her kesintinin oyun günü cinsinden son tarihi olur.

## Yapım sırası (dilimler) ve "bitti" ölçütleri

| Dilim | İçerik | Bitti ölçütü |
|---|---|---|
| 1 | Saat, defter, yeniden oynatma | Aynı tohum aynı iz; 30 tohumda sapma 0 pul; haksız açlık 0. **Yapıldı (testler yeşil).** |
| 2 | Bir hamalın haftası: ekmek, iş, kira, pazarlık; gerçekçi ekonomi dengesi | Oyuncu ve bot eylem listeleri özdeş; 200 koşuda tür başına kese dağılımı makul bantta |
| 3 | Kontratlar: borç, rehin, sabit iş | Her "güvenmeyecek / selam vermiyor" cümlesinin karşılığı olan durum 7 gün içinde en az bir sonucu değiştiriyor |
| 4 | Bilgi, dedikodu, durumdan anlatım | Çelişki sayısı 0; aynı şablon 30 günde en çok 2 kez |
| 5 | Kuşatma ve baskı | 200 koşuda hamal geliri kuşatmada %30–50 düşüyor; açlık ölümü %5–15 |
| 6 | Rol değişimi, esaret, bot planları (hikâye iplikleri) | Hanelerin %10–20'si rol değiştiriyor, en az üçte biri aşağı; planlar oyuncusuz dünyada da tamamlanıyor |
| 7 | Yapay zekâ ve insan oyuncu paneli | Sert ölçüler: gün başına gerçek karar sayısı, rutinin en iyi seçenek olduğu günlerin oranı, yeni şablon oranı |

Sonra: ikinci nesil, sonra ortak dünya.

## Tuzaklar

- Hepsini birden yeniden yazmak. Prototip oynanır kalır; dilim dilim taşınır.
- Dosyayı bölüp aynı ortak değişkenlerle bırakmak (kozmetik ayrım).
- Durumda karşılığı olmayan cümle; durumdan türemeyen fırsat (herkesin karısının bileziği).
- Tek itibar sayısı (`rep`).
- Sohbetin oyuncu adına karar vermesi.
- 12 koşuyla denge kurmak; yapay zekâ oyuncuyu tek ölçü yapmak.
- Hikâye ipliklerini oyuncuya özel görev zinciri olarak yazmak: iplik bir botun kendi planıdır, oyuncu ona rastlar.

## Prototipten taşınacaklar / atılacaklar

Taşınır: ekonomi kuralları ve sayıları, yer ve hane verisi, tarih omurgası, olay ve dava tabloları, sosyal modelin
kavramları (kesinlik, kanallar, iki taraflı hikâye, budama), ortaklık, yeniden oynatma, iyi metin satırları.

Atılır: dev `act()`, oyuncuya özel alanlar, gömülü metinler, çizimle iç içe durum, tek itibar sayısı, iş kabul eden
sohbet akışları, yoktan fırsat üreteci, sabit adımlı rutinler (yerine hane talimatı).
