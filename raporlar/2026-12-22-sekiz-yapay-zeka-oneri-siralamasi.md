# Sekiz yapay zekânın önerileri, birleştirilmiş ve sıralanmış (iki günün ardından)

Girdi: `raporlar/2026-12-22-iki-gun-derlemesi.md` (sekizine de aynı metin). Her yapay zekâ karakterinden çıkıp denetçi
olarak A–F biçiminde cevap verdi. Her birinin cevabının tam metni bu dosyanın sonunda.

Sayım yöntemi: aynı şeyi öneren yapay zekâlar tek başlıkta toplandı. "8/8" = sekizi de bu başlığı önerdi (A listesinde,
B çözümünde ya da C itirazında). Etki/maliyet, yapay zekâların verdiği değerlerin çoğunluğu.

## 1. Neredeyse oybirliği olanlar

| # | Öneri | Kaç YZ | Etki / maliyet | Not |
|---|---|---|---|---|
| 1 | **Sessiz başarısızlık yasağı:** her komut "oldu / olmadı: neden" döner; kısmi alımda ne kadarının yapıldığı yazılır | 8/8 | yüksek / düşük | Herkesin 1. ya da 2. maddesi |
| 2 | **Tek alım yolu:** `ekmek al` ile `al ekmek N` aynı koddan geçer; katık ayrı komut (`al katık N` / `katık al 7`); katık asla ekmek yerine sessizce alınmaz | 8/8 | yüksek / düşük | AI Studio ve Grok: `ekmek al` kaldırılsın, tek `al <mal> N` |
| 3 | **Plan önizlemesi:** her komutun tur maliyeti ve saati görünür; sığmayan kuyruk atılır ve bildirilir, plan bütünüyle reddedilmez | 8/8 | yüksek / düşük | ChatGPT, Fable: körlemesine atma tehlikeli (son komut `git ev` ya da borç ödemekse); önizleme ve düzeltme hakkı önce. Kimi: tur ile saat tek birim olsun |
| 4 | **Görülen fiyat "Bildiklerin"e düşer** (fiyat + gün/saat + yer); görülmeyen fiyat yalnız `kulak ver` ile | 8/8 | yüksek / düşük | Kimi: `fiyat sor <mal>` |
| 5 | **Mal kataloğu herkese açık;** "böyle bir mal yok" ≠ "şu an satan yok" ≠ "fiyatını bilmiyorsun" | 8/8 | orta / düşük | Hasan iki günü yok malları arayarak geçirdi |
| 6 | **Şehir talep defteri (H7):** uğranıp boş bulunan her fırına "mal kalmadı", pahalı bulunana "pahalı buldu"; sabah her üreticiye "dün X somun karşılanamadı, senden Y müşteri pahalı bulup gitti" | 8/8 | yüksek / düşük-orta | Sınır (Fable, ChatGPT, Kimi): büyüme un/odun/kârla sınırlı; aynı müşteri dört fırında dört ihtiyaç sayılmaz; açlık parasızlıktansa fazla üretim çözmez |
| 7 | **Öneri/söz sistemi:** `öner`, `reddet`, karşı teklif | 8/8 | yüksek / orta | En çok yazılan İSTEDİM |
| 8 | **H1:** `tezgah aç` fiyatı ezmez; yedek 100 pul kalkar; fiyat yalnız `fiyat ekmek N` ile değişir; fiyatsız mal tezgâha konmaz | 7/8 | yüksek / düşük | ChatGPT: Yusuf bilerek 100 pul isterse izin ver, satamamak meşru risk. Gemini: oyuncu tezgâhı ayrı yuva, şehrin taban arzı korunur |
| 9 | **Fırın/değirmen oyuncuya:** stok, girdi, alet, `pişir N`, `öğüt N`, `fiyat`, kendi ekmeğinden haneye ayırma | 7/8 | yüksek / orta-yüksek | gpt-oss yalnız ekran istiyor, devri savunmuyor |
| 10 | **Otomatik işlemler "Dün"de adıyla,** karşı taraf ve fiyatla; açılıp kapatılabilir ("olağan düzen") | 7/8 | orta / düşük | Fable: "sabah ham deri alındı" ile "ham deri satan bulamadın" çelişiyordu |

## 2. Çoğunluğun itirazları (tasarım önerisini değiştirenler)

| İtiraz | Kim | Karar önerisi |
|---|---|---|
| **"Un yalnız değirmenciden" tek noktayı bir kat yukarı taşır.** Yakub iş bırakırsa ya da fiyat şişirirse dört fırın birden söner | Fable, ChatGPT, Kimi, Gemini, AI Studio (5/8) + tasarımcı | Şehirde birden çok değirmen (bot) + pahalı kervan unu; Yakub tekel değil, avantajlı fiyatla oynar. Yeni değirmen kurmak uzun bir yatırım projesi (tarih araştırması bekliyor) |
| **Öneri kabulü yer şartına bağlı olmasın:** söz uzaktan (haber, han kütüğü, gelen kutusu), teslim ve ödeme yerinde | Fable, ChatGPT, AI Studio, Kimi (han buluşma noktası), Gemini (randevu) (5/8) | Kabul edildi sayılabilir; G11 korunur: teklif ancak bilinen kişiye |
| **`ara <kişi>` kör yürüyüş tur yakar** (eşzamanlı planda kişi oradan gitmiş olur) | Gemini, AI Studio | Yerine `haber bırak <kişi> <yer> <saat>` / randevu (ChatGPT, Kimi). `ara` yalnız son görülen yer + kısa ömürle |
| **Pazarlığı erteleme;** tek karşı teklif ilk pakette gelsin | ChatGPT, Kimi | Söz sistemiyle birlikte |
| **Arz kendiliğinden büyürse kıtlık ısırmaz** ve kötü fırıncının cezası boşa düşer | Fable, ChatGPT | Büyüme stok ve kârla sınırlı; parasızlık ile kıtlık ayrı kaydedilir |
| **"Karar yalnız o haneyi bozar" ilkesi fazla katı;** ortak dünyada kararlar başkalarını etkilemeli | ChatGPT | İlke yeniden yazılır: korunan şey şehrin muafiyeti değil, alternatifleri ve tepki verebilmesi |
| **Paket tek karara fazla;** ayrı kararlar ve ayrı 10 yıllık ölçüm | Fable | Kabul: K-0029 dört karara bölünür |
| Bedros'un tepkisi de görünür ve otomatik olmalı | Grok, Mistral | Bedros bot ise talep defterine botlar gibi tepki verir; fiyatı G11 ile öğrenilir |

## 3. Tasarımcı paketinin sıralaması (D)

| YZ | Sıra |
|---|---|
| ChatGPT | 1 → 2 → 4 → 3 → 5 (H7 ilk pakete) |
| AI Studio | 1 → 2 → 4 → 3 → 5 |
| Grok | 1 → 2 → 4 → 3 → 5 |
| Mistral | 1 → 2 → 4 → 3 → (H7) |
| Gemini | 1 → 4 → 2 → 3 → 5 |
| Kimi | 1 → 2 → 3 → 4 → 5 |
| Fable | 1 → 2 → 3 → 5 → 4 |
| gpt-oss | 1 → B1 → H6 → H2 → B2 |

