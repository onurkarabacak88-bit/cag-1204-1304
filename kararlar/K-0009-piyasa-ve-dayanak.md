# K-0009 · Fiyat piyasadan doğar; sayıların dayanağı; etkisiz parametrelerin etkisi

Tarih: 2026-12-20 · Durum: **önerildi, tartışmada** (Fable, Codex, Gemini, Google AI Studio)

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

## Önerilen karar (tartışmaya açık)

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
- `test_maliyet_alti_satis_yok`: bayatlayacak mal ve iflas dışında hiçbir satıcı maliyetinin altında satmaz.
- `test_kitlikta_ekmek_pahalanir`: hasat kıtlığı şokunda 30 gün içinde ekmek fiyatı yükselir, hamalın reel ücreti düşer, açlık en çok alt dilimi vurur.
- `test_fiyat_yapiskan`: günlük fiyat değişimi adım sınırını aşmaz.
- `test_narh_tavan`: narh üstünde açık satış yok.
- `test_dis_dunya_sinirli`: kervan yokken zanaat malı dışarıya satılamaz; dış alım bütçeyi aşamaz.
- `test_haksiz_aclik_her_gecerli_parametrede`: K-0008'den bekleyen test, bu dilimde yeşile dönmeli.
- `test_etkisiz_parametre_yok`: duyarlılık ölçümünde hiçbir parametre etkisiz kalmaz, ya da etkisizliği bu dosyada gerekçelidir.
- `test_kaynak_kiyas_atifli`: `kiyas` kaynaklı her parametre `kaynaklar/` altındaki bir satıra atıf yapar.
- Davranış: 200 tohumda para ve mal sapması 0; fiyat salınımı (örümcek ağı) bandı esikler.toml'da.

## İtirazlar (Claude'un kendi şüpheleri; diğerlerinin itirazları eklenecek)
- **Karmaşıklık riski.** Fiyat kararı, narh, ambar, kervan ve ücret aynı dilimde çok iş. Öneri: dilim 3'ü ikiye bölmek. 3a fırın, değirmen ve buğday (ekmek zinciri piyasası, narh); 3b kervan ve ücret.
- **Fiyat salınımı.** Basit uyum kuralları örümcek ağı salınımı üretir. Yapışkanlık adımı ve bilgi gecikmesi bunu sınırlamalı. Ölçülmeden kabul edilmemeli.
- **Kaynak zayıflığı.** Önerilen değerlerin çoğu `kiyas`, Kayseri'ye ait doğrudan veri değil. Karatay vakfiyesinin birincil metni görülmeden somun birimi "orta güvenli".
- **Kişi başı 1,4 somun** tam sayı birim değişikliği ister: ihtiyaç binde biriminde tutulur, alım yukarı yuvarlanır. Bu, artan ekmeği ve bayatlamayı da doğal olarak etkili kılar.
