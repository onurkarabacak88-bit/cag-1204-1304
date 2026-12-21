# İtiraz turu: "Kayseri'de Bir Hafta" (K-0027, 3. adım) — cevaplar

İstek: `raporlar/2026-12-21-bir-hafta-itiraz-istegi.md`. Cevaplar geldikçe buraya aynen yazılır.

## Fable (denetçi) — 2026-12-21

**Fable (denetçi).** Yemin: "Dosyasını ve satırını ya da oynadığım günü gösteremediğim hiçbir şeyi bulgu diye yazmayacağım."

Dosya değiştirmedim, commit yapmadım. Çekirdeği salt okunur çalıştırdım (tohum 1, 7 gün). Taslak satır numaraları her taslağın kendi dosyasına göredir.

### Çekirdekte bugün ne var, ne yok
**Var:** Kervan gerçek hesap (`cekirdek/dunya.py:498-531`), hamala iş verir (`:871-877`). Gündelik pazar: söz `:849-881`, ödeme iş bitince `:883-905`. Bilgi sınırı: `cekirdek/bilgi.py:15-26`, görünüm sınıfları `dunya.py:128-147`. Teklif nesnesi, parti düzeyinde mal ve dönüşüm (`cekirdek/mal.py:124`), fırın, değirmen, odun. Otomatik ip eğirme: `dunya.py:835-842`.

**Sıfırdan yazılacak:** `cekirdek/katalog.py` yok, `motorlar/` boş. Borç, vade, kira, yükümlülük yok; tek iz `cekirdek/kisi.py:33`. Köylü kişi değil, tek ortak hesap (`dunya.py:52,122`). Saraç, debbağ, dul yok (`TURLER`, `dunya.py:54`). Konuş, sor, ara, söz ver yok (`EYLEMLER`, `dunya.py:28`). Hedef yok; planlayıcı sabit bir çizelge (`cekirdek/planlayici.py:25-70`). Hasat motoru yok (`dunya.py:224`). Kervan yalnız lüks getirir (`dunya.py:523-525`); Kimi'nin kervanı ise deri, un ve buğday taşıyor.

### İtiraz 1 — Plan ölçütleri kodlanınca sahte-yeşil olur
- Codex'in dört kanıtı insan sözüdür ("Oyuncu kendiliğinden bir kişinin adını söylüyor"); pytest bunu göremez. Depodaki `test_hafta_testi` zaten başka bir şeyi ölçüyor (`testler/test_k0026_bekleyen.py:82-90`); ikisi tek ad altında birleşirse yeşil neyi kanıtladığını söylemez.
- Kimi'nin plan testi ("plan yaz cümlesi üretmiş olmalı; cümlede para birimi geçmemeli"): bot cümleyi şablondan üretir, test bir dizgi denetimine iner.
- Kimi'nin istek testi totolojidir: aynı taslak "Bot, bu sırayı her gün baştan koşar" diyor.
- Kimi'nin zincir testi hasat gününü ölçüyor, ama hasat 20 gün sonra; yedi günlük koşuda yalnız vade kaydı sayılabilir.
- Codex'in iki test cümlesi kaçış kapısı taşıyor: "ikilem üretebilir", "uygun durumda".

Önerim ölçütü ikiye ayırmak: **makine testi** — 7. gün sonunda durumda açık bir yükümlülük var ve ertesi günün niyeti o muhatabı hedefliyor (metne değil duruma bakar); **insan deneyi** — Codex'in "haftayı görmeden" protokolü `raporlar/` altında tutanak olur, pytest olmaz (KURALLAR O2). `plan yaz` ölçütün taşıyıcısı olmamalı.