Sonuç: **hatalar (8/8 birinci) → görünürlük (7/8 ikinci) → fırın/değirmen devri (5'i sosyalden önce) → söz sistemi →
ikinci yetişkin.**

## 4. İkinci yetişkin (E)
**Tek el + günlük görev: 6/8** (Fable, ChatGPT, Kimi, Gemini, AI Studio, Grok). Ayrı plan: 2/8 (Mistral, gpt-oss).
Öneri: hane tek planla yönetilir; ikinci yetişkin adıyla görünür ve günde bir görev alır
(`eş tezgâha bak / alışveriş / odun topla / ev / gündeliğe git`).

## 5. Karakterlerin gözünden en çok eksik olan (F)
- Meryem (ChatGPT): "Kendi ticari anlaşmamı kuramıyorum; Hatice'ye siparişi oyun benim adıma yaptı."
- Hatice (Kimi): "Oyun bana eşya veriyor, ilişki vermiyor."
- Mihran (Fable): "Söz verememek: derim tabakta yatarken Vartan derisiz kaldı, aynı çarşıdaydık."
- Yusuf (AI Studio): "35 somunum varken soframa 4 ekmek koyamadım; usta değil seyirci kaldım."
- Yakub (Gemini): "Değirmenin kendisi ve öğütme karşılığı pay (çuvaldan bir ölçü un) yok; tüccar ya da hamal kopyasıyım."
- Hasan (Mistral): düzenli gelir. İlyas (Grok) ve Vartan (gpt-oss): fiyat, stok ve konum görünmüyor.

Üç büyük tema: **ilişki/söz** (3), **mesleğe sahip olmak** (2), **görmek** (3).

## 6. Birleşik sıralama (uygulama sırası)

Ölçüt: kaç yapay zekâ istedi × etki ÷ maliyet, ve bağımlılık (sonrakiler öncekilerin üstüne kurulur).

| Sıra | Paket | İçerik | Destek | Karar |
|---|---|---|---|---|
| **1** | Hatalar ve dürüst geri bildirim | Sessiz başarısızlık yasağı; tek alım yolu, katık ayrı; H1 (fiyat ezilmez, yedek fiyat yok); hatalı kayıt izolasyonu + bütün komutlar × bütün hayatlar rastgele test + aynı tohumla tekrar | 8/8 | K-0029a |
| **2** | Görünürlük | Plan önizlemesi (tur, saat, atılanlar, düzeltme); Bildiklerin'de fiyat + zaman + yer; mal kataloğu; otomatik işlemler adıyla ve kapatılabilir; ikinci yetişkin adıyla görünür | 8/8 | K-0029b |
| **3** | Piyasanın tepkisi | Şehir talep defteri; sabah üretici raporu; büyüme girdi ve kârla sınırlı; parasızlık ≠ kıtlık; birden çok değirmen + kervan unu (tek nokta yok) | 8/8 + 5/8 itiraz + tasarımcı | K-0029c (10 yıllık sakin/kıtlık ölçümü şart) |
| **4** | Mesleğe sahip olmak | Fırın ve değirmen kataloğa: stok, `pişir N`, `öğüt N`, `fiyat`, haneye ayır, öğütme payı; rakip fırıncı Bedros (bot); batma yolu (borç → kredi → sönme → kirala/sat) | 7/8 | K-0029d (tarih araştırması: değirmen mülkiyeti, öğütme ücreti) |
| **5** | Söz ve ilişki | `öner` / `reddet` / karşı teklif; söz uzaktan, teslim yerinde; `haber bırak` / randevu; düzenli anlaşma (tekrarlayan teslim, ihlal sonucu); aynı stok iki kişiye vaat edilmez | 8/8 | K-0030 |
| **6** | Hane | İkinci yetişkine günlük görev (tek plan) | 6/8 | K-0030 içinde |

Benim (Claude) iki notum:
- 3 ile 4'ün sırası: yapay zekâların çoğu fırın devrini sosyal komutlardan önce koydu. Ben piyasanın tepkisini (3) devirden
  önce koyuyorum, çünkü devir sonrası oyuncu fırıncının kararları talep defteri olmadan ölçülemez (Fable'ın itirazı).
- 5 bu sırada son büyük paket ama F cevaplarında en çok geçen eksik. 1–3 ucuz olduğu için 5'e hızla gelinebilir; söz
  sisteminin bir kısmı (`reddet`, uzaktan kabul) 1. pakete ucuzca eklenebilir.

---

## Ek: her yapay zekânın cevabı, tam metin

Aşağıdaki metinler cevapların kendisidir; kısaltılmadı, yalnız biçimi (madde işaretleri, kalın başlıklar) düzeltildi. Sayfadan okunamayan birkaç kod bloğu olduğu yerde belirtildi. İki istisna var: AI Studio geçici sohbette çalıştığı için 1. tur metni sayfada kalmadı; onun cevabı o sırada aldığım notlardan düzgün cümlelerle yeniden yazıldı ve bu, başında açıkça söyleniyor. Fable'ın metni kendi transkriptinden aynen alındı.

### Fable — Debbağ Mihran

Not: Yalnız `raporlar/2026-12-22-iki-gun-derlemesi.md` dosyasını okudum; kod ve başka dosya okumadım, hiçbir dosya yazmadım. Aşağıdaki çözümler davranış düzeyindedir, koddaki yerini doğrulamadım.

A) GELİŞTİRME ÖNERİLERİ

1. `tezgah aç` hiçbir zaman mevcut fiyatı ezmesin, yedek fiyat (100 pul) tümden kalksın — H1 — etki: yüksek — maliyet: düşük
2. Tek ekmek yolu: `ekmek al` = "bugünkü açığı kapat", içeride `al ekmek N` ile aynı kod; ret nedeni yazılır — H4 — etki: yüksek — maliyet: düşük
3. Her komut "oldu / olmadı: neden" döndürsün, "Dün" tur tur dökülsün (tur, saat, komut, sonuç) — H4, H5, B1 — etki: yüksek — maliyet: düşük
4. Ekrana "Tur cetveli": yürüyüş ve iş süreleri, çarşı/han saatleri; plan sunulunca saatli önizleme ve atılan komutların listesi — B1 — etki: yüksek — maliyet: orta
5. "Bildiklerin"e görülen fiyat, görülen gün ve yer; `kulak ver` de fiyat ve "kim nerede" söylentisi versin — B2, H6, fiyat sorma İSTEDİM'i — etki: yüksek — maliyet: orta
6. Otomatik işlemler "Dün"de adıyla, karşı tarafıyla ve fiyatıyla yazılsın; ekranın başına "Hanenin olağan düzeni" listesi gelsin, satırları aç/kapa — H5, B4 — etki: orta — maliyet: orta
7. `öner <kişi> ...` ve `reddet <no>`; öneri bir söz kaydıdır, kabul için aynı yerde olmak gerekmez, teslim ve ödeme için gerekir — H6, öneri/söz İSTEDİM'leri — etki: yüksek — maliyet: orta
8. Fırın ve değirmen ekranı (stok, un, odun, fırın kapasitesi, `pişir N`, `fiyat`, haneye ayır) — H2 — etki: yüksek — maliyet: yüksek
9. Arz sinyali her uğranan fırına yazılsın ("mal kalmadı" / "pahalı buldu"), fırın ertesi gün yalnız unu ve odunu yettiği kadar fazla pişirsin — H7 — etki: yüksek — maliyet: orta
10. Mal listesi ve "böyle bir mal yok" ile "satan yok" ayrımı — B5/B6 — etki: orta — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

- **H1:** Fırının günlük teklifi (miktar, fiyat) tek kaynak olsun. `tezgah aç ekmek` yalnız "tezgâhın başındayım" anlamına gelsin, fiyata dokunmasın. Fiyat ancak `fiyat ekmek N` ile değişsin. Fiyatı olmayan mal tezgâha konmasın: "olmadı: ekmeğe fiyat koymadın, son fiyatın 10 pul; `fiyat ekmek 10` yaz." Fırıncı sabah ekranında şunu görsün: "Tezgâhın: 35 somun, tanesi 10 pul (dün şehirde gördüğün: 9–11)". Test: `tezgah aç` öncesi ve sonrası fiyat aynı kalmalı.
- **H4:** `ekmek al` hanenin o günkü açığını hesaplar (3 − evdeki) ve `al ekmek N` ile aynı yoldan alır. Katık ayrı komut olur (`katık al` / `katık al 7`). Olmadıysa satır yazılır: "olmadı: Yusuf'un fırını tanesi 100 pul istiyor, alışılmış fiyatın 10 katı; öbür fırına gitmedin" ya da "olmadı: çarşı 6'da açılır, sen 5'te vardın". İlyas üç kez yazıp nedenini öğrenemedi; bu iki günün en pahalı sessizliği buydu.
- **B1:** Plan sunulunca sunucu günü işletmeden bir önizleme döndürsün: "1. tur 05:00 git çarşı (2 tur) · 3. tur 07:00 ekmek al · … · 12. tur dolu; ATILDI: bekle". Plan bütünüyle reddedilmesin. Ama sondan körlemesine atmak da yanlış: atılan komut `git ev` ise oyuncu gece dışarıda kalır. Kural şu olsun: sığmayan kuyruk atılır, atılanlar ertesi günün "Dün"ünde ilk satırdır ve gün sonunda ev dışındaysan bunun sonucu açıkça yazılır.
- **H5:** Her otomatik işlem "Dün"de kendi satırını alsın: "sabah kendiliğinden: Kasap Artin'den 1 ham deri aldın, 14 pul (hanenin olağan düzeni)". Ekranın başında "Olağan düzen: ham deri alımı AÇIK" görünsün; oyuncu `düzen ham-deri kapat` diyebilsin. Benim ekranımda "çarşıda ham deri satan bulamadın" yazarken sabah ham deri alınmış; iki bilgi çelişiyordu.
- **H6:** Öneri iki aşamalı olsun. Kabul uzaktan olur ve söz defterine "kabul edildi, teslim bekliyor" diye düşer. Teslim ve ödeme aynı yerde yapılır. Ekranda öneri satırı karşı tarafın bilinen son yerini taşısın: "İlyas: onarım önerisi #3 · son gördüğün: dün çarşıda, öğleden sonra". Kimin nerede olduğu her şeyi bilen bir harita olmasın; yalnız görülen ve duyulan bilinsin.
- **H7:** Sinyal müşterinin alıştığı fırına değil, o gün gerçekten uğradığı her fırına yazılsın. Ertesi gün artış stok sınırlı olsun: fırın unu, odunu ve fırın kapasitesi yettiği kadar büyütür; yetmezse değirmenciye ve oduncuya talep olarak geçer. Ölçüm depo kuralına göre 30 günle değil, 10 yıllık koşuyla ve aynı tohumla sakin/kıtlık karşılaştırmasıyla yapılmalı; yoksa kıtlık senaryosunda arzın yoktan büyüdüğü fark edilmez.

C) İTİRAZ

