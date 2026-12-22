# Bir haftalık revizyon planı ve kodun şişmemesi için mimari

Girdi: rollere gönderilen `raporlar/2026-12-22-revizyon-istegi.md`. Cevap veren yedi rol: Codex (ChatGPT), Kimi, Gemini,
AI Studio, Grok, Mistral, Fable. Her birinin özeti dosyanın sonunda.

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

## Ek: rollerin cevaplarının özeti

# Codex (ChatGPT) — oyun tasarımı ve sistem bütünlüğü
A: (1) her ekonomik kararın izlenebilir sonucu: komut → işlem → stok → para → neden; bitti: sessiz başarısızlık sıfır (2) meslekler birbirine muhtaç: oyuncunun kurduğu sipariş, avans, veresiye, teslim; bitti: üç hane oyuncu başlattığı zinciri müdahalesiz tamamlar (3) piyasa tepki versin, kıtlık mümkün kalsın: karşılanmamış ihtiyaç, ödeme gücü, fiyat, stok ayrı; bitti: pahalılık, yoksulluk, gerçek kıtlık üç ayrı tepki; karşılıksız mal yok (4) tarihsel olayda kişisel kader alanı: sabit olgu / belirsiz ayrıntı / değiştirilebilir sonuç ayrı tanımlı; bitti: aynı olay iki geçmişte aynı ana sonuç, farklı açıklanabilir hane sonuçları (5) hane içi yetki ve sorumluluk: üyelerin zamanı, görevi, ortak kaynak yetkisi; kâhya bütçesi; bitti: iki oyuncu + bir bot aynı hanede para/mal/emeği iki kez kullanamaz
B: (1) T2/T4 yeni fırıncı için kanıt yok; önce dört fırınla fiyat, müşteri geçişi, talep tepkisi düzelsin (2) T5 oranlar yalnız başlangıç dünyası; büyümeyi kazanç, işsizlik, karşılanmayan talep, sermaye, giriş engeli belirlesin (3) T7 bilinmeyen başlatıcıya zorunlu eyleme karşı: motor hatası (açlık) bir haneyi zorunlu isyancı yapabilir; isyan tarihinde başlasın, haneler örgütlenme/destek/uzak durma seçsin; kimse üstlenmezse kimliği bilinmeyen topluluk başlatsın; oyuncuya işlemediği siyasi fiil ve cezası yüklenmesin
C: 1 ekmek alımı, tezgâh fiyatı, hata izolasyonu (ilk iki günün hatalı senaryoları aynı tohumla tekrarlanmaz) · 2 komut sonuçları + otomatik işlem dökümü · 3 plan önizlemesi, saatler, fiyat hafızası, mal kataloğu · 4 fırın ve değirmen oyuncuya (botlar aynı kurallarla) · 5 talep defteri ve üretici tepkisi (pahalı/boş/parasız ayrı; ihtiyaç bir kez sayılır) · 6 asgari söz (teklif, ret, karşı teklif, avans, teslim) · 7 sekiz haneli yeniden oynatma ve ekonomik tutarlılık sınaması
Girmesin: yeni fırın/değirmen, meslek oranlaması, ikinci yetişkin tam sistem (üyeler yalnız görünür), gelişmiş sözleşmeler/ortaklık, kâhya/yokluk/susuzluk/göç, sunucular arası ekonomi, savaş, tarih motoru. Tarih araştırması paralel; kalıcı kişi, hane, varlık, işlem kimlikleri bugünden korunsun. Süre daralırsa 6'yı küçült; 1–5 ve 7 çıkmaz
D: 7. gün sekiz oyuncu da kendi kararıyla değiştirdiği bir hayatı, başka bir haneyle sonuç doğuran bir ilişkiyi ve kazancının/kaybının/açlığının nedenini anlatabilmeli; motor hatası kimsenin kaderini belirlememeli

