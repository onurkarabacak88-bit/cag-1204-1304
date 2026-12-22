# Bir haftalık revizyon planı ve kodun şişmemesi için mimari

Girdi: rollere gönderilen `raporlar/2026-12-22-revizyon-istegi.md`. Cevap veren yedi rol: Codex (ChatGPT), Kimi, Gemini,
AI Studio, Grok, Mistral, Fable. Her birinin cevabının tam metni dosyanın sonunda.

## 1. Tasarımcının sözlerine (T1–T9) gelen itirazlar

| T | Ne dendi | İtiraz eden | İtirazın özü | Önerilen uzlaşma |
|---|---|---|---|---|
| **T7** isyan başlatıcısı | aktör bilinmiyorsa en mutsuz/güçlü hane başlatır, yapmak zorunda | **7/7** (Codex, Kimi, Gemini, AI Studio, Grok, Mistral, Fable) | Gizli mutsuzluk ölçüsü denetlenemez ve aynı tohumla test edilemez; motor hatası (ilk iki gündeki gibi) bir haneyi zorunlu isyancı yapabilir; tarih herkese açık olduğu için oyuncular eşikten kaçar, başlatıcı en habersiz olur (Fable); oyuncu "neden ben" der ve rolü reddeder (Grok); oyuncuya işlemediği siyasi fiilin cezası yüklenmemeli (Codex) | Olay ve tarihî sonuç sabit kalır. Başlatıcı tek hane değil, **görünen olaylarla** (aç yatılan gün, satamama, kırılan söz, el konan mal) eşiği geçen haneler kümesidir; onlara önceden örgütlenme/destek/uzak durma seçeneği sunulur. Kimse üstlenmezse olay adsız bir topluluk ya da bot haneler eliyle olur. Kaçanlar katılmamanın bedelini, katılanlar katılmanın bedelini öder. (K-0030 bu yönde düzeltilmeli; tasarımcının onayı gerekli) |
| **T5** oranlar | 40 hane gerçek Kayseri'nin ölçeklenmiş dilimi; büyüme oranla | Codex, Gemini, AI Studio, Fable | Oranlar kaynaksız ("tasarım"), "gerçek" diye sunulmamalı; büyümeyi oran değil kazanç, işsizlik, karşılanmayan talep, sermaye ve giriş engeli belirlemeli; ölçek henüz test edilmedi | Oranlar yalnız **başlangıç dünyasını** kurar ve "tasarım" etiketi taşır; sonraki büyüme piyasa sinyalinden doğar |
| **T2/T4** fazla üretim, yeni fırıncı | şehir doymazsa öbür fırınlar fazla üretsin; alternatif fırıncı | Codex, Kimi, Grok, Fable (kısmi) | Şehirde zaten 4 fırın var; önce sinyal (talep defteri) düzelsin; büyüme girdiyle sınırlı olmalı, yoksa kıtlık ısırmaz; "3. gün açlık sıfır" testi un yetmezse sahte yeşil olur | T2 kalır ama **un/odun/kapasite/kredi sınırıyla**; yeni fırın ancak ölçülen kapasite açığı varsa (Bedros mevcut fırınlardan birinin adı olur) |
| **T3** ikinci değirmen | birileri uyanmalı; dönem araştırılsın | Kimi, Mistral, AI Studio, Fable | Şehirde zaten 2 değirmen var ama iki günde çarşıda hiç un satılmadı; önce bu düzelsin; araştırma Yakub'u haftalarca seyirci bırakmasın | Bu hafta: değirmenin stok/fiyat ekranı + bot değirmen tabanı + basit öğütme ücreti. Vakıf, su hakkı, izin araştırması paralel; sonuçlanmadan kodlanmaz |
| **T6, T8, T9** sunucu, kâhya ölümü, çok insanlı hane | | Gemini, AI Studio, Codex | Tek şehrin muhasebe korunumu kanıtlanmadan çekirdeğe bağlanırsa kapsam kayması ve sahte yeşil; uzaktan söz ve çok insanlı hane çifte harcama yarışları getirir | Hepsi ertelenir; yalnız **kalıcı kimlikler** (kişi, hane, varlık, işlem) ve hane içi yetki kuralı şimdiden korunur (Codex) |
| T1 | kötü oyun batırır, oyunu çökertmez | itiraz yok (Fable, Grok, AI Studio destekledi) | Grok: "kötü oynayamamak" sıkıcıdır; istismar mümkün olsun ama bedeli olsun | Kalır; batma zinciri muhasebe kuralıyla (AI Studio) |

**Uzaktan söz bu hafta mı?** Bölünme var: Kimi, Fable, AI Studio, Codex evet; Gemini ve Grok "önce aynı yerde tekil
öneri/kabul kararlılığı". Uzlaşma: bu hafta `öner` + `reddet` + **aynı yerde** kabul ve teslim, ama öneri gelen kutusuna
uzaktan düşer (görmek uzaktan, bağlanmak yerinde). Gerçek uzaktan kabul sonraki hafta, çifte vaat testiyle.

## 2. Önerilerin tek tek sıralaması (zorluk ve risk ile)

Zorluk: K = küçük (bir gün altı), O = orta (1–2 gün), B = büyük (3+ gün). Risk: neyi kırabilir.

| # | İş | İsteyen | Zorluk | Risk / dikkat | Hafta günü |
|---|---|---|---|---|---|
| 1 | **Tek kayıt sözleşmesi:** her eylem tek şemayla kaydedilir (aktör, eylem, mal, miktar, fiyat, yer, saat, sonuç, neden); "Dün" bu kayıttan basılır; boş alan kabul edilmez | Gemini, Fable, Codex, AI Studio | O | Bütün kayıt üreticileri değişir; eski kayıtlar göçle (D2) | 1 |
| 2 | **Sessiz başarısızlık yasağı** ("Olmadı: neden") + tek alım yolu `al <mal> N` (katık da tezgâh malı; `ekmek al` bu yolun kısayolu) + `fiyat <mal> N`; `tezgah aç` fiyata dokunmaz (H1, H4) | 7/7 | O | Bot planlayıcısı da aynı yoldan alır; ekmek alımı ekonominin kalbi, 10 yıllık ölçüm şart | 1–2 |
| 3 | **Muhasebe korunum kapısı:** gün sonu şehir geneli para ve mal mutabakatı (açılış + giren − çıkan = kapanış); kaynaksız pul ya da somun = kırmızı | AI Studio, Fable | K | Var olan defter zaten çift kayıtlı; mal tarafı eklenecek | 1 |
| 4 | **Plan önizlemesi:** tek tur/saat tablosu; sığmayan kuyruk atılır ve bildirilir (plan reddedilmez); `git ev` atılırsa sonucu yazılır | 7/7 | O | Saat penceresi kuralları (çarşı 6–20) zaten var; önizleme gün işlemeden çalışmalı | 2 |
| 5 | **Görünürlük:** görülen fiyat + saat Bildiklerin'e; mal kataloğu ("yok" ≠ "satan yok"); otomatik işler adıyla, karşı tarafıyla, aç/kapa ("olağan düzen") | 7/7 | O | G11 bilgi sınırı korunur: yalnız görülen/duyulan | 2–3 |
| 6 | **Talep defteri:** müşteri bütün açık tezgâhları tarar; uğranan boş tezgâh "mal kalmadı", pahalı "pahalı buldu", parasız "ödeyemedi" ayrı; ihtiyaç bir kez sayılır; sabah üreticiye rapor; büyüme un/odun/kapasite/kredi ile sınırlı | 7/7 | O | **Piyasa değişikliği**: 10 yıllık sakin/kıtlık koşusu aynı tohumla, önce/sonra | 3–4 |
| 7 | **İşyeri ve tarif genelleştirmesi** (mimari, aşağıda): fırın ve değirmen katalog kaydına geçer; `üret <tarif> N` (pişir, öğüt aynı komut); stok, kapasite, alet, haneye ayırma; bot değirmen tabanı ve öğütme ücreti | 6/7 | **B** | En büyük iş: bugün `dunya.py` içindeki fırın/bakkal özel dalları taşınır; ekonomi değişir, 10 yıl ölçümü ve eski davranışın karşılaştırması gerekir | 4–6 |
| 8 | **Asgari söz:** `öner` (sipariş, satış), `reddet`, gelen kutusu; kabul ve teslim aynı yerde; aynı stok iki kişiye vaat edilmez | 6/7 | O | Var olan yükümlülük/emanet mekanizması üstüne kurulur | 5–6 |
| 9 | **Olaylar defteri** (görünür): aç yatılan gün, ödenmeyen alacak, pahalı bulunan ekmek, kırılan söz; ileride T7'nin ölçüsü bu olur | Fable, Kimi, Grok | K | Gizli sayı yok (G5); defter "Dün"lerden yeniden üretilebilmeli | 6 |
| 10 | **Hane üyeleri görünür;** ikinci yetişkine tek satır günlük görev | 5/7 | K | Tam hane içi yetki sistemi ertelenir (Codex: çifte harcama) | 6 |
| 11 | **Regresyon kapısı:** ilk iki günün sekiz planı aynı tohumla yeniden oynatılır; H1–H7 vakalarının her biri için kasıtlı hata enjeksiyonunda kırmızıya düşen test; kapı geçmeden yeni hafta başlamaz | AI Studio, Codex, Gemini | O | Testin kendisi sahte yeşil olmamalı (denetçi Fable) | 7 |