1. **"Un yalnız değirmenciden" ilkenin kendisiyle çelişiyor.** İlke "şehrin ekmeği tek oyuncunun fiyatına bağlı kalamaz" diyor. H1'de tek fırıncının 100 pulu üç haneyi aç yatırdı. Değirmeni tek oyuncuya verip unu yalnız ona bağlamak aynı tek noktayı bir kat yukarı taşır ve bu sefer 4 fırını birden söndürür. Değirmen oyuncuya geçecekse en az bir bot değirmeni ya da kervanla gelen un olmalı.
2. **"Doymayan şehir ertesi gün arzı büyütür" bu haliyle bir emniyet supabı, ekonomi değil.** Girdi sınırı yazılmamış. Arz kendiliğinden büyürse kıtlık hiç ısırmaz ve fırıncının kötü kararı sonuçsuz kalır. Bu, ilkenin öbür yarısını ("kötü oyun oyuncuyu batırır") boşaltır. Büyüme rakip fırınların kâr güdüsünden ve stoğundan gelmeli.
3. **Paket tek karara (K-0029) fazla.** Hata düzeltmesi, arayüz, yeni sosyal komutlar ve iki mesleğin oyuncuya devri ayrı ölçülmeli. Hepsi birlikte girerse 10 yıllık koşuda hangi değişikliğin neyi bozduğu ayrılamaz. Madde 1–2 bir karar, 3 ayrı, 4 ayrı olmalı.
4. **"Sığmayan komut atılır" eksik:** hangi komutun atılacağı ve eve dönüşün atılması halinde ne olacağı tanımlı değil (B1 çözümüne bakın).
5. Küçük bir not: "Bedros aynı komutlarla oynar" doğru yön, ama "oyuncuya özel dal yok" kuralı gereği Yusuf için de aynı planlayıcı çalışmalı; fırın ekranı botun gördüğünden fazlasını ya da azını göstermemeli.

D) SIRALAMA

1 → 2 → 3 → 5 → 4. Önce sessiz hatalar ve görünürlük gelmeli, çünkü onlar olmadan öbür maddelerin sonucu okunamıyor. Sosyal komutlar İSTEDİM'lerin çoğunu tek hamlede karşılıyor. İkinci yetişkin ucuz bir karar ve dördü etkiliyor. Fırın/değirmen devri en pahalı ve en riskli madde; sağlam günlük ve fiyat görünürlüğü üstüne kurulmalı.

E) İKİNCİ YETİŞKİN

Tek el; hane tek planla yönetilsin ama ikinci yetişkin ekranda adıyla görünsün ve günde bir iki basit görev alabilsin (ekmek al, odun topla, tezgâhı bekle). Ayrı tam plan komut yükünü ikiye katlar, bot hanelerle simetriyi de zorlaştırır.

F) MİHRAN'IN GÖZÜNDEN EN ÇOK EKSİK OLAN TEK ŞEY

Birine söz söyleyememek. Derim dört gün sepide yatarken Saraç Vartan derisiz kaldı ve ikimiz aynı çarşıdaydık. "İki deri 4. gün senin, şu fiyata" diyebilseydim hem benim haftamın hem onun haftasının bir anlamı olurdu. Şimdi yalnız bekleyip bana öneri gelmesini umabiliyorum.

### ChatGPT — Tüccar Meryem

A) GELİŞTİRME ÖNERİLERİ

1. Ekmek alış ve satış işlemlerini tek bir tutarlı sistemde birleştir — H1/H4 — etki: yüksek — maliyet: orta
2. Karşılanmayan talebi şehir genelinde ölç, fırınların üretim kararlarına yansıt — H7 — etki: yüksek — maliyet: orta
3. Her komuta sonuç, başarısızlık nedeni ve gerçekleşen miktar döndür — H4/H5 — etki: yüksek — maliyet: düşük
4. Meslek ekranına stok, girdi, üretim süresi, maliyet ve otomatik işlemleri ekle — H2/H5 — etki: yüksek — maliyet: orta
5. Fırın ve değirmenin üretim, fiyatlandırma ve satış kararlarını oyuncuya ver — H2/İSTEDİM — etki: yüksek — maliyet: yüksek
6. Görülen fiyatları, görüldüğü zamanı ve mal kataloğunu göster — B2/B5/B6 — etki: yüksek — maliyet: düşük
7. Plan önizlemesi ve komut sürelerini göster — B1 — etki: yüksek — maliyet: orta
8. Sipariş, veresiye, vadeli teslimat ve karşı teklif komutlarını ortak bir söz sistemiyle kur — H6/İSTEDİM — etki: yüksek — maliyet: yüksek
9. Kişi arama, haber bırakma ve buluşma kararlaştırma ekle — H6/İSTEDİM — etki: yüksek — maliyet: orta
10. İkinci yetişkine görev, çocuklara bakım düzeni tanımla — B4/İSTEDİM — etki: orta — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 — Tezgâh açmak fiyatı değiştirmemeli.** Her malın satıcıya ait tek bir aktif satış kaydı olsun. `tezgah aç ekmek` mevcut kaydı güncellesin, fiyatı korusun. Fiyat yalnızca `fiyat ekmek 12` gibi açık bir kararla değişsin. Tanımsız fiyat varsa satış başlatılmasın.

Oyuncunun göreceği sonuç: "Tezgâh açıldı. 35 somun, tanesi 10 pul. Önceki fiyat korundu."

Yusuf bilinçli olarak 100 pul isterse buna izin verilmeli. Satamamak meşru bir ticari risktir.

**H4 — Ekmek ve katık alışverişini ayır.**
- `ekmek al` → Hanenin günlük ekmek açığını tamamlar.
- `al ekmek 6` → Altı somun almaya çalışır.
- `katık al 7` → Yedi günlük katık almaya çalışır.

İki ekmek komutu aynı satın alma mekanizmasını kullanmalı. Bir satıcıdan yeterli ekmek bulunamazsa erişilebilir diğer satıcılar değerlendirilmeli.

"3 ekmek istedin, 2 alabildin. 20 pul ödedin. Kalan 1 ekmek için açık tezgâhta stok yok."