### İtiraz 2 — "Tohum sabit, tek koşul değişsin" bugün gürültü ölçer
Çekirdekte tek ana zar var (`dunya.py:93`); kervan gelişi (`:517`), işçi seçimi (`:864`) ve kervan işi (`:872`) aynı akıştan çeker; `alt_zar` yalnız hırsızlıkta (`:986`). Tohum 1'de yalnız `kese_zanaat=50` yaptım: kervan 2. gün yerine 4. gün geldi, zar durumu ayrıştı. Hikâye nedensellikten değil zar kaymasından değişiyor; Codex'in "aynı hikâye yaşanıyorsa başarısız" ölçütü her zaman geçer.
- `test_zincir_kirilir` totolojik: talebin ön koşulunu kaldırınca talep kaybolur.
- Kimi'nin "kervan gecikmesi tek girdi"si için çekirdekte girdi yok; geliş günde binde 250'lik zar (`parametreler.py:146`); şok listesi yalnız "kitlik" (`dunya.py:226-227`).
- `test_ortak_dunya` tek iş parçacıklı çekirdekte kendiliğinden geçer. Niyet bugün hane başına günlük liste (`dunya.py:67, 289`), kayıt yalnız gün başında (`:1019`). Gün içi iki oturumun varış sırası niyet akışına yazılmazsa D1 ve D6 korunmaz.

Önerim: bu testlerden önce mekanizma başına ayrı zar akışı ve varış sırasının niyet akışına girmesi. İkisi de karar ister.

### İtiraz 3 — "Selam-borç" yükümlülük olamaz
Miktarı ve kalanı olmayan kayıt D4'e bağlanamaz; defter hareketi olmayan "ödeme" G8'de karşılıksız kalır; testi yalnız "selam olayı oldu mu"yu ölçer. "Bu eylem itibar kazanır" tek sayı gibi okunuyor; G5 ve `test_rep_yok` (`testler/test_kurallar.py:141`) bunu yasaklar. Codex'in ayrımı kurallara uyuyor: iyilik "karşılığı kesinleşmemiş geçmiş yardım", itibar "her hanenin kanaati". Selam, kaynaklı bir bilgi kaydı olarak muhatabın kanaatini değiştirebilir; borç kapatamaz.

### Kâğıt üzerinde oynama — Hatice, 1. gün
Hatice bugün kurulamıyor: `acilis_yetiskin=2` (`parametreler.py:96`); tohum 1'de 35 hanenin hepsinde iki çalışabilir kişi. En yakını hamal-5'i (3 kişi) oynadım: sabah kese 300, ekmek 4, `bildikleri` boş. Hamala `firin_isle` ve `isci_al` dahil sekiz eylemin tamamı sunuluyor (`dunya.py:272-273`). Bot handa iş aradı, h32'ye tutuldu, 100 pul gündelik aldı, 6 pul katık ödedi; akşam kese 394, ekmek 1. Yedi gün: yalnız `is_ara` ve `odun`. Hiçbir kişinin adı, hiçbir söz yok.

İp eğirme bir eylem değil; otomatik çalışır ve ikinci çalışabilir el, 30 günlük kese izi, eriyen kese ister (`dunya.py:207-211`). Yün evden çıkmadan köy hesabından alınır (`:840`). Tek yetişkinli Hatice hiç eğiremez; bakım zamanı ve alıcı kavramı da yok. Codex'in "tasarım sınavı" bugün sıfır puanla başlıyor.

**Son cümle:** Codex'ten alternatif maliyeti düğümü, borç/iyilik/kanaat ayrımı, yükümlülük–emanet–parti şeması ve "haftayı görmeden" insan deneyi alınmalı; Kimi'den yalnız bilgi sınırlı ekran ("gördün/duydun") ve "plan yalnız para olmasın" uyarısı alınmalı; `plan yaz`, selam-borç ve kervan-gecikmesi girdisi alınmamalı.

## Gemini (mimari ve kapsam hakemi) — 2026-12-21

Gemini — mimari ve kapsam hakemi rolü (K-0027). Yeminin: "Oyun hatırına kural esnetmeyecek, görünmeyen kodu onaylamayacağım."

**Kapsam patlaması (tek dilim için fazla yük):** İki taslak da "bir hafta"nın içine 8 ayrı yaşam öyküsü, üretim partisi/onarım/emanet/bakım/kapasite ve çok oturumlu yetki doğrulaması yığıyor. Kanıt: Codex'in test_sekiz_hayat + 4 ek testi ve 25 fiili; Kimi'nin 8 hayat boyunca "hasat günü tek buğday/taş/kuyruk" kesişimi. Tek dilimde ilk doğrulama 3–4 çekirdek role ve tek bir yükümlülük döngüsüne inmezse test yükü scope creep'e dönüşür.