**Bu haftaya girmez:** düzenli anlaşma ve dedikodu (Kimi istedi; sözden sonra), karşı teklif ağacı, `ara <kişi>`,
gün içi fiyat dalgalanması (Mistral), rekabet sinyali ve "günün zaferi" satırı (Grok; görünürlükten sonra ucuz), yeni fırın
ve değirmen kurmak, vakıf/su hakkı, oran tablosuyla oyuncu kabulü, kâhya, susuzluk, göç, T7 motoru, çok sunucu.

## 3. Mimari: kod şişmesin, her meslek tek tek kodlanmasın

**Cevap: hayır, meslekler tek tek kodlanmayacak.** Kural zaten var (M9: yeni meslek kod dalı değil katalog kaydıdır).
Ama bugün fırın, bakkal ve değirmen hâlâ `dunya.py` içinde özel dallar; `dunya.py` 1103 satırla cırcır sınırında. Şişmenin
kaynağı bu dallar. Plan, kodu büyütmek değil **küçültmek**:

Çekirdekte yalnız yedi genel parça olur; her meslek bunların veriyle doldurulmuş bir birleşimidir:

| Parça | Ne | Örnek (veri) |
|---|---|---|
| **Mal** | adı, birimi, bozulma süresi, katalogda var mı | ekmek (küf 2 gün), un, buğday, deri, ip, odun |
| **İşyeri** | sahibi, yeri, kapasitesi, aleti ve aletin ömrü, stoğu | fırın (günde 40 somun), değirmen (su mevsimi), tabakhane |
| **Tarif** | girdiler → çıktı, süre, emek, hangi işyerinde | un 1 + odun ⅕ → ekmek 4; buğday 1 → un 1; ham deri 1 → deri 1 (3 gün) |
| **Teklif (tezgâh)** | mal, fiyat, miktar, kimin | Yusuf: ekmek 35, 10 pul |
| **Söz** | taraflar, edim, vade, durum | sipariş, onarım, borç, gündelik |
| **Kayıt** | tek şema, zorunlu alanlar | "al ekmek 3 → Olmadı: fırın boş" |
| **Talep defteri** | mal başına karşılanmayan ihtiyaç ve nedeni | ekmek: 14 boş döndü, 8 pahalı buldu |

Komutlar da genel olur: `üret <tarif> N`, `al <mal> N`, `sat/tezgah aç <mal>`, `fiyat <mal> N`, `öner`, `reddet`, `kabul`,
`öde`, `iste`, `git`, `kulak ver`. "Pişir" ve "öğüt", `üret`in katalogdaki adlarıdır. Bot ile oyuncu aynı komutları kullanır.

**Yeni meslek eklemek** (ör. kasap, oduncu, kervancı) = katalogda bir mal, bir işyeri, bir-iki tarif ve bir "olağan düzen"
(botun günlük sırası) kaydı. Kod satırı eklenmez. Bunu zaten bir test (`test_yeni_meslek_kodsuz_eklenir`, seyyar satıcı)
doğruluyor; aynı test kasap ve oduncu için de yazılır.

**Bakımı kolay tutan cırcırlar (testle zorlanır):**
- `test_cekirdekte_meslek_dali_yok`: çekirdek kodda meslek adı geçmez (fırın, değirmen dahil); bugünkü sayaç 40'tan
  her iş sonrası aşağı iner, asla yukarı çıkmaz.
- Dosya başına satır sınırı: `dunya.py` 1103'ten aşağı iner; yeni dosya 500 satırı geçemez.
- Her yeni katalog kaydı için otomatik test: bütün tarifler, bütün komutlar × bütün hayatlar bir hafta rastgele planla
  oynatılır; sunucu düşmez, sessiz başarısızlık yok, korunum bozulmaz.
- Davranış farkları (ör. fırın taşınırken) aynı tohumla eski/yeni karşılaştırmasıyla ölçülür, 10 yıl.

**Zorluk:** 7. iş (fırını genel işyeri/tarif yapısına taşımak) haftanın en büyük ve en riskli işi. Fırının bugünkü bot
mantığı (fiyat, kaç somun pişireceği, K-0012 kapanış alt evresi) ekonominin kalbinde. Bu yüzden önce 1–6 (ölçüm araçları
ve sinyal) gelir; taşıma bunların üstüne, eski ve yeni koşunun karşılaştırmasıyla yapılır. Gerekirse taşıma iki haftaya
bölünür: önce değirmen (daha basit), sonra fırın.

## 4. Yeniden oynanan haftanın başarı ölçütü (rollerin D cevaplarından)
7. günde:
- hiçbir hane "fırında ekmek vardı ve paran yetiyordu" satırıyla aç yatmamış (Fable, AI Studio, Gemini);
- her kese ve mal hareketi "Dün"de adı olan bir satıra bağlı, kaynaksız pul yok (Fable, AI Studio);
- hiçbir oyuncu "neden olmadığını bilmiyorum" dememiş (Grok, Codex);
- en az bir söz iki oyuncu arasında açılıp teslim edilmiş (Fable, Codex, Kimi);
- fırıncı ve değirmenci kendi işinin başında (Kimi, Gemini);
- kötü yöneten bir hane kurala uygun bedel ödemiş, en az bir oyuncu "bugün bir şey başardım" demiş (AI Studio, Grok).

---

## Ek: her yapay zekânın cevabı, tam metin

Aşağıdaki metinler cevapların kendisidir; kısaltılmadı, yalnız biçimi (madde işaretleri, kalın başlıklar) düzeltildi. Sayfadan okunamayan birkaç kod bloğu olduğu yerde belirtildi. Fable'ın metni kendi transkriptinden aynen alındı.

### Codex (ChatGPT) — oyun tasarımı ve sistem bütünlüğü

Codex (ChatGPT) — Oyun tasarımı ve sistem bütünlüğü

Yemin metni ekte yer almıyor. Rolüm gereği kararların oyuncuya anlamlı seçimler sunmasını, sonuçların dünya kurallarıyla tutarlı olmasını ve sistemlerin birbirini bozmamasını esas alıyorum.

A. KATKI

**1. Her ekonomik kararın izlenebilir bir sonucu olsun.**
- Ne: Komut, gerçekleşen işlem, stok değişimi, para hareketi ve başarısızlık nedeni birbirine bağlansın.
- Neden: Oyuncu yanlış kararından ders çıkarabilmeli. Motor hatasını kendi hatası sanmamalı.
- Oyuncu ne yaşar: Meryem neden ekmek alamadığını öğrenir ve ertesi gün stratejisini değiştirir.
- Bitti ölçütü: Her ekonomik işlem oyuncunun görebildiği kayıtlarla açıklanabilir. Sessiz başarısızlık sıfırdır.

**2. Mesleklerin birbirine ihtiyaç duyduğu bir ekonomi kurulsun.**
- Ne: Üretici, aracı ve tüketici arasında oyuncunun kurabileceği sipariş, avans, veresiye ve teslim ilişkileri oluşturulsun.
- Neden: Mesleklerin değeri birbirlerine sağladıkları imkânlardan doğar.
- Oyuncu ne yaşar: İlyas yün sağlar, Hatice ip eğirir, Meryem sermaye koyar ve satış riskini üstlenir. Taraflardan biri anlaşmayı bozabilir.
- Bitti ölçütü: Üç ayrı hane, oyuncuların başlattığı bir üretim ve satış zincirini dışarıdan müdahale olmadan tamamlayabilir.

**3. Piyasa tepki versin, kıtlık mümkün kalsın.**
- Ne: Karşılanmamış ihtiyaç, ödeme gücü, fiyat ve stok ayrı kaydedilsin. Üreticiler bunlara göre karar versin.
- Neden: Açlık her zaman üretim yetersizliğinden kaynaklanmaz.
- Oyuncu ne yaşar: Yusuf fiyatı yüksek tutarsa rakibi müşteri kazanır. Şehirde un gerçekten tükenirse ikisi de zorlanır.
- Bitti ölçütü: Pahalılık, yoksulluk ve gerçek mal kıtlığı senaryoları üç farklı ekonomik tepki üretir. Sistem karşılıksız mal yaratmaz.

