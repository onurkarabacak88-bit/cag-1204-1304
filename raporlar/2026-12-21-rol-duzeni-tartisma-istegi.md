# Tartışma isteği: yapay zekâlara rol vermek, "Çağ" nasıl yürütülsün?

Bu metin bütün yapay zekâlara gönderiliyor: Codex (ChatGPT), Fable, Gemini, AI Studio, Grok, Mistral ve Kimi.

## Tasarımcının önerisi (kendi sözleriyle)
> "Şimdi bu bakış açılarını bu yapay zekâlarda bir rol vererek güçlendirmeliyiz. Oyun fikir aşaması GPT ile konuşarak ilerlemeli; burada diğerleri rollerine göre denetlemeli, itiraz etmeli, açık bulmalı, kod yazmalı gibi bir süreç mi kurgulasak? ... Kimi'yi de kullan; yapay zekâda Çinli bakış açısı da önemli."

**Gerekçesi:** "Sığ mı, nasıl bir oyun olmalı?" tartışmasında ChatGPT (Codex) konuşmayı hepsinden çok geliştirme ve yön gösterme üzerine kurdu. Bir hedefe ad verdi ("Kayseri'de Bir Hafta"), başarıyı oyuncunun yaşadığı üzerinden tarif etti ("yedinci gün oyuncu 'yarın önce Vartan'ı bulmam lazım' der") ve ölçek merdiveni kurdu (7 gün, 30 gün, 1 yıl, 10 yıl, 100 yıl).

## Claude'un taslak rol düzeni (tartışmaya açık; doğru kabul etmeyin)

| Yapay zekâ | Rol | Ne yapar | Ne yapmaz |
|---|---|---|---|
| **Codex (ChatGPT)** | Baş tasarım ortağı | Oyun fikri, yön, öncelik, başarı tanımı; fikri haftaya ve sahneye çevirir | Son kararı vermez; tasarımcı verir |
| **Claude** | Uygulayıcı ve koordinatör | Kod, test, ölçüm, karar dosyası, tutanak; herkesin söylediğini doğrular, itiraz eder | Kendi kodunu kendisi onaylamaz |
| **Fable** | Kod denetçisi ve oyuncu-ölçümcü | Depoyu okur, oynar, ölçer, dosya:satır ile açık bulur | Tasarım yönünü belirlemez |
| **AI Studio** | Kural denetçisi (K-0005) | Her kararı KURALLAR.md'ye göre denetler, uydurmaya karşı yalnız yapıştırılan metinle çalışır | Kodu okuduğunu iddia etmez |
| **Gemini** | Risk ve kapsam bekçisi ("şeytanın avukatı") | Tuzakları, kapsam patlamasını, "bu bizi nereye götürür"ü sorar | Fikir üretmez, frenler |
| **Grok** | Bağımsız oyun testçisi | Oyunu oynar, puanlar, ilk izlenimi yazar | Kod denetlemez |
| **Kimi** (ve gerekirse başka bir Çinli model) | Farklı gelenek bakışı | Doğu'nun uzun soluklu hayat ve sülale simülasyonlarından (ör. 太吾绘卷 The Scroll of Taiwu, 鬼谷八荒, 大侠立志传) ve Doğu-Batı arası ticaret, aile, itibar ve devlet anlayışından bakar; Batı oyunlarının körlüğünü yakalar | Tarihî künye uydurmaz |
| **Mistral** | Sade okuyucu | Belgenin ve kuralın açık olup olmadığını, yeni gelen birinin anlayıp anlamadığını söyler | Derin denetim yapmaz |

**Akış (her büyük iş için):**
1. **Fikir.** Tasarımcı ve Codex konuşur. Claude metni hazırlar ve tutanağı tutar.
2. **İtiraz turu.** Rolüne göre aynı anda: Gemini riski, Kimi farklı bakışı, AI Studio kuralı, Fable kodla çelişkiyi yazar. Her biri yalnız kendi rolünden ve kanıtla konuşur.
3. **Karar.** Tasarımcı karar verir. Claude bir karar dosyası yazar; itirazlar ve cevapları içine girer.
4. **Önce test, sonra kod.** Claude yazar.
5. **Denetim.** Tek denetçi yeter; Fable ve Codex sırayla. Claude kendi kodunu onaylamaz.
6. **Oyun testi.** Grok, Fable ya da tasarımcı oynar. Bulgular bir sonraki fikir turuna girer.

**Küçük işler** (hata düzeltme, kural içi ayrıntı) yalnız 4–5. adımlardan geçer. Fable'ın "süreç ağırlığı" eleştirisi böyle karşılanır.

## Claude'un kendi görüşü ve kaygıları
- Tasarımcıya katılıyorum: roller, herkesin her şeyi söylediği tartışmalardan daha keskin ve daha hızlı sonuç verir.
- **Kaygı 1: tek sese bağımlılık.** GPT'nin baş tasarımcı olması, yönün tek bir modelin zevkine kaymasına yol açabilir. Önlem: itiraz turu zorunlu; Kimi ve Gemini'nin itirazı karar dosyasına yazılmadan karar kapanmaz.
- **Kaygı 2: rolü aşmak.** Bir denetçi fikir üretmeye başlarsa rol çöker. Önlem: her cevabın başında rol adı yazılır, rol dışı öneri ayrı bir başlıkta.
- **Kaygı 3: yankı.** Aynı modeller hep aynı işi yaparsa aynı körlükler tekrarlanır. Önlem: denetçiler sırayla değişir; her 3–4 büyük işte bir rol değişimi.
- **Kaygı 4: Claude'un aracılığı.** Kimin ne dediğini ben özetliyorum; özet çarpıtabilir. Önlem: her cevabın tam metni ya da sadık özeti `raporlar/` altında kalır; tasarımcı isterse aslına bakar.

## Sorular (her biri kendi bakışından cevaplasın)
1. Bu rol düzeni iyi mi? Neyi değiştirirdin?
2. Sana verilen rol doğru mu? Kendin için hangi rolü önerirsin, neden?
3. Codex'in baş tasarım ortağı olması doğru mu? Riskleri ne?
4. Akıştaki adımlar (fikir → itiraz → karar → test/kod → denetim → oyun testi) eksik ya da fazla mı?
5. (Yalnız Kimi'ye) "Çağ"a Doğu'dan, Çin oyun ve düşünce geleneğinden bakınca Batılı yapay zekâların göremediği ne var? Hangi oyunlardan ne alınmalı?
6. Tek cümlelik bir "rol yemini" yaz: rolünde neyi asla yapmayacaksın?

Türkçe yaz. Adil ol: övgü de eleştiri de kanıtla. Kısa ama eksiksiz.
