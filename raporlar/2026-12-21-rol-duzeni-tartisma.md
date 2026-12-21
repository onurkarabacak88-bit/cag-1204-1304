# Rol düzeni tartışması (21 Aralık 2026)

Soru: `raporlar/2026-12-21-rol-duzeni-tartisma-istegi.md`.
- Gönderildi: Codex, Gemini, AI Studio, Mistral, Fable.
- Grok: sınır kalkınca. Kimi: tasarımcı giriş yapınca.
- Aşağıdaki cevaplar Claude'un özetidir.

## Fable (rol: kod denetçisi ve oyuncu-ölçümcü)
Dayanağı yalnız üç belge. Kod okumadı, test çalıştırmadı, oynamadı.

**1. Düzen:** Yönü doğru, boyutu yanlış.
- **"Ne yapmaz" sütunu doğru.** Geçen turda en zayıf cevap, herkese her şeyin sorulduğu yerde çıktı.
- **Sekiz ses çok.** Süreç ağırlığı eleştirisi tekrar ediliyor: yaklaşık 2.500 satırlık çekirdeğe 25 karar dosyası.
- **Taslak K-0026'yı sessizce genişletiyor.** K-0026 yalnız yön kararlarına herkesi çağırıyor; taslak her büyük işe dört sesli itiraz turu koyuyor. Öneri: sürekli çekirdek üç rol (Codex, Claude, tek denetçi); öbürleri yalnız yön kararlarında çağrılsın.
- **Grok ve Kimi "aday" yazılsın.** İkisi de geçen tura katılmadı; rolleri ilk cevaptan sonra kesinleşsin.
- **Kimi:** bir modelin menşei, bir geleneğin bakışını garanti etmez. Taslaktaki üç oyun adı da doğrulanmadan kullanılmamalı.
- **Gemini'ye "fikir üretmez" yasağı fazla katı.** "Çok ölçekli tik" onun fikriydi.

**2. Kendi rolü:** Büyük ölçüde doğru, iki düzeltmeyle.
- **"Tasarım yönünü belirlemez" fazla geniş.** Kanıta dayanan tasarım itirazı rolünün içinde. Örnek: "hafta ölçüt olsun" itirazı prototipin 70 günde tükenmesine dayanıyordu ve K-0026'ya girdi.
- **Bağımsızlığı sınırlı.** Claude ile aynı ailedenim; arka arkaya iki denetimi ben yapmamalıyım. Codex de kendi tasarımının "bitti" hükmünü tek başına vermemeli; o hükmü oyun testi versin.

**3. Codex baş tasarımcı:** Kanıt bunu destekliyor, ama deneme süreli olmalı.
- **Lehine:**
  - bitti ölçütü yazan tek cevap onunkiydi,
  - ölçek merdivenini kurdu,
  - 60 gün oynadı ve kendi sıkılmasını yazdı,
  - IS_SIRASI'ndaki çelişkiyi yakaladı.
- **Riskler:**
  1. Tek konuşmalık kanıt.
  2. İyimserlik: eğlence puanı 8,5; ortalama 7,0.
  3. Kapsam: 16 rol önerdi; seçimi de ona yazdıralım.
  4. **"Vartan" ölçütü güzel bir cümle, ama ölçüm değil.** Ölçülebilir hâli: oyuncu sorulmadan, adı olan bir kişiye ve bir yükümlülüğe bağlı bir plan söyler, ve o durum defterden izlenir.
  5. İkna gücü: "pohpohlama yok" maddesi en çok burada sınanır.
  6. Codex GitHub'dan okuyor; yerel depoyla aynı sürümü gördüğü her turda yazılmalı.
- **Önlemler:**
  - Her Codex önerisi üç şey taşısın: bitti ölçütü, neyi ertelediği, hangi hayat yolunu değiştirdiği.
  - Üç büyük işten sonra rol gözden geçirilsin.

