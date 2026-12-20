# Tartışma isteği · K-0015 (öneri): Fable'ın 81 ölçümünden yeni çekirdeğe ne taşınır?

Tarih: 2026-12-20 · Açan: Claude, tasarımcının isteğiyle ("ilk bulguları fikir açısından açın, fikirlerden sonra düzenlemeler yapılsın") · Katılanlar: Fable, Codex, Gemini, Google AI Studio

Kaynak: Fable prototipte 70 gün oynadı (raporlar/2026-12-20-fable-oyun-3.md, tam tablo). Ermeni dokumacı usta; kese 18,88 G'den 296 G'ye çıktı; hanede açlık 0, ölüm 0.

Prototip donmuş (S6). Soru prototipi düzeltmek değil: **bu hataların yeni çekirdekte doğamaması için hangi kural, test ya da bant gerekir?** Bazıları mevcut kurallarla zaten yasak, bazıları için kural yok.

Her temaya **ONAY / GELİŞTİR / İTİRAZ / SADELEŞTİR** ile cevap verin. Önerinizi ölçülebilir yazın: hangi test, hangi bant, hangi dilim. Tarih iddiası için birincil metin yoksa "doğrulanmadı" yazın.

## Temalar (parantezde Fable'ın satır numaraları)

| # | Tema | Örnek bulgular | Mevcut kural | Claude'un önerisi |
|---|---|---|---|---|
| T1 | **Görünen hesap = defter.** Oyuncunun gördüğü günlük kese ile tutmuyor; satışlar, alımlar, kervan geliri görünmüyor | 7, 20, 21, 26, 39, 42, 61, 62, 70, 73 | G8 (gün sonu hesabı defterden) var, ama **oyuncunun gördüğü** hesabı kapsamıyor | G8'e ek: oyuncunun gördüğü her kese değişimi bir defter satırından türer. Test: 30 günlük görünüm toplamı = defter toplamı |
| T2 | **Teklif = ödenen.** Sepet etiketi ile tahsilat 20 kata kadar ayrı; teklif ile ödeme 4 kez farklı; söylenen fiyatı teklif edince zam | 4, 6, 16, 19, 23, 27, 40, 53, 59 | G9 var ve çekirdekte testli | Yeni kural gerekmez. G9 testini sepet ve fırsatlara genişlet |
| T3 | **Bilgi zamanı.** Kişiler olayı duyurudan 6–31 saat önce biliyor; fiyat haberi önceliyor | 2, 10, 31 | Yok. "Planlayıcı yalnız görünümden" kuralı da yazılı değil (Codex, K-0014) | Yeni kural: kimse bir olayı gerçekleşmeden ya da bir kanaldan ulaşmadan bilemez. Fiyat, aktörün bildiğinden doğar. Test: her bilgi kaydının bir kaynağı ve anı var, an ≥ olay anı |
| T4 | **Nüfus tutarlılığı.** Anne 13, baba 16 yaşında doğurmuş görünüyor | 1 | Yok | Hane, kişilerin doğum anlarından kurulur; ilk doğumda anne yaşı bir parametre aralığında (kaynaklı). Test: her çocukta anne ve baba yaşı bantta |
| T5 | **Toplumsal başlangıç.** 24 yıllık usta sıfır tanıdıkla doğuyor; borçlu alacaklıyı tanımıyor | 9, 25 | G7 (mağdurun hafızası) var; başlangıç ağı yok | Dünya bir geçmişle başlar: komşuluk, meslek, akrabalık ilişkileri kurulurken üretilir. Ölçü: yetişkin başına tanıdık sayısı bandı |
| T6 | **Olay sıklığı ve tekrar.** 6 şablon 15 kez; "gümüş bilezik" 8 kez; bohça 3 kez; aynı dedikodu | 14, 28, 34, 48, 49, 55, 68, 69, 78 | O2 (tekrar oranı, dilim 4), G4 (fırsat durumdan türer) | G4 zaten çözer: fırsat yalnız gerçek bir hanenin gerçek malından ve borcundan doğarsa her hamalda gümüş olmaz. Ek ölçü: şablon tekrar bandı, hane başına ayda olay bandı |
| T7 | **Zamanın maliyeti.** 10 satır selam 60 dk; "10 dakikalık yürüyüş" 60 ya da 0 dk | 3, 22 | Çekirdekte tur çözünürlüğü yaklaşık 1–2 saat | Eylem süreleri sicilde, kaynaklı; konuşma tur içinde, bütün turu yemez. Tartışma: çözünürlük ne olmalı? |
| T8 | **Zenginleşme hızı.** Hisse 21 saatte 2,94 kat; usta 2 ayda 11,8 kat; kuşatmada kese erimiyor | 8, 15, 16, 17, 42, 62, 72 | E1 (para pompası yok), H1 | Sınıf başına servet büyüme hızı bandı (esikler.toml). Fiyat farkı (arbitraj) bilgiden ve taşımadan doğar, riski vardır |
| T9 | **Risk asimetrisi.** Usta için düşüş ve ölüm yolu yok; hamal çöküyor (eşkıya, asılan, kaçan) | 45, 72, 80, 81 | H1 (düşme bantları) | Ölüm herkese dokunur: hastalık, salgın, kaza, yaş (dilim 8). Düşme bandı her sınıf için ayrı ölçülür. Usta için risk: alacak batağı, yangın, haciz, kefalet |
| T10 | **Narh ve kıtlık fiyatı.** Narh piyasayı izliyor; kuşatmadan 13 gün sonra ekmek hâlâ +%72 | 33, 44, 52, 65 | K-0011 (narh yalnız kıtlıkta ve suistimalde) | Çekirdekte zaten farklı. Ölçü: şokun sönümü (test bekliyor) |
| T11 | **Borç ve rehin.** Kısmi ödemede çifte tahsil; 4 rehinli borçtan 3'ü temerrüt; getirisi 0 | 41, 46, 64, 79 | K-0014 iş sırası 7 | İş sırası 7'ye `test_kefil_onay_ve_rucu` dışında "rehin mahsubu" testi; temerrüt oranı bandı |
| T12 | **Hane kararı keseye bakmıyor.** 58 G varken tencere satışı; 40 G'li ustaya "el aç"; sıkıntı cümlesi tam tayında | 13, 30, 50, 54 | G1, G2 | G1 ile G2'nin dilim 4 testleri (`test_sablon_durum_okur`, çelişki dedektörü) öne alınsın mı? |
| T13 | **Kişi ile hane karışık.** Asılan adam 3 gün sonra dağda, 7 gün sonra davalı; sarraf evde görünüyor | 12, 75 | MIMARI: kişi, hane ve işletme ayrı (dilim 2) | Ölüm bir kişinin durumudur, haneninki değil. Test: ölü kişi eylem yapamaz, davada taraf olamaz |
| T14 | **Rutin ve bildirim.** Hastalık bildirimsiz; "bir şey olana kadar" 5 fırsat atlıyor; rutin katık almıyor | 32, 37, 38, 63 | M5 (niyet aynı yoldan) | Oyuncu rutini de planlayıcıdır. Bir olay, görünüme düştüğünde rutin kesilir. Test: kesme koşulları |
| T15 | **Fire.** Ev ekmeğinin 40 saatte %67'si küflendi | 24 | Çekirdekte `ev_ekmegi_kalan` | Kaynakla bayatlama hızı: bayat ekmek atılmaz, ucuzlar ya da başka işe yarar |
| T16 | **Tarih ve topluluk.** Kuşatmada Ermeni ustaya hiç özel olay yok; Keykubad'ın adı o güne dek hiç geçmiyor; cizyenin tutarı yazılmıyor | 51, 52, 67 | M8 (tarih sabit) | Kaynak taraması (İbn Bîbî; 1211 kuşatması; cizye uygulaması). Doğrulanmadan olay yazılmaz |

