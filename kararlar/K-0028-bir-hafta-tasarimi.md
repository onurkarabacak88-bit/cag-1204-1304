# K-0028 · "Kayseri'de Bir Hafta" tasarımı: sekiz hayat, iki halka, ayrı zar

Tarih: 2026-12-21 · Durum: kabul (tasarımcı, AskUserQuestion: "İki aşama", "Mekanizmaya ayrı zar", "Kabul")

## Sorun
K-0026 yönü belirledi ("Kayseri'de Bir Hafta"). Ama haftanın içeriği, mekanizmaları ve ölçütü yazılmadı. K-0027 akışıyla (bağımsız taslak, sonra itiraz) iki taslak ve üç itiraz toplandı:
- Taslaklar: `raporlar/2026-12-21-bir-hafta-taslak-codex.md`, `raporlar/2026-12-21-bir-hafta-taslak-kimi.md`
- İtirazlar: `raporlar/2026-12-21-bir-hafta-itiraz-turu.md` (Fable, Gemini, AI Studio)

Kanıt (Fable, çekirdek tohum 1, 7 gün): hamal 7 günde yalnız `is_ara` ve `odun` yaptı. Hiçbir kişinin adı geçmedi, hiçbir söz verilmedi.

Kanıt (Claude, ölçüm): yalnız `kese_zanaat` 1500 → 50 yapılınca kervan geliş günleri [2, 6, 15] → [4, 27, 29] oldu. Kervanın keseyle bir ilgisi yok; tek ana zar kaydığı için değişti.

## Seçenekler
- **(a) Codex taslağı:** her hanenin kendi başlangıç sıkıntısı, alternatif maliyetinden doğan bağımlılık, 8 kayıtlı şema, mekanik testler.
- **(b) Kimi taslağı:** tek dış baskı (kervan gecikmesi, yaklaşan hasat), sıkı zincir, selam-borç, `plan yaz`.
- **(c) Birleşik:** iskelet (a), ayrıca (b)'den seçilmiş parçalar. Üç denetçi de bunu önerdi.
- **Kapsam:** Gemini 3–4 rol istedi. Tasarımcı 8 hayat dedi.

## Karar
**1. Birleşik tasarım (c).**
- **İskelet Codex'ten:**
  - Bağımlılık, alternatiflerin maliyetinden doğar.
  - Borç / iyilik / kanaat ayrımı.
  - Şema: meslek, mal, ihtiyaç, eylem, konut, ilişki, yükümlülük, hedef. Ayrıca üretim partisi, emanet, bakım, kapasite.
- **Kimi'den:**
  - Bilgi sınırlı ekran ("gördün / duydun").
  - Mahalle içi komşu iyiliği ve kuyruk–söylenti gerilimi, ilişki hafızası olarak.
  - Haftaya tek bir ortak baskı (Gemini).
  - "Plan yalnız para olmasın" uyarısı, ama ölçüt olarak değil.
- **Alınmayanlar:**
  - Selam-borç (G8, D4).
  - `plan yaz` komutu.
  - Hasada bağlı 7 günlük zincir testi (hasat 20 gün sonra).
  - "Planda para geçmez" ölçütü.
  - Kimi'nin kervan-gecikmesi girdisi: çekirdekte buna karşılık gelen bir girdi yok, kervan yalnız lüks getiriyor.

**2. Sekiz başlangıç hayatı, iki halka.**
- **İlk halka:** Hamal Hasan, Saraç Vartan, Köylü İlyas (kişi olarak; bugün köy tek ortak hesap), Dul Hatice (tek yetişkinli hane).
  - Genel mekanizmalar bu dört hayatla kurulur ve test edilir.
  - Bu dört hayat; yükümlülük, onarım/üretim partisi, taşıma kapasitesi ve bakım emeğini birlikte zorlar.
