# Bağımsız taslak isteği: "Kayseri'de Bir Hafta" (K-0026, K-0027 akışı, 2. adım)

Bu metin iki tasarımcıya ayrı ayrı gönderiliyor: Codex (ChatGPT) ve Kimi. İkiniz de öbürünün taslağını görmeden yazıyorsunuz (K-0027: çıpa etkisine karşı bağımsız taslak). Taslaklar sonra yan yana konacak, tasarımcı seçecek.

**Rolün:** oyun tasarımı. Türkçe yaz. Kanıtsız tarihî künye yok; emin değilsen "doğrulanmadı" yaz. Kurum adları (ahilik, esnaf kethüdası vb.) 1211 Kayseri'si için doğrulanmadı; kaynaksız kullanma, gerekirse işlev adıyla yaz ("çarşı denetçisi").

## Bağlam (kısa)
- **Oyun:** Kayseri, Temmuz 1211. Talihin doğurduğu bir hane, 100 yıl.
- **Çekirdek (Python, testli) bugün şunları yapıyor:**
  - 35 hane ve kişiler: yaş, çocuk, emek.
  - Para ve mal defteri (para yoktan var olmaz).
  - Fırın ve bakkal fiyatı arz-talepten doğar.
  - Köy ve kervan gerçek hesaplardır.
  - Gündelik iş pazarı.
  - Bilgi sınırı: kimse görmediğini bilmez.
  - Ev emeği: ip eğirme.
  - Kış açlığı.
  - Bot ile oyuncu aynı kurallarla yaşar.
- **Teşhis (beş yapay zekâ):** "Ekonomi derin, hayat sığ; bot hiçbir şey istemiyor."
- **Kimi'nin eki:** İnsan ilişkisel bir varlıktır. İlişkiler karşılıklı yüktür; itibar harcanır; miras itibar ve borçtur.
- **Yeni kural M9:** Meslek, mal, bina, ihtiyaç katmanı ve eylem katalogda veridir; çekirdekte kod dalı olarak yazılmaz.
- **Gelecek:** Oyun ileride çok oyunculu olacak. Aynı dünyada birden çok hane, insan ya da yapay zekâ tarafından aynı kurallarla oynanacak. Metin arayüzü baştan buna uygun olmalı.

## İstenen taslak
### 1. Kâğıt üzerinde bir hafta
Bir mahalle, 7 gün, gün gün. Kod yok.
- **Beş başlangıç hayatı:** hamal, saraç, fırıncı, küçük tüccar, köylü. Her birinin haftası ayrı yazılsın: gün gün ne ister, neyle karşılaşır, ne karar verir.
- **Bağlantılar:** Bu beş kişi birbirine gerçekten muhtaç olmalı. Kimin kararı kimi etkiliyor? Bir neden-sonuç zinciri göster.
- **Senaryo değil:** Hiçbir olay takvime yazılmış olmasın. Her olay hangi durumdan (stok, borç, vade, ihtiyaç, ilişki) doğuyor, onu yaz.
- **7. gün:** Her başlangıç hayatı için oyuncunun kendiliğinden kurabileceği bir plan cümlesi. Bu plan adı olan bir kişiye ve bir yükümlülüğe bağlı olsun.

### 2. Botun isteği
Botlar neyi, neden ister?
- İhtiyaç katmanları ve uzun hedef.
- İlişki: borç, iyilik, itibar.
- **Karar sırası:** her adımı tek cümleyle.

### 3. Asgari katalog şeması
Haftayı kurmaya yetecek en az alan:
- meslek, mal, ihtiyaç katmanı, eylem, konut,
- ilişki ve yükümlülük kaydı.

Her alanın neden gerekli olduğu tek satırla.

### 4. Metin arayüzü
Oyuncunun ekranda gördüğü ve yazabildiği:
- komut listesi,
- bir günlük örnek ekran.

Aynı dünyada birden çok oturum olacağını unutma.

### 5. Erteleme
Bu haftaya **girmeyecek** olanlar ve nedeni.

### 6. Bitti ölçütü
Ölçülebilir hâliyle. Codex ve Fable'ın ortak ölçütü: oyuncu söylenmeden, adı olan bir kişiye ve bir yükümlülüğe bağlı bir plan kurar ve bu plan defterden izlenebilir.

En çok ~1.500 kelime. Kısa ama eksiksiz.