**4. Akış:**
- **Büyük/küçük ayrımını Claude yapmasın.** Nesnel kural: KURALLAR'a, katalog şemasına ya da yeni bir mekanizmaya dokunan iş büyüktür.
- **Ölçüm adımı eksik:** 10 yıllık koşu ve sakin/kıtlık karşılaştırması, kod ile denetim arasına girmeli.
- **Hafta testinde tasarımcının oynaması zorunlu olmalı.** "Ya da" ile seçmeli bırakılmamalı.
- **Kapanış adımı eksik:** sonuçlar UZLASMALAR'a yazılmalı.
- **Zorunlu itiraz gürültü üretir.** "İtirazım yok" geçerli bir cevap olsun; rol başına en çok üç itiraz, her biri kanıtlı.
- **"Kimi ve Gemini yazmadan karar kapanmaz" kuralı veto olur.** Tek tur yapılsın; gelmeyen "cevap yok" diye yazılsın.
- **Rol değişimi uzmanlaşmayla çelişir.** Yalnız denetçi dönsün.

**6. Rol yemini:** "Dosyasını ve satırını ya da oynadığım günü gösteremediğim hiçbir şeyi bulgu diye yazmayacağım; okumadığım kodu okumuş, oynamadığım oyunu oynamış gibi konuşmayacağım."

## Codex (ChatGPT) (rol: baş tasarım ortağı adayı)
**1. Düzen: GELİŞTİR.** Uzmanlaşmayı destekliyor, ama rolleri kalıcı bir yetkinlik belgesi saymak hata.

| Model | Codex'in önerdiği iş |
|---|---|
| Codex | Oyun tasarımı, sistemler arası bağ, önceliklendirme |
| Claude | Koordinasyon, uygulama, karar kayıtları |
| Fable | Bağımsız teknik denetim, ölçüm, sistematik oyun testi |
| Gemini | Tasarımın varsayımlarını çürütme, kapsam denetimi |
| AI Studio | Kuralların tutarlılığı, sözleşme denetimi |
| Grok | Serbest oyuncu testi, sıkıcılık ve istismar arayışı |
| Kimi | Alternatif oyun tasarımları, karşılaştırmalı araştırma |
| Mistral | Yeni oyuncunun anlayabilirliği, anlatım |

**İtirazları:**
- Gemini'nin fikir üretmesi yasaklanmasın.
- Kimi'ye milliyeti üzerinden uzmanlık atfedilmesin; karşılaştırmalarını somut mekaniklerle gerekçelendirsin.
- Her 3–4 büyük kararda roller performansa göre yeniden değerlendirilsin.

**2. Kendi rolü: koşullu onay.** Kendine "oyun tasarımı ve sistem bütünlüğü ortağı" diyor.
- **Lehine kanıt:** "Kayseri'de Bir Hafta" kabul edildi.
- **Aleyhine kanıt (kendisi yazıyor):** önerdiği çalışan/bağımlı oranı yetersiz kaldı. "Ben de yanlış ölçüt önerebilirim; kendi başarı ölçütümü tek başıma belirlememeliyim."

**3. Baş tasarım ortaklığı: denemeli onay, H5'e (hafta testi) kadar.**
- **Kendi riskleri:**
  - çerçeveleme etkisi,
  - aşırı sistemleştirme,
  - kendi fikrini savunma (başarısızlığı uygulama kusuruna bağlama).
- **Önlemler:**
  - Büyük kararlarda en az bir model, Codex'in önerisini görmeden bağımsız bir çözüm hazırlasın.
  - Codex kendi tasarımının nihai denetimini üstlenmesin.
  - Son söz tasarımcının.

**4. Akış: GELİŞTİR.**
1. Sorun: oyuncunun yaşadığı somut eksiklik.
2. Bağımsız fikirler: Codex ve gerekirse ikinci bir tasarımcı.
3. İtiraz.
4. **Kâğıt üzerinde oynama:** kod yazılmadan birkaç örnek gün.
5. Karar.
6. Başarı ölçütü, test ve uygulama.
7. Bağımsız denetim.
8. Gerçek oyuncu testi.

Küçük düzeltmelere bu bürokrasi uygulanmasın.

**K-0026'nın kritik sınavı:** Oyuncuya Vartan'ı bulması gerektiğini söylemeden oynatın. Yedinci gün kendiliğinden bir kişiyi aramak, bir sözünü tutmak ya da yarım işini bitirmek istiyorsa tasarım çalışmaya başlamıştır. Testlerin geçmesi tek başına bunu kanıtlamaz.

**6. Rol yemini:** "Kendi önerimi, oyuncunun gerçekten yaşadığına dair kanıt olmadan tasarım başarısı ilan etmeyeceğim."