Ayrıca fiyat sınırı koyabilmeliyim: `al ekmek 6 ençok 12`.

**H7 — Talep ile satın alma gücünü ayır.** Her başarısız alışverişin sebebi kaydedilmeli.

| Sebep | Ekonomik karşılığı |
|---|---|
| Stok tükenmiş | Üretimi artırmak için sinyal |
| Fiyat yüksek | Fiyat rekabeti fırsatı |
| Müşterinin parası yok | Yoksulluk veya kredi ihtiyacı |
| Fırın kapalı | Erişim veya çalışma saati sorunu |

Aynı müşterinin dört fırını dolaşması dört ayrı ihtiyaç sayılmamalı. Gün sonunda hanenin karşılanmamış gerçek ihtiyacı hesaplanmalı.

Fırıncı ertesi sabah şöyle bir bilgi alabilir: "Dün çarşıda 12 somunluk ihtiyaç karşılanamadı. Senin fırınından 4 müşteri fiyatı yüksek bulup ayrıldı."

Botlar bu bilgiyle, mevcut sermayeleri ve girdileri ölçüsünde üretim kararlarını değiştirsin. İnsan oyuncu kararı kendisi versin.

**H2/H5 — Mesleğin ekonomik hesabını görünür kıl.** Örnek fırıncı ekranı, temsili değerlerle. *(Örnek ekran sayfada kod bloğu olarak verilmişti; sayfa metninden okunamadı.)*

Otomatik işlemler kapatılabilmeli veya bütçeyle sınırlandırılmalı. Değirmenci de kendi hesabına un üretmekle müşterinin tahılını ücret karşılığı öğütmek arasında seçim yapabilmeli.

**B1 — Planı göndermeden önce doğrula.** Plan önizlemesi, yürüyüşleri ve iş sürelerini hesaba katmalı. *(Örnek önizleme kod bloğu olarak verilmişti; okunamadı.)* Saatler gerçek oyun takviminden gelmeli. Oyuncu planı düzeltebilmeli. Özellikle bir yürüyüş başarısız olursa konuma bağlı sonraki komutların durumu yeniden değerlendirilmeli.

**B2/B5/B6 — Dünyanın kurallarıyla karakterin bilgisini ayır.** Mal kataloğu herkese açık olsun. Fiyat, stok ve satıcı bilgisi ise keşifle edinilsin. Böylece Hasan iki gününü var olmayan malları arayarak kaybetmez. Fiyat eskiyebilir, satıcı başka yere gidebilir. Ticari bilgi toplamak hâlâ değerlidir.

**H6 — Sözleşme ile fiziksel teslimatı ayır.** Öneri yapmak ve kabul etmek haber yoluyla mümkün olsun. Malın, paranın veya aletin el değiştirmesi ise fiziksel buluşma ya da ücretli taşıma gerektirsin. *(Örnek komutlar kod bloğu olarak verilmişti; okunamadı.)* Her sözün tarafları, teslim tarihi, kalan borcu, peşinatı ve ihlal sonucu görünmeli. Kabul edilen siparişlerde aynı stok iki kişiye birden vaat edilmemeli.

**H3 — Tek hatalı kaydın etki alanını sınırla.** Mevcut düzeltme ve test gerekli ama yeterli değil. Hatalı kayıt gösterim sırasında ayrıştırılmalı, diğer kayıtlar gösterilmeye devam edilmeli. Eksik alanlar ve sıra dışı komut dizileri otomatik test edilmeli. Aynı tohumla yeniden oynatma, bu testlerin önemli bir parçası olmalı.

C) İTİRAZ

1. "Bir karar yalnız o haneyi bozabilir" ilkesine itiraz ediyorum. Ortak dünya kuruyorsanız kararların başkalarını etkilemesi gerekir. Mihran deri üretmezse Vartan'ın zorlanması, Meryem yünü toplarsa Hatice'nin alternatif araması oyunun değerli tarafıdır. Korunması gereken şey şehrin ekonomik sonuçlardan muafiyeti değil, alternatiflere ve tepki verebilecek mekanizmalara sahip olmasıdır.
2. Doymayan şehrin ertesi gün otomatik olarak daha fazla üretmesine itiraz ediyorum. Açlığın sebebi parasızlıksa fazla üretim sorunu çözmez. Fırıncı zarar eder, ertesi gün daha ağır bir kriz doğabilir. Üretim artışı ancak karşılanmamış talep, beklenen kârlılık ve mevcut girdiler birlikte değerlendirilerek gerçekleşmeli.
3. Sığmayan komutun doğrudan atılması eksik bir çözüm. Son komutum borç ödemekse, planın başındaki gereksiz bir dinleme yüzünden sözümü bozabilirim. Önizleme ve düzeltme hakkı öncelikli olmalı.
4. "Un yalnız değirmenciden" kararına koşullu itirazım var. Şehirde tek erişilebilir değirmenci Yakub olacaksa ekmek krizini bir üretim basamağı geriye taşımış olursunuz. Alternatif değirmen, köyden tedarik veya daha pahalı kervan unu bulunmalı. Bunların sürekli ucuz ya da sınırsız olması gerekmiyor.
5. Pazarlığı fazla ertelemeyin. Dört oyuncu bağımsız olarak fiyat konuşmak istemiş. İlk sürümde serbest diyalog gerekmiyor. Fiyatı değiştirilmiş tek bir karşı teklif bile ticareti anlamlı ölçüde geliştirir.

D) SIRALAMA

1 → 2 → 4 → 3 → 5. Önce temel alışveriş güvenilir hâle gelmeli, ardından oyuncu dünyayı ve kararlarının sonuçlarını okuyabilmeli, mesleğini yönetebilmeli, diğer oyuncularla anlaşmalar kurabilmeli ve son olarak hane içi yönetim genişletilmeli. H7'yi ayrıca ilk pakete dahil ederdim.

E) İKİNCİ YETİŞKİN

Tek elden yönetilen hanede ikinci yetişkin ayrı bir günlük görev almalı, kendi zamanını ve emeğini kullanmalı, fakat oyuncuya ikinci bir 12 turluk plan yazma zorunluluğu getirilmemeli.

F) MERYEM'İN GÖZÜNDEN EN BÜYÜK EKSİK

Kendi ticari anlaşmalarımı kurabilmek.

Hatice'nin ipini aldım, ona sipariş verdim. İki günün en anlamlı ticari olayı buydu. Fakat bunu ben tasarlamadım; oyun benim adıma yaptı.

Ben İlyas'tan yün almak, Hatice'ye peşin sermaye vermek, eğirdiği ipin satışını üstlenmek ve kazancı paylaşmak isterdim. Hatice sözünü tutmazsa zararıma katlanır, tutarsa gelecek hafta daha büyük bir iş teklif ederdim.

Bir tüccar olarak asıl oynamak istediğim şey, kime ne kadar güveneceğime kendi paramla karar vermek.

### Kimi — Dul Hatice

A) GELİŞTİRME ÖNERİLERİ