# Kimi — yapısal eleştirmen
A: (1) söz defteri + kırılan yüz: ihlal ertesi gün yabancı hanede dedikodu; üç ihlalde "sözü tutulmaz" ve veresiye kapanır; bitti: bir ihlal üçüncü haneden duyulup bir fiyatı/teklifi değiştirir (2) uzaktan öneri + haber bırakma ("İlyas'a de ki…"); kabul/teslim handa; bitti: hiçbir öneri "orada değildi" ile ölmeden el değiştirir (3) düzenli anlaşma komutu `anlaş <kişi> <mal> <adet> <fiyat> <gün> [avans]`, ihlal söz defterine; 4 ayrı istek var (4) ikinci yetişkin = hane ilişki ajanı (tek plan içinde görev; haber ve komşuluk bağını o kurar) (5) çarşıda duranlar listesi: tezgâhı görünce yanındaki kişi de Bildiklerin'e düşer
B: (1) T7 gizli başlatıcı ölçüsüne itiraz: gözlemlenebilir olaylar seçsin (satamama, eli boş dönme, kırılan söz) (2) T3 kısmi: araştırma ertelemesi Yakub'u üçüncü hafta da seyirci bırakır; vakıf/su hakkı ertelenebilir ama değirmenin stok/fiyat ekranı + bot değirmen tabanı bu hafta (3) T2 yetersiz: şehir talep defteri olmadan kağıt üstünde
C (günlere dağıtılmış): 1 H1+H4, sessiz başarısızlık yasağı (1–2) · 2 plan önizleme, tur=saat, görülen fiyat (2–3) · 3 öner/reddet/karşı teklif/haber bırakma; kabul/teslim handa (3–4) · 4 söz defteri + dedikodu (4–5) · 5 düzenli anlaşma (5–6) · 6 ikinci yetişkin görevi + çarşıda duranlar (5–6) · 7 fırın/değirmen oyuncuya + bot değirmen tabanı + sabah talep raporu (6–7)
Ertelenecek: vakıf/su hakkı derinliği, T6 sunucu vizyonu, tam pazarlık motoru (önce karşı teklif), kayıt defterinin çarşı geneline taşınması
D: 7. gün en az üç düzenli anlaşma dönerken bir hane borç batağında, bir söz ihlali dedikoduyla üçüncü haneye ulaşmış, fırıncı ve değirmenci işinin başında, tek bir sessiz başarısızlık yok

# Gemini — mimari ve kapsam hakemi
A: (1) tek kaynaklı kayıt/olay sözleşmesi: mal adı, aktör, "olmadı: neden" zorunlu alan; H1/H3/H4/H5 aynı kökten (boş/örtük alan geçerli sayılıyor); bitti: null mal kaydı ve sessiz başarısızlık içeren tohum testleri sıfır hata (2) sondan kırpan plan derleyicisi + atlanan_komutlar; bitti: taşan planda sıfır sunucu hatası (3) katalog meslekleri için açık işyeri varlığı (fırın/değirmen stok, alet, kapasite, hane payı); bitti: Yakub ve Yusuf birer manuel öğüt/pişir turunu hatasız tamamlar (4) ayrık tezgâh + fiyat bandı; fiyat yalnız açık fiyat komutuyla; bitti: aşırı fiyatlı tezgâhtan sonra en az bir fırının baz arzı korunur (5) gece toplanan talep defteri; bitti: iki gün açık veren senaryoda 3. gün üretim tavanı artar
B: (1) T5 4 fırın/2 değirmen ölçeği test edilmedi; önce tek zincirin darboğazı (2) T6–T9 çekirdeğe erken bağlanırsa kapsam kayması; gizli duruma dayanan tetikleyici aynı tohumla denetlenemez (3) "söz uzaktan, teslim yerinde" + haber bırakma ilk haftaya girmesin: kilitlenme, iptal, çifte harcama yarışları; önce aynı mekânda tekil öneri/kabul kararlılığı
C: 1 H1+H3: ayrık tezgâh, fiyat koruması, null-safe kayıt, regresyon tohum testleri · 2 H4 tek yol + neden · 3 H5 otomatik işlemler Dün'de aktör ve nedenle · 4 B1/B2/B5 plan kırpma + önizleme, katalog, görülen fiyat · 5 H2 ilk adım: fırın/değirmen stok, alet, pişir/öğüt, hane payı · 6 H7 gece talep defteri, girdi/kâr sınırlı tepki · 7 ikinci yetişkin (tek plan, görev satırı) + temel öner/reddet
Ertelenecek: T6 çok sunucu/göç, T7 isyan/azil, T8 kâhya ölümü/devri, T9 aynı hanede çok insan, pazarlık ağacı, susuzluk
D: 7. gün sunucu hiç çökmemiş, her başarısız komut gerekçesini yazmış, fırın ve değirmen kendi stok/fiyatıyla çalışmış, şehir tek hatalı tezgâh yüzünden toplu açlığa sürüklenmemiş