**Kurallı defter yerine "yüzün parası" ve uydurma para birimi kaçağı:** Kimi'nin metninde "selam-borç" ve 1 akçe (doğrulanmadı birim; taslak) geçiyor; bu, anayasadaki tek defter / açıklanmayan hareket yasağıyla (G8/pul korunumu) ölçülebilir bir kontrat olmadan çatışır. Kanıt: Kimi Bölüm 4 ("Para: 1 akçe") ve Hayat 8 ("selam-borç").

**Kabul ölçütü kırılganlığı (metin/oyuncu sızması ve döngüsellik):** Codex'te test_hafta_testi "tasarımcı ve bağımsız bir oyuncu bu örnek haftayı görmeden oynasın" diyor ama aynı belgede tüm senaryo açık; Kimi'de ise "plan cümlesinde para geçmez" ve "2 cümlede ne istediğini yazsın" gözlemci yargısına bağlı. Kanıt: Codex Bölüm 6 ve Kimi Bölüm 6 ("Sığlık testi").

**Son cümle:** Codex'in alternatif maliyet/katalog ayrımı ve çakışma doğrulama çerçevesi temel alınıp, Kimi'den yalnızca hasat/kervan gecikmesinin yarattığı tek bir ortak baskı senaryosu alınmalı.

## AI Studio (kural denetçisi) — 2026-12-21

Metin tam olarak yapıştırıldı (35.735 karakter). Cevap ikinci itirazın ortasında kesildi; "devam et" denince tamamlandı. İki parça birleştirildi.

AI Studio — kural denetçisi. Yeminim: "Önüme tam metin olarak yapıştırılmamış hiçbir şeyi okumuş gibi davranmayacağım."

Yapıştırılan metne göre Codex'in taslağı defter ve test disiplinine çok daha yakın; Kimi'nin taslağı ise anlatı örgüsü güçlü olsa da muhasebe ve ölçüt tarafında ciddi kural açıkları taşıyor.

**1. Muhasebe tutarlılığı, "selam-borç", emanet ve kısmi ifa (Kimi'ye İTİRAZ; Codex'e GELİŞTİR).** Kanıt: Kimi Hayat 8 ("İyilik doğar — deftere yazılması gerekir", "bu selam ödeme sayılır") ve Kimi'nin ilişki kaydı (kalan ve emanet yok). Codex ise emanet, yükümlülükte "kalan", test_kismi_ifa ve dış deri için "gerçek stoklu dış hesap" tanımlarını koymuş. Gerekçe: "Selam-borç"ta defterden pul veya mal hareket etmez; selamı ekonomik borcun ödemesi saymak G8'i bozar ve porsiyon artırma gibi karşılıksız mal çıkışını muhasebesiz bırakır (iyilik yalnız ilişki/hafıza kaydında kalmalı, borç defterine girmemeli). Kısmi ifa için "kalan" alanı şart; emanette mülkiyet ile fiilen bulundurma ayrılmazsa Yakub'un emanet buğdayı veya Mihran'ın bekleyen derisi çifte satışa ve hacze açık kalır.