1. Sessiz başarısızlık yasağı — her reddedilen/boş dönen komut nedenini ekrana yazar — H1, H4, H5 — etki: yüksek — maliyet: düşük
2. Üretim meslekleri oyuncuya geçer: fırın/değirmen `pişir N`, fiyat, stok ekranıyla — H1, H2 — etki: yüksek — maliyet: yüksek
3. Plan zamanlayıcı: her komutun tur/saat maliyeti yazılır, güne sığmayan komut tek tek bildirilir, kalan plan reddedilmez — B1 — etki: yüksek — maliyet: düşük
4. Fiyat görünürlüğü: görülen tezgâhın fiyatı Bildiklerin'e düşer; `kulak ver` fiyat dedikodusu getirir — B2 — etki: yüksek — maliyet: düşük
5. Sosyal komutlar: `öner <kişi> ...`, `ara <kişi>`, `reddet <no>` ve öneriye karşı teklif — H6 + en çok yazılan İSTEDİM — etki: yüksek — maliyet: orta
6. Düzenli anlaşma (söz) komutu: tekrarlayan alım-satım, şartı, başlangıç/bitiş günü ve ihlal cezasıyla — İSTEDİM — etki: yüksek — maliyet: orta
7. Şehir talep defteri: karşılanamayan talep toplanır, sabah her üreticiye "dün X talep açık kaldı, ödenen ort. fiyat Y" raporu düşer — H7 — etki: yüksek — maliyet: düşük
8. Mal kataloğu; "böyle bir mal şehirde yok" ile "var ama şu an satan yok" ayrımı — B5/B6 — etki: orta — maliyet: düşük
9. Hanı buluşma noktası yap: öneri kabulü ve sözleşme her zaman handa mümkün olsun — H6 — etki: orta — maliyet: düşük
10. Girdi yedekliliği: un/deri/yün için bot taban üretimi + kervan ithalatı; oyuncu üretici bunlara göre avantajlı fiyatla oynar — H1'in kaydırdığı yeni tek hata noktası — etki: yüksek — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 — İki ayrı satış kanalı, bir asla sessiz yedek fiyat yok.** Fırının günlük üretimi "şehir teklifi"ne, `tezgah aç` ise oyuncunun kendi tezgâhına yazılır; ikisi aynı kaydı asla paylaşmaz. Fiyat, maliyet + kâr ile hesaplanır ve 3 günlük medyanın 3 katından saparsa sınırda tutulup oyuncuya uyarı verilir. Yusuf ekranında: "Fırın: bugün 35 somun · tanesi 12 pul (maliyet 9) · un: 2 ölçek · odun: yeterli" ve tezgâh listesi ayrı satırda.

**H4 — Tek satın alma çözümleyici.** `ekmek al [N]` artık `al ekmek N` ile aynı yolu izler: bilinen fırın bulunur, yürüme turu işlenir, stok+para kontrol edilir. Başarısızlık her zaman nedenle döner: "ekmek alınamadı: fırında ekmek kalmamış (un yok)" veya "para yetmiyor (gerek 36, var 20)". Katık asla sessizce "ekmek yerine" satın alınmaz.

**H6 — `ara` komutu + han pazarlığı.** `ara İlyas` seni onu son gördüğün yere götürür; orada değilse `kulak ver` bir ipucu verir ("onu sabah değirmen önünde görmüşler"). Öneri kabulü iki taraf da handaysa her zaman mümkündür; `sözleş <kişi> <saat> <yer>` randevusu eklenir.

**B1 — Zaman şeffaflığı.** Komut listesine her komutun tur maliyeti yazılır (`git çarşı` 1 tur, `üret` 7 tur, vs.); plan işlenirken sığmayan komut atılır ama bütün plan reddedilmez: "12 tura sığmadı: 'al yün 2' atlandı." Ayrıca "tur" ile "saat" iki ayrı birim gibi davranıyor; tek birime indirgenmeli (1 tur = 1 saat), yoksa oyuncu sürekli çarpıyor.

**B2 — Fiyatlar Bildiklerin'e düşer.** Bir tezgâhı gördüğünde fiyat kaydedilir: "Yusuf: ekmek 12 pul." Görmediğin tezgâhın fiyatı yalnızca `kulak ver` ile ve garantili biçimde gelir ("Meryem, Yusuf'un ekmeğini 100 puldan aldığından yakınıyor"). `fiyat sor <mal>` komutu satıcıya yönelik kısa yol olur.

**H7 — Talep defteri.** Her başarısız alım denemesi (miktar + oyuncunun ödeyebileceği azami fiyat) şehir düzeyinde toplanır. Sabah her fırıncı/değirmenci rapor alır: "Dün 41 somun ekmek talebi karşılanamadı; ortalama ödenen 11 pul." Bot fırınlar büyür ama haftalık sınırlı; oyuncu fırıncı hem talebi hem bot büyümesini görür — sonuçlar ekranda, kimsenin bilmediği bir simülasyon olarak değil.

(Küçük not: listede B3 yok; düşürüldüyse metinde belirtilmeli, yoksa numaralandırma hatası.)

C) İTİRAZ

Tasarımcının 4. maddesindeki "un yalnız değirmenciden" hükmü, kendi ilkesini ihlal ediyor. "Şehrin ekmeği tek oyuncuya bağlı kalamaz" ilkesi fırından una taşınıyor: Yakub pasifleşir ya da fiyatı şişirirse şehir yine aç kalır, bu kez suçlu fırıncı değil değirmenci olur. Bot değirmen tabanı + kervan un ithalatı şart; Yakub bunlara göre avantajlı fiyatla oynar, tekel değil. Ayrıca "pazarlık sonra" ertelemesine katılmıyorum: pazarlık dört oyuncunun ortak İSTEDİM'i ve çarşının kalbi; karşı teklif zaten öneri mekaniğinin içinde doğar, 3. maddeyle birlikte gelmeli.

D) SIRALAMA (tasarımcının 1–5)

1 → 2 → 3 → 4 → 5. 1 ve 2 ucuz, temel ve sekiz oyuncunun hepsini kör eden hataları kapatıyor; 3 sekizin sekizine dokunan en ucuz büyük kazanım (İSTEDİM trafiğinin çoğunu açar); 4 iki ölü mesleği diriltiyor ama maliyeti en yüksek, o yüzden 3'ten sonra; 5 bir karar sorusu, kod önceliği taşımıyor.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin: 12 tur zaten kıt, ikinci plan bölünmeyi ve eşgüdüm yükünü getirir; asıl düzeltilmesi gereken B4 — ikinci yetişkin aynı plan içinde görevlendirilebilsin (örn. eş odun toplar, eş tezgâhı tutar).

F) HATİCE'NİN GÖZÜNDEN EN EKSİK ŞEY

Belirli birini bulup onunla yüz yüze konuşarak düzenli bir anlaşma kuramamak: ipim satılıyor, yünüm geliyor ama hepsi ekranda adsız sayılara dönüyor — oyun bana eşya veriyor, ilişki vermiyor; bir dul için asıl hayat, kiminle hangi sözü yaşadığındadır.

### Gemini — Değirmenci Yakub

A) GELİŞTİRME ÖNERİLERİ

1. Tezgâh fiyatını günlük fırın arzıyla ezmeyen ayrık fiyat katmanı ve sunucu/ekran null-safe şeması — H1, H2, H3 — etki: yüksek — maliyet: düşük
2. Tüm komutlarda zorunlu "olmadı: neden" gerekçe kodu ve `ekmek al` / `al ekmek N` birleşmesi — H4, B5/B6 — etki: yüksek — maliyet: düşük
3. Fırın ve değirmene gerçek stok/alet/üretim ekranı ve `pişir N`, `öğüt N`, hane içi ekmek ayırma — H2, H5, İSTEDİM — etki: yüksek — maliyet: orta
4. Otomatik işlemlerin (değirmen, ham deri, odun, fırın girdisi) "Dün" dökümünde aktör ve neden adıyla yazılması — H5, B1 — etki: yüksek — maliyet: düşük
5. Çoklu fırın talep sinyali: boş tezgâh ve yüksek fiyat eşiği aşımının tüm açık fırınlara/Bedros'a yayılması — H7 — etki: yüksek — maliyet: düşük
6. Plan doğrulayıcıda "tümünü reddet" yerine sırayla kırpma ve tur/saat önizlemesi — B1 — etki: orta — maliyet: düşük
7. "Bildiklerin"e görülen son fiyat, gözlem saati ve katalog/mal listesi eklenmesi — B2, B5/B6 — etki: orta — maliyet: düşük
8. Sosyal komut seti: `öner`, `reddet`, `ara <kişi>` (son bilinen konum + kısa TTL) ve öneri durum/süre sınırı — H6, İSTEDİM — etki: orta — maliyet: orta
9. Hanedeki 2. yetişkinin görünürlüğü ve "hane içi görev" satırı (tek plan altında) — B4, İSTEDİM — etki: orta — maliyet: düşük
10. Kademeli iflas/borç/kredi döngüsü ve tezgâh/fırın kiralama-devir mekaniği — K-0029 — etki: düşük — maliyet: yüksek

B) ÇÖZÜM ÖNERİLERİ