# AI Studio — kural, sahte-yeşil test, muhasebe
A: (1) tek defter ve korunum değişmezi: açılış + giren − çıkan = kapanış; gün sonu şehir geneli para/mal mutabakatı; bitti: 7 günlük koşuda 40 hanede kaynaksız mal/para sıfır (2) sahte-yeşile karşı davranışsal uçtan uca testler (tezgah aç 100 pula ezmez; ucuz ekmek ve para varken hane aç yatmaz; şehir aç kalınca girdisi elveren rakip büyür); bitti: her vaka için kasıtlı hata enjeksiyonunda kırmızıya düşen test (3) tekilleştirilmiş komut sözleşmesi: `al <mal> N`, katık da tezgâh malı, `fiyat <mal> N`, "Olmadı: <sebep>"; bitti: sessiz dönüş sıfır (4) deterministik tur/saat bütçesi tek kural tablosunda; plan önizlemesi; bitti: 13 turluk plan 12'yi işletir, 13.'yü sebeple düşürür; iz bit düzeyinde aynı (5) T1 iflas ve T2 arz büyümesi için girdi/kredi sınırı: stok eksiye düşmeden büyür; 0 kese + 0 kredi fırın söner
B: (1) T5–T3 çelişkisi: 2 değirmen var ama iki günde çarşıda hiç un satılmadı; önce mevcut değirmenin neden un çıkarmadığı (H2/H5) düzelsin; un tek oyuncuya bağlanırsa tek nokta yukarı taşınır (2) T7 gizli ölçüyle zorla isyan ya da bir gecede birikimi sıfırlamak T1 muhasebesini ve test edilebilirliği kırar (3) T6/T8 erken karmaşıklık ve sahte-yeşil kaynağı; tek şehrin korunumu kanıtlanmadan sunucular arası Defter.aktar açılmasın
C: 1 H1/H3/H4 komut sözleşmesi · 2 fırın/değirmen stok, pişir/öğüt/eve ayır + otomatik alımlar adıyla + görünürlük · 3 piyasa tepkisi: bütün tezgâhları tarama, sinyal, Bedros + en az 1 bot değirmen (girdi/kâr sınırlı) · 4 asenkron söz (öner, reddet, karşı teklif…) · 5 ikinci yetişkin görevi · 6 T1 batma zinciri muhasebe kurallarıyla · 7 regresyon + gün sonu korunum kapısı %100 geçmeden yeni hafta başlamasın
Ertelenecek: T3 vakıf/su hakkı (şimdilik bot değirmen + basit öğütme ücreti), T6, T7, T8 susuzluk/devir
D: 7. gün hiçbir hane parası ve ekmek varken sessiz komut/fiyat hatası yüzünden aç kalmamış, defterde kaynağı belirsiz tek pul/mal oluşmamış, en az bir oyuncu sözleşmeyle büyürken kötü yöneten bir hane kurala uygun bedel ödemiş

# Grok — serbest oyuncu (sıkıcılık ve istismar)
A: (1) görünen risk ve kayıp hissi: her sabah "bugün batabilirim"; bitti: bir oyuncu "gerçekten sıkıştım" yazar (2) istismar edilebilir ama cezası olan açıklar (fiyat uçurma, veresiye tuzağı, tekel denemesi → ün ve kredi kaybı); "hiç kimse kötü oynayamaz" sıkıcıdır; bitti: bir oyuncu sistemi zorlayıp pişman olur (3) boş turların maliyeti: rutin/bekle her zaman güvenli olmasın; bitti: rutinciler aktif plancılardan az kazanır (4) kişisel rekabet sinyali: aynı meslekteki başka hanenin ne yaptığı kısa görünsün; bitti: üç oyuncu rakip hareketine göre plan değiştirir (5) küçük somut zaferler: "bugünün zaferi" satırı; bitti: her oyuncunun en az bir gününde zafer satırı
B: (1) T2 kısmi: sinyal bütün üreticilere gitmezse arz tepkisi tek noktaya kilitlenir (2) T7: mutsuzluk ölçüsü görünmezse oyuncu rolü reddeder; zorunluluk görünen olaylardan doğsun (3) (uyarı) büyüme fazla yumuşak olursa kıtlık hissi ölür; iki günde oyuncular kıtlığı hissetmedi, sessizce aç kaldı
C: 1 sessiz başarısızlık yok · 2 tek alım yolu · 3 plan önizlemesi + atılanlar · 4 fırıncı/değirmenci ekranına stok+alet+kapasite · 5 görülen fiyat Bildiklerin'e · 6 otomatik işlemler Dün'de · 7 şehir talep defterinin ilk hali (sinyal bütün fırınlara)
Girmesin: tam söz sistemi, ikinci değirmen araştırması, T7, göç altyapısı, susuzluk
D: 7. gün en az iki oyuncu "sistemi zorladım ve bedelini ödedim", en az üçü "bugün gerçekten bir şey başardım" demeli; kimse "neden olmadığını bilmiyorum" dememeli

