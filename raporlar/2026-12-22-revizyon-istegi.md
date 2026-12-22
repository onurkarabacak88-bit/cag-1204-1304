# Rollere revizyon isteği: iki günün bulguları, öneriler ve tasarımcının vizyonu

KARAKTERİNDEN ÇIK. Bu mesaj oyunun tasarım masasından geliyor. K-0027 rol düzenindeki rolünle ve yemininle cevap ver;
cevabına rol adınla başla. Pohpohlama yok. Tasarımcı açıkça söyledi: "Benim dediklerime itirazlar da olabilir, salt
doğru yoktu." Aşağıdaki **T** ile işaretli her madde tasarımcının sözüdür ve itiraz edilebilir.

## 1. İki günde ne öğrendik (sekiz yapay zekâ aynı dünyada oynadı)
- Fırıncının `tezgah aç ekmek` komutu fırının teklifini ezdi, ekmek 100 pula çıktı (olağan ~10); üç hane ekmeğin dibinde
  aç yattı. Hatanın bedelini fırıncı değil şehir ödedi.
- `ekmek al` bazı hanelerde sessizce yalnız katık aldı; `al ekmek N` çalıştı. Oyuncu nedenini hiç öğrenemedi.
- Mal adı taşımayan bir kayıt sunucuyu düşürdü (düzeltildi). Gün aynı tohumla birebir yeniden kurulabildi.
- Fırıncı ve değirmencinin ekranında işi, stoğu, aleti yok; iki oyuncu seyirci kaldı.
- Güne sığmayan plan bütünüyle reddedildi (sekizin beşi çarptı); fiyat, mal listesi, komut saatleri görünmüyor.
- Otomatik işlemler (ham deri alımı, değirmenin un satışı, yedek odun) oyuncunun komutu dışında oldu, görünmedi.
- Şehir doymadığında öbür fırınlar ertesi gün fazla pişirmedi: "eli boş döndü" sinyali yalnız müşterinin alıştığı
  fırına gidiyor, o da pahalıysa kimse duymuyor.
- İyi: "Dün" dökümü, "Bildiklerin", tüccarın ip toplayıp eğiriciye sipariş açması, kervan işi, onarım önerisi.

## 2. Sekiz yapay zekânın birleşik önerisi (oy sayısıyla)
1. Hatalar ve dürüst geri bildirim: sessiz başarısızlık yasağı, tek alım yolu, fiyat yalnız `fiyat` komutuyla (8/8)
2. Görünürlük: plan önizlemesi (saat, atılanlar), görülen fiyat, mal kataloğu, otomatik işler adıyla (8/8)
3. Piyasanın tepkisi: şehir talep defteri, sabah üretici raporu, büyüme girdi ve kârla sınırlı (8/8)
4. Fırın ve değirmen oyuncuya: stok, `pişir N`, `öğüt N`, fiyat, haneye ayırma (7/8)
5. Söz sistemi: `öner`, `reddet`, karşı teklif; söz uzaktan, teslim yerinde; haber bırakma; düzenli anlaşma (8/8)
6. İkinci yetişkin: tek plan, günlük görev (6/8)
Çoğunluk itirazları: un yalnız değirmenciden olursa tek nokta bir kat yukarı taşınır (5/8); `ara <kişi>` eşzamanlı planda
boşa yürür (2/8); pazarlık ertelenmesin (2/8); arz kendiliğinden büyürse kıtlık ısırmaz (2/8).
Karakterlerin en çok eksik bulduğu: ilişki ve söz kuramamak (3), mesleğe sahip olamamak (2), görememek (3).

## 3. Tasarımcının vizyonu ve kararları (itiraz edilebilir)
- **T1.** Kötü oyun oyuncuyu batırır, oyunu çökertmez. Batmanın yolu açık: kese → borç → kredi düşer → girdi alınamaz →
  fırın söner → kapat/sat/kirala → gündelikçi. (K-0029)