**4. Tarihsel olayların içinde kişisel kader alanı açılsın.**
- Ne: Her tarihsel olay için sabit olgular, belirsiz ayrıntılar ve oyuncunun değiştirebileceği sonuçlar ayrı tanımlansın.
- Neden: Tarihsel sadakat ile oyuncunun iradesi birlikte korunabilir.
- Oyuncu ne yaşar: İsyanı engelleyemese bile ailesini kaçırabilir, komşusunu saklayabilir, taraf değiştirebilir veya fırsatçılık yapabilir.
- Bitti ölçütü: Aynı tarihsel olay iki farklı oyun geçmişinde aynı tarihsel ana sonuca, farklı ve açıklanabilir hane sonuçlarına ulaşır.

**5. Hane yönetiminde yetki ve sorumluluk açık olsun.**
- Ne: Her hane üyesinin zamanı, görevi ve ortak kaynakları kullanma yetkisi tanımlansın. Kâhya da bu kurallara bağlansın.
- Neden: T8 ve T9 birlikte uygulanınca aynı keseyi harcayan birden fazla karar verici ortaya çıkacak.
- Oyuncu ne yaşar: Meryem ticaret yaparken diğer yetişkin odun toplar. Kâhya kendisine ayrılan bütçeyi aşamaz.
- Bitti ölçütü: İki oyuncu ve bir bot aynı hanede eşzamanlı karar verdiğinde para, mal ve emek iki kez kullanılamaz.

B. İTİRAZ

**1. T2 ve T4 — Yeni fırıncı eklemek için henüz kanıt yok.** Kanıt: Şehirde zaten dört fırın var. İlk açlık krizinde Yusuf'un 35 somunu satılmadan duruyordu. Alım komutu da bazı hanelerde çalışmadı. Beşinci fırıncı eklemek mevcut hataları örtebilir. Önce dört fırınla fiyatlandırma, müşteri geçişi ve talep tepkisi düzeltilmeli. Gerçek kapasite açığı ölçülürse yeni fırın yatırımı anlam kazanır.

**2. T5 — Nüfus oranları mesleklerin kalıcı dağılımını belirlememeli.** Kanıt: İlk iki günde iki değirmen bulunduğu belirtilmesine rağmen fırıncının un tedariki yönetilemiyor. Hatice yün, Vartan deri bulamıyor. Meslek sayısı tek başına erişilebilir arzı açıklamıyor. Oranlar başlangıç dünyasını kurmak için kullanılabilir. Sonraki büyümede kazanç, işsizlik, karşılanmayan talep, sermaye ve mesleğe giriş engelleri belirleyici olmalı. Aksi hâlde oyuncuların ekonomik kararları şehir yapısını değiştiremez.

**3. T7 — Kaynakta bilinmeyen isyan başlatıcısına zorunlu eylem yüklenmesine karşıyım.** Kanıt: İlk gün üç hane sistem hataları yüzünden aç kaldı. Açlık mutsuzluğu etkiliyorsa motor hatası ileride bir haneyi zorunlu isyancıya dönüştürebilir. Üstelik tarihsel kaynak o kişinin kim olduğunu söylemiyor. Tarihsel isyan belirtilen tarihte başlasın. Uygun hanelere önceden örgütlenme, destekleme veya uzak durma fırsatı verilsin. Kimse başlatıcılığı üstlenmezse olay, kimliği tarihsel olarak bilinmeyen bir topluluk üzerinden başlasın. Oyuncunun hanesine işlemediği bir siyasi fiil ve onun cezası yüklenmesin.

C. BİR HAFTALIK REVİZYON (öncelik sırasıyla)

| Sıra | İş | Kabul ölçütü |
|---|---|---|
| 1 | Ekmek alımı, tezgâh fiyatı ve hata izolasyonu | İlk iki günün hatalı senaryoları aynı tohumla yeniden çalıştırıldığında hatalar tekrarlanmıyor. |
| 2 | Komut sonuçları ve otomatik işlem dökümü | Her başarısızlığın nedeni, her otomatik işlemin kaynağı ve bedeli görülebiliyor. |
| 3 | Plan önizlemesi, saatler, fiyat hafızası ve mal kataloğu | Oyuncu planın sığıp sığmadığını göndermeden biliyor. Var olmayan mal ile bulunamayan mal ayrılıyor. |
| 4 | Fırın ve değirmenin oyuncuya açılması | Yusuf ve Yakub üretim miktarını, satış fiyatını ve stok kullanımını yönetebiliyor. Botlar aynı işlem kurallarına tabi. |
| 5 | Talep defteri ve üretici tepkisi | Pahalı fırın, boş fırın ve parasız müşteri ayrı sonuçlar doğuruyor. Tek ihtiyaç tekrar tekrar sayılmıyor. |
| 6 | Asgari söz sistemi | Oyuncu teklif verebiliyor, reddedebiliyor, karşı teklif sunabiliyor, avans ödeyebiliyor ve teslimatı tamamlayabiliyor. |
| 7 | Sekiz haneli yeniden oynatma ve ekonomik tutarlılık sınaması | Aynı başlangıç ve aynı kararlar aynı sonucu üretiyor. Eşzamanlı alımlarda stok çoğalmıyor, keseler ve borçlar açıklanabiliyor. |

Bu haftaya girmemeli:
- Yeni fırın ve değirmen eklenmesi, kapsamlı meslek oranlaması.
- İkinci yetişkinin tam görev sistemi ve çok oyunculu hane yönetimi. Şimdilik üyeler görünür olsun.
- Düzenli sözleşmelerin gelişmiş türleri, ortaklık ve komisyon muhasebesi.
- Kâhya devri, uzun süreli yokluk, susuzluk ve göç.
- Sunucular arası ekonomi, savaş ve tarihsel olay motoru.

T3 kapsamındaki tarih araştırması paralel yürüyebilir. Sonuçlanmadan vakıf, su hakkı ve değirmen izni hakkında kesin mekanikler kodlanmamalı. Gelecekteki göç ve ortak hane yönetimi için ise bugünden kalıcı kişi, hane, varlık ve işlem kimlikleri korunmalı.

Kapsam kararı: Süre daralırsa altıncı maddedeki söz türlerini azaltırım. İlk beş maddeyi veya son sınamayı çıkarmam.

D. TEK CÜMLE

Yedinci gün sekiz oyuncunun da kendi kararlarıyla değiştirdiği bir hayatı, en az bir başka haneyle kurduğu sonuç doğuran bir ilişkiyi ve kazancının, kaybının ya da açlığının nedenini anlatabildiği, motor hatalarının kimsenin kaderini belirlemediği bir Kayseri görmeliyiz.

### Kimi — yapısal eleştirmen

A) Katkı — hane/soy/ilişki/yüz bakışından 5 öneri

1. **Söz defteri + kırılan yüz.** Ne: her hanenin açık ve kapanan sözlerinin kaydı; ihlal ertesi gün en az bir yabancı hanede dedikodu olarak belirir, üç ihlalde "sözü tutulmaz" damgası ve veresiyenin kapanması. Neden: iki günde hiç söz kırılmadı, çünkü söz hiç kurulamadı; "ilişki kuramamak" en çok eksik bulunan şey (3 oy). Oyuncu ne yaşar: kapısını çalan alacaklının yüzüne bakmak; alışverişin fiyatından önce gelen itibar. Bitti ölçütü: bir ihlal, üçüncü bir hanenin ağzından duyulup bir fiyatı ya da teklifi gerçekten değiştirdiği gün.
2. **Uzaktan öneri + haber bırakma.** Ne: öneri her zaman ulaşır, kabul/teslim yalnızca handa olur; "İlyas'a de ki..." yazılabilir. Neden: Meryem'in siparişi uzaktan ulaştı ve çalıştı; Vartan'ın evden kabulü "aynı yerde değilsiniz" ile çöktü (H6) — aynı mekaniğin iki yüzü. Oyuncu ne yaşar: Hatice'nin İlyas'a veresiye yün + komisyonlu ip önerisi asıl oyun konusu olur. Bitti ölçütü: hiçbir öneri "karşı taraf orada değildi" için ölü doğmadan en az bir kez el değiştirmişse.
3. **Düzenli anlaşma komutu.** Ne: `anlaş <kişi> <mal> <adet> <fiyat> <gün sayısı> [avans]`; ihlal söz defterine düşer. Neden: oyuncular dört kez ayrı ayrı istedi (Meryem–Yusuf sabah ekmek, Hatice–İlyas, Mihran–Vartan, İlyas–Yusuf). Bitti ölçütü: en az bir anlaşma hafta boyunca erteleme olmadan işler ve gündelik komut ihtiyacını azaltırsa.
4. **İkinci yetişkin = hane ilişki ajanı.** Ne: tek plan içinde günlük görev; dışarıdayken haber ve komşuluk bağını o kurar. Neden: B4'teki görünmez yetişkin asıl sorun, plan ikiye bölünmeli değil (6/8 tek plan dedi). Bitti ölçütü: ikinci yetişkin tek başına en az bir söz ilişkisi kurmuşsa.
5. **Çarşıda duranlar listesi.** Ne: bir tezgâh görüldüğünde yanındaki kişi de Bildiklerin'e düşer ("Yusuf'un tezgâhında Meryem bekliyordu"). Neden: ilişki, satıştan önce kurulur; ayrıca T7'nin isyan kıvılcımı oyuncuya görünür hale gelir. Bitti ölçütü: bir oyuncu, görmediği bir buluşmayı sadece izleyerek araya girebildiyse.