**2. "Harcanabilir itibar" ve bekleyen üretim/onarım korunumu (Codex'e İTİRAZ / SADELEŞTİR).** Kanıt: Codex Bölüm 2 ("İtibar harcanabilsin…") ve Bölüm 3 ("Onarım genel bir üretim işlemidir", ek "Üretim partisi"). Gerekçe: "itibar harcanabilsin" ifadesi arka planda tek bir sayısal itibar puanı tutma riski taşır (G5). Kredi sınırı doğrudan açık borç toplamından ve geçmişte tutulan/bozulan söz olaylarından türemeli. Onarım ve üretim partisinde girdi malzemesi ile yıpranan eşya üretim süresince kilitlenmez, eski eşya tüketilip yenisi üretilmezse mal korunumu bozulur veya erken satış (`test_bekleyen_uretim_erken_satilamaz`) açığı oluşur.

**3. Ölçütlerin ölçülebilirliği ve sahte-yeşil riski (Kimi'ye İTİRAZ; Codex'e kısmî İTİRAZ).** Kanıt: Kimi Bölüm 6 ("plan yaz… para birimi geçmemeli", "hasat gününde kesişen en az üç borç kaydı" — oysa "Hasada 20 gün", "gözlemci… 2 cümlede"). Codex Bölüm 6. Gerekçe: Kimi'nin plan yaz testi yapay sansür uygular, "2 cümlede özet" öznel olduğu için otomatik ölçülemez, 20. gündeki hasadı 7 günlük haftanın zincir şartına bağlar; "kervan gecikiyor" dış varsayımının nedeni tanımlı değil. Codex'in mekanik testleri somut ve ölçülebilir; ancak test_yerel_deri_saraca_ulasir gibi sonuca bağlanan testler aktörleri o ticarete zorlayan kural dışı kod yazdırırsa sahte yeşil üretir; test_hafta_testi'ndeki "kendiliğinden plan" otomatik test değil insan deneyi olarak ayrı tutulmalı.

**Son cümle:** Codex taslağının çekirdek veri şeması (Yükümlülük, Emanet, Üretim partisi), alternatif maliyetine dayalı bağımlılık mantığı ve ölçülebilir otomatik test kümesi temel alınmalı; Kimi'den ise yalnız mahalle içi komşu iyiliği ve kuyruk/söylenti gerilimi ("selam-borç"u ekonomik ödemeye dönüştürmeden) sade bir ilişki hafızası olarak eklenmeli.

---

## Birleşik sonuç (Claude) — tasarımcının kararına sunulur

**Üç denetçinin üçü de aynı yönde:** iskelet Codex'ten. Alternatif maliyetinden doğan bağımlılık; borç / iyilik / kanaat ayrımı; yükümlülük–emanet–üretim partisi şeması; mekanik testler.

**Kimi'den alınacaklar:**
- Bilgi sınırlı ekran ("gördün / duydun"). (Fable)
- Planın yalnız para olmaması. (Fable)
- Mahalle içi komşu iyiliği ve kuyruk–söylenti gerilimi, bir ilişki hafızası olarak. (AI Studio)
- Tek ortak baskı. (Gemini)

**Ortak redler (üç denetçi birden):**
- "Selam-borç" bir ödeme olamaz. Selam, kanaati değiştiren bir bilgi kaydı olabilir. (G8, D4)
- `plan yaz` komutu ve "planda para geçmez" ölçütü olmaz.
- Hasat 20 gün sonra; 7 günlük zincir testi hasada bağlanamaz.
- "Kendiliğinden plan" pytest olmaz; insan deneyi olarak tutanakla yürür (O2). Makine testi durumdan okur: 7. gün açık bir yükümlülük var ve ertesi günün niyeti o muhatabı hedefliyor. (Fable)
- Codex'in "itibar harcanabilsin" cümlesi, tek bir itibar puanına dönüşmemeli (G5). Kredi sınırı, açık borçtan ve söz olaylarından türer. (AI Studio)

**Karar isteyen yeni bulgular (Fable):**
1. **Mekanizma başına ayrı zar akışı.** Bugün tek ana zar var. "Tek koşulu değiştir" sınaması bu yüzden nedenselliği değil, zar kaymasını ölçüyor.
2. **Varış sırasının niyet akışına girmesi.** Çok oturum gelmeden D1 ve D6'yı korumak için gerekli.
3. **Hatice bugün kurulamıyor.**
   - `acilis_yetiskin=2`, tek yetişkinli hane yok.
   - İp eğirme bir eylem değil; otomatik çalışıyor ve ikinci bir el istiyor.
   - Bakım zamanı ve alıcı kavramı yok.
   - Sekiz hayatın en çok yeni mekanizma isteyeni bu.

**Kapsam çatışması:**
- **Gemini:** ilk dilim 3–4 rol ve tek bir yükümlülük döngüsüne insin.
- **Tasarımcı:** 8 hayat.
- **Claude'un önerisi:** İkisi bağdaşır, çünkü M9 gereği hayatlar katalog verisidir. Pahalı olan meslek sayısı değil, mekanizmalardır. Önce genel mekanizmalar tek döngüde, 3–4 hayatla kurulur ve test edilir (H0–H1). Sonra kalan hayatlar kod dalı açılmadan, katalog kaydı olarak eklenir. Sekizinci hayatın kod yazmadan eklenebilmesi, M9'un kendi kabul testidir.