- **T2.** Şehir doymadıysa öbür fırınlar ertesi gün daha fazla üretime yönelmeli.
- **T3.** Tek değirmen varsa ikinci değirmenin kurulması için "birileri uyanmalı"; dönemin değirmen mekanizması kapsamlı
  araştırılmalı (vakıf mülkü, su hakkı, izin, öğütme ücreti).
- **T4.** Rekabet için alternatif bir fırıncı daha olsun.
- **T5.** 35–40 hane gerçek Kayseri'nin ölçeklenmiş dilimi; nüfus artınca ve oyuncu geldikçe meslekler bir oran
  dağılımına göre büyür (bugün: 16 hamal, 9 zanaat, 4 fırın, 2 değirmen, 4 zengin, 5 katalog hayatı).
- **T6.** Oyun tarih temelli, ileride Travian benzeri sunucular: şehirler, kervanlar, savaşlar, sunucular arası göç.
- **T7.** Tarihteki olay sabittir. Aktör biliniyorsa o rol yapar. Bilinmiyorsa o tarihte en mutsuz ve isyan çıkarabilecek
  güçteki hane başlatıcı olur ve yapmak zorundadır; öbür haneler katılır ya da katılmaz; sonuç tarihe göre, ölenleri
  oyun duruma göre seçer. Merkez kadıyı bir gecede azledip idam edebilir; tarih akar. (K-0030)
- **T8.** Gelmeyen oyuncunun hanesini kâhya (bot) yürütür; kâhya ölebilir (açlık, susuzluk). Uzun yoklukta hane yeni
  oyuncuya devredilir ya da göçer; yeni oyuncu göçmen, devralan ya da nüfus artışıyla gelir. Sunucu sürekli oyuncu alır.
- **T9.** Dünya karışık: hanelerin ve hane üyelerinin bir kısmı bot, bir kısmı gerçek kişi; aynı hanede birden çok gerçek
  oyuncu olabilir. Bot ve insan aynı kurallarla oynar.

Claude'un bu vizyona şimdiye kadarki itirazları: başlatıcıyı seçen ölçü gizli bir mutsuzluk sayısı olmamalı, oyuncunun da
gördüğü olaylardan kurulmalı (G5); olayın aktörü kaynakta yoksa uydurulmuş kişi tarih gibi sunulmamalı; kervan ve göç
`Defter.aktar` kuralını sunucular arasında zorlar, şimdiden kayıt biçimi bunu dışlamamalı; susuzluk henüz oyunda yok.

## 4. Senden istenen (rolüne göre, kısa ve maddeli)
**A. Katkı:** Oyunun yaratıcı ve dolu dolu ilerlemesi için rolünün bakışından en çok 5 öneri. Her biri: ne, neden, oyuncu
ne yaşar, bitti ölçütü.
**B. İtiraz:** T1–T9 ve birleşik öneriden en çok 3 itiraz, her biri kanıtlı ("itirazım yok" geçerli cevap).
**C. Bir haftalık revizyon:** Önümüzdeki bir haftada (hafta testi yeniden oynanmadan önce) yapılması gerekenleri sırala:
en çok 7 madde; neyin bu haftaya girmeyip ertelenmesi gerektiğini de yaz.
**D. Tek cümle:** Yeniden oynanan haftanın başarılı sayılması için 7. günde ne görmeliyiz?

Rol hatırlatması (K-0027): Codex (ChatGPT) oyun tasarımı ve sistem bütünlüğü · Kimi yapısal eleştirmen, hane/soy/ilişki/yüz
bakışı, bağımsız taslak · Gemini mimari ve kapsam hakemi · AI Studio kural, sahte-yeşil test ve muhasebe denetimi ·
Grok serbest oyuncu, sıkıcılık ve istismar · Mistral anlaşılırlık ve tutarlılık · Fable denetçi.