B) İtirazlar

- **T7'ye itiraz (gizli başlatıcı ölçüsü).** İki günlük veride hiçbir hane mutsuzluktan değil, sessiz hatalardan (H1, H4) bataklığa saplandı; asıl kıvılcım taşıyan Yusuf üç kez üst üste aynı tezgâhı açtı — tekrar, gizli sayıdan daha dürüst bir öfke ölçüsü. Gizli mutsuzluk sayısı ne denetlenir ne itiraz edilir; başlatıcıyı gözlemlenebilir olaylar seçsin: satamama, eli boş dönme, kırılan söz.
- **T3'e kısmi itiraz (araştırma ertelemesi riski).** "Kapsamlı araştırılmalı" cümlesi Yakub'un üçüncü hafta da seyirci kalmasının kapısını açar. Vakıf/su hakkı detayı ertelenebilir; asgari düzeltme bu haftaya girmeli: değirmenin stok/fiyat ekranı + bot değirmen tabanı.
- **T2'nin yetersizliğine itiraz.** H7 kanıtladı: sinyal tek fırına gidiyor, o pahalıysa hiçbir fırın duymuyor. "Daha fazla üretim" kararı sinyal mekanizmasını çözmez; şehir talep defteri (A-öneri değil, temel şart) olmadan T2 kâğıt üstünde kalır.

C) Bir haftalık revizyon (sıralı)

1. H1 + H4 düzeltme; hiçbir komut sessiz boş dönmez ("olmadı: neden") — gün 1–2.
2. Plan önizleme, tur = saat birleşimi, görülen fiyatın Bildiklerin'e düşmesi — gün 2–3.
3. Öneri akışı: öner, reddet, karşı teklif, haber bırakma; kabul/teslim handa — gün 3–4.
4. Söz defteri + dedikodu yayılımı — gün 4–5.
5. Düzenli anlaşma komutu — gün 5–6.
6. İkinci yetişkin görev + çarşıda duranlar — gün 5–6.
7. Fırın/değirmen oyuncuya (pişir/öğüt/stok) + bot değirmen tabanı + sabah talep raporu — gün 6–7.

Ertelenmeli: T3'ün vakıf/su hakkı derinliği, T6 sunucu vizyonu, tam pazarlık motoru (önce karşı teklifle yetinsin), kayıt defterinin çarşı geneline taşınması.

D) Tek cümle

[7.] günde: en az üç düzenli anlaşma dönerken bir hane borç batağında olsun, bir söz ihlali dedikoduyla üçüncü haneye ulaşmış olsun, fırıncı ve değirmenci kendi işinin başında olsun ve ekranda tek bir sessiz başarısızlık olmasın.

### Gemini — mimari ve kapsam hakemi

Gemini — Mimari ve Kapsam Hakemi. **Yeminim:** kapsamı şişirmeden, gizli yan etkileri saklamadan ve sunucuyu çökerten sözleşmeleri onaylamadan gerçeği söylemek.

A. Katkı

1. **Tek kaynaklı Defter ve kasa şeması.** Ne: mal adı, aktör ve "olmadı: neden" alanlarını zorunlu kılan tek bir kayıt/olay sözleşmesi. Neden: H1, H3, H4 ve H5 aynı kök hatadan (boş/örtük alanların geçerli sayılması) besleniyor. Oyuncu ne yaşar: kasa satırında "neden bu para girdi/çıktı" sorusunun yanıtını net görür. Bitti ölçütü: null mal kaydı ve sessiz başarısızlık içeren deterministik tohum testleri sıfır hata verir.
2. **Sınırda kesilen (sondan kırpan) plan derleyicisi.** Ne: 12 turu aşan planı reddetmek yerine yürütülen son turu ve atlanan komutları raporlayan derleyici. Neden: ilk gün 5/8 oyuncunun çarpması toptan ret yüzündendi. Oyuncu ne yaşar: hangi komutun hangi saatte düştüğünü bilerek ertesi gün planını ayarlar. Bitti ölçütü: taşan planlarda 0 HTTP/sunucu hatası ve eksiksiz `atlanan_komutlar` çıktısı.
3. **Katalog meslekleri için açık iş-yeri varlığı.** Ne: fırın ve değirmeni "Dün" ve "Durum" ekranında stok, alet, kapasite ve hane-ayrımıyla açmak. Neden: iki oyuncu seyirci kaldı, arz/talep zinciri kopuk. Oyuncu ne yaşar: un çekme, pişirme ve kendi hanesine pay ayırma kararını bizzat verir. Bitti ölçütü: Yakub ve Yusuf'un en az birer manuel öğüt/pişir turunu hatasız tamamlaması.
4. **Ayrık tezgâh ve fiyat bandı koruması.** Ne: oyuncu tezgâhını şehrin baz ekmek havuzundan ayırmak, fiyat değişimini açık `fiyat` komutuna bağlamak. Neden: 100 pulluk yedek fiyat tüm şehri aç bıraktı. Oyuncu ne yaşar: pahalı koyduğu malın satılmadığını görür ama şehir çökmez. Bitti ölçütü: aşırı fiyatlı `tezgah aç` sonrası en az bir fırının baz arzının korunması.
5. **Sabit zamanlı talep defteri (gece toplama).** Ne: boş dönen veya fiyat eşiği aşan aramaları gün sonu defterinde biriktirip ertesi gün arz/üretim sınırıyla eşlemek. Neden: tek fırın bağımlılığı H7'yi doğuruyor. Oyuncu ne yaşar: "şehir bugün doymadı" sinyaliyle ertesi gün daha hareketli çarşı görür. Bitti ölçütü: 2 gün üst üste ekmek açığı veren senaryoda 3. gün üretim tavanının artması.

B. İtiraz

1. **T5'teki oran dağılımı ve 4 fırın / 2 değirmen varsayımı** (kanıt: 2 günlük veri): Kırk haneye yakın ölçekte 4 fırın ve 2 değirmen, üstelik unun değirmene/fırına bağlı olduğu bir modelde 2 günlük testte bile 3 hane aç yattı ve iki meslek oyuncusu seyirci kaldı. Kapsam önce tek zincirin darboğazını (girdi-çıktı-fiyat) doğrulamalı; ölçek çarpanı henüz test edilmedi.
2. **T6/T7/T8/T9'un çekirdek motorla aynı katmana erken bağlanması** (kanıt: H3, B1, H5): Sunucu null mal kaydında düşerken, kâhya ölümü, göç, çok oyunculu hane ve "en mutsuz hane isyan başlatır" gibi çapraz kurallar kapsam kayması (scope creep) üretir. Tarihî olay tetikleyicisi görünür metrikler yerine gizli duruma dayanırsa deterministik yeniden kurulum (aynı tohum) denetlenemez hale gelir.
3. **Birleşik önerideki "söz uzaktan, teslim yerinde" + "haber bırakma"nın ilk haftaya girmesi** (kanıt: H6): Konum ve zamanlama doğrulanmadan uzaktan sözleşme, kilitlenme/iptal ve çift-harcama yarış koşullarını erken getirir. Önce aynı mekânda çalışan tekil öneri/kabul kararlılığı sağlanmalı.

C. Bir haftalık revizyon

1. H1 ve H3 yamaları: ayrık tezgâh, fiyat koruması, null-safe kayıt ve regresyon tohum testleri.
2. H4 birleşmesi: `ekmek al` / `al ekmek N` tek yol, zorunlu "olmadı: neden".
3. H5 görünürlüğü: otomatik işlemlerin (değirmen, deri, odun, fırın girdisi) "Dün"de aktör ve neden ile yazılması.
4. B1 ve B2/B5: plan kırpma + tur/saat önizlemesi, katalog listesi, görülen fiyat.
5. H2 ilk adımı: fırın ve değirmene stok, alet ve pişir/öğüt + hane payı.
6. H7 talep defteri: gece sonu açık sayacı ve girdi/kâr sınırlı üretim tepkisi.
7. İkinci yetişkin (tek plan, günlük görev satırı) ve temel öner/reddet.

