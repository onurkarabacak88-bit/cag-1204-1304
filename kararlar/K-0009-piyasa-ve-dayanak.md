# K-0009 · Fiyat piyasadan doğar; sayıların dayanağı; etkisiz parametrelerin etkisi

Tarih: 2026-12-20 · Durum: **kabul** (Fable, Codex, Gemini, Google AI Studio tartıştı; tasarımcı üç kararı verdi, 2026-12-20). "Tartışma sonucu" ve "Tasarımcının kararları" bölümleri öneriyi günceller.

## Sorun
Tasarımcı: "Sayıların dayanağını mümkün mertebe neyse yapalım. Fiyatın piyasadan doğmasını detaylandır, diğerleriyle tartışmayı aç. 12 parametrenin de bazı etkileri olmalı."

K-0008 duyarlılık ölçümü ve AI Studio denetimi şunları gösterdi:
1. **Fiyatlar sabit.** Un yarıya inince değirmenci her somunda zarar ediyor, fiyatını değiştiremiyor ve batıyor; açlık %10'dan %69'a çıkıyor. Kıtlıkta ekmek pahalanmıyor. Hamal parasını harcayacak yer bulamıyor, kesesi şişiyor (8 G'den 24 G'ye). Gerçek dünyada kıtlıkta para değer kaybeder.
2. **Dış dünya sınırsız alıcı.** Kervan her zanaat malını, her odunu, her emeği aynı fiyattan alıyor. Zenginleşme kolay, ama sahte.
3. **12 parametre etkisiz.** Botlar hiç çalmıyor, hiç stok tutmuyor; saatler yalnız etiket; gün 16'da bitiyor.
4. **Sayıların çoğunun dayanağı yok.** Dayanak taraması için `kaynaklar/parametre-dayanaklari.md`.

## Seçenekler

**Fiyat için**
- A) **Sabit fiyat ve narh.** Bugünkü durum, tavanla birlikte. Basit, ama kıtlık, zenginleşme ve yoksullaşma doğmaz.
- B) **Merkezî piyasa.** Her mal için arz ve talepten günlük tek bir denge fiyatı (Walras). Matematik olarak temiz. Ama 1211 Kayseri'sinde tek fiyat yoktu: her fırın kendi tezgâhında satar, bilgi yavaş yayılır. Ayrıca oyuncu fiyatın neden değiştiğini kişilere bağlayamaz.
- C) **Satıcı fiyat koyar** (önerilen). Her satıcı (fırın, değirmen, zanaatkâr, işveren) teklifini kendi bildiğine göre koyar: maliyetine, dünkü satışına, elinde kalana, gördüğü rakip fiyatına, muhtesibin narhına. Fiyat bir kişinin kararıdır, görünümde nedeniyle durur. Kurum olarak narh vardır.

**Dış dünya için**
- D) Bugünkü gibi sınırsız ve sabit fiyatlı.
- E) **Sınırlı dış piyasa** (önerilen). Köyler, mevsimine ve hasadına göre sınırlı buğday getirir. Kervanlar gelir ve gider; her kervanın alım gücü ve malı sınırlıdır. Dış fiyat da arz ve talebe göre oynar.

## Karar (öneri; tartışmaya açık)

### 1. Fiyat bir kişinin kararıdır (C)
Her satıcının günlük teklifi, görünümünden şöyle doğar:

```
maliyet   = girdi fiyatları + emek + odun  (dünkü gerçek ödemelerinden)
hedef     = maliyet × (1 + kâr payı)        (kâr payı: meslek alışkanlığı, parametre)
doluluk   = dün satılan / dün pişirilen      (talep sinyali)
kuyruk    = dün eli boş dönen müşteri sayısı (görünüme yalnız kendi tezgâhından girer)
yeni      = eski × (1 + uyum × (doluluk ve kuyruk sinyali))
            sınırlar: günlük en çok ±%adım; asla narh üstü; maliyet altı yalnız bayatlayacak malda
```

