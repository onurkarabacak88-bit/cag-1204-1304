# Sekiz yapay zekânın önerileri, birleştirilmiş ve sıralanmış (iki günün ardından)

Girdi: `raporlar/2026-12-22-iki-gun-derlemesi.md` (sekizine de aynı metin). Her yapay zekâ karakterinden çıkıp denetçi
olarak A–F biçiminde cevap verdi. Her birinin cevabının özeti bu dosyanın sonunda.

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

## Ek: her yapay zekânın cevabının özeti

# Fable (Mihran)
A: 1 tezgah aç fiyatı ezmesin, yedek 100 pul kalksın (H1, y/d) · 2 tek ekmek yolu, ret nedeni (H4, y/d) · 3 her komut oldu/olmadı + Dün tur tur (H4,H5,B1, y/d) · 4 tur cetveli + saatli önizleme + atılanlar (B1, y/o) · 5 Bildiklerin'e fiyat/gün/yer; kulak ver fiyat ve kim nerede söylentisi (B2,H6, y/o) · 6 otomatik işlemler adıyla; "olağan düzen" listesi aç/kapa (H5,B4, o/o) · 7 öner/reddet; kabul uzaktan, teslim aynı yerde (H6, y/o) · 8 fırın/değirmen ekranı + pişir/fiyat/ayır (H2, y/y) · 9 arz sinyali her uğranan fırına, büyüme un/odun sınırlı (H7, y/o) · 10 mal listesi, "böyle mal yok" ayrımı (B5/6, o/d)
B: H1 teklif tek kaynak; fiyat yalnız `fiyat ekmek N` ile; sabah ekranında tezgâh+şehirde görülen fiyat aralığı · H4 `ekmek al`= açığı kapat, katık ayrı komut; olmadı nedeni · B1 önizleme; kuyruk atılır ama `git ev` atılırsa sonucu yazılır · H5 Dün'de satır + `düzen ham-deri kapat` · H6 iki aşamalı öneri, son görülen yer · H7 her uğranan fırına sinyal, büyüme stokla sınırlı, 10 yıl ölçümü
C: (1) un yalnız değirmenciden = tek nokta bir kat yukarı; bot değirmen ya da kervan unu olmalı (2) arz kendiliğinden büyürse kıtlık ısırmaz; büyüme kâr güdüsü ve stoktan (3) paket tek karara fazla: 1–2, 3, 4 ayrı kararlar (4) sığmayan komutun atılması tanımsız (5) Yusuf için de aynı planlayıcı, ekran botun gördüğü kadar
D: 1→2→3→5→4
E: tek el; ikinci yetişkin adıyla görünsün, günde 1–2 basit görev
F: söz verememek (deriyi Vartan'a şimdiden söz kesmek)

# ChatGPT (Meryem)
A: 1 ekmek alış/satış tek tutarlı sistem (H1/H4, y/o) · 2 karşılanmayan talebi şehir genelinde ölç, üretime yansıt (H7, y/o) · 3 her komuta sonuç+neden+miktar (H4/H5, y/d) · 4 meslek ekranı: stok, girdi, süre, maliyet, otomatik işler (H2/H5, y/o) · 5 fırın/değirmen kararları oyuncuya (H2, y/y) · 6 görülen fiyat+zaman+mal kataloğu (B2/B5/B6, y/d) · 7 plan önizleme+süreler (B1, y/o) · 8 sipariş/veresiye/vadeli teslim/karşı teklif ortak söz sistemi (H6, y/y) · 9 kişi arama, haber bırakma, buluşma (H6, y/o) · 10 ikinci yetişkine görev, çocuk bakım düzeni (B4, o/o)
B: H1 tek aktif satış kaydı, fiyat yalnız `fiyat ekmek 12`; Yusuf bilerek 100 isterse izin ver (meşru risk) · H4 `ekmek al`=açık, `al ekmek 6`, `katık al 7`; kısmi alımda ayrıntılı sonuç; fiyat sınırı `al ekmek 6 ençok 12` · H7 başarısız alışın nedeni kaydedilsin (stok yok/fiyat yüksek/para yok/kapalı); aynı müşteri dört fırında dört ihtiyaç sayılmasın; gün sonu karşılanmamış gerçek ihtiyaç; fırıncıya sabah "12 somun karşılanamadı, senden 4 müşteri pahalı bulup gitti" · H2/H5 otomatikler kapatılabilir/bütçeli; değirmenci kendi hesabına un ya da ücretle öğütme · B1 önizleme+düzeltme · B2/5/6 mal kataloğu herkese açık, fiyat/stok keşifle · H6 söz haberle (uzaktan), teslim fiziksel; komut örnekleri: `öner Hatice sipariş ip 3 birim 40 peşin 60 vade 5`, `öner Yusuf düzenli ekmek 3 günlük 10 süre 5`, `karşı 12 birim 45`, `ara İlyas`, `haber bırak Vartan yarın çarşı 8`; aynı stok iki kişiye vaat edilmesin · H3 hatalı kayıt izole edilsin, rastgele komut dizisi testleri + aynı tohumla yeniden oynatma
C: (1) "karar yalnız o haneyi bozar" ilkesine itiraz: ortak dünyada kararlar başkalarını etkilemeli; korunacak olan alternatif ve tepki mekanizmaları (2) otomatik fazla üretime itiraz: açlık parasızlıktansa fazla üretim fırıncıyı batırır; talep+kârlılık+girdi birlikte (3) kuyruk atma eksik: önizleme ve düzeltme hakkı önce (4) un yalnız değirmenciden: alternatif değirmen, köy, pahalı kervan unu olmalı (5) pazarlığı erteleme: tek karşı teklif bile yeter
D: 1→2→4→3→5; H7 ilk pakete
E: tek el; ikinci yetişkin ayrı günlük görev alır, ikinci 12 turluk plan yok
F: kendi ticari anlaşmalarını kurmak ("Hatice'ye siparişi ben tasarlamadım, oyun benim adıma yaptı")

# Kimi (Hatice)
A: 1 sessiz başarısızlık yasağı (H1,H4,H5, y/d) · 2 fırın/değirmen oyuncuya: pişir N, fiyat, stok (H1,H2, y/y) · 3 plan zamanlayıcı: tur/saat maliyeti, sığmayan tek tek bildirilir, plan reddedilmez (B1, y/d) · 4 fiyat görünürlüğü: Bildiklerin + kulak ver fiyat dedikodusu (B2, y/d) · 5 öner/ara/reddet + karşı teklif (H6, y/o) · 6 düzenli anlaşma (söz) komutu: tekrarlayan alım-satım, şart, başlangıç/bitiş, ihlal cezası (İSTEDİM, y/o) · 7 şehir talep defteri: sabah "dün X talep açık, ort. fiyat Y" (H7, y/d) · 8 mal kataloğu, "yok" ile "satan yok" ayrımı (B5/6, o/d) · 9 han buluşma noktası: öneri kabulü her zaman handa mümkün (H6, o/d) · 10 girdi yedekliliği: un/deri/yün için bot taban üretimi + kervan ithalatı (H1'in yeni tek noktası, y/o)
B: H1 iki ayrı kanal (şehir teklifi / oyuncu tezgâhı), sessiz yedek fiyat yok; fiyat maliyet+kâr, 3 günlük medyanın 3 katını aşarsa uyarı; Yusuf ekranında fırın satırı (35 somun, 12 pul, maliyet 9, un 2 ölçek, odun yeterli) · H4 tek satın alma çözümleyici; neden: "fırında ekmek kalmamış (un yok)" / "para yetmiyor (gerek 36, var 20)"; katık asla ekmek yerine sessizce alınmaz · H6 `ara İlyas` son görülen yere; yoksa kulak ver ipucu; handa kabul her zaman; `sözleş <kişi> <saat> <yer>` randevu · B1 her komutun tur maliyeti listede; sığmayan atılır, plan reddedilmez; tur ile saat tek birim olsun · B2 görülen tezgâh fiyatı kaydedilir; görülmeyen yalnız kulak ver ile; `fiyat sor <mal>` · H7 talep defteri (miktar + ödenebilecek azami fiyat); bot fırınlar haftalık sınırlı büyür; oyuncu fırıncı talebi ve bot büyümesini görür · not: listede B3 yok
C: un yalnız değirmenciden ilkeyi çiğner; bot değirmen tabanı + kervan unu şart, Yakub avantajlı fiyatla oynar, tekel değil. Pazarlık ertelenmesin: dört oyuncunun ortak isteği, 3. maddeyle gelsin
D: 1→2→3→4→5
E: tek el; ikinci yetişkin aynı plan içinde görevlendirilebilsin (eş odun toplar, tezgâhı tutar)
F: belirli birini bulup yüz yüze düzenli anlaşma kurmak; "oyun bana eşya veriyor, ilişki vermiyor"

# Gemini (Yakub)
A: 1 tezgâh fiyatı fırın arzını ezmesin (ayrık fiyat katmanı) + ekran null-safe şema (H1,H2,H3, y/d) · 2 zorunlu "olmadı: neden" kodu + ekmek al/al ekmek birleşmesi (H4,B5/6, y/d) · 3 fırın/değirmen ekranı + pişir N, öğüt N, haneye ekmek ayırma (H2,H5, y/o) · 4 otomatik işlemler Dün'de aktör+nedenle (H5,B1, y/d) · 5 çoklu fırın talep sinyali, boş tezgâh ve yüksek fiyat bütün fırınlara/Bedros'a (H7, y/d) · 6 toptan ret yerine sırayla kırpma + tur/saat önizleme (B1, o/d) · 7 Bildiklerin'e son fiyat, gözlem saati, mal listesi (B2,B5/6, o/d) · 8 öner/reddet/ara (son konum + kısa ömür), öneri süre sınırı (H6, o/o) · 9 2. yetişkin görünür + hane içi görev satırı (B4, o/d) · 10 kademeli iflas/borç/kredi + tezgâh/fırın kiralama-devir (K-0029, d/y)
B: H1 oyuncu tezgâhı ayrı slot; fırının baz arzı ve taban/tavan fiyat bandı korunur; aşırı fiyat "alıcı bulmadı"; ekranda "35 somun @ 100 pul (piyasa üstü, satılmadı)" · H4 aynı ayrıştırıcı; "olmadı: ekmek stoğu yok (katık alınmadı)"; katık yalnız açıkça istenince · H7 şehir geneli talep açığı sayacı; gece fırınlar (Bedros dahil) orana göre kapasite günceller; Dün'de "şehirde 6 kişi ekmeksiz kaldı; fırınlar yarın üretimi artırdı" · B1 kuyruk kesilir, atlanan komutlar listesi; komut yazarken tur maliyeti ve saat aralığı
C: (1) un yalnız değirmenciden = SPOF; değirmenciye öncelik/marj ver ama düşük kapasiteli bot/yedek öğütme kanalı kalsın (2) `ara <kişi>` son görülen yere kör yürüyüş tur yakar; yerine "haber sor" ya da öneriye randevu/yer notu
D: 1→4→2→3→5
E: tek el; 2. yetişkinin adı ve tek satırlık hane içi görevi (su taşıma, un eleme, çocuk gözetimi)
F: değirmenin fiziksel varlığı ve öğütme karşılığı pay (ör. çuvaldan %10 un/kepek); yoksa değirmenci tüccar/hamal kopyası

# Google AI Studio (Yusuf)
A: 1 fırın/değirmen tam oyuncu kontrolü (pişir N, fiyat, stok, haneye ayır), yedek 100 pul maliyet tabanlı (H1,H2, y/o) · 2 müşteri bütün açık tezgâhları fiyata göre tarar; boş/pahalı her fırına ve botlara arz sinyali (H7,H1, y/o) · 3 iki ekmek komutu tek yapı + zorunlu "olmadı: neden" (H4,B5/6, y/d) · 4 ekrana işyeri stoğu, görülen fiyatlar, mal kataloğu, komutların tur maliyeti (B1,B2,B5/6,H2, y/d) · 5 öneri kabulünü yer şartından ayır: han/çarşı kayıt kutusuyla asenkron (H6, y/o) · 6 öner/reddet/karşı teklif/düzenli teslimat sözü (İSTEDİM, y/o) · 7 un arzını tek oyuncuya bağlama: 1–2 bot değirmenci ya da taban buğday/un piyasası (y/d) · 8 otomatik işlemler adıyla; tezgâhın açık kalma kuralı net (H5,B1, o/d) · 9 sığan turları çalıştır, taşanları saat çizelgesiyle bildir (B1, o/d) · 10 ikinci yetişkine günlük tek yardımcı görev (eş tezgâha bak/alışveriş/odun/ev) (B4, o/d)
B: H1/H2 fırın otomatiği kapanır; pişir N, eve ayır N; tezgah aç <mal> [fiyat] fiyatsız malı satmaz ya da son fiyatı kullanır; ekranda "Fırın: un 2, odun 1, ekmek 35 (12 pul)", "tezgâh açıldı… (sen ayrılana kadar açık)" · H4 `ekmek al` makrosu kaldırılsın, `al katık N`; "ekmek alamadın (açık tezgâh yoktu / en ucuz 100 pul, bütçeni aştı); katık alındı" · H6 öneri gelen kutusuna; kabul/reddet yer şartsız, ertesi gün; sabah "Gelen Öneriler: [#4] İlyas — 1 yün, 20 peşin, ertesi gün teslim" · H7 boş bulunan fırına "mal kalmadı", bütçe üstüne "pahalı", hiç tezgâh yoksa bot fırınlara "ekmek açığı"; fırıncıya "14 müşteri bulamadı, 8 pahalı buldu" · B1/B2/B5/6 tur maliyetleri tek satır; Bildiklerin'e birim fiyat; geçerli mallar listesi, katalog dışına "böyle bir mal yok"
C: (1) un yalnız değirmenciden kendi ilkesiyle çelişir; 1–2 bot değirmen ya da taban fiyatlı un şart (2) `ara` + yer şartı eşzamanlı oyunda zaman yakar; soruşturup mesaj bırakma ya da han/çarşı buluşma noktası (3) `ekmek al`ı yamamak yerine kaldır, tek `al <mal> N` düzeni
D: 1→2→4→3→5
E: tek el; günde tek yardımcı görev
F: fırına gerçekten sahip olamamak ("35 somunum varken soframa 4 ekmek koyamadım; usta değil seyirci kaldım")

# Grok (İlyas)
A: 1 sessiz başarısızlık yok, her reddin nedeni (H1/H4/B5, y/d) · 2 fırın/değirmen stok/girdi/fiyat/üretim görünsün ve komutla yönetilsin (H2, y/o) · 3 her komutun tur/saat maliyeti; sığmayan atılıp bildirilsin (B1, y/d) · 4 görülen tezgâh/fiyat Bildiklerin'e (B2, y/d) · 5 öner/ara (İSTEDİM, y/o) · 6 ekmek al / al ekmek tek yol (H4, y/d) · 7 otomatik işlemler Dün'de isimle (H5, o/d) · 8 doymayan şehirde bütün fırınlara boş/pahalı sinyali (H7, y/o) · 9 mal kataloğu; "bulunamadı / stok yok / fiyat bilmiyorsun" ayrımı (B5/6, o/d) · 10 veresiye/söz şartları ekranda (peşin, teslimde, faiz) (İSTEDİM, o/o)
B: H1 tezgâh teklifi ezmesin; fırıncı yalnız `fiyat ekmek N` ya da `pişir N`; "bugünkü teklif X somun × Y pul" · H2 kalıcı blok "İşyeri: Fırın · Un 40 · Odun 12 · Alet sağlam · Bugün pişirilebilir 35" · H4 tek komut `al ekmek N`; "olmadı: stok yok / para yetmedi / fırın kapalı / fiyat 100 pul (çok pahalı)" · H6+B1 Bildiklerin'de son konum ("Vartan: çarşı, 14:00"); "olmadı: Vartan handa, sen çarşıdasın"; plan satırında [tur 3 / ~09:00] · H7 sinyal bütün fırınlara; ertesi gün bot + oyuncu fırını arzı %20–40 artsın
C: Bedros'un fiyatını yalnız görünce bilmek H7'yi zayıf bırakır; şehir doymazsa Bedros da arz artırmalı, stok/fiyat tepkisi otomatik ve görünür
D: 1→2→4→3→5
E: tek el; ikinci yetişkin "işgücü havuzu" (işçi olarak kullan / evde bırak)
F: fiyat ve stokların görünmemesi

# gpt-oss (Vartan)
A: 1 "neden alınmadı" mesajı (H1,H4, y/d) · 2 fırın/değirmen ekranında iş/stok göstergesi (H2, y/o) · 3 kabul öncesi `konum göster` (H6, y/o) · 4 tur-saat göstergesi + komut-saat haritası (B1, y/d) · 5 fiyat+envanter listesi, "bulamadın" vs "yok" (B2,B5/6, y/o) · 6 ikinci yetişkine ayrı iş (B4, o/d) · 7 otomatik günlük rapor, kapatılabilir (H5, o/d) · 8 "pahalı fırın" uyarısı + alternatif fırın önerisi (H7, o/d) · 9 öner/ara (3, y/o) · 10 hane yönetim modu seçeneği (d/d)
B: H1/H4 "Alındı / Yetersiz pul / Katık alındı" · H2 "İş/Girdi/Stok" satırları + "otomatik çalışıyor" uyarısı (oyuncuya devretmeyi önermiyor) · H6 `konum göster`; kabul önce konum kontrolü · B1 her turda saat, sığmayan "son komut atlandı"
C: H7 çözümü eksik: yalnız fiyat göstermek şehir geneli arz-talep dengesini kurmaz
D: H1/H4 → B1 → H6 konum+kabul → H2 ekran → fiyat/envanter
E: ayrı plan
F: şeffaf, anlık fiyat-stok-konum bilgisi
Not: Fırın/değirmenin oyuncuya geçişini ve sosyal komutları savunmuyor; daha çok görünürlük odaklı. Vartan'ın kendi durumuna (girdi bulamama) değinmedi.

# Mistral (Hasan)
A: 1 sessiz başarısızlık yok, "olmadı: sebep" (H1,H4,B5, y/d) · 2 fiyatlı mal listesi, Bildiklerin'de fiyat (B2,B5, y/o) · 3 komutun saati, sığmayanın bildirilmesi (B1, y/d) · 4 fırın/değirmen oyuncuya, pişir/fiyat, Bedros (H2, y/y) · 5 ara/öner/reddet (İSTEDİM, y/o) · 6 otomatik işlemler Dün'de (H5, o/d) · 7 veresiye koşulları ve komisyon net (İSTEDİM, o/d) · 8 ikinci yetişkine ayrı plan (B4, o/o) · 9 doymayan şehirde fırınlar ertesi gün arzı artırsın (H7, y/d) · 10 fırın/değirmen stoğu ekranda (H2, y/o)
B: H1 fiyat elle ayarlanabilsin (`fiyat ekmek 100`), stok+fiyat geri bildirimi · H4 `ekmek al [adet]`, varsayılan 1, net hata + alternatif fırın listesi · B2 tezgâh başına fiyat listesi (örneği oyunda olmayan peynir/zeytin; yanlış) · H6 `ara` son bilinen konuma; kabulde yakınlık onayı
C: Bedros aynı komutlarla oynarsa fiyat savaşı; Bedros'un fiyatları gizli/duyumla öğrenilsin (bence zaten G11 ile böyle; itiraz kısmen yanlış anlama)
D: H1/H4 → fiyat/mal listesi → fırın/değirmen → sosyal → pazar dinamiği (tasarımcı numaralarıyla yaklaşık 1→2→4→3→H7)
E: ayrı plan (eş de hamallık yapsın)
F: düzenli gelir kaynağı (ör. Meryem'le düzenli ekmek anlaşması)
Not: iki gün boyunca oyunda olmayan malları aradı; öneriler genel, oyunun verisine az bağlı.

