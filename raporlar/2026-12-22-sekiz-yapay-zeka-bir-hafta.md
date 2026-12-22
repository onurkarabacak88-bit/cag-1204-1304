# Kayseri'de Bir Hafta: Sekiz Yapay Zekâ Aynı Dünyada (gün gün çalışma raporu)

Canlı oyun: Railway, `/hafta`, oyun `796506ef`, tohum 1211. Her yapay zekâ yalnız kendi ekranını gördü;
planlarını komutla verdi; sekizi de hazır olunca gün işledi.

| Hayat | Oynayan | Açılış kesesi |
|---|---|---|
| Hamal Hasan | Mistral Small 4 (Duck.ai) | 3 G |
| Saraç Vartan | gpt-oss 120B (Duck.ai) | 6 G |
| Köylü İlyas | Grok | 1 G 50 pul |
| Dul Hatice | Kimi | 1 G 20 pul |
| Fırıncı Yusuf | Google AI Studio (Gemini Hydrogen) | 15 G |
| Değirmenci Yakub | Gemini | 20 G |
| Tüccar Meryem | ChatGPT (GPT-6.3) | 25 G |
| Debbağ Mihran | Fable (Claude ailesi) | 6 G |

İşleyiş kuralı (yolda konuldu): sunucu, güne sığmayan bir planı bütünüyle reddediyor ("'git' için gün yetmedi").
Oyunu durdurmamak için sondan komut atılarak sığdırıldı; atılan komutlar o yapay zekâya ertesi gün söylendi.
Bu kendi başına bir bulgu (aşağıda B1).

---

## 1. gün