**H1 (Fırıncı tezgâhının şehri aç bırakması):** `tezgah aç` komutu, oyuncunun tezgâhını ayrı bir `oyuncu_tezgah` slotuna açar; fırının baz arzı ve taban/tavan fiyat bandı ([min, max]) korunur. Aşırı yüksek fiyat girilirse teklif "alıcı bulmadı" olarak kayda geçer, şehrin temel ekmek havuzu silinmez. Oyuncu ekranında "Tezgâh: 35 somun @ 100 pul (piyasa üstü — satılmadı)" görünür.

**H4 (Ekmek alım tutarsızlığı):** `ekmek al` ve `al ekmek N` aynı ayrıştırıcıya bağlanır; stok/bütçe yetersizse katığa sessiz kaymak yerine "olmadı: ekmek stoğu yok (katık alınmadı)" döner. Katık alımı yalnızca açıkça istendiğinde veya `ekmek al 7` gibi tanımlı modda çalışır.

**H7 (Fırın arz tepkisizliği):** Her başarısız ekmek araması (boş tezgâh veya referans fiyatın üzerinde etiket) şehir geneli `talep_acigi` sayacını artırır. Gece sonunda açık/bot fırınlar (Bedros dahil) bu açığa oranla ertesi günkü pişir kapasitesini günceller. "Dün" ekranında "şehirde 6 kişi ekmeksiz kaldı; fırınlar yarınki üretimi artırdı" satırı yer alır.

**B1 (Plan reddi ve saat körlüğü):** Sunucu planı toptan düşürmek yerine 12 turu aşan kuyruğu keser ve `atlanan_komutlar` listesini döner. Komut yazımında her eylemin tahmini tur maliyeti (ör. git: 1 tur, iş ara: 2 tur) ve tahmini saat aralığı gösterilir.

C) İTİRAZ

1. Madde 4'teki "un yalnız değirmenciden" kuralı erken aşamada tek noktadan boğulma (SPOF) üretir: Tek aktif oyuncu değirmenci (Yakub) çevrimdışı kaldığında, planı kırpıldığında ya da stok/çökme yaşadığında tüm fırınların (ve dolaylı olarak şehrin) un zinciri kilitlenir. Çözüm: değirmenciye öncelik ve marj avantajı ver ama şehirde en azından düşük kapasiteli bir bot/yedek öğütme kanalı veya acil buğday-kırma cezası bırak.
2. Madde 3'teki `ara <kişi>` (bildiğin son yerine gider) kuralı bilgi sızıntısı ve hayalet takip yaratır: Oyuncuların birbirini bilmediği bir oyunda "son görülen yer"e kör yürümek, kişi o saatte handa/bağda değilse boşa tur yakar ve H6 (aynı yerde olma şartı) sorununu yalnızca geciktirir. Bunun yerine çarşıda/handa "haber sor" veya öneriye "randevu/yer notu" eklemek daha tutarlı.

D) SIRALAMA

Öncelik sırası: 1 → 4 → 2 → 3 → 5. Gerekçe: Önce motorun çökmesini, sessiz başarısızlıkları ve tek oyuncunun şehri aç bırakmasını kapatmadan (1 ve 4) görünürlük (2), meslek derinliği (3) ve sosyal komutlar (5) yalnızca daha gürültülü hata üretir.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin ama ekran/plan içinde ikinci yetişkinin adı ve tek satırlık "hane içi görevi" (ör. su taşıma, un eleme, çocuk gözetimi) açıkça görünsün.

F) EKSİK OLAN TEK ŞEY

Değirmenci Yakub'un gözünden en çok eksik olan şey: değirmenin kendi fiziksel varlığı ve "öğütme karşılığı pay" (ör. çuvaldan %10 un/kepek) kurabilme imkânı — aksi halde değirmenci tüccar/hamal kopyası gibi kalıyor.

### Google AI Studio — Fırıncı Yusuf

AI Studio "geçici sohbet" (Temporary chat) kipinde çalıştığı için 1. turun tam metni sayfada artık yok. Aşağıdaki metin, o sırada cevaptan çıkardığım notların düzgün cümlelere çevrilmiş hâlidir; AI Studio'nun kendi kelimeleri değildir, içerik ve sıralama aynıdır. Tırnak içindeki örnek ekran satırları cevabın kendisinden alınmıştır.

A) GELİŞTİRME ÖNERİLERİ

1. Fırın ve değirmen tam olarak oyuncunun kontrolüne geçsin (`pişir N`, `fiyat`, stok, haneye ayırma); 100 pulluk yedek fiyat kalksın, yerine maliyet tabanlı fiyat gelsin — H1, H2 — etki: yüksek — maliyet: orta
2. Müşteri bütün açık tezgâhları fiyata göre tarasın; boş ya da pahalı bulunan her fırına ve bot fırınlara arz sinyali gitsin — H7, H1 — etki: yüksek — maliyet: orta
3. İki ekmek komutu tek yapıya insin ve her başarısızlıkta "olmadı: neden" zorunlu olsun — H4, B5/B6 — etki: yüksek — maliyet: düşük
4. Ekrana işyeri stoğu, görülen fiyatlar, mal kataloğu ve komutların tur maliyeti gelsin — B1, B2, B5/B6, H2 — etki: yüksek — maliyet: düşük
5. Öneri kabulü yer şartından ayrılsın: han ya da çarşıdaki kayıt kutusuyla eşzamansız işlesin — H6 — etki: yüksek — maliyet: orta
6. `öner`, `reddet`, karşı teklif ve düzenli teslimat sözü eklensin — İSTEDİM — etki: yüksek — maliyet: orta
7. Un arzı tek oyuncuya bağlanmasın: bir iki bot değirmenci ya da taban fiyatlı bir buğday/un piyasası olsun — etki: yüksek — maliyet: düşük
8. Otomatik işlemler adıyla yazılsın; tezgâhın ne zamana kadar açık kaldığı kuralı netleşsin — H5, B1 — etki: orta — maliyet: düşük
9. Güne sığan turlar çalıştırılsın, taşanlar saat çizelgesiyle bildirilsin — B1 — etki: orta — maliyet: düşük
10. İkinci yetişkine günde tek bir yardımcı görev verilebilsin (`eş tezgâha bak / alışveriş / odun / ev`) — B4 — etki: orta — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

**H1/H2:** Fırının otomatik işleyişi kapanır; fırıncı `pişir N` ve `eve ayır N` komutlarıyla çalışır. `tezgah aç <mal> [fiyat]` fiyatı bilinmeyen malı satışa koymaz ya da son fiyatı kullanır. Ekranda "Fırın: un 2, odun 1, ekmek 35 (12 pul)" ve "tezgâh açıldı… (sen ayrılana kadar açık)" gibi satırlar görünür.

**H4:** `ekmek al` makrosu kaldırılır, katık için `al katık N` kullanılır. Başarısızlıkta oyuncu "ekmek alamadın (açık tezgâh yoktu / en ucuz 100 pul, bütçeni aştı); katık alındı" gibi bir açıklama görür.

**H6:** Öneri karşı tarafın gelen kutusuna düşer; kabul ve ret yer şartı olmadan yapılır, teslim ertesi gündür. Sabah ekranında "Gelen Öneriler: [#4] İlyas — 1 yün, 20 peşin, ertesi gün teslim" gibi bir satır çıkar.

**H7:** Boş bulunan fırına "mal kalmadı", bütçenin üstünde bulunan fırına "pahalı" kaydı düşer; hiç açık tezgâh yoksa bot fırınlara "ekmek açığı" sinyali gider. Fırıncı sabah "14 müşteri bulamadı, 8 pahalı buldu" gibi bir rapor görür.

**B1/B2/B5/B6:** Komutların tur maliyetleri tek satırda gösterilir; "Bildiklerin"e birim fiyat yazılır; geçerli malların listesi verilir, katalog dışı bir mal istenirse "böyle bir mal yok" denir.

C) İTİRAZ

1. "Un yalnız değirmenciden" kuralı tasarımcının kendi ilkesiyle çelişir; bir iki bot değirmen ya da taban fiyatlı un şarttır.
2. `ara` komutu ile yer şartı birlikte, eşzamanlı oynanan bir oyunda zaman yakar; bunun yerine soruşturup mesaj bırakma ya da han/çarşı buluşma noktası olmalıdır.
3. `ekmek al` yamanmamalı, kaldırılmalı; tek `al <mal> N` düzenine geçilmeli.