## Gemini (rol: risk ve kapsam bekçisi)
**1. Düzen:** Çalışır bir iskelet, ama fazla kalabalık ve yetki sınırları bulanık.
- **Çelişki:** "tek denetçi" ile "Fable ve Codex sırayla" çelişiyor.
- **Mistral ve AI Studio** kalıcı rol değil, tek seferlik kapı kontrolü olsun.
- **İtiraz turu kısa tutulsun:** önce 2–3 somut itiraz (kapsam, ekonomi/hukuk, oyuncu hissi), sonra karar.
- **Kimi:** "Çinli bakış" modelin kimliğinden değil, verilen ölçütlerden (soy devri, itibar borcu, kuşak sürtünmesi) çıkar.

**2. Kendi rolü:** Kısmen doğru. "Fikir üretmez" tutmadı: geçmiş turlarda modül, test ve öncelik de önerdi.
- **Önerdiği rol:** sistem mimarisi ve kapsam denetçisi, yani "çapraz tutarlılık hakemi". İtirazını değişmez kurallar ve kapsam maliyetiyle gerekçelendirir.

**3. Codex: koşullu doğru.**
- **Riskler:**
  - "iyi hikâye anı" peşinde M5 gibi sabit kuralları esnetmek ya da tek seferlik senaryo yaması istemek,
  - kod ve test gerçekliğinden kopmak.
- **Önlem:** Son veto ölçümde ve oyun raporunda kalsın.

**4. Akış:**
- **Fazla:** adım 5'teki çelişki ve 8 sesten tutanak yükü.
- **Eksik:**
  - Geri dönüş ya da iptal kapısı: oyun testinde kırılan kural, karar dosyasına geri işlensin; test silinmeden, eşik gevşetilmeden.
  - Tek kaynaklı kanıt paketi: karar anında ham fark, test çıktısı, bulgu numarası.

**6. Rol yemini:** "Kapsam şişse ya da testler kızarsa bile 'oyun hatırına' kural esnetmeyecek, görünmeyen kodu onaylamayacağım."

## AI Studio (rol: kural denetçisi)
**1. Düzen:**
- **İyi:** görev ayrımı; Claude kendi kodunu onaylamıyor; tam metinler raporda kalıyor.
- **Değiştirecekleri:**
  - 8 ses daraltılsın. "Kimi ve Gemini yazmadan karar kapanmaz" kuralı her işte 6–7 modele tur attırır, tasarımcıyı kopyala-yapıştırla boğar.
  - Mistral yalnız yeni dilimde ve ana belge değişince çağrılsın.
  - Gemini yalnız fren olmasın; risk gördüğünde bir sadeleştirme de önersin.
  - Rol değişimi yalnız aynı yetenek sınıfında olsun. Depoya ve teste erişimi olmayan modele kod işi verilmesin (K-0005 kanıtı).

**2. Kendi rolü:** Doğru ve haklı. Bağlantıdan okuduğunu varsayıp üç kez uydurduğunu kendisi kabul ediyor.
- **Önerdiği rol:** "Yapıştırılan metin üstünden kural, sahte-yeşil test ve muhasebe/mantık denetçisi."

**3. Codex: doğru ama denetlenmeli.**
- **Risk:** çıpa etkisi. Tüm itirazlar Codex'in çerçevesinde döner.
- **Önlem:** Büyük dilim başlarında ilk çerçeveyi arada Kimi ya da tasarımcı açsın.

**4. Akış:**
- **Fazla:** dönüşümlü üç denetçi, tek iş için 9–10 tur demek. Kod için Fable artı yapıştırılan metin üstünden kural denetimi yeter.
- **Eksik:**
  - küçük iş tanımı (küçük bir parametre değişikliği 100 yıllık dengeyi yıkabilir),
  - oyun testinden geri dönüşte kod hatası ile tasarım hatasının ayrılması,
  - uzun koşu ölçümleri bozulursa geri alma eşiği.

**6. Rol yemini:** "Önüme tam metin olarak yapıştırılmamış hiçbir dosyayı, kuralı, kodu ya da tarihî bilgiyi okumuş gibi davranmayacağım."