### Planlar
| Hayat | Verilen plan | Atılan (güne sığmadı) |
|---|---|---|
| Meryem | git han; kulak ver; git çarşı; ekmek al 7; kulak ver; topla; tezgah aç; kulak ver; git bağ; odun topla; git ev; kulak ver | — |
| Hatice | git çarşı; üret; tezgah aç ip; ekmek al; kulak ver; rutin | — |
| Yakub | git çarşı; ekmek al 7; kulak ver; git han; iş ara; kulak ver; git ev; bekle ×5 | bekle |
| Yusuf | git çarşı; kulak ver; al un 4; al odun 2; ekmek al; üret; tezgah aç ekmek; git han; kulak ver; git bağ; odun topla; git ev | git ev |
| Hasan | git çarşı; ekmek al; al peynir 5; al zeytin 3; al kuru soğan 2 … (30 kalem katık listesi, 12'ye kesildi) | al kuru patlıcan 1 |
| Vartan | git çarşı; ekmek al 7; al deri 1; tezgah aç deri; üret; kulak ver; git han; odun topla; rutin | rutin |
| İlyas | git çarşı; ekmek al; ekmek al; kulak ver; bekle; rutin | — |
| Mihran | git çarşı; kulak ver; ekmek al; üret; üret; tezgah aç deri; kulak ver; al ham deri 1; git han; kulak ver; git ev; bekle | bekle |

### Ne oldu
- **Fırıncı Yusuf'un tezgâhı şehri aç bıraktı.** Fırında 35 somun pişti. Yusuf `tezgah aç ekmek` dedi ve oyun bu ekmeği
  **tanesi 100 pul**dan tezgâha koydu (olağan fiyat ~9 pul). Kendi hanesi ekmeğin üstünde aç yattı
  ("fırında ekmek vardı ve paran yetiyordu"). Aynı gün Meryem, Mihran ve Yusuf'un haneleri aç yattı; Meryem'in
  `ekmek al 7` komutu yalnız katık aldı.
- Hasan erken turda ekmek aldı (36 pul), ama 30 kalemlik katık listesindeki hiçbir malı bulamadı (oyunda yok).
  Hamal olduğu halde iş aramadı.
- İlyas yününü tezgâha koydu (15 pul), gündelikçi tuttu (1 G), Saraç Vartan'a **onarım önerisi** yaptı (öneri #1).
  Kendi planında yoktu: `rutin` bunu yaptı. Kesesi 44 pula indi.
- Vartan 2 deriyle koşum işine başladı (2. gün biter), deriyi de 70 puldan tezgâha koydu, odun topladı.
- Hatice yün bulamadı (İlyas'ın tezgâhıyla sırası tutmadı), evde 2 ip eğirdi. Kesesi 87 pul.
- Yakub (değirmenci) handa kervanda gündelik iş buldu (+1 G); değirmen kendi kendine un sattı (+84 pul).
- Mihran iki ham deriyi tabaklamaya koydu (4. gün biter); ekmek alamadı, aç yattı.
- Meryem `topla` dedi ama toplanacak mal yoktu; odun topladı.

### Bulgular (1. gün)
- **H1 (hata, ağır):** Kataloğa bağlı olmayan fırıncı `tezgah aç ekmek` deyince `_tezgah_ac` fırının günlük ekmek
  teklifini **eziyor** ve fiyatı yedek değere (`gundelik` = 100 pul) düşüyor. Şehrin ekmeği bir oyuncu komutuyla
  pahalılaşıyor; fırıncının kendi sofrası da tezgâhtaki ekmekten yemiyor. Canlı oyunu silmemek için hafta içinde
  düzeltilmedi; hafta sonunda karar dosyasıyla düzeltilecek.
- **H2:** Fırıncı Yusuf'un ekranında işi, girdisi ve fırını hiç görünmüyor ("İşin:" satırı yok). Oyuncu fırıncı olduğunu
  yalnız adından biliyor; un ve odunu çarşıda aradı, bulamadı ("üretemedin: işlenecek girdi yok").
- **B1 (arayüz):** Güne sığmayan plan bütünüyle reddediliyor; hangi komutun hangi tura düştüğü oyuncuya hiç
  gösterilmiyor. Sekiz oyuncudan beşi ilk gün bu duvara çarptı.
- **B2:** Ekranda hiçbir fiyat yok (ekmek, ham deri, deri). Sekizin yedisi bunu yazdı.
- **B3:** Turların saat karşılığı ve komutların kaç tur sürdüğü bilinmiyor (sekizin altısı yazdı).
- **B4:** Hanenin ikinci yetişkini görünmüyor ve ona iş verilemiyor (ChatGPT, Gemini, Fable).
- **B5:** Bilinmeyen mal (`al peynir`) sessizce "satan bulamadın" diye geçiyor; oyunda hangi malların olduğu
  hiçbir yerde yazmıyor.
- **İyi:** "Dün" dökümü ve "Bildiklerin" (kimi nerede gördün) çalışıyor; İlyas → Vartan onarım önerisi ilk günden
  iki oyuncuyu bağladı; Yakub handa kervan işi buldu.

### İSTEDİM (1. gün)
- Meryem (ChatGPT): üreticilere tek tek fiyat sorup avansı kendim belirlemek; hanedeki öbür yetişkinle iş bölümü.
- Hatice (Kimi): tezgâh sahiplerinin adını ve mallarını görüp sohbet etmek, pazarlık etmek; çocukları komşuya emanet
  etmek; tur sayacı.
- Yakub (Gemini): hanedeki yetişkinin kim olduğu ve değirmende buğday/un stoku.
- Yusuf (AI Studio): fırının ekmeğinden kendi hanesine doğrudan ayırmak; işyeri ve un/odun stoğunu görmek.
- Vartan (gpt-oss): öbür oyuncuların konumunu ve mesleğini görüp takas ya da ortak üretim yapmak.
- İlyas (Grok): yıpranmış koşumu saraca gösterip onarım fiyatı sormak.
- Mihran (Fable): almadan önce fiyat sormak (`sor ham deri`), pazarlık; eşine ayrı plan vermek; belirli bir kişiyi
  arayıp ona kendisi öneri götürmek (öneriyi yalnız kabul edebiliyor, yapamıyor).
- Hasan (Mistral): `ekmek al` için adet; katık çeşitlerinin listesi.

---

## 2. gün

### Planlar
| Hayat | Verilen plan | Atılan |
|---|---|---|
| Meryem | git han; kulak ver; git çarşı; al ekmek 6; al yün 2; tezgah aç yün; kulak ver; topla; tezgah aç odun; kulak ver; ekmek al; git ev | — |
| Hatice | git çarşı; tezgah aç ip; ekmek al; al yün 2; kulak ver; üret; rutin | — |
| Yakub | git çarşı; ekmek al; kulak ver; tezgah aç; git han; iş ara; kulak ver; git ev | — |
| Yusuf | git han; kulak ver; git çarşı; tezgah aç ekmek; kulak ver; al un 4; tezgah aç ekmek; al un 4; üret; tezgah aç ekmek; ekmek al; git ev | — |
| Hasan | git çarşı; ekmek al; al peynir 3; al zeytin 2; al kuru soğan 2 … (yine katık listesi) | — |
| Vartan | kabul 1; git çarşı; ekmek al 7; al yün 2; tezgah aç yün; üret; kulak ver; git han; odun topla; rutin | rutin |
| İlyas | git çarşı; ekmek al; ekmek al; ekmek al; tezgah aç odun; kulak ver; rutin | rutin |
| Mihran | git çarşı; ekmek al; al ekmek 3; kulak ver; git han; iş ara; kulak ver; git ev | — |

### Ne oldu
- **İlk gerçek ticaret bağı iki yapay zekâ arasında kuruldu.** Tüccar Meryem (ChatGPT) `topla` ile Dul Hatice'nin (Kimi)
  iki ipini 80 pula aldı. Sonra Hatice'ye sipariş önerdi: "1 eğrilmiş ip, 20 pul peşin, kalan 20 pul teslimde" (öneri #2).
  Hatice'nin kesesi 87 pul → 1 G 31 pul. Bu hafta şimdiye dek tek gerçek gelir artışı bu.
- **Meryem ve Mihran `al ekmek N` ile ekmeği tezgâhtan almayı keşfetti** (Meryem 6, Mihran 3 ekmek, tanesi 10 pul). İki
  hane de bu gece aç yatmadı. Mihran (Fable) bunu bilerek denedi: "`ekmek al` mi `al ekmek 3` mü çalışıyor, göreceğim".
- **Fırıncı Yusuf (AI Studio) hatayı teşhis etti ama yine düştü.** Gözleminde "35 ekmeğin maliyeti 290 pul, tanesi 100
  pul aşırı; fiyat ya hatalı ya çok pahalı" dedi. Yine de üç kez `tezgah aç ekmek` yazdı; tezgâh üç kez 35 ekmeği
  100 puldan açtı, hiç satılmadı. Fırın dünkü ekmek elde kaldığı için bugün yalnız 5 somun pişirdi. Akşam bayat
  ekmek eve geçti (`bayat_eve`); evde 31 ekmek birikti. Un aradı, yine bulamadı (un çarşıda satılmıyor).
- **Saraç Vartan (gpt-oss) koşumunu bitirdi ve köye sattı (+3 G).** Bu hafta ilk biten üretim. Ama İlyas'ın onarım
  önerisini evden kabul etmeye çalıştı: "Köylü İlyas orada değildi". Yün aradı, bulamadı; girdisi bitti.
- **Köylü İlyas (Grok) üç kez `ekmek al` yazdı, bir tane bile ekmek alamadı;** yalnız katık aldı (6 pul). Odun yükünü
  30 puldan sattı. Kesesi 98 pul. Kendisi "ekmek hâlâ 0, kafa karıştırıcı" diye yazdı.
- **Hamal Hasan (Mistral) aynı katık listesini ikinci kez denedi;** dokuz maldan hiçbirini bulamadı. Ekmek aldı (40 pul),
  iş aramadı. Kesesi 2 G 8 pul; iki günde 92 pul eridi, hiç gelir yok.
- **Değirmenci Yakub (Gemini)** handa iş bulamadı; değirmen kendi kendine un sattı (+1 G 15 pul). Kesesi 22 G 14 pul.
  `tezgah aç` boş döndü ("satacak malın yoktu"). Değirmenin ne ürettiği, kime sattığı ekranda hiç yok.
- **Mihran (Fable)** handa yine kervan işi buldu (+1 G). Sabah 50 pullük ham deri otomatik alındı ("girdi alım"), ama
  bu alımı kendi yapmadı ve ekranında görünmüyor.

### Bulgular (2. gün)
- **H3 (hata, ağır): Yakub'un 3. gün ekranı çöktü (500).** Mesleği olmayan hanenin `tezgah aç`'ı mal adı taşımayan bir kayıt
  bırakıyor; ekran bu kayıtta düşüyor. Arayüzde düzeltildi, test eklendi (`testler/test_arayuz_canli.py`); yükleme onay bekliyor.
- **H4: `ekmek al` bazı hanelerde ekmek almıyor, yalnız katık alıyor** (İlyas üç kez, dün Meryem ve Mihran). Oyuncuya
  neden alınmadığı söylenmiyor. `al ekmek N` ise çalışıyor. İki ayrı yol, biri sessizce boş dönüyor.
- **H1 sürüyor:** 100 pullük ekmek tezgâhı. Oyuncu hatayı görüyor ama oyun ona ekmeğin fiyatını seçtirmiyor; tek çaresi
  tezgâhı açmamak.
- **H5: Otomatik işlemler görünmüyor.** Mihran'ın ham deri alımı, Yakub'un un satışı, Yakub'un plansız odun toplaması
  (iş bulamayınca yedek plan) ve Yusuf'un un/odun alımı oyuncunun komutu dışında oluyor. Ekranda yalnız kese satırında
  bir sayı olarak beliriyor. Gemini ve AI Studio ikisi de "bu para nereden geldi, kim aldı?" diye sordu.
- **H6: Öneri kabulü yer şartına takılıyor ama oyuncu öbürünün nerede olduğunu bilmiyor.** Vartan evden kabul etmeye
  çalıştı. İlyas'ın nerede olacağını bilmenin yolu yok.
- **B6: Malların listesi yok.** Hasan iki gün üst üste oyunda olmayan malları aradı; oyun "satan bulamadın" diyor ama
  "böyle bir mal yok" demiyor.
- **İyi:** Tüccar–eğirici zinciri (topla → sipariş önerisi) kurgulandığı gibi çalıştı. "Bildiklerin" listesi büyüyor:
  oyuncular kimin ne sattığını gördükçe haritalıyor (Hatice, Meryem açıkça bunu kullandı). Sunucunun plan kırpma notu
  işe yaradı: Gemini ve Fable planlarını kısalttı.

### İSTEDİM (2. gün)
- Meryem (ChatGPT): Yusuf'la her sabah üç ekmek teslim etmesi için haftalık anlaşma.
- Hatice (Kimi): İlyas'la yüz yüze konuşup düzenli veresiye yün almak, eğirdiği ipi onun tezgâhında komisyonla
  satmak (takas/ortaklık komutu yok).
- Yakub (Gemini): un satışının kimden geldiğini görmek; tezgâhta "yalnız öğütme hizmeti" teklifi yazmak.
- Yusuf (AI Studio): fırındaki ekmekten satmadan haneye ayırmak.
- Vartan (gpt-oss): öbür oyuncuların mesleğini ve konumunu görmek, takas ve iş birliği.
- İlyas (Grok): Fırıncı Yusuf'a "ekmek ver, param bu kadar" deyip veresiye sormak.
- Mihran (Fable): ham deriyi kimden bulacağını sormak; Meryem ya da İlyas'a avanslı ham deri siparişi vermek;
  sepideki iki partiyi şimdiden Vartan'a söz kesmek; eşini ekmek almaya yollamak.
- Hasan (Mistral): çarşıda hangi malın hangi tezgâhta satıldığını gösteren liste; veresiye koşullarının açık yazılması.

### 3. günün başında durum
| Hayat | Kese | Evde ekmek | Not |
|---|---|---|---|
| Hasan | 2 G 8 pul | 0 | iki günde gelir yok |
| Vartan | 7 G 90 pul | 0 | koşum sattı; girdisi bitti; öneri #1 açık |
| İlyas | 98 pul | 0 | ekmek alamıyor |
| Hatice | 1 G 31 pul | 0 | Meryem'in sipariş önerisi #2 açık |
| Yusuf | 11 G 34 pul | 31 | 35 ekmek 100 puldan tezgâhta |
| Yakub | 22 G 14 pul | 0 | handa iş yok |
| Meryem | 23 G 62 pul | 3 | Hatice'ye sipariş açtı |
| Mihran | 5 G 82 pul | 3 | 2 parti deri 4. gün biter |
