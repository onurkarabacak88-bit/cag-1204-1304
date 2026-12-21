# Tartışma isteği: "Çağ: 1204–1304" nasıl bir oyun olmalı?

Bu metin, oyunun genel yapısını ve tasarımcının kaygısını bütün yapay zekâlara sorar. Gönderilenler: Fable, Codex, Gemini, AI Studio, Grok, Mistral ve ulaşılabilen öbürleri.

**Rolün:** bağımsız oyun tasarımcısı ve eleştirmensin. Türkçe yaz.
- Adil ol: övgüyü hak eden yeri kanıtıyla öv, eleştiriyi hak eden yeri kanıtıyla eleştir. Boş övgü de boş yergi de istemiyoruz.
- Tasarımcının ve öbür yapay zekâların fikirleri doğru kabul edilmez. Mantıklıysa geliştir, mantıksızsa itiraz et.

## 1. Oyun ne olmak istiyor
- **Yer ve zaman:** Kayseri, Temmuz 1211. 100 yıl (1204–1304).
- **Tasarımcının hedefi:** "100 yıllık bir simülasyonu gerçekten yaşamak; gerçek yaşam zorlukları, gerçek zenginleşme yolları, gerçekten yaşanan bir dünya."
- **İleride:** çok oyunculu, sonra görsel bir video oyunu.
- **Oyuncu:** talihin doğurduğu bir hanede doğar (hamal, zanaatkâr, fırıncı, tüccar...). Ailesini doyurur, iş bulur, ticaret yapar, borçlanır, insanlarla ilişki kurar.

## 2. Bugün ne var
**İki katman:**
- **Tarayıcı prototipi (donmuş):** Oyuncu şehirde gezer: çarşı, han, debbağlar, köy. Fırınlardan ekmek alır, pazarlık eder, dükkânında çalışır, insanlarla konuşur.
  - Olaylar: kuşatma, narh, yankesici, kadıya şahitlik, siyasi haberler.
- **Çekirdek (Python, asıl motor, testli):** 35 hane ve kişiler, para defteri (para yoktan var olmaz), mal defteri, fiyatın arz-talepten doğması, köy ve kervan hesapları, iş pazarı, bilgi sınırı (kimse görmediğini bilmez), ev emeği, kış açlığı ölçümü.
  - 10 yıllık koşularda ekonomi çökmüyor. Haksız açlık 0.
  - Kalabalık yoksul aileler kışın dörtte bir ile üçte bir oranında aç.

**Kurallarımız:** para yalnız defterden geçer; rastgelelik yalnız zardan; oyuncuya özel dal yok, bot ile oyuncu aynı kurallarla yaşar; anlatım durumu değiştirmez; her sayının kaynağı yazılır (tarih / kıyas / tahmin / tasarım).

**Bugün başka bir yapay zekânın (Grok) 11 turluk oyun testinde bulduğu sorunlar:**
- Para günlükle tutmuyor.
- Bazı eylemler sessizce sonuçsuz kalıyor.
- Herkes aynı kalıp cümleyle konuşuyor.
- Odun Pazarı'nda odun yok.
- Saraç ham madde bulamıyor.
- Dört fırın hep aynı fiyatta.

**İyi bulunanlar:** yol süreleri, stok sınırı, yankesici ve kadı olayları, siyasi haberler.

## 3. Tasarımcının kaygısı (kendi sözleriyle, düzeltilmeden)
> "Mesela evler yapılmalı ya da nüfus artışına göre artan ihtiyaçlar vs. Her şey şu anda çok saçma değil mi? 1 haftada olanlar vardır şehirde: ihtiyaçlar, yaşam için zorunluluklar, sorunlar. Kadı olunacak, zabıt olunacak; düzen, yağma, hırsızlık; her konuda hareket edecek botlar lazım. 1 haftayı mı kursak mesela? Böyle çok sığ gibi geliyor. Sanki yol bizi en sonunda ortada saçma, 2-3 oyundan sonra kişinin oynamak istemeyeceği bir şeye mi dönüştürecek?"

**Claude'un notu (tasarımcının değil):** Şimdiye kadar "önce ekonomi temelini sağlam kur" yolunu izledik. Sırada kalanlar: yükümlülük ve borç, kişiyi sorup bulmak, emanet, karşı teklif, hukuk (kadı, subaşı, muhtesip), sönme, doğum-ölüm-miras. Şehirde inşaat, nüfus artışı, kurumların botlarca doldurulması (kadı, zabit, esnaf kethüdası) ve olayların bir haftalık yoğunluğu henüz yok.

## 4. Sorular (hepsine ayrı ayrı cevap ver)
1. **Sığ mı?** Tasarımcının kaygısı haklı mı? Hangi kısmı haklı, hangisi değil? Kanıtla.
2. **Yön:** Bu oyun nasıl bir oyun olmalı? Referans oyunları adıyla ve bu oyuna neyi öğretebileceğiyle söyle. Örnek: Dwarf Fortress, Crusader Kings, RimWorld, Mount & Blade, Kenshi, Banished, Victoria, Medieval Dynasty. Hangi yanını almalıyız, hangisinden kaçınmalıyız?
3. **"Bir hafta" önerisi:** Tasarımcı, bir haftayı her ayrıntısıyla (ihtiyaç, sorun, kurum, suç, düzen) kurmayı öneriyor. 100 yılın önce bir haftası mı kurulmalı, yoksa 100 yıl kaba bir şekilde mi kurulup sonra derinleşmeli? Gerekçeyle seç; ikisinin karışımını önereceksen nasıl yapılacağını yaz.
4. **Botlar ve kurumlar:** Kadı, subaşı/zabit, muhtesip, esnaf, hırsız, yağmacı, inşaatçı... hangi rollerle bir şehir "yaşıyor" hissi verir? En az kaç rol? Hangisi ilk? Botlar nasıl karar vermeli (ihtiyaç, çıkar, ilişki, bilgi)?
5. **Büyüme:** Evler yapılması, nüfus artışı, artan ihtiyaçlar, göç, salgın, kuşak değişimi. 100 yılda şehrin değişmesi oyunun merkezinde mi olmalı, arka planda mı?
6. **Tekrar oynanabilirlik:** "2-3 oyundan sonra oynamak istemez" riskine karşı ne yapmalı? Oyuncuya her seferinde farklı hikâye çıkaran mekanizmalar hangileri?
7. **Bugünkü yolumuz:** Önce ekonomi temeli, sonra yükümlülük, hukuk, sosyal sistem. Bu doğru sıra mı? Değiştirecek olsan ilk üç işi ne yaparsın?
8. **Tehlike:** Bu projenin başarısız olmasının en olası üç yolu ne?
9. **Puan:** Anlattığımız yapıya 10 üzerinden ayrı puan ver: vizyon, şimdiki derinlik, teknik temel, eğlence potansiyeli. Her puanı bir cümleyle gerekçelendir.

Kısa ama eksiksiz yaz. Bilmediğin tarihî bilgiyi uydurma; emin değilsen "doğrulanmadı" de.