Ertelenecekler: T6 çok-sunuculu göç/Travian katmanı, T7 isyan/azil motoru, T8 kâhya ölümü/devri, T9 aynı hanede çoklu insan oyuncu, pazarlık/karşı-teklif ağacı ve susuzluk simülasyonu.

D. Tek cümle

[7.] günde sunucunun hiç çökmediğini, her başarısız komutun gerekçesini yazdığını, fırın ve değirmenin kendi stok/fiyatıyla çalıştığını ve şehrin tek bir hatalı tezgâh yüzünden toplu açlığa sürüklenmediğini görmeliyiz.

### AI Studio — kural, sahte-yeşil test, muhasebe

**Yeminim:** Hiçbir komut sessizce boş dönemez, hiçbir test kırık dünyayı yeşil gösteremez, defterdeki tek bir pul ya da somun havadan doğup havaya karışamaz.

A. Katkı

**1. Tek Defter ve Korunum Değişmezi (Muhasebe Kilidi)**
- Ne: Kese, borç, kredi, hammadde (un, odun, deri, yün) ve mamullerin (ekmek, ip, koşum) tamamını Açılış + Giren − Çıkan == Kapanış korunum kuralına bağlamak; gün sonunda şehir geneli para/mal mutabakatı çalıştırmak.
- Neden: İlk iki günde görünmez otomatik alımlar (H5), fırında varken sofraya konulamayan somunlar ve mal adı eksikliğiyle sunucuyu düşüren kayıt (H3) muhasebe sınırlarının gevşekliğinden doğdu; korunum yoksa T1'deki borç ve iflas zinciri de tutmaz.
- Oyuncu ne yaşar: Kesesinden çıkan her pulun ve deposuna giren her malın hesabını açıkça görür; "param nereye gitti" belirsizliği biter.
- Bitti ölçütü: 7 günlük deterministik tohum koşusunda 40 hanenin hiçbirinde kaynaksız mal/para oluşmaması ve gün sonu mutabakat assertion'ının %100 geçmesi.

**2. Sahte-Yeşil Önleyici Davranışsal Uçtan Uca Testler**
- Ne: "Komut hata fırlatmadı" testleri yerine sonuç doğrulayan regresyon testleri eklemek (ör. `tezgah aç` fiyatı 100 pula ezmez; ucuz ekmek ve para varken hane aç yatmaz; şehir aç kalınca girdi/kâr elveren rakip fırın arzı büyütür).
- Neden: 1. ve 2. günde `ekmek al` (−8 pul katık alıp ekmeksiz dönerek) ve `tezgah aç` teknik olarak "başarılı" çalıştı ama şehir aç yattı; birim testlerin yeşil kalıp dünyanın bozulması klasik sahte-yeşil tuzağıdır.
- Oyuncu ne yaşar: Ekranda "işlem yapıldı" görünüp fiilen aç kalma ya da sıfır satışla kilitlenme yaşamaz.
- Bitti ölçütü: H1, H3, H4, H7 ve taşan plan vakalarının her biri için CI'da koşan, kasıtlı hata enjeksiyonunda kırmızıya düşen en az bir E2E testin bulunması.

**3. Tekilleştirilmiş Komut Sözleşmesi ve Sessiz Başarısızlık Yasağı**
- Ne: `ekmek al` / `al ekmek N` ikiliğini kaldırıp katık malını açık tezgâh ürününe çevirmek (`al <mal> N`); fiyat değişimini yalnız `fiyat <mal> N` komutuna ayırmak; her başarısız komuta net "Olmadı: <sebep>" dönüşü zorunlu kılmak.
- Neden: Hasan oyunda olmayan malları arayıp "satan yok" sandı, İlyas/Meryem/Mihran `ekmek al` yüzünden aç kaldı, Yusuf `tezgah aç` ile fiyatı bozdu (H1, H4, B5/B6).
- Oyuncu ne yaşar: İşlem tutmadığında "böyle mal yok", "tezgâh kapalı" veya "6 pul eksik" gibi net teşhis görür, karanlıkta deneme-yanılma yapmaz.
- Bitti ölçütü: Komut işleyicilerinde sessiz boş/kısmi dönüş sayısının sıfır olması ve katalog dışı mal testinin net hata metni döndürmesi.

**4. Deterministik Tur/Saat Bütçesi ve Plan Önizleme Doğrulaması**
- Ne: Her komutun tur süresini tek kural tablosunda sabitlemek; plan işlenirken saat pencerelerini (çarşı 6–20, han 5–20) ve 12 tur sınırını doğrulayıp güne sığmayan sondaki komutları tüm günü reddetmeden açık uyarıyla düşürmek.
- Neden: İlk gün 8 oyuncunun 5'i tur maliyetini bilmediği için 12 turu aştı (B1); belirsiz saat kuralı stratejiyi bozuyor.
- Oyuncu ne yaşar: Planının hangi saatte ne yapacağını ve kaçıncı komuttan sonrasının sığmadığını net görür.
- Bitti ölçütü: Aynı tohum ve aynı planla arka arkaya koşumda saat/konum izinin bit düzeyinde özdeş çıkması ve 13 turluk planın 12 turu işletip 13.'yü sebeple düşürmesi.

**5. T1 İflas ve T2 Arz Büyümesi İçin Girdi/Kredi Sınır Kuralları**
- Ne: Bot fırın ve değirmenlerin ertesi günkü arz artışını (T2) eldeki un/odun ve kese + kredi limiti ile sınırlamak; kredi sınırı dolunca otomatik borçlanmayı kilitleyip T1'deki sönme/kiralama/gündelikçi kuralını işletmek.
- Neden: Sınırsız veya girdisiz arz büyümesi muhasebe korunumunu bozar, kıtlığı yapay biçimde siler ve kötü yönetimin bedelini (T1) anlamsızlaştırır.
- Oyuncu ne yaşar: Kıtlık ve bolluk gerçek hammaddeyle yaşanır; iyi yöneten büyür, kötü yöneten gerçekten batar.
- Bitti ölçütü: Hiçbir botun un/odun stoku eksiye düşmeden arz artırdığını ve 0 kese + 0 kredi durumundaki fırının üretim yapamayıp söndüğünü kanıtlayan testlerin geçmesi.

B. İtiraz

**T5–T3 çelişkisi ve "tek değirmen" kapsam tuzağı.** Kanıt: T5 bugün şehirde 2 değirmen bulunduğunu yazıyor; buna karşın 2 günlük testte çarşıda hiç un satılmadı ve T3 "tek değirmen varsa ikinci değirmen için vakıf mülkü, su hakkı, izin araştırılmalı" diyor. Veri ile tasarım varsayımı çelişiyor: önce mevcut 2. değirmenin neden piyasaya un çıkarmadığı (H2/H5) düzeltilmeden bir haftalık takvime vakıf/su hakkı katmanı sokmak işi kilitler; ayrıca un yalnız tek oyuncuya (Yakub) bağlanırsa H1'deki tek nokta çöküşü bir basamak yukarı taşınır (5/8 çoğunluk itirazının işaret ettiği risk).

**T7 (Tarihsel Olay Zorunluluğu) T1 kuralını ve test edilebilirliği kırar.** Kanıt: T7 "aktör bilinmiyorsa en mutsuz ve isyan çıkarabilecek güçteki hane başlatıcı olmak zorunda, sonuç tarihe göre, merkez kadıyı bir gecede azledip idam edebilir" diyor. T1 hanenin kaderini kese → borç → kredi → girdi → ün muhasebesine bağlarken, T7'nin görünmeyen bir "mutsuzluk" ölçüsüyle oyuncuyu zorla isyana sokması veya bir gecede tüm birikimi sıfırlaması oyun içi muhasebe kurallarını geçersiz kılar; üstelik gizli ölçüye dayalı tetikleyici denetlenemez (Claude'un G5 itirazıyla paralel).

**T6 ve T8 (Travian ölçeği, sunucular arası göç, susuzlukla kâhya ölümü) erken karmaşıklık ve sahte-yeşil kaynağıdır.** Kanıt: Motor 2 günlük tek şehir testinde bile `ekmek al` katık muhasebesini (H4), mal adı olmayan kaydı (H3) ve arz sinyalini (H7) kaçırdı; susuzluk ise henüz kodda yok. Tek şehrin Defter korunumu ve 7 günlük döngüsü kanıtlanmadan sunucular arası `Defter.aktar` ve susuzluk ölüm kuralı açmak muhasebe sızıntılarını ve test borcunu büyütür.

C. Bir haftalık revizyon