D) SIRALAMA

1 → 2 → 4 → 3 → 5.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin; ikinci yetişkin günde tek bir yardımcı görev alsın.

F) YUSUF'UN GÖZÜNDEN EN ÇOK EKSİK

Fırına gerçekten sahip olamamak: "35 somunum varken soframa 4 ekmek koyamadım; usta değil seyirci kaldım."

### Grok — Köylü İlyas

A) GELİŞTİRME ÖNERİLERİ

1. Hiçbir komut sessizce başarısız olmasın; her reddin açık nedeni yazılsın — H1/H4/B5 — etki: yüksek — maliyet: düşük
2. Fırın ve değirmen stok/girdi/fiyat/üretim satırları oyuncuya görünsün ve komutlarla yönetilsin — H2 — etki: yüksek — maliyet: orta
3. Plan yazılırken her komutun tahmini tur/saat maliyeti gösterilsin; sığmayanlar atılıp bildirilsin — B1 — etki: yüksek — maliyet: düşük
4. Görülen her tezgâh/fiyat "Bildiklerin"e otomatik yazılsın — B2 — etki: yüksek — maliyet: düşük
5. `öner <kişi> <tür> …` ve `ara <kişi>` komutları eklensin — İSTEDİM (sosyal) — etki: yüksek — maliyet: orta
6. Ekmek alımında `ekmek al` ile `al ekmek N` tek yola indirilsin, stok/fiyat kontrolü net olsun — H4 — etki: yüksek — maliyet: düşük
7. Otomatik işlemler (ham deri, un satışı, odun toplama vb.) "Dün"de isimle listelensin — H5 — etki: orta — maliyet: düşük
8. Doymayan şehir ertesi gün tüm fırınlara "boş/pahalı" sinyali göndersin — H7 — etki: yüksek — maliyet: orta
9. Mal kataloğu + "bulunamadı / stok yok / fiyat bilmiyorsun" ayrımı — B5/B6 — etki: orta — maliyet: düşük
10. Veresiye/söz şartları (peşin, teslimde, faiz) ekranda görünsün — İSTEDİM — etki: orta — maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

- **H1:** `tezgah aç ekmek` fırının günlük üretim teklifini ezmesin. Fırıncı yalnızca `fiyat ekmek N` veya `pişir N` yazabilsin. Oyuncu ekranında "bugünkü teklif: X somun × Y pul" görsün; yanlış komut "olmadı: fırın stokunu bozmaz, fiyat komutu kullan" desin.
- **H2:** Fırıncı/değirmenci ekranına kalıcı blok ekle: "İşyeri: Fırın · Un: 40 · Odun: 12 · Alet: sağlam · Bugün pişirilebilir: 35". Komutlar bu stoktan düşsün.
- **H4:** Tek komut kalsın: `al ekmek N`. Başarısızsa "olmadı: stok yok / para yetmedi / fırın kapalı / fiyat 100 pul (çok pahalı)" diye açık metin dönsün. `ekmek al` eski kısayol olarak aynı mantığa yönlendirilsin.
- **H6 + B1:** Her oyuncunun son bilinen konumu "Bildiklerin"de görünsün (ör. "Vartan: çarşı, 14:00"). `kabul` veya `öner` aynı yerde değilse "olmadı: Vartan handa, sen çarşıdasın" desin. Plan satırında her komutun yanında [tur 3 / ~09:00] gibi saat tahmini çıksın.
- **H7:** Müşteri "eli boş" veya "pahalı buldum" kaydı bıraktığında sinyal tüm fırınlara gitsin. Ertesi gün bot fırınlar + oyuncu fırını arzı otomatik %20–40 artırsın; fiyat rekabeti görülsün.

C) İTİRAZ

Madde 4'teki "rakip fırıncı Bedros aynı komutlarla oynar" yeterli değil. Bedros'un fiyatını yalnız "gördüysen veya duyduysan" bilmek, bilgi asimetrisini korur ama H7'yi zayıf bırakır: şehir doymadığında Bedros'un da arz artırması gerekir. Aksi halde tek oyuncu fırını hâlâ şehrin ekmek arzını tek başına bozabilir. Bedros'un stok ve fiyat tepkisi de otomatik ve görünür olmalı.

D) SIRALAMA

1 → 2 → 4 → 3 → 5. Önce sessiz başarısızlıkları ve görünürlüğü düzelt (oyuncu ne olduğunu anlasın), sonra meslek kontrolünü ver, en son sosyal katmanı ekle; aksi halde yeni komutlar da aynı karanlıkta kaybolur.

E) İKİNCİ YETİŞKİN

Tek elden yönetilsin; ikinci yetişkin "işgücü havuzu" olarak görünsün (işçi olarak kullan / evde bırak), ayrı plan karmaşası yaratmasın.

F) İLYAS'IN GÖZÜNDEN EN ÇOK EKSİK

Fiyatların ve stokların görünmemesi; neyin satıldığını, neyin kaç pul olduğunu bilmeden pazarlık ve plan yapmak imkânsız.

### gpt-oss — Saraç Vartan

(gpt-oss revizyon turuna rol olarak çağrılmadı; yalnız bu turda cevabı var.)

A) GELİŞTİRME ÖNERİLERİ

1. Tekrar eden "sessiz boş dönüş" hatasını (H1, H4) komut yanıtına "neden alınmadı" mesajı ekleyerek gider — etki: yüksek — maliyet: düşük
2. Fırın ve değirmen ekranındaki eksik iş/yetenek/stoğu (H2) oyuncuya otomatik bir "iş yok/stoğu 0" göstergesi ekleyerek çöz — etki: yüksek — maliyet: orta
3. "Öneri kabulü aynı yerde olmalı" kuralını (H6) `konum göster` komutuyla destekleyerek, kabul öncesi oyuncuya konum bilgisi verir — etki: yüksek — maliyet: orta
4. Tur-saat göstergesi (B1) ve komut-saat haritası ekleyerek planın hangi turda olduğu netleştirilir — etki: yüksek — maliyet: düşük
5. Malların fiyat ve envanter listesini (B2, B5/B6) her çarşı/han ekranına yansıtmak, "bulamadın" ile "yok" ayrımını gösterir — etki: yüksek — maliyet: orta
6. Hanenin ikinci yetişkinine ayrı iş atama yeteneği (B4) eklenir; "ikinci yetişkin" seçeneği komut listesine eklenir — etki: orta — maliyet: düşük
7. Otomatik işlemler (H5) ayrı bir "otomatik günlük rapor" olarak gösterilir; oyuncular bunları kapatabilir/azaltabilir — etki: orta — maliyet: düşük
8. Fırın ve değirmen fiyat kontrol mekaniği (H7) eklenir; "pahalı fırın" uyarısı ve alternatif fırın önerisi görünür — etki: orta — maliyet: düşük
9. `öner <kişi> <sipariş/onarım/satış> …` ve `ara <kişi>` sosyal komutları (3) eklenir; oyuncular doğrudan istek ve konum sorgulayabilir — etki: yüksek — maliyet: orta
10. "İkinci yetişkin ayrı plan mı?" sorusuna yanıt olarak "hanenin yönetim modu" seçeneği (tek/çok oyunculu) eklenir — etki: düşük — maliyet: düşük

B) ÇÖZÜM ÖNERİLERİ

- **H1 / H4:** `ekmek al` komutunun iki varyantını (sessiz ve miktarlı) ayırıp, başarılı/başarısız sonuçta "Alındı / Yetersiz pul / Katık alındı" mesajı gösterilir. Böylece oyuncu neden ekmek alamadığını anlar.
- **H2:** Fırın ve değirmen ekranına "İş: none", "Girdi: 0", "Stok: 0" satırları eklenir; ayrıca "Bu tesis otomatik çalışıyor, manuel müdahale gerekmez" uyarısı görünür.
- **H6:** `konum göster` komutunu ekleyerek, bir oyuncunun bulunduğu haneyi diğerine bildirir; `kabul <no>` önce otomatik konum kontrolü yapar, eşleşmezse "Karşı taraf aynı yerde değil" uyarısı verir.
- **B1:** Her turda "Saat X: Y" göstergesi ve "Plan-satırı Z-tur" etiketi eklenir; sığmayan komut "plan çok uzun, son komut atlandı" mesajı ile bildirilir, böylece oyuncular planlarını yeniden düzenleyebilir.

