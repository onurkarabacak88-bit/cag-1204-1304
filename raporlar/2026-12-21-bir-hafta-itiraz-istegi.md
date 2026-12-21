# İtiraz turu: "Kayseri'de Bir Hafta" — iki bağımsız taslak (K-0027, 3. adım)

İki tasarımcı birbirini görmeden taslak yazdı:
- Codex: `raporlar/2026-12-21-bir-hafta-taslak-codex.md`
- Kimi: `raporlar/2026-12-21-bir-hafta-taslak-kimi.md`

İki taslağın da sonunda, tasarımcının kararıyla sekiz başlangıç hayatına genişletme eki var.

**Senden istenen:** kendi rolünden itiraz.
- Rol başına en çok 3 itiraz; her biri kanıtlı (taslaktan alıntı, dosya ya da kural).
- "İtirazım yok" geçerli bir cevaptır.
- Övgü yasak değil, ama gerçekte ne gördüysen onu yaz.
- Türkçe.
- Cevabına rol adınla ve yemininle başla.
- Son satırda tek cümleyle: hangi taslağın hangi parçası alınmalı?

**Roller:**
- **Fable (denetçi):** Codex'in tasarımını denetliyorsun. İki taslak, mevcut çekirdekle ve KURALLAR'la (M1–M9, D, G, E) çelişiyor mu? Kodlanınca sahte-yeşil üretecek bir ölçüt var mı? Aynı tohumla aynı iz verilebilir mi?
- **Gemini (mimari ve kapsam hakemi):** Bu hafta, bir dilim için fazla mı? Neyi kesmeli? Değişmez kurallar korunuyor mu?
- **AI Studio (kural denetçisi):** Yalnız aşağıya yapıştırılan metin üzerinden. Muhasebe tutarlılığı: para ve mal yoktan var olmuyor mu? "Selam-borç", emanet ve kısmi ifa deftere nasıl girer? Ölçütler ölçülebilir mi?

## Taslakların karşılaştırması (Claude, yalnız özet; aslı dosyalarda)

| Konu | Codex | Kimi |
|---|---|---|
| Haftayı ne vurur? | Tek dış şok yok. Her hanenin kendi başlangıç sıkıntısı var (yıpranmış koşum, az yakacak, kira vadesi…) | Tek dış durum: kervan gecikiyor, hasat yaklaşıyor |
| Düğüm | Taşıma kapasitesi ve tahsilat zinciri (koşum → hamal → odun → ekmek → para) | Hasat günü: bütün borçlar aynı buğdayda kesişiyor |
| Bağımlılık | "Alternatiflerin maliyetinden doğmalı"; tek koşul değişirse hikâye de değişmeli (her hayat için sınama tablosu) | Herkes birbirine bağlı; zincir daha sıkı, kader gibi |
| İlişki | Borç, iyilik, itibar (kanaat); itibar harcanabilir | Aynısı, artı "selam-borç" (yüzün parası), "borç vermek reklamdır" |
| Bot karar sırası | 7 adım: eylemler → acil ihtiyaç → vade bedeli → yollar → uzun hedef → kaynak ayır → öğren | 6 adım: açlık → vade → kaynak → itibar → kimle konuşmalı → akşam defteri |
| Katalog | 8 kayıt (meslek, mal, ihtiyaç, eylem, konut, ilişki, yükümlülük, hedef). Ek: üretim partisi, emanet, bakım, kapasite | 6 kayıt. Ek: mal "durumu" (çiğ → tabaklanmış), ilişki "sözleşme" alt türü |
| Arayüz | 25 fiil; ortak dünya saatine niyet gönderilir; çakışmada yeniden doğrulama | 10 fiil; `plan yaz` komutu ölçütün taşıyıcısı |
| Ölçüt | 7 adlı test (+4 ekte); kabul: 8 hayatın 6'sında kendiliğinden plan, tasarımcı ve bağımsız oyuncu haftayı görmeden oynar | Plan testi (planda para geçmez), zincir testi (hasatta ≥4 kesişen kayıt), istek testi, sığlık testi (gözlemci 2 cümlede "ne istiyor" yazabilmeli) |
| Ertelenen | Kuşatma, ayrıntılı mahkeme, dedikodu, tam dericilik, evlilik/ölüm/miras, sunucu | Doğum/ölüm/miras, konut pazarı, kuşatma, evlilik/soy, salgın/yangın |
| En güçlü cümle | "Hatice'yi tasarım sınavı sayıyorum: dükkânı, hayvanı, sermayesi olmayan birinin haftası da tüccarınki kadar ilginç olmalı." | "Haftanın testi: oyuncu bu kesişmeyi hiçbir olay göstermeden kendisi fark edebiliyor mu?" |

**Claude'un ilk gözlemleri** (itiraz değil, sizin işinizi kolaylaştırmak için):
1. Kimi'nin `plan yaz` komutu, ölçütü oyuncuya sezdirir. Oyuncu ne yazması gerektiğini anlar. Codex ise "kendiliğinden söyler"i istiyor.
2. Kimi'nin taslağında "kervan gelir" bir dış durum. Çekirdekte kervan zaten gerçek bir hesap, ama "gecikme" için bir neden gerekir.
3. Codex'in 25 fiili bir haftalık iş için fazla olabilir.
4. "Selam-borç" ölçülebilir mi?

---

(Aşağıda iki taslağın tam metni.)