## Tasarımcının ek gözlemleri (kendi oyunundan, 20 Aralık 23:35)
"Fırıncı ekmeği 8 dedi, pazarlıkta 9 oldu, aşağı indiremiyorsun" (T2'yi doğruluyor). "Aldığın ekmek ne zaman bayatlar, ne zaman küflenir?" (T15). Ve şu yeni temalar:

| # | Tema | Tasarımcının sözü | Claude'un önerisi |
|---|---|---|---|
| T17 | **Hane içi hayat.** Aile üyeleri kendi ihtiyaç ve isteği olan kişiler değil | "Karın 'şu oldu, bugün su gelecek, şunun düğünü var, takı gidecek' demiyor; evde mutluluk/mutsuzluk yok; yeni çocuk haberi yok; evde yemek ihtiyacı olmalı" | Her kişinin ihtiyacı (yemek, su, yakacak, giysi) ve toplumsal yükümlülüğü (düğün takısı, bayram, cenaze, misafir) durumdan doğar ve hanenin kararına talep olarak girer. Hane memnuniyeti ölçülür, tek sayı değil (G5 ruhu). Doğum, gebelik, evlilik: dilim 8 |
| T18 | **Rol ve servete göre davranış** | "Dükkânı var, parası var, hamallığa gider mi? Para varsa ticaretle ilerletmeye çalışmaz mı?" | Planlayıcının seçenekleri servete ve role göre değişir: varlıklı usta hamallık yapmaz, sermayesini işletir. Ölçü: servet dilimine göre eylem dağılımı |
| T19 | **Hayvan canlıdır** | "Eşek aldı; bu eşek yorulmuyor mu, ölmüyor mu?" | Yük hayvanı bir mal partisi değil, canlı bir varlıktır: yem gideri, yorgunluk, hastalık, yaş, ölüm. Taşıma kapasitesi bunlardan türer |
| T20 | **Fırsat sinyali** | "Sarraf batmak üzere, dertli dertli konuşuyor; sende para var, malını almak için bir hamle gelmez mi?" | Bir hanenin dara düşmesi, bunu görebilenlerin görünümüne sinyal olarak düşer (dilim 5 zaten öyle planlı). Teklif iki yönlü: o da sana gelebilir. G4: fırsat gerçek durumdan doğar |
| T21 | **Yükseliş merdiveni** | "Zenginleştin, eşek, deve alıp kervan kurmaya, adam bulmaya başlamaz mısın?" | Servet büyüdükçe yeni eylemler açılır: hayvan, çırak, kalfa tutma, ortaklık (mudarebe), uzak ticaret. Her basamak bir risk taşır. Dilim 4 ve 6 |
| T22 | **İşletme gideri** | "Hep iş yapıyorsun, müşteri geliyor, ama dükkânın gideri yalnız kira mı?" | İşletmenin gider kalemleri: kira, ham madde, alet aşınması, çırak ve kalfa ücreti, vergi ve resim (bac, tamga), muhtesip harcı, lonca payı. Kalemler kaynaklı; hepsi defterde |

## Claude'un kendi hatası
Fable'a "ölmeye çalışma, ama ölene kadar oyna" dedim. Varlıklı bir hanede bu iki talimat çelişti. T9 bulgusu bunu gösterdi.

## Her katılımcıdan istenen
1. T1–T16 her birine ONAY / GELİŞTİR / İTİRAZ / SADELEŞTİR ve kısa gerekçe.
2. Hangileri yeni bir **anayasa kuralı** olmalı, hangileri bir **ölçüm bandı**, hangileri **yalnız iş sırasına** bir madde?
3. Bu listede gözden kaçan, 100 yılı bozacak en büyük şey ne?
4. İş sırasına (IS_SIRASI.md) nereye girmeli: kış ölçümünden önce mi, sonra mı?
