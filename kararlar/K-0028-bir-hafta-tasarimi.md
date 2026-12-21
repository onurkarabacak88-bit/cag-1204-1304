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
- `test_ikinci_halka_kodsuz_eklenir`: debbağ katalog kaydıyla eklenir, ürettiği deri tezgâha çıkar, çekirdek dosyalarına dokunulmaz.

İnsan: hafta testi tutanağı (H5).

## İtirazlar
- **Gemini:** "İlk dilim 3–4 role insin." Cevap: kabul, ilk halka 4 hayat. Kalan 4 hayat kod değil katalog.
- **Kimi** (taslağından, itiraz değil): "Selam, yüzün parasıdır." Cevap: selam, muhatabın kanaatini değiştiren kaynaklı bir bilgi olayı olabilir; borç kapatamaz (G8, D4; Fable ve AI Studio).
- **AI Studio:** `test_yerel_deri_saraca_ulasir`, aktörleri ticarete zorlayan kod yazdırırsa sahte yeşil üretir. Cevap: bu test alınmadı. Yerine `test_ikinci_halka_kodsuz_eklenir` gelir: deri tezgâha çıkar, alıp almamak saracın kararıdır.
- **Fable:** `test_zincir_kirilir` totolojik, `test_ortak_dunya` tek iş parçacıklı çekirdekte kendiliğinden geçer. Cevap: ikisi de alınmadı.
- **Codex** (taslağında): "Beş mesleği birbirine mutlaka bağlamak önceden yazılmış hikâye yaratır." Cevap: kabul, bu yüzden Kimi'nin sıkı zinciri değil, Codex'in alternatif maliyeti alındı.
- **Claude, kendine:** İlk halkaya Hatice'yi koymak işi zorlaştırıyor, çünkü en çok yeni mekanizmayı o istiyor (Fable). Bilerek koyuldu: dükkânı ve sermayesi olmayan bir hayat ilk halkada çalışmazsa, iskelet yalnız tüccara göre kurulmuş olur (Codex'in "tasarım sınavı").