- **İkinci halka:** Fırıncı Yusuf, Değirmenci Yakub, Küçük tüccar Meryem, Debbağ Mihran.
  - Yalnız katalog kaydıyla, çekirdeğe kod dalı açılmadan eklenir (M9'un kabul testi).
- **Sekizi de bu dilimde** (tasarımcı, 17:56: "ben sekizde istiyorum"). İki halka bir sıralamadır, erteleme değildir. Hafta testi (H5) sekiz hayatın sekizi de oynanabilir olmadan başlamaz.

**3. Mekanizma başına ayrı zar akışı.**
- Her mekanizma (kervan, iş pazarı, üretim, ilişki…) kendi alt zarını tohumdan türetir. Ana akış kaymaz.
- Aynı tohum aynı izi verir (D1). Bir başlangıç koşulunu değiştirmek, ilgisiz mekanizmaların zarını kaydırmaz.

**4. Ölçüt ikiye ayrılır (Fable, AI Studio, Gemini).**
- **Makine:** durumdan okunur, metinden okunmaz (aşağıdaki testler).
- **İnsan deneyi:** "Kendiliğinden plan" pytest değildir.
  - Tasarımcı ve bağımsız bir oyuncu, örnek haftayı ve başarı cümlelerini görmeden oynar.
  - Tutanak `raporlar/` altına yazılır (O2).
  - Kabul eşiği (Codex): sekiz hayattan altısında kendiliğinden kişisel plan.

**5. İtibar tek sayı değildir (G5).** Kredi sınırı, açık borç toplamından ve kaynaklı söz olaylarından (tutulan, bozulan) her seferinde türetilir. "Harcanabilir itibar puanı" yoktur.

**6. Varış sırasının niyet akışına girmesi (Fable'ın ikinci önerisi) bu kararda yok.** Tasarımcı seçmedi. Çok oyunculu dilime ertelendi.

## Neden
- Üç denetçi de iskeleti Codex'ten almayı önerdi:
  - **Fable:** kurallara ve koda uyuyor.
  - **AI Studio:** defter disiplinine yakın.
  - **Gemini:** çakışma doğrulaması var.
- Kimi'nin gücü anlatı ve ilişkideydi; bunlar ilişki hafızası olarak alındı, borç defterine girmez.
- Tasarımcının "8 hayat" kararı ile Gemini'nin kapsam uyarısı M9 sayesinde bağdaşıyor: pahalı olan meslek sayısı değil, mekanizmalardır.

## Ölçüt
Makine (dilim 4, `testler/test_k0028_bekleyen.py`):
- `test_kervan_gelisi_ilgisiz_ayardan_bagimsiz`: ayrı zar. Bugün kırmızı (Claude ölçümü).
- `test_kismi_ifa_kalan_kadar_kapatir`: D4, kısmi ödeme yalnız ödenen kadar kapatır; para sapması 0.
- `test_emanet_satilamaz`: sahip ile elinde bulunduran ayrıdır.
- `test_bekleyen_uretim_erken_satilamaz`: üretim partisi tamamlanmadan satılamaz; girdi kilitlidir.
- `test_bakim_emegi_cifte_sayilmaz`: bakım saati üretim saati olamaz.
- `test_kredi_kanaatten_turur`: bozulan söz aynı alacaklının sonraki kredi kararını azaltır; tek itibar sayısı yok.
- `test_ilk_halka_kurulur`: dört hayat (tek yetişkinli hane ve kişi olarak köylü dahil) dünyada yaşar.
- `test_acik_yukumluluk_yarinki_niyeti_belirler`: Fable'ın makine ölçütü. 7. gün sonunda ilk halkanın en az üçünde açık bir yükümlülük var ve ertesi günün niyeti o muhatabı hedefliyor.
- `test_sekiz_hayat_oynanabilir`: sekiz başlangıç hayatının her biri dünyada yaşar ve 7 gün sonunda her birinin defterde en az bir kendi işlemi vardır.
- `test_ilk_halka_haftada_soz_yasar` ve `test_vadesi_gelen_soz_yarinki_plana_girer`: uygulamada eklendi (aşağıya bakın).
- `test_ikinci_halka_kodsuz_eklenir`: debbağ katalog kaydıyla eklenir, ürettiği deri tezgâha çıkar, çekirdek dosyalarına dokunulmaz.

İnsan: hafta testi tutanağı (H5).

## İtirazlar
- **Gemini:** "İlk dilim 3–4 role insin." Cevap: kabul, ilk halka 4 hayat. Kalan 4 hayat kod değil katalog.
- **Kimi** (taslağından, itiraz değil): "Selam, yüzün parasıdır." Cevap: selam, muhatabın kanaatini değiştiren kaynaklı bir bilgi olayı olabilir; borç kapatamaz (G8, D4; Fable ve AI Studio).
- **AI Studio:** `test_yerel_deri_saraca_ulasir`, aktörleri ticarete zorlayan kod yazdırırsa sahte yeşil üretir. Cevap: bu test alınmadı. Yerine `test_ikinci_halka_kodsuz_eklenir` gelir: deri tezgâha çıkar, alıp almamak saracın kararıdır.
- **Fable:** `test_zincir_kirilir` totolojik, `test_ortak_dunya` tek iş parçacıklı çekirdekte kendiliğinden geçer. Cevap: ikisi de alınmadı.
- **Codex** (taslağında): "Beş mesleği birbirine mutlaka bağlamak önceden yazılmış hikâye yaratır." Cevap: kabul, bu yüzden Kimi'nin sıkı zinciri değil, Codex'in alternatif maliyeti alındı.
- **Claude, kendine:** İlk halkaya Hatice'yi koymak işi zorlaştırıyor, çünkü en çok yeni mekanizmayı o istiyor (Fable). Bilerek koyuldu: dükkânı ve sermayesi olmayan bir hayat ilk halkada çalışmazsa, iskelet yalnız tüccara göre kurulmuş olur (Codex'in "tasarım sınavı").

## Uygulama (21 Aralık 2026, Claude)

Tasarımcı: "bütün eski yazdığımız ve gayet iyi denilenleri de geçirerek 6 maddeyi de hallet", "oynayacak hale getir".

**Yapılanlar:**
1. **Ayrı zar.** `Dunya.akis(ad)`: kervan, uretim, dis_alim, yakit, sira, isci ve soylenti kendi akışından çeker. Kayıt v13 (`_goc_12_13`). Yalnız `kese_zanaat` değişince kervan günleri artık aynı kalıyor.
2. **Hayat mekanizmaları** (`cekirdek/hayat.py`, meslek adı yok):
   - yükümlülük (kısmi ifa, vade, gecikme), emanet, üretim partisi (girdi kilitli), onarım, bakım emeği
   - kredi: tek sayı yok; bilen ile borçlu çiftinin tutulan ve bozulan söz sayısından ve açık borçtan türer (G5)
   - tezgâh ve veresiye, aracı (toplama, avans, sipariş ve bakiyesi), doğal üretim ve alet yıpranması
   - kulak verme (söylenti)
   - ödenemeyen gündelik artık vadeli yükümlülük; önceden hiç ödenmiyordu
   - işçi, tanıdığına vadeli çalışabilir
3. **Sekiz hayat** `cekirdek/katalog.py`'den kuruluyor.
   - Köylü kendi tarlasının ekmeğini yer ve yıpranmış koşumla başlar (Codex).
   - Tüccar ip ve koşum toplar, deri toplamaz; deri saracın girdisidir.
   - Seyyar satıcı testi (K-0026) katalogla geçti.
4. **İsteyen bot.**
   - Vadesi gelen söz, iki tarafın ertesi günkü planına muhatabıyla girer.
   - Siparişin üretim adımı da muhatabını taşır.
5. **Metin arayüzü** (`arayuz/oturum.py`, saf ekran) ve ortak dünya (`arayuz/sunucu.py`, `/hafta`, `/h/<oyun>/<anahtar>`).
6. **Hız ve bakım.**
   - Bilgi dizini (`bilgi.py`) ve açık söz listesi eklendi.
   - Göç (`goc.py`) ve bilgi yöntemleri dunya.py'den ayrıldı. dunya.py 1.201 satırdan 1.103 satıra indi; cırcır 1.103'te.

**Ayar** (tahmin; 30 günlük ilk koşuda Hatice, Vartan ve Mihran batıyordu):
- kosum_fiyat 300, ip_satis 40, koylu_yun 2, egirme_saat 3, bakim_saat_cocuk 2, kucuk_cocuk_yas 11, debbag_gunluk 2
- Satıcının tezgâhı bütün serbest malını gösterir.
- Girdi alımında birkaç günlük ekmek parası ayrılır.

Sonrasında 4 tohumla 30 günde sekiz hayatın sekizi de geçiniyor. Hatice sınırda: kesesi sıfıra yakın, aç kaldığı gün 1. Para sapması ve haksız açlık 0.

**Ölçüt değişikliği (açıkça):**
- `test_acik_yukumluluk_yarinki_niyeti_belirler` **bekliyor**, eşiği gevşetilmedi. Ekonomi düzelince sözler hafta içinde kapanıyor; 7. gün sonunda açık söz kalmıyor.
- Ölçütün iki parçası ayrı testlere bölündü:
  - `test_ilk_halka_haftada_soz_yasar`: haftada en az üçü bir söz yaşar.
  - `test_vadesi_gelen_soz_yarinki_plana_girer`: vadesi gelen her söz plana muhatabıyla girer.
- Denetçinin bakacağı yer burası.

**Bulgu:** Hamal Hasan bir haftada hiçbir söz yaşamıyor, sekiz hayatın en sığı o.
- Codex'in taslağında Hasan'ın sözü kiraydı. Kira, konut (H6) gelmeden yok.
- İlyas'ın hamal tutması da ekonomik değil: fazladan getirdiği yük, gündeliği karşılamıyor.

**10 yıllık ölçüm** (`raporlar/2026-12-21-k0028-olcum.md`):
- Ayrı zar ekonomiyi değiştirmedi.
- Sekiz hayatla açlık 0,079'dan 0,125'e çıktı. Dul ve tüccar uzun koşuda dayanmıyor, esnafın açlığı arttı, köy kesesi eriyor.
- Haftalık oyun için yeterli, 100 yıl için değil. Açık bulgu: uzun koşu ayarı (dış talep, tüccarın pazarı) sıradaki ekonomi işi.

**Prototipten taşınmayanlar (sıradaki adım):** kefillik, pazarlık, bulunan kese ve şahitlik, misafir ağırlama.

## Denetim (Fable, d648eab) ve cevaplar

Tam metin: `raporlar/2026-12-21-k0028-fable-denetim.md`. Hüküm: "Açılış ekmek çöküşü, rızasız sözler ve sahte-yeşil kredi testi düzelmeden 'oynanır' diye onaylanamaz; insan deneyi başlatılmamalı."

**1. Açılış ekmek çöküşü** (2. gün 40 haneden 31'i aç; K-0028 öncesinde de vardı). Kabul.
- Herkes 4 açılış ekmeğiyle başlıyordu. 1. gün kimse almıyor, fırın 2. gün pişirmiyordu.
- `acilis_ekmek` 4'ten 0'a indi. Şimdi ilk hafta günde 0–2 hane aç (tohum 1211 ve 0).
- Karardaki "aç kaldığı gün 1" cümlesi yalnız Hatice içindi ve yanıltıcıydı. Düzeltildi.

**2. Rızasız söz ve satış (G6).** Kabul.
- Sipariş ve onarım artık **öneridir**. Karşı taraf aynı yerde `kabul` ederse doğar; bot girdisi yoksa siparişi, girdisi varsa onarımı kabul eder.
- Tüccar artık üreticinin gizli stoğunu okumuyor. Satıcı olduğunu bildiği (gördüğü), bugün tezgâhı boş olan üreticiye öneri yapıyor.
- Katalog hanesinin ipini dokumacı yalnız o hane tezgâh açtıysa, onun fiyatından alabiliyor. Eski ev emeği hanelerinin davranışı (K-0022) değişmedi.

**3. Sahte yeşil kredi testi.** Kabul.
- Test artık borç kapandıktan sonra ölçüyor.
- Ayrıca `kredi_dusus=0` ile aynı senaryoda sınırın eski değerine döndüğünü de doğruluyor; böylece testin boş olmadığı görülüyor.

**Küçükler:**
- Düzeltilenler:
  - İz (D1) artık alt zarları, emaneti, üretimi, aleti ve önerileri kapsıyor (`_hayat_ozeti`).
  - `öde` ve `iste` yalnız kendi açık sözünde çalışıyor; başkasının söz numarası kabul edilmiyor.
  - Ekranda paranın nereden geldiği neden koduna göre gösteriliyor (G8).
  - Açlığın nedeni yazılıyor; çevrilmemiş kayıtlar çevrildi.
  - Yıl ekrana dinamik yazılıyor.
  - Plan içindeki `yardım` planı bozmuyor.
  - `baslat` ve `zorla` kurucu anahtarı istiyor.
  - Hatalı plan "ALINMADI" diye dönüyor.
- **Kalanlar:**
  - "kendi_tarlasi" ekmeği **geçicidir, hasat motoruna kadar**. Kıtlık çarpanı ona uygulanmıyor; köylü bu yüzden hiç aç kalmıyor ve H1'i çarpıtıyor. Bu bir açık bulgu.
  - `ekmek al` sonucunun kaydı (dunya.py cırcırı).
  - Haftalık ekmek stoklama.
  - M9 kokuları: mal adlı fiyat sözlüğü, `egirme`.

**10 yıllık gerileme.** Kabul. Fable haklı:
- Ayarı 30 günlük koşuya göre yaptım; CLAUDE.md bunu yasaklıyor.
- `koy_alet_binde` için üç değer deneyip birini seçtim; bu O1'in yasakladığı elle ayar.
- Bu ayar **geçici** sayılır.
- `/hafta` bir deney olarak yayında. Ekonominin eşdeğer olduğu iddia edilmiyor.
- Uzun koşu ayarı 200 koşu ve O1 ile yapılacak.

## İkinci denetim (Fable, 2742f8e) ve cevaplar

Tam metin: `raporlar/2026-12-22-k0028-fable-ikinci-denetim.md`. Fable'ın hükmü: "Üç ana itirazım kapandı, ama sekiz yapay zekâlık hafta şimdi başlatılmamalı: tek bir `üret` komutu ortak dünyayı geri dönüşsüz kilitliyor; bu, ekmek açığı ve evdeki 'aynı yer' boşluğu düzelince başlatılabilir."

**1. Mesleksiz hayatta `üret` çöküyordu, sunucu yarım günde kalıyordu.** Kabul.
- `üret` artık "bu hanenin işlenecek girdisi yok" kaydı bırakıyor.
- Sunucu günü bir bütün olarak işletiyor (`_gun_isle`): hata olursa dünya gün başındaki kayda döner ve planlar yeniden istenir.
- GET ile plan göndermek için `g` (gün) zorunlu. Aynı adres iki kez açılırsa ertesi günün planı sayılmaz.

**2. Ekmek her gün 7–8 somun eksik pişiyordu.** Kabul. Fırıncının kendi sofrası satış geçmişinde görünmüyordu; hedef artık satış talebiyle kendi evinin toplamı (`dunya.py`).
- Beş tohumda ilk hafta aç hane: her gün 0.
- `test_kis_aclik_calisan_bagimli_orani` (K-0025 bulgusu, xfail) geçti. Kalabalık hanenin kış açlığı bu kronik açıktan doğuyormuş. Xfail kaldırıldı; denetçinin bakacağı yer burası.

**3. Evde "aynı yer" boştu.** Kabul. `_yaninda`: "ev" ortak bir yer değildir. Ödeme, isteme, kabul, onarım teslimi ve kulak vermede yüz yüze olma şartı var.

**Küçükler:**
- **Yapıldı:**
  - Bot, deriyi tezgâhtan alabildiği için onarımı kabul ediyor. 5 tohumda 1 öneri, 1 kabul.
  - Küflenen ekmek kaydı ve ekran metni eklendi; odun ekran metni eklendi.
- **İleride:**
  - Ret komutu ve düşen önerinin bildirimi.
  - Öneri ekranında ücret, vade ve gereken girdi.
  - `rutin` öneriyi kabul ettiğinde ekranda söylenmesi.
  - Pasif üç hayat: Hasan, Yusuf, Yakub; fırıncı komutu.
  - Bot ekranını okumanın onu "katılan" yapması.
  - Kese satırında neden kodunun yönü.

**10 yıllık ölçüm (ikinci denetimden sonra)** (`raporlar/2026-12-22-k0028-olcum-ikinci.md`): sakin açlık 0,079 (K-0028 öncesi) → 0,121 (birinci düzeltme) → **0,069**. Gerileme kapandı; haksız açlık ve sapma 0. Ayar hâlâ geçici (O1, 200 koşu yapılmadı).