C) İTİRAZ

Tasarımcının önerdiği "paketin 1–5 maddesini uygulamak" önerisi eksik; özellikle H7 çözümü eksik, çünkü fırın fiyatlarının yalnızca tek fırın üzerinden kontrol edilmesi şehir genelinde fiyat dengelemesi sağlamaz. Sadece fiyat görüntüsü eklemek, fiyat rekabeti ve arz-talep mekanizmasını iyileştirmez; bu, hâlâ tek fiyatlı bir ekmek krizine yol açar.

D) SIRALAMA

1. H1/H4 düzeltmesi – Çünkü temel bir "neden alınmadı" eksikliği tüm ekonomik akışı bozar.
2. Tur-saat ve plan görünürlüğü (B1) – Oyuncuların planlarını kontrol etmesi ve zamanlamayı anlaması kritiktir.
3. Konum göster ve kabul (H6) – İş/onarım tekliflerinin gerçekleşmesi için temel koordinasyon sağlar.
4. Fırın/değirmen eksik ekran (H2) – Oyuncuların bu tesislerde pasif kalmasını önler, aktif katılımı artırır.
5. Fiyat ve envanter listesi (B2/B5/B6) – Piyasa şeffaflığı ve pazarlık isteklerini destekler.

E) İKİNCİ YETİŞKİN

İkinci yetişkin ayrı bir plan almalı; bu, hane içi iş dağılımını dengeler ve yetişkinlerin aynı anda iki işi yürütmesini mümkün kılar.

F) EN ÇOK EKSİK ŞEY

Şeffaf ve anlık fiyat-stok-konum bilgisi – oyuncuların nerede ne satıldığını, fiyatları ve kendi konumlarını bilebilmesi olmadan "dolu dolu" bir yaşam ve ticaret mümkün değil.

### Mistral — Hamal Hasan

A) GELİŞTİRME ÖNERİLERİ

1. H1/H4 Düzeltme: Komutların sessizce başarısız olmaması — "olmadı: [sebep]" mesajı ekle (H1, H4, B5) — etki: yüksek / maliyet: düşük
2. Fiyat ve mal listesi arayüzü — Her tezgâhta fiyatlı mal listesi, "Bildiklerin"de fiyatlar (B2, B5) — etki: yüksek / maliyet: orta
3. Planlama iyileştirmesi — Hangi komutun hangi saatte çalışacağı, sığmayan komutların bildirilmesi (B1) — etki: yüksek / maliyet: düşük
4. Fırın/değirmen oyuncu kontrolüne geçiş — `pişir N`, `fiyat <mal> N` komutları, rakip fırıncı "Bedros" (H2, B2) — etki: yüksek / maliyet: yüksek
5. Sosyal komutlar genişletmesi — `ara <kişi>`, `öner <kişi> <sipariş>`, `reddet <no>` (İSTEDİM: pazarlık, yer bulma) — etki: yüksek / maliyet: orta
6. Otomatik işlemlerin görünürlüğü — "Dün"de adlarıyla kayıt (H5) — etki: orta / maliyet: düşük
7. Veresiye koşullarının netleştirilmesi — Hangi mallarda veresiye mümkün, komisyon oranları (İSTEDİM: düzenli anlaşmalar) — etki: orta / maliyet: düşük
8. İkinci yetişkinin ayrı planlama opsiyonu — Haneye ikinci yetişkin eklenmesi (B4, İSTEDİM: ikinci yetişkine iş verme) — etki: orta / maliyet: orta
9. Pazar dinamikleri iyileştirmesi — Doymayan şehirde fırınların ertesi gün arzı artırması (H7) — etki: yüksek / maliyet: düşük
10. Ekranda fırın/değirmen stoğu ve girdileri — Stoktaki un, ekmek, ham deri vb. görünürlük (H2) — etki: yüksek / maliyet: orta

B) ÇÖZÜM ÖNERİLERİ

**H1 (Fırıncı `tezgah aç` fiyatı ezmesi).** Çözüm: Fırıncı `tezgah aç ekmek` komutunu verdiğinde, sistem önce fırının mevcut stokunu ve girdilerini kontrol eder. Eğer stok yeterliyse, fiyatı elle ayarlamasına izin verir (`fiyat ekmek 100` gibi). Aksi takdirde varsayılan fiyatı kullanır. Oyuncuya "fırın stok: 35 ekmek, fiyat: 100 pul" şeklinde geri bildirim verir. Oyuncu görecek: Fırının mevcut stoku ve fiyatı, elle müdahale imkânı.

**H4 (`ekmek al` komutunun sessizce yalnız katık vermesi).** Çözüm: `ekmek al` komutu her zaman `ekmek al [adet]` olarak çalışır. Eğer adet belirtilmezse varsayılan 1 olarak kabul edilir. Sistem, "ekmek bulunamadı" ya da "fırın stokta değil" gibi net hata mesajları verir. Oyuncu görecek: Hata mesajı ve alternatif fırınlar listesi.

**B2 (Fiyatların görünürlüğü eksikliği).** Çözüm: Her tezgâhta satılan malların fiyatları, mal adıyla birlikte listelenir. Örneğin:

```
Çarşı · Peynir Tezgâhı
- Peynir (100 pul/kg)
- Zeytin (50 pul/kg)
```

Oyuncu görecek: Açık fiyat listesi, pazarlık imkânı.

**H6 (Öneri kabulünde "aynı yerde olma" şartı).** Çözüm: `ara <kişi>` komutu eklenir. Oyuncu, `ara Saraç Vartan` dediğinde, sistem son bilinen konumuna götürür (örneğin "Saraç Vartan son görüldü: Saraç Çarşısı"). Öneri kabulünde de "yakınında mısın?" şeklinde basit bir mesajla onay alır. Oyuncu görecek: Kişinin son konumu, yakınlık onayı.

C) İTİRAZ

Tasarımcının önerisinde eksik: Fırın ve değirmenin oyuncuya geçmesi (4. madde) konusunda, rakip fırıncı "Bedros"un nasıl yönetileceği net değil. Bedros'un da aynı komutları kullanması, fiyat savaşlarına yol açabilir. Önerilen sistemde, Bedros'un fiyatları gizli tutulmalı ya da yalnızca duyum yoluyla öğrenilebilmeli. Aksi takdirde, fiyat manipülasyonu ve haksız rekabet oluşur.

D) SIRALAMA

1. H1/H4 Düzeltme — Fiyat manipülasyonu ve sessiz başarısızlıklar oyunun temelini sarsıyor.
2. Fiyat ve mal listesi arayüzü — Fiyatlar olmadan pazarlık ve planlama imkânsız.
3. Fırın/değirmen oyuncu kontrolü — Otomatik işlemler oyuncuyu oyundan koparıyor.
4. Sosyal komutlar genişletmesi — İletişim eksikliği, oyuncuların birbirini bulmasını zorlaştırıyor.
5. Pazar dinamikleri iyileştirmesi — Şehrin doymaması, fırınların kapanmasına yol açabilir.

E) İKİNCİ YETİŞKİN

Ayrı planlama — İkinci yetişkinin ayrı bir planlama aracı olması, hanenin verimliliğini artırır. Örneğin, hamal Hasan'ın hanesinde eşi de hamallık yapabilir ve farklı saatlerde çalışabilir.

F) HAMAL HASAN'IN GÖZÜNDEN EN BÜYÜK EKSİK

Düzenli gelir kaynağı — Hamallık dışında, hanenin geçimini sağlayacak başka bir iş ya da anlaşma (örneğin, Meryem'le düzenli ekmek anlaşması) olmalı. Aksi takdirde, kese sürekli daralıyor ve hayatta kalmak zorlaşıyor.