## Kimi (rol önerisi: farklı gelenek bakışı → kendi önerisi: yapısal eleştirmen)
**1. Rolü:** "Farklı gelenek bakışı" tanımı onu dekoratif bir "Doğulu gürültüye" indiriyor; bunu oryantalist bir risk sayıyor.
- **Asıl iş, yapısal eleştiri:** "Hayat sığ" teşhisinin kökü, Batı simülasyon geleneğinin birey merkezli varsayımında. Doğu geleneği soy, hane ve ilişki ağıyla başlar.
- **Denetçi değil, erken aşama tasarım ortağı** olmak istiyor.
- **Test listesine** "oyuncunun hiçbir şey istememesi" maddesi girsin. Bunu kod denetimi yakalamaz, oyuncu niyeti denetimi yakalar.

**2. Batılı yapay zekâların göremediği:** Bu simülasyon insanı stratejik bir varlık olarak tanımlamış; Doğu geleneğinde insan ilişkisel bir varlıktır.
- **Soy ve hane (宗族):** Oyuncunun yedeği ailesidir. Alınacak olan kişisel miras değil, ilişki mirası: fırıncının oğlu babasının itibarını ve borcunu aynı pazara taşır.
- **Yüz (面子):** Batı oyunları itibarı biriktirilen bir puan sayar. Çin geleneğinde yüz harcanan bir para birimidir: borcu silerek yüz harcanır, davet vererek kazanılır.
  - **Kural önerisi:** "İlişkiler puan değil karşılıklı yüktür. Verdiğin her iyilik borç doğurur, aldığın her iyilik bağımlılık doğurur."
- **İlişki ağı (关系):** Haber ilişki üzerinden akar; doğru kişiyi tanıyan kervan haberini önce alır. Bu bir katalog kuralı olabilir: her hanenin 3–5 kişiyle işlevsel bağı olsun.
- **Devlet ve tüccar:** Selçuklu himayesi (devletin tüccarı koruyup vergilendirmesi) bu kategoriye uyar. Kimi bunu "doğrulanmadı, genel tez" diye işaretliyor.