1. **Kritik hatalar ve komut sözleşmesi (H1, H3, H4):** `tezgah aç`'ın fiyatı ezmesini kaldırıp fiyatı yalnız `fiyat <mal> N` komutuna bağlamak; `ekmek al` ikiliğini kaldırıp `al ekmek N` / `al katık N` (ve geçersiz malda net hata) düzenine geçmek; tüm sessiz dönüşleri "Olmadı: <sebep>" ile kapatmak.
2. **Fırın/değirmen ve görünürlük (H2, H5, B1, B2, B5/B6):** Fırın ve değirmene açık stok, `pişir N`, `öğüt N`, `eve ayır N` eklemek; gizli otomatik alımları kaldırıp/adlandırmak; ekrana görülen fiyatları, mal listesini ve tur/saat maliyetlerini (taşan son komutları düşürüp bildirerek) koymak.
3. **Piyasa tepkisi ve un güvencesi (H7 + T4 + değirmen tabanı):** Müşterilerin tüm açık ekmek tezgâhlarını taramasını sağlamak; boş/pahalı kalan fırın sinyallerini aktarmak; rakip bot fırın "Bedros" ile birlikte en az 1 bot değirmeni girdi/kâr sınırıyla çalıştırmak.
4. **Asenkron söz sistemi (H6 + Birleşik Öneri #5):** öner, reddet, karşı teklif ve uzaktan kabul mekanizmasını eklemek (teslimat/ödeme yerinde ya da han emanetiyle); kör kovalamaca yapan `ara <kişi>` yerine han/çarşıda haber bırakma ve son görülen yer bilgisini vermek.
5. **İkinci yetişkinin günlük görevi (B4):** Ayrı 12 turluk plan açmadan haneye günlük tek satırlık yardımcı görev (`eş <tezgâha bak / alışveriş / odun / ev>`) eklemek.
6. **T1 batma akışının temel zinciri:** Kese eksiye düşünce borç/kredi düşüşü ve kredi yetmeyince girdi alamama sınırını muhasebe kurallarıyla kilitlemek.
7. **Regresyon ve muhasebe mutabakat kapısı:** 2 günlük testte tespit edilen tüm hataları kapsayan E2E + gün sonu korunum testlerini koşup %100 geçmeden yeni 7 günlük haftayı başlatmamak.

Bu haftaya girmeyip ertelenmesi gerekenler: T3'teki vakıf mülkü/su hakkı/izin hukuku (şimdilik bot değirmen ve basit öğütme ücreti yeterli), T6 (Travian benzeri çoklu sunucu, savaş, `Defter.aktar`), T7 (tarihsel isyan başlatıcısı ve kadı idamı) ve T8'deki susuzluk/oyuncu devri mekanikleri.

D. Tek cümle

[7.] günün sonunda hiçbir hane parası ve şehirde ekmeği varken sessiz komut ya da fiyat hatası yüzünden aç kalmamış, defterde tek pul veya mal kaynağı belirsiz biçimde oluşmamış ve en az bir oyuncu sözleşmeyle işini büyütürken kötü yönetilen bir hane de kurallara uygun biçimde kesesinde ve kredisinde bunun bedelini görmüş olmalıdır.

### Grok — serbest oyuncu (sıkıcılık ve istismar)

A. Katkı

1. **Görünen risk ve kayıp hissi** — Oyuncu her sabah "bugün batabilirim" duygusunu yaşamalı. Neden: sessiz başarı/başarısızlık sıkıcıdır; kayıp görünür olunca kararlar gerilir. Oyuncu ne yaşar: kese düşerken, stok erirken, söz bozulurken net uyarı görür. Bitti ölçütü: en az bir oyuncu "bugün gerçekten sıkıştım" diye yazar.
2. **İstismar edilebilir ama cezası olan açıklar** — Fiyatı uçurmak, veresiye tuzağı, tekelleşme denemesi mümkün olsun ama şehir ve ün hemen ceza kessin. Neden: "hiç kimse kötü oynayamaz" sıkıcıdır. Oyuncu ne yaşar: bir tur kâr eder, sonraki turlar ün ve kredi kaybıyla öder. Bitti ölçütü: en az bir oyuncu sistemi zorlayıp pişman olur.
3. **Boş turların maliyeti** — `rutin` ve `bekle` her zaman güvenli olmasın; bazen fırsat kaçırsın, bazen küçük zarar versin. Neden: güvenli otomatik yol oyunu uyutur. Oyuncu ne yaşar: "bugün tembel davrandım, komşu işi kaptı" duygusu. Bitti ölçütü: rutin kullananların ortalama geliri, aktif plan yapanlardan düşük çıkar.
4. **Kişisel rekabet sinyali** — Aynı meslekteki başka hanenin (bot veya oyuncu) ne yaptığı kısa, net görünsün. Neden: yalnız kendi ekranına bakmak sıkıcıdır. Oyuncu ne yaşar: "Vartan koşumu bitirdi, ben hâlâ deri arıyorum" kıskançlığı. Bitti ölçütü: en az üç oyuncu rakip hareketine göre plan değiştirir.
5. **Küçük, somut zaferler** — Bir sözü tutturmak, bir onarımı bitirmek, bir kervan yükünü yetiştirmek ekranda "bugünün zaferi" olarak işaretlensin. Neden: sadece batma korkusu yorar. Oyuncu ne yaşar: akşam "şunu başardım" diyebilsin. Bitti ölçütü: her oyuncunun en az bir gününde kişisel zafer satırı çıkar.

B. İtiraz

- **T2'ye kısmi itiraz:** "Şehir doymadıysa öbür fırınlar daha fazla üretsin" doğru ama yetersiz. Kanıt: iki günde sinyal yalnız alışılan fırına gitti ve pahalıysa hiç kimse duymadı. Sinyal tüm üreticilere gitmezse arz tepkisi yine tek noktaya kilitlenir; kıtlık ısırmaz, sadece yavaşlar.
- **T7'ye itiraz:** "Aktör bilinmiyorsa en mutsuz hane başlatıcı olur ve yapmak zorundadır" tehlikeli. Kanıt: mutsuzluk ölçüsü oyuncuya görünmezse, oyuncu "ben neden isyan etmek zorundayım?" der ve rolü reddeder. Zorunluluk, görünen olaylardan (borç, açlık, haksız hüküm) doğmalı; gizli skor olmamalı.
- **Birleşik öneri 3'teki "arz girdi ve kârla sınırlı büyüsün"e itiraz yok, ama ek uyarı:** Büyüme çok yumuşak olursa kıtlık hissi ölür. İki günde gördük ki oyuncular kıtlığı hissetmedi; sadece sessiz aç kaldı. Kıtlık ısırmazsa sıkıcılık artar.

C. Bir haftalık revizyon

1. Sessiz başarısızlığı tamamen kaldır; her reddin nedenini yaz.
2. `ekmek al` / `al ekmek` tek yola indir, fiyat ve stok kontrolünü netleştir.
3. Plan önizlemesi: her komutun tur/saat maliyeti + sığmayanların atıldığı bildirimi.
4. Fırıncı ve değirmenci ekranına stok + alet + günlük kapasite satırı ekle.
5. Görülen fiyatları "Bildiklerin"e otomatik yaz.
6. Otomatik işlemleri "Dün"de isimle listele.
7. Şehir talep defterinin ilk hali (boş/pahalı sinyali tüm fırınlara).

Bu haftaya girmesin (ertelensin): Tam söz sistemi (öner/reddet/karşı teklif), ikinci değirmen araştırması, tarihsel olay zorunluluğu (T7), sunucular arası göç altyapısı, susuzluk.

D. Tek cümle

7. günde en az iki oyuncu "sistemi zorladım ve bedelini ödedim", en az üç oyuncu "bugün gerçekten bir şey başardım" demeli; hiç kimse "neden olmadığını bilmiyorum" dememeli.

### Mistral — anlaşılırlık ve tutarlılık

A. KATKI

**1. Komut hiyerarşisi ve önceliklendirme**
- Ne: Komutlar arasında net bir hiyerarşi (örneğin, acil ihtiyaçlar > planlama > sosyal etkileşim) ve otomatik önceliklendirme sistemi.
- Neden: Oyuncuların planlarını net bir şekilde sıralamasına yardımcı olmak ve çatışmaları önlemek.
- Oyuncu ne yaşar: Planlama ekranında komutların otomatik olarak gruplandırılması ve "öncelikli" olarak işaretlenmesi.
- Bitti ölçütü: Tüm oyuncuların planlarını en az bir kez bu sistemle oluşturması ve geri bildirim vermesi.

**2. Gerçek zamanlı fiyat dalgalanmaları**
- Ne: Fiyatların gün içinde talep/arz durumuna göre dalgalanması (örneğin, sabahları ekmek fiyatı düşük, akşamları yüksek).
- Neden: Piyasa dinamiklerini daha gerçekçi hale getirmek ve oyuncuların stratejik kararlar almasını sağlamak.
- Oyuncu ne yaşar: Sabah ekranında "Bugünkü fiyatlar: ekmek 8 pul, yün 20 pul" gibi bildirimler.
- Bitti ölçütü: En az 5 farklı malın fiyatının gün içinde değişmesi ve oyuncuların buna tepki vermesi.

**3. Söz sistemi iyileştirmesi: "Haber bırakma"**
- Ne: `öner` komutuna ek olarak, oyuncuların birbirlerine mesaj bırakabilmesi (örneğin, "Yarın sabah ekmek almaya gelirim").
- Neden: Sözlerin unutulmasını önlemek ve oyuncular arasındaki iletişimi güçlendirmek.
- Oyuncu ne yaşar: Hanesinde "Saraç Vartan'dan mesaj: 'Deri onarımı için yarın geliyorum.'" gibi bildirimler.
- Bitti ölçütü: En az 3 oyuncunun birbirine mesaj bırakması ve bunu uygulaması.

**4. Otomatik işlemlerin görünürlüğü ve kontrolü**
- Ne: Değirmenin un satışı, fırının ekmek pişirmesi gibi otomatik işlemlerin ekranda adım adım gösterilmesi ve oyuncunun müdahale edebilmesi.
- Neden: Oyuncuların ne olduğunu anlamasını ve müdahale etmesini sağlamak.
- Oyuncu ne yaşar: "Değirmen 10 kg un sattı. Kalan stok: 5 kg." gibi bildirimler.
- Bitti ölçütü: Tüm otomatik işlemlerin en az bir kez oyuncu tarafından görülmesi ve müdahale edilmesi.

**5. Mal kataloğu ve "Bildiklerin" genişletmesi**
- Ne: Çarşıda satılan tüm malların kataloğu ve hangi tezgâhta bulunduğunun haritalanması.
- Neden: Oyuncuların mal arama sürecini kolaylaştırmak ve veresiye alma opsiyonunu genişletmek.
- Oyuncu ne yaşar: "Peynir Tezgâhı: 3. sıra, 100 pul/kg" gibi net bilgiler.
- Bitti ölçütü: Tüm oyuncuların en az bir kez kataloğu kullanması ve geri bildirim vermesi.

B. İTİRAZ

**T3 (Değirmen mekanizması ve ikinci değirmenin kurulması).** İtiraz: "Tek değirmen varsa ikinci değirmenin kurulması için 'birileri uyanmalı'" ifadesi belirsiz. Değirmenlerin kurulması için gerekli koşullar (örneğin, su hakkı, vakıf izni) net bir şekilde tanımlanmalı. Aksi takdirde, oyuncuların değirmen kurması rastgele ve anlaşılmaz hale gelir. Kanıt: Oyuncuların değirmen kurma sürecini anlaması için net bir kılavuz ve gereksinimler listesi olmalı.

**T7 (Tarih sabitliği ve aktörlerin rolü).** İtiraz: "Aktör biliniyorsa o rol yapar. Bilinmiyorsa o tarihte en mutsuz ve isyan çıkarabilecek güçteki hane başlatıcı olur" ifadesi, oyunun tarihsel doğruluğunu zedeler. Oyuncuların tarihsel rollerini rastgele bir şekilde alması, oyunun tutarlılığını bozar. Kanıt: Oyuncuların tarihsel rollerini seçebilmesi için bir seçim sistemi (örneğin, "Kadı olmak için 50 pul öde") daha uygun olur.

**Birleşik öneri 4 (Fırın ve değirmenin oyuncuya geçmesi).** İtiraz: Fırın ve değirmenin oyuncuya geçmesi, rekabeti sınırlar ve tekelleşmeye yol açabilir. Rakip fırıncı "Bedros"un nasıl yönetileceği net değil ve fiyat manipülasyonuna yol açabilir. Kanıt: Rakip fırıncıların fiyatlarını gizli tutan bir sistem (örneğin, yalnızca duyum yoluyla öğrenilebilmesi) daha adil olur.

C. BİR HAFTALIK REVİZYON

1. H1/H4 Düzeltmesi (Sessiz başarısızlık yasağı ve tek alım yolu) — Neden: Temel bir hata olan sessiz başarısızlıklar, oyunun güvenilirliğini zedeler. Ertelenmemeli.
2. Fiyat ve mal kataloğu ekleme — Neden: Oyuncuların mal arama ve fiyat karşılaştırma sürecini kolaylaştırır. Ertelenmemeli.
3. Planlama iyileştirmesi (Komut saatleri ve sığmayan komut bildirimi) — Neden: Oyuncuların planlarını daha iyi yönetmesini sağlar. Ertelenmemeli.
4. Fırın ve değirmenin oyuncu kontrolüne geçişi — Neden: Otomatik işlemler oyuncuyu oyundan koparıyor. Ertelenmemeli.
5. Söz sistemi genişletmesi (öner, reddet, haber bırakma) — Neden: Oyuncular arasındaki iletişimi ve anlaşmaları güçlendirir. Ertelenmemeli.
6. Otomatik işlemlerin görünürlüğü (Dün dökümünde adlarıyla kayıt) — Neden: Oyuncuların ne olduğunu anlamasını sağlar. Ertelenmemeli.
7. Pazar dinamikleri iyileştirmesi (Şehir talebi ve fırınların tepkisi) — Neden: Piyasa dinamiklerini daha gerçekçi hale getirir. Ertelenebilir (hafta sonuna ertelenebilir).

Ertelenmesi gerekenler:
- T3 (Değirmen mekanizması) — Net gereksinimler ve süreç tanımlanmadan uygulanmamalı.
- T7 (Tarih sabitliği ve aktörlerin rolü) — Daha net bir seçim sistemiyle değiştirilmeli.
- Rakip fırıncı "Bedros"un yönetimi — Fiyat manipülasyonunu önleyecek net kurallar olmadan uygulanmamalı.

D. TEK CÜMLE

7. günde başarılı sayılması için: Tüm oyuncuların hanelerinde yeterli yiyecek ve gelir kaynağı bulunmalı, piyasa fiyatları dengeli olmalı ve en az 3 oyuncu arasında karşılıklı anlaşma veya söz sistemi kullanılmış olmalı.

### Fable — denetçi

**Fable (denetçi).** Okuduğum dosyalar: `raporlar/2026-12-22-revizyon-istegi.md`, `kararlar/K-0029-kotu-oyun-batirir-oyunu-cokertmez.md`, `kararlar/K-0030-tarih-motoru-kahya-olum.md`. Kod, test ve parametre sicilini okumadım; aşağıda koda dair hiçbir iddia yok. Hiçbir dosya yazmadım. Kanıtlar ya dosya satırı ya da Mihran olarak oynadığım 1. ve 2. gündür.

A. Katkı (denetçi bakışı, 5 öneri)

**1. Tur tur gün kaydı.**
- Ne: Her komut için tur no, saat, yer, sonuç ve "olmadı: neden" satırı; "Dün" bu kayıttan basılır.
- Neden: 1. günümde iki `üret` yazdım, "Dün"de üç üretim satırı çıktı (2 "iş başladı" + 1 "üretemedin"). `ekmek al` yalnız "katık −4 pul" bıraktı. Hangi komutun neye dönüştüğünü ne ben ne denetçi çıkarabiliyor.
- Oyuncu ne yaşar: Hatasını o akşam anlar, ertesi gün düzeltir.
- Bitti ölçütü: Bir günün kaydından o günün planı eksiksiz geri okunur; kayıtta komutsuz satır, satırsız komut yoktur.

**2. Otomatik işler "olağan düzen" olarak görünsün ve kapatılabilsin.**
- Ne: Hanenin kendiliğinden yaptığı her iş adıyla, karşı tarafıyla ve fiyatıyla yazılır; ekran başında aç/kapa listesi durur.
- Neden: 2. gün ekranım "çarşıda ham deri satan bulamadın" diyordu; derleme aynı sabah ham derinin kendiliğinden alındığını ve ekranda görünmediğini yazıyor (`iki-gun-derlemesi.md` satır 23). İki bilgi çelişiyor. Kese hareketi açıklanamazsa muhasebe denetlenemez.
- Oyuncu ne yaşar: "Mesleğimi ben yönetiyorum" duygusu; isterse düzeni bırakır, isterse eline alır.
- Bitti ölçütü: Bir haftalık koşuda her kese değişimi "Dün"de adı olan bir satıra bağlanır; açıklanmayan pul sıfırdır.

**3. Söz defteri tek gerçek kaynak olsun.**
- Ne: `öner` / `kabul` / `reddet` / teslim, hepsi numaralı söz kaydı; kabul uzaktan, teslim ve ödeme yerinde.
- Neden: 1. ve 2. gün İSTEDİM'imde Vartan'a "iki deri 4. gün senin" diyemedim. Aynı günlerde Vartan'ın derisi bitti ve bulamadı (`iki-gun-derlemesi.md` satır 17). İki oyuncu aynı çarşıda birbirinin çözümüydü.
- Oyuncu ne yaşar: Bekleme günleri pazarlığa, söze ve alacak takibine dönüşür.
- Bitti ölçütü: Yeniden oynanan haftada iki oyuncu arasında en az bir söz açılır, teslim edilir ve iki tarafın "Dün"ünde aynı numarayla görünür.

**4. Hanenin görünür "olaylar defteri" şimdiden tutulsun (isyan yok, yalnız kayıt).**
- Ne: "aç yatılan gün", "ödenmeyen alacak", "pahalı bulunan ekmek" gibi olaylar hanenin ekranında birikir.
- Neden: K-0030 başlatıcıyı "açlık, borç, vergi, haksızlık, ün, adam sayısı"ndan ölçecek (satır 15–16). Bu veri bugün toplanmazsa ileride ölçü ister istemez gizli bir sayı olur. 1. günümün "hane aç yattı (fırında ekmek vardı ve paran yetiyordu)" satırı tam böyle bir olaydı ve ertesi gün ekrandan kayboldu.
- Oyuncu ne yaşar: Hanesinin hikâyesi birikir; şikâyet edeceği şeyi gösterebilir.
- Bitti ölçütü: 7. günde her hanenin defteri, o hanenin yedi "Dün" dökümünden yeniden üretilebilir.

**5. Süren iş boş gün bırakmasın; süreler sicilde dürüst kaynakla dursun.**
- Ne: Ekranda işyerinin kapasitesi (aynı anda kaç parti), partinin aşaması ve bekleme sırasında yapılabilecek meslek işi görünsün.
- Neden: 1. gün iki parti başladı, "4. gün biter" dendi. 2. gün mesleğimle ilgili yazabileceğim tek komut yoktu; hamallığa gittim. Tabaklama süresinin kaynak türünü (tarih mi, tasarım mı) görmedim; bu bir bulgu değil, sorudur.
- Oyuncu ne yaşar: Debbağ üç gün seyirci kalmaz; girdi arar, söz keser, ikinci partiyi planlar.
- Bitti ölçütü: Yeniden oynanan haftada hiçbir meslek sahibi iki gün üst üste meslek komutu yazamaz durumda kalmaz.

B. İtiraz (3)

**1. K-0029 kendi ilkesiyle ve kendi ölçütüyle çelişiyor.**
- Satır 21–22: "Şehrin ekmek arzı tek bir oyuncunun fiyatına bağlı kalamaz." Satır 37–38: "un yalnız değirmenciden alınır … Değirmenci kime kaça un satacağını seçer." Bu, fırıncıda yaşanan tek noktayı değirmenciye taşır. Sekizin beşi aynı itirazı yaptı (`revizyon-istegi.md` satır 26), karar metni değişmemiş.
- Satır 51–52: `test_doymayan_sehir_yarin_fazla_pisirtir` "üçüncü gün haksız açlık sıfıra döner" şartını koyuyor. Birleşik öneri ise büyümenin "girdi ve kârla sınırlı" olmasını istiyor (`revizyon-istegi.md` satır 22). Un yetmediği bir koşuda bu test ya kırmızı kalır ya da arz yoktan büyütülerek yeşile çevrilir; ikincisi sahte yeşildir. "Haksız açlık" da karar dosyasında tanımlı değil.
- Önerim: Un için en az iki kaynak; test "un ve odun yeterliyse sıfıra döner, yetersizse açlık un açığıyla orantılı kalır" diye ikiye bölünsün; "haksız açlık" tanımı karara yazılsın.

**2. T7 / K-0030: "yapmak zorundadır"ın yaptırımı ve yokluk hali tanımsız; "oyuncu tarihi bilmez" bir varsayım.**
- Satır 16–17 başlatıcının olayı yapmak zorunda olduğunu söylüyor. Yapmazsa, o gün gelmezse (T8) ya da hanesi kâhyadaysa ne olacağı yazmıyor. Seçilen hane kâhyadaysa "oyuncuların içinden gerçekleşen olay" fiilen bot olayına döner.
- Satır 31 "Çoğu oyuncu ayrıntılı tarihi bilmez" diyor. Tarih sabit ve herkese açık olduğu için, kalıcı bir sunucuda tek bir oyuncunun tarihi paylaşması yeter. Sonra herkes o tarihten önce borcunu kapatır, adamını dağıtır ve "en mutsuz ve güçlü" olmaktan kaçar. Ölçü istismar edilir; başlatıcı en habersiz oyuncu olur.
- Önerim: Olay sabit kalsın. Başlatıcı tek hane değil, eşiği geçen haneler kümesi olsun. Hiçbiri yapmazsa olay bot hanelerin eliyle yine olur ve kaçınan haneler katılmamanın bedelini 4. maddedeki gibi taşır. Bu, kod yazılmadan karar metninde çözülmeli.

**3. T5 oranları kaynak türü yazılmadan "gerçek Kayseri'nin ölçeklenmiş dilimi" diye sunuluyor.**
- `revizyon-istegi.md` satır 37–38 dağılımı veriyor: 16 hamal, 9 zanaat, 4 fırın, 2 değirmen, 4 zengin, 5 katalog. Okuduğum üç dosyada bu oranların dayandığı bir kaynak yok.
- Depo kuralı her sayının kaynak türünün dürüst yazılmasını, yapay zekâ kaynaklı tarihsel sayıların birincil metin görülmeden kullanılmamasını istiyor (CLAUDE.md, K-0005).
- Kaynak görülene kadar bu dağılım "tasarım" ya da "tahmin" diye etiketlenmeli. Oyuncu kabulünü bu orana bağlamak, tahmini tarihe çevirir.
- Ayrıca T3 "tek değirmen varsa" diyor (satır 34), T5 iki değirmen sayıyor (satır 38). Bugünkü durumun hangisi olduğu bu dosyalardan anlaşılmıyor; soru olarak bırakıyorum.

T1, T2 (girdi sınırı şartıyla), T4, T6, T8, T9'a bu turda itirazım yok. T8'deki susuzluk açığı K-0030 satır 47'de zaten kayıtlı.

C. Bir haftalık revizyon (sırayla, 7 madde)

1. H1 ve H4 düzeltmesi, önce testleriyle: `tezgah aç` fiyata dokunmaz; `ekmek al` ile `al ekmek N` tek yol. K-0029'un 1. ve 3. testi.
2. Sessiz başarısızlık yasağı ve tur tur gün kaydı (A1). Öbür bütün maddelerin denetimi buna bağlı.
3. Plan önizlemesi: komut saatleri, yürüyüş ve iş süreleri; sığmayan kuyruk atılır ve bildirilir; `git ev` atıldıysa sonucu yazılır.
4. Görünürlük: görülen fiyat, mal kataloğu, otomatik işler adıyla ve aç/kapa (A2).
5. Talep sinyali düzeltmesi: uğranan her fırın "mal kalmadı" ya da "pahalı buldu" yazar; büyüme un, odun ve kapasiteyle sınırlı. 10 yıllık koşu, aynı tohum, sakin/kıtlık karşılaştırması bu haftada koşulur.
6. Asgari söz sistemi: `öner` (yalnız sipariş ve satış sözü), `reddet`, uzaktan kabul, yerinde teslim (A3).
7. Fırıncıya asgari kol: stok ekranı, `pişir N`, `fiyat`, haneye ayırma. Un kaynağı çoğul kalır. K-0029 karar metni B1'e göre düzeltilir ve fırın devri ayrı karar numarası alır.

Bu haftaya girmesin:
- Değirmenin oyuncuya devri ve ikinci değirmen (T3). Vakıf, su hakkı ve öğütme ücreti birincil kaynak ister; bir haftada görülmez.
- T5 oranlarıyla oyuncu kabulü.
- K-0030'un tamamı (T6–T9). Yalnız A4'teki olay kaydı bu haftaya girebilir.
- Pazarlık ve karşı teklif, `ara <kişi>`, düzenli anlaşma.
- İkinci yetişkine görev.
- Susuzluk ve sağlık.

D. Tek cümle

7. günde, hiçbir hane "fırında ekmek vardı ve paran yetiyordu" satırıyla aç yatmamış, sekiz oyuncunun her kese hareketi "Dün"de adı olan bir satıra bağlanmış ve en az bir söz iki oyuncu arasında açılıp teslim edilmiş olmalı.