# Mistral — anlaşılırlık ve tutarlılık
A: (1) komut hiyerarşisi ve önceliklendirme (acil ihtiyaç > plan > sosyal) (2) gün içi fiyat dalgalanması (sabah ucuz, akşam pahalı) (3) haber bırakma / mesaj ("Vartan'dan mesaj: yarın geliyorum") (4) otomatik işlemler adım adım ve müdahale edilebilir (5) mal kataloğu ve tezgâh haritası (örneği yine oyunda olmayan peynir)
B: (1) T3 belirsiz: değirmen kurmanın koşulları (su hakkı, vakıf izni) açık yazılmalı (2) T7 tarihsel doğruluğu zedeler; rolü oyuncu seçsin ("kadı olmak için 50 pul öde") — not: bu öneri dönem için kaynaksız ve satın alınan makam fikri ayrıca tartışmalı (3) fırın/değirmen devri tekelleşmeye yol açabilir; rakip fiyatı yalnız duyumla
C: H1/H4 · fiyat ve mal kataloğu · plan saatleri ve sığmayan bildirimi · fırın/değirmen oyuncuya · öner/reddet/haber bırakma · otomatik işlemler görünür · (ertelenebilir) talep defteri
Ertelenecek: T3 (koşullar netleşene kadar)

# Fable (denetçi)
A: (1) tur tur gün kaydı (tur, saat, yer, sonuç, neden); bitti: plan kayıttan eksiksiz geri okunur (2) otomatik işler "olağan düzen" adıyla+aç/kapa; bitti: açıklanmayan pul sıfır (3) söz defteri tek kaynak: öner/kabul/reddet/teslim numaralı; kabul uzaktan, teslim yerinde; bitti: en az bir söz iki oyuncu arasında açılıp teslim (4) hanenin görünür "olaylar defteri" şimdiden (aç yatılan gün, ödenmeyen alacak, pahalı ekmek) — K-0030 ölçüsü gizli sayı olmasın; bitti: defter yedi Dün'den yeniden üretilir (5) süren iş boş gün bırakmasın: kapasite, aşama, bekleme sırasında meslek işi; bitti: hiçbir meslek sahibi iki gün üst üste meslek komutsuz kalmaz
B: (1) K-0029 kendi ilkesiyle çelişiyor: un yalnız değirmenciden + test "3. gün haksız açlık sıfır" girdi sınırıyla çelişir, sahte yeşil riski; "haksız açlık" tanımsız → un için en az iki kaynak, test ikiye bölünsün (2) T7: "zorunda"nın yaptırımı ve yokluk hali tanımsız; tarih açık olduğundan oyuncular eşikten kaçar, başlatıcı en habersiz olur → başlatıcı eşiği geçen haneler kümesi; kimse yapmazsa bot haneler yapar, kaçanlar bedel öder (3) T5 oranları kaynaksız "gerçek Kayseri" diye sunuluyor → "tasarım/tahmin" etiketi; ayrıca T3 tek değirmen / T5 iki değirmen çelişkisi
C: 1 H1+H4 testleriyle · 2 sessiz başarısızlık yasağı + tur tur kayıt · 3 plan önizlemesi, `git ev` atılırsa sonucu · 4 görünürlük (fiyat, katalog, otomatik işler aç/kapa) · 5 talep sinyali, büyüme girdiyle sınırlı, 10 yıl ölçüm · 6 asgari söz: öner (sipariş/satış), reddet, uzaktan kabul, yerinde teslim · 7 fırıncıya asgari kol (stok, pişir, fiyat, haneye ayır), un kaynağı çoğul; K-0029 düzeltilir, fırın devri ayrı numara
Ertelenecek: değirmen devri ve ikinci değirmen (kaynak ister), T5 oranlarıyla kabul, K-0030 (yalnız olay kaydı girer), pazarlık/karşı teklif/ara/düzenli anlaşma, ikinci yetişkin, susuzluk
D: 7. günde hiçbir hane "fırında ekmek vardı ve paran yetiyordu" ile aç yatmamış, her kese hareketi Dün'de adı olan bir satıra bağlı, en az bir söz iki oyuncu arasında açılıp teslim edilmiş