- Fiyat bir gecede uçmaz; bu, yapışkanlık adımıyla ayarlanır ve bir parametredir.
- **Bayatlayacak mal akşam ucuzlar.** Akşam indirimi gerçekçidir ve "evde kalan ekmek" parametresine etki kazandırır.
- **Teklif görünen ve gerçek olandır (G9).** Fiyat teklif nesnesinde durur ve gün içinde ancak kural yoluyla değişir.

### 2. Narh ve muhtesip (kurum)
- **Dayanak:** Balta'ya göre ekmek fiyatı harmanda buğdaya bağlanır ve yıl boyu sabit kalır. Baykara'ya göre Konya'da "muhtesibü's-sultânî" vardı. M&C'ye göre Bizans "olağan fiyatı" korumaya çalışırdı.
- **Model:** Muhtesip harman sonunda (Temmuz–Ağustos; oyun Temmuz 1211'de başlıyor) narhı ilan eder: `narh_ekmek = harman buğday fiyatı × narh katsayısı`. Narh bir tavandır.
- **Kıtlıkta narh fırıncıyı zarara sokar.** Gerçekte de böyleydi. Fırıncı ya az pişirir, ya gizli satar (dilim 5'te hukuk motoru), ya da muhtesip narhı yeniler (tarih olayı ya da kural). Bu gerilim oyunun malzemesidir; çözülmesi gereken bir hata değildir.

### 3. Buğday ve ambar
- Şehrin buğdayı, değirmenci ve tüccar ambarlarında **gerçek stok** olarak durur (mal defteri).
- Köy arzı yıllık hasada bağlıdır: hasat iyi, orta ya da kıtlık. Bu, tohumlu zar ve tarih kaydıyla belirlenir (dönem parametresi, P6). Kıtlık çarpanının üst sınırı M&C'ye göre 10×.
- Değirmencinin buğday alış fiyatı köy arzı ile şehir talebinden doğar. Ambarı dolu olan ucuz satar, boşalan pahalı alır.
- **İhtikâr** (ucuzken alıp kıtlıkta satmak) bir zenginleşme yoludur ve tarihte kınanmıştır. Muhtesip ve dedikodu bunun bedelini ödetir (dilim 5).

### 4. Ücret işçi pazarından doğar
- Gündelik, handa iş arayan sayısı ile iş verenlerin ihtiyacından doğar ve yapışkandır (haftalık uyum).
- Kıtlıkta gündelik ekmekten yavaş yükselir; hamalın reel ücreti düşer. P&Ş 2014 ve M&C 2002'deki krizlerde görülen tam budur.

### 5. Dış dünya sınırlıdır (E)
- **Kervanlar:** gelir, kalır, gider. Her kervanın alım bütçesi (pul) ve getirdiği mal sınırlıdır. Kervan yoksa zanaat malı satılmaz, stok birikir.
- **Dış para giriş-çıkışı** kervan ve köy işlemleriyle açıklanır. E1 korunur: kapalı döngü para üretmez.

### 6. Etkisiz 12 parametreye etki (tasarımcı isteği)
| Parametre | Etki kazanacağı yol |
|---|---|
| `hirsizlik_*` (3) | Aç, parasız ve çarşıda olan bot düşük olasılıkla cebe el atar. Yakalanırsa mağdur hatırlar (G7). Kadı ve itibar dilim 5'te. |
| `ev_ekmegi_kalan` | Akşam indirimi ve ucuz günde stoklama; artan ekmeğin bayatlaması gerçek kayıp olur. |
| `firin_saati` | Pişirme saati bayatlamayı belirler: gece pişen sabah taze, öğlen pişen akşam bayat. |
| `ham_alim_saati`, `isleme_saati`, `mal_satis_saati` | Bunlar etiket değil, mekân kapısı (`yapabilir_mi`) ve kapasite olur. Çarşı kapalıyken ham mal alınmaz; işleme süresince zanaatkâr başka iş yapamaz; kervan handa değilse satış olmaz. |
| `isci_pazari_saati` | Pazar o saatte kurulur. Hanın dışındaki işçi o gün iş bulamaz. |
| `eve_donus_saati`, `han_kapanis`, `bag_kapanis` | Gün planı 5 ile 20 arasına yayılır (tur başına yaklaşık 1,5 saat). Han kapanınca kervan işi biter. Bağdan geç dönen, kapılar kapalıysa dışarıda kalır. |

### 7. Sayıların dayanağı
- `kaynaklar/parametre-dayanaklari.md`'deki değerler önerilir:
  - kişi başı 1,4 somun (binde birimine geçilerek)
  - buğday 5 pul/somun
  - un 6 pul/somun
  - somun birimi 0,42 kg buğday (Karatay vakfiyesi)
- Yeni kaynak türü: `kiyas` (komşu bölge ve dönemden oran). `atif` zorunlu.

## Neden
Gerçek zenginleşme ve gerçek yoksullaşma fiyatın hareket etmesini ister. Ucuz alıp pahalı satmak, kıtlıkta kesenin erimesi, ambar sahibinin güçlenmesi, narhın fırıncıyı sıkıştırması: hepsi fiyat bir karar olduğunda doğar. Fiyatı tek bir merkezî formül yerine kişilerin kararı yapmak, oyuncuya "kim, neden pahalandırdı" diye izlenebilir bir dünya verir. 100 yıllık bir hikâyenin ham maddesi de budur.

## Ölçüt (önce kırmızı yazılacak testler)
- `test_maliyet_alti_satis_gerekceli`: maliyet altı her satışın kayıtlı bir nedeni var (bayatlama, nakit sıkışması, vade, stok eritme). Codex itirazı üzerine yasak kaldırıldı.
- `test_kitlikta_ekmek_pahalanir`: hasat kıtlığı şokunda 30 gün içinde ekmek fiyatı yükselir, hamalın reel ücreti düşer, açlık en çok alt dilimi vurur.
- `test_fiyat_yapiskan`: günlük fiyat değişimi adım sınırını aşmaz.
- `test_narh_tavan`: narh üstünde açık satış yok.
- `test_dis_dunya_sinirli`: kervan yokken zanaat malı dışarıya satılamaz; dış alım bütçeyi aşamaz.
- `test_haksiz_aclik_her_gecerli_parametrede`: K-0008'den bekleyen test, bu dilimde yeşile dönmeli.
- `test_etkisiz_parametre_yok`: her parametre, kendi koşulunun gerçekten oluştuğu senaryoda ölçülür; tüketicisi olmayan parametre ya silinir ya "dilim N'de bekliyor" diye işaretlenir (Codex ve Fable).
- `test_fiyat_kurali_saf_ve_kilitsiz` (Fable): kural yalnız görünümden hesaplanır; 9 pulluk fiyatta 1 pulluk hareket mümkündür; adım aşılmaz.
- `test_sok_sonumlenir_ve_geri_doner` (Fable ve Codex): aynı tohumla sakin ve kıtlık koşusu, 120 gün. Fiyat salınımının genliği azalır, şok kalkınca fiyat eski bandına döner. Satılan miktar, karşılanamayan ihtiyaç, reel ücret ve işletme zararı ölçülür.
- `test_para_stogu_uzun_kosu` (Fable): 3.650 gün, 5 tohum; şehrin toplam kesesi bantta kalır, köye para sızıntısıyla deflasyon olmaz.
- `test_dis_ticaret_hesabi` (Codex): kervan kesesi açıklamasız yenilenmez; köy ve kervan şehirden de alır.
- `test_kaynak_kiyas_atifli`: `kiyas` kaynaklı her parametre `kaynaklar/` altındaki bir satıra atıf yapar.
- Davranış: 200 tohumda para ve mal sapması 0; fiyat salınımı (örümcek ağı) bandı esikler.toml'da.

## İtirazlar (Claude'un kendi şüpheleri; diğerlerinin itirazları eklenecek)
- **Karmaşıklık riski.** Fiyat kararı, narh, ambar, kervan ve ücret aynı dilimde çok iş. Öneri: dilim 3'ü ikiye bölmek. 3a fırın, değirmen ve buğday (ekmek zinciri piyasası, narh); 3b kervan ve ücret.
- **Fiyat salınımı.** Basit uyum kuralları örümcek ağı salınımı üretir. Yapışkanlık adımı ve bilgi gecikmesi bunu sınırlamalı. Ölçülmeden kabul edilmemeli.
- **Kaynak zayıflığı.** Önerilen değerlerin çoğu `kiyas`, Kayseri'ye ait doğrudan veri değil. Karatay vakfiyesinin birincil metni görülmeden somun birimi "orta güvenli".
- **Kişi başı 1,4 somun** tam sayı birim değişikliği ister: ihtiyaç binde biriminde tutulur, alım yukarı yuvarlanır. Bu, artan ekmeği ve bayatlamayı da doğal olarak etkili kılar.


## Tartışma sonucu (2026-12-20)

**Ortak sonuç:** dördü de C'yi (satıcı karar verir) ve E'yi (sınırlı dış dünya) onayladı. Hiçbiri fiyat kuralını bu hâliyle kabul etmedi.

### Kabul edilen düzeltmeler
1. **Kural eksikti** (Fable, Codex, AI Studio). `hedef` hesaplanıyor ama formüle girmiyordu; rakip fiyatı da yoktu. Yeni fiyat ikisinden de etkilenecek.
2. **Maliyet dünkü ödeme değil.** Satılan partinin gerçek maliyeti ile yenileme maliyeti ayrı tutulur (Fable, Codex). Kıtlıkta dünkü maliyetle satan fırın unu yenileyemez.
3. **"Eli boş dönen" iki ayrı sinyaldir** (Codex). "Mal kalmadı" fiyatı artırır; "pahalı buldu" düşürür.
4. **Müşteri fırın seçer** (Fable): alışkanlık ve dün gördüğü birkaç fiyat. En ucuza koşma fiyatı maliyete çökertir, rastgele seçim rekabeti öldürür.
5. **Miktar kararı fiyatla aynı sinyale bağlanmaz** (Fable). Miktar satışa, fiyat kalıcı kuyruğa bağlanır; yoksa salınım iki katına çıkar.
6. **Tam sayı kilidi** (Fable). 9 pulun %5'i 0 pula yuvarlanıyordu. Fiyat binde-pul ile tutulur, ödeme pul ile yapılır.
7. **Salınım önlemleri** (Fable): ölü bant, 3 günlük ortalama, fırınlara farklı uyum hızı. Fable'ın düşünce deneyinde 4 fırın aynı kuralla eşzamanlı salınıyor: 12 günde fiyat 9'dan 28'e çıkıyor, sonra keseler aynı gün tükeniyor.
8. **Maliyet altı satış yasak değil, gerekçeli** (Codex). Nakit sıkışması, vade ve stok eritme gerçek nedenlerdir.
9. **Akşam indirimi yalnız kapanış turunda** (Fable). Yoksa herkes akşamı bekler, sabah satışı çöker.
10. **Narh:**
    - Narh tavan olarak kalır; somunun ağırlık standardı da narha girer, yoksa fırıncı somunu küçültür (Codex).
    - Una da narh gelir, yoksa bütün sıkışma fırıncıya kalır, kazancı ambar toplar (Fable).
    - Narh yenileme kuralı 3a'ya alınır: N fırın M gün kapalıysa muhtesip narhı yeniler (Fable).
    - Kuyruk görünür olur, erken gelen alır (Fable).
    - AI Studio ve Gemini: sürekli katı narh yerine kıtlıkta ve suistimalde müdahale. Muhtesibin denetim sıklığı ve ceza riski kural olur, sabit fiyat değil.
11. **10× bir tavan değil, inceleme eşiği** (Codex). Hasat miktarı zaten sınırlıysa ayrıca fiyat çarpanı uygulanmaz; aynı şok iki kez sayılmasın.
12. **Ambarın gerçek maliyetleri var:** kapasite, depolama kaybı, bağlı sermaye (Codex).
13. **Dış dünyanın kesesi açıklamasız yenilenmez; köy de alıcıdır** (Fable, Codex). Bugün köye günde yaklaşık 980 pul akıyor ve sınırsız kervan bunu geri getiriyor. Kervan sınırlanır ama köy şehirden almazsa 100 yılda deflasyon kesin.
14. **Kervanın taşıma kapasitesi, hedef pazarı ve kalış süresi var.** Gündelik ve mal alımı ayrı bütçelerdir, yoksa tüccar hamalın işini yer (Fable, Codex, Gemini). Kayseri mevsimlik bir kavşaktır: dış talep mevsimle dalgalanır (Gemini).
15. **Ücret:** işverenin ödeme gücü ve işçinin aile durumu ücreti sınırlar. İşçi sabah tutulur, akşam ödenir (Fable, Codex).

### 12 parametre: tasarımcı isteğiyle hakemlerin itirazı arasındaki uzlaşma
Tasarımcı "etkisi olmalı" dedi. Codex, Fable ve AI Studio ise "duyarlılık testini geçirmek için sahte etki eklemeyin" diye itiraz etti. İkisi çelişmiyor: etki ancak gerçek bir mekanizmadan gelirse kabul edilir.
- **Gerçek mekanizmayla etki kazananlar:**
  - `ev_ekmegi_kalan`: bayatlama somunun yaşına bağlanır.
  - `firin_saati`: bayatlama üretimden geçen süreye bağlanır.
  - Ham alım ve işleme saatleri: mekân kapısı ve kapasiteye bağlanır.
  - `isci_pazari_saati`: sabah tutma ve akşam ödeme olarak ikiye bölünür.
  - Kapanış ve dönüş saatleri: gün gerçek eylem sürelerine yayılınca kendiliğinden etkili olur.
- **Silinen:** `mal_satis_saati`, çünkü kervanın varlığı zaten kapıdır (Fable).
- **Görüş ayrılığı: hırsızlık.** Codex dilim 5'e ertelenmesini istiyor ("suç eklemek için suç eklemeyin"). Fable onaylıyor, Gemini yakalanma kaydının net olmasını şart koşuyor. Tasarımcıya soruluyor.

### Kaynaklar: düzeltmeler
- **Benim hesap hatam (Fable yakaladı).** 860 kg, yalnız ekmek değil bütün sepetin (bakla, et, yağ dahil) buğday karşılığıydı. Yalnız buğday yılda 172 kg, yani günde **1,12 somun** eder. 1,4 ancak "ekmek bütün geçimdir" denirse doğru olur.
- **Fable'ın en derin itirazı.** Tek mallı ekonomide fiyat tercihi değil, yalnız keseyi dağıtır. Hamalın şişen kesesi fiyat oynayınca çözülmez; harcayacak ikinci bir mal gerekir (katık, odun, giysi, kira). Tasarımcıya soruluyor.
- **Buğday fiyatı tek değer değil, aralık:** 5–8 pul/somun. Morrisson ve Cheynet'le sağlama 7–8 pul veriyor, 5 iyimser uç (Fable).
- **Ekmek/buğday oranı** bizde yaklaşık 1,5. Fable'ın bildiği tarihsel oranlar 1–1,3; doğrulanmadı.
- **0,42 kg somunun buğday girdisidir,** pişmiş ağırlığı değil (Codex).
- **En zayıf halka: "1 müdd = 230 somun".** AI Studio, Turan'a göre Anadolu müddünün 100–120 kg olduğunu ve Karatay vakfiyesinde "24 müd buğday ≈ 200 dirhem" hesabı bulunduğunu söylüyor. Bu doğruysa buğdayın dirhem fiyatı doğrudan çıkar (somun başına yaklaşık 3,6 pul, 1 G = 1 dirhem kabulüyle). **Doğrulanmadı.** AI Studio aynı yanıtta depoda olmayan test adları ve önerimizde olmayan sayılar uydurdu; tarihsel künyeleri birincil metinle doğrulanmadan kullanılmayacak.
- **Kaynak türü `kiyas`** onaylandı. Kaynağın dönemi, coğrafyası ve dönüşüm hesabı da kayda girecek (Codex).
- **AI Studio'nun önerdiği, doğrulanacak künyeler:**
  - O. Turan, *Türkiye Selçukluları Hakkında Resmî Vesikalar* (TTK 1958)
  - C. Lange, "Changes in the Office of Hisba under the Seljuqs", *The Seljuqs* (Edinburgh 2011)
  - Şeyzerî, *Nihâyetü'r-rütbe*
  - Turan'ın Altun-Aba (1947), Er-Tokuş (1947) ve Karatay (1948) vakfiyeleri
  - A. Temir, *Caca Oğlu Nur el-Din vakfiyesi* (1989)
  - A. Sabra, "Prices are in God's Hands" (2003)

### Dilim sırası (Fable'ın bölmesi kabul)
- **3a0:** birim değişikliği ve kaynaklı değerler (kayıt göçüyle)
- **3a:** fırın fiyat ve miktar kararı, müşteri seçimi, narh (ekmek ve un), narh yenileme; buğday şoku dışarıdan verilir
- **3b:** ambar, hasat, ihtikâr
- **3c:** kervan, köy, ücret, dış ticaret hesabı

### En tehlikeli varsayım (hakemlerin ortak uyarısı)
- **Fable:** Miyop yerel kuralların 36.500 gün kendiliğinden dengede kalacağı varsayılıyor. 20 tohum × 30 günlük ölçüm salınımı ve para sızıntısını göremez.
- **Gemini:** Katsayıların birleşik etkisi test edilmedi; tek bir çarpan sistemi "ya sıfır ya tam çöküş" noktasına itebilir.
- **Karar:** Her piyasa değişikliği uzun koşu (10 yıl) ve eşleşik sakin/kıtlık koşusuyla ölçülmeden kabul edilmez.

### Tasarımcıdan beklenen üç karar
1. **İkinci geçim malı.** Katık (bakla, yağ, et) 3a0'a girsin mi? Öyleyse ekmek 1,12 somun, katık ayrı mal olur. Girmezse ekmek bütün geçimi temsil eder ve 1,4 somun kalır.
2. **Hırsızlık** şimdi mi (Fable), dilim 5'te kadı ve itibarla birlikte mi (Codex)?
3. **Narh** sürekli tavan mı, yoksa yalnız kıtlıkta ve suistimalde muhtesip müdahalesi mi (AI Studio, Gemini)?

### Tasarımcının kararları (2026-12-20)
1. **Katık şimdi eklenecek (3a0).** Ekmek kişi başı 1,12 somuna iner. Katık (bakla, yağ, et) ayrı mal olur ve hamalın harcayabileceği ikinci geçim kalemi olarak kendi parametreleri ve kaynaklarıyla gelir (P&Ş sepeti: kişi başı yılda 20 kg bakla, 5 kg et, 8 kg yağ).
2. **Hırsızlık dilim 5'te,** kadı ve itibarla birlikte gelir (Codex'in görüşü). Üç hırsızlık parametresi "dilim 5'te bekliyor" diye işaretlenir; duyarlılık ölçümünde etkisiz olmaları gerekçelidir.
3. **Narh yalnız kıtlıkta ve suistimalde** (AI Studio ve Gemini'nin görüşü). Olağan zamanda ekmek ve un fiyatı serbesttir. Muhtesip iki durumda müdahale eder: kıtlık eşiği aşıldığında, ya da fiyat maliyetin ve rakiplerin çok üstüne çıktığında (suistimal). Müdahale geçici tavan ve ceza riski olarak işler. Böylece öneride "narh tavanı" olarak geçen sürekli kural kalkar; `test_narh_tavan` "ilan edilmiş narh varken narh üstü açık satış yok" anlamına daralır. Gerçek uygulamalar arasında bu kararla en uyumlu dayanak Sabra (2003) ve Lange (2011, doğrulanacak).