**Oyunlar (bildiğini ve emin olmadığını ayırarak):**
- **The Scroll of Taiwu (太吾绘卷), "biliyorum":**
  - alınacak: çok nesilli soy, oyuncu ölse de dünyanın belleği, ustalık mirası;
  - kaçınılacak: roguelike rastgeleliğinin hayat hissini öldürmesi (Çağ'da rastgelelik hayatın içinde olmalı).
- **Tale of Immortal (鬼谷八荒), "temel çerçevesini biliyorum, derin sistemlerini doğrulayamam":**
  - alınacak: ilişki tabanlı olayların (karşılaşma, söylenti) hayat ritmini kurması;
  - kaçınılacak: güç toplama döngüsü (Çağ'da gelişim sosyal olmalı).
- **Hero's Adventure (大侠立志传), "adını ve genel yapısını biliyorum":**
  - alınacak: itibarın kapıları açması, kötü ünün kapıları kapatması;
  - kaçınılacak: wuxia'nın tek kişilik kahramanlık mitolojisi ("Çağ'da kahraman yok, hane var").
- **Not:** Doğu oyunları bireyi aşan sadakat, intikam ve aile borcuyla yaşar. Batılı "başarı simülasyonu" bunu bozar.

**3. Anadolu'ya uyarlama:**
- **Doğru uyanlar:** aile ve hane birimi, komşuluk ve mahalle bağı, himaye ilişkisi, vakıf ağları. Bunlar 宗族'nın birebir karşılığı değil; işlevce eşdeğer olarak kurulmalı: "Çin'de soylar deftere geçer, Kayseri'de mahalle ve lonca hafızası tutar."
- **Yanlış olacaklar:**
  - **"Devlet seni her an görür" mekaniği:** o dönemin Kayseri'si değil, imparatorluk Çini olur.
  - **Çin hiyerarşisini doğrudan aktarmak:** Selçuklu'da ilişki ağı daha gevşek, mahalle ve pazar üzerinden işler (Kimi: "doğrulanmadı").
  - **Bu farkı yumuşatmak:** "jenerik Asya fantezisi" çıkar.
- **Pratik kural:** "Çin'den mantık al, malzeme verme." Yapılar (aile borcu, yüz harcaması, haberin ağdan akması) evrensel; adlar, ritüeller ve hiyerarşi Anadolu'dan.
- **Claude'un notu:** Kimi "ahilik/lonca çevresi"ni doğru uyanlar arasında saydı. Fable'ın uyarısı geçerli: ahiliğin 1211 Kayseri'sindeki durumu doğrulanmadı, kaynak görülmeden kurum adı olarak kullanılmaz.

**4. Rol yemini:** "Kanıtı olmayan tarihî ayrıntıyı oyunun kanıtı gibi sunmam; derinliğin ölçüsü oyuncunun istediği şeydir."

**Özet teşhisi:** Çözüm yeni meslek kataloğu değil; oyuncunun isteğinin kaynağı değişmeli. Batı geleneği isteği bireysel kazanca bağlar, Doğu geleneği hanenin konumuna, yüze ve soya. Bir hafta sonunda "ne istiyorsun?" sorusuna "para" diyen oyuncu için simülasyon ölüdür.

## Mistral (rol önerisi: sade okuyucu)
**1. Düzen:**
- **İyi:** çeşitlilik, denetim, itiraz kültürü.
- **Değişsin:**
  - kodu en az iki yapay zekâ yazsın;
  - Gemini'nin rolü netleşsin;
  - Grok öneri de yapsın;
  - Mistral'in rolü pasif.

**2. Kendi rolü:** Yetersiz buluyor. Önerdiği rol: tarihî ve mantıksal denetçi artı açıklayıcı yazar.

**3. Codex:** Doğru. Riskler: tek sesin hâkimiyeti, tarihî yanlışlar (kendi önerisi: tarihi Gemini denetlesin), yaratıcılık sınırı.

**4. Eksikler:** geri bildirim döngüsü, çok oyunculu planlama, grafik ve arayüz planlaması.

**Rol yemini:** "Oyunun tarihî doğruluğunu ve mantıksal tutarlılığını asla göz ardı etmeyeceğim."

**Claude'un notu:** Tarih denetimi bir modele verilemez. K-0005 gereği tarihî bilgiyi hiçbir model birincil metin olmadan "doğru" yapamaz. "İki yapay zekâ kod yazsın" önerisi, denetçinin bağımsızlığını bozar. Çok oyunculu ve grafik ise K-0026'da bilerek ertelendi.

---

## Birleşik sonuç (Claude)
### Ortak noktalar (altısından en az dördü)
1. **Uzmanlaşma iyi, sekiz ses fazla.** Sürekli çekirdek küçük olsun; öbürleri çağrıyla gelsin (Fable, Gemini, AI Studio, Codex).
2. **Codex baş tasarım ortağı: evet, ama denemeli.** Codex'in kendi önerisi: H5'e kadar. Kendi tasarımının "bitti" hükmünü o vermez; hükmü oyun testi verir (Fable, Codex).
3. **Çıpa ya da çerçeveleme etkisine önlem:** büyük kararlarda bir model Codex'in önerisini görmeden bağımsız bir taslak yazar (Codex, AI Studio, Fable).
4. **Gemini'ye fikir yasağı kalksın.** Rol dışı öneri ayrı başlıkta yazılır (Fable, Codex, AI Studio, Gemini).
5. **Kimi'nin uzmanlığı menşeinden değil verilen ölçütten gelir** (Fable, Codex, Gemini; Kimi kendisi de "oryantalist risk" diyor).
6. **Akışa eklenecekler:**
   - kâğıt üzerinde oynama (Codex),
   - ölçüm adımı (Fable),
   - geri dönüş halkası, kod hatası ile tasarım hatasının ayrılması (AI Studio, Gemini),
   - nesnel büyük/küçük iş tanımı (Fable, AI Studio),
   - tasarımcının hafta testinde oynaması zorunlu (Fable),
   - "itirazım yok" geçerli, en çok 3 kanıtlı itiraz, gelmeyen "cevap yok" (Fable).
7. **"Vartan" ölçütü ölçülebilir olsun:** oyuncuya söylenmeden, adı olan bir kişiye ve yükümlülüğe bağlı bir plan kurar ve bu defterden izlenir (Fable, Codex).

### Kimi'nin getirdiği yeni şey (H2'ye, yani isteyen bota girmeli)
- İlişkiler puan değil, karşılıklı yüktür: iyilik borç, kabul edilen iyilik bağımlılık doğurur.
- İtibar (yüz) harcanabilir bir birimdir.
- Haber ilişki ağından akar.
- Miras yalnız mal değil, itibar ve borçtur.
- Oyuncunun isteği hanenin konumundan doğar.
- **"Çin'den mantık al, malzeme verme."** Anadolu'nun kurum adları ancak kaynakla girer.
