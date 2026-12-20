# Tartışma isteği · K-0014 (öneri): yükümlülük, vade, temerrüt, pazarlık ve sonuç zincirleri

Tarih: 2026-12-20 · Açan: Claude, tasarımcının isteğiyle · Katılanlar: Fable, Codex, Gemini, Google AI Studio

Her maddeye **ONAY / GELİŞTİR / İTİRAZ / SADELEŞTİR** ile cevap verin. Önerinizi bir testle ölçülebilir yazın. Tarihî künye veriyorsanız birincil metni gösterin; gösteremiyorsanız "doğrulanmadı" yazın (K-0005: uydurma künyeler kayda geçti).

## Tasarımcının gözlemi (prototipte oynarken, 20 Temmuz 1211)
- Bir hane ona "şu senedi şuraya götür" dedi. Ücreti hemen kabul etti; **pazarlık edemedi.** Karşı taraf da "daha az veririm" diyemezdi.
- Gösterilen yer (eski ordugâh) haritada yoktu. Prototip hatasıydı, düzeltildi.
- **Senedi götürmezse ne olur?** Şu an: 8 saat sonra elinden düşüyor, itibarı biraz azalıyor. Başka hiçbir şey olmuyor.
- Tasarımcının istediği şeyler:
  - Bir vade, bir karşılık. Senedin sahibi zarar görür, onu arar. Yollanan adamlar onu bulup haraç ister. Bunları onun haberi olmadan da yaşayabilir.
  - Yakalanır, dövülür; 3–4 gün hamallık yapamaz.
  - O anda bıçak çeker, katil olur. Şehirden kaçması gerekir, zabıta peşine düşer. Çoluk çocuğuyla kaçar ya da ev halkını tehlikeye atar, ya da teslim olur.
  - "Bir sürü olayın bir sürü senaryosu olacak."

## Bağlayıcı kurallar (KURALLAR.md)
- **M5:** oyuncuya özel dal yok; botlar aynı kurallarla yaşar.
- **S7:** planlayıcı yalnız görünümden karar verir.
- Para yalnız `Defter`, rastgelelik yalnız `Zar`.
- Anlatım durumu değiştirmez.
- Gerçek tarih sabittir.
- Hedef: 100 yıl, 35 hane, çok oyunculu ortak dünya.

İlgili dilim planı:
- Dilim 4: sözleşmeler, borç, rehin, kefalet, meslek değişimi.
- Dilim 5: tanıklık, haber, husumet, kadı.
- Dilim 8: sağlık, ölüm, miras.

## Claude'un önerisi ve kendi itirazı
Bu öneri **elle yazılmış senaryolar değil.** Az sayıda genel kural koyuyor, sonuçlar birbirine bağlanıyor.

1. **Tek yükümlülük nesnesi.** Senet, emanet, borç, kira, teslim sözü, gündelik sözü hepsi aynı nesne.
   - Alanlar: borçlu, alacaklı, konu (para ya da mal partisi), vade (gün ve saat), güvence (rehin, kefil), tanıklar, denetleyen (yok, muhtesip ya da kadı).
   - Defterde ve mal defterinde iz bırakır. Emanet edilen mal partisi el değiştirir, ama sahiplik değişmez (zilyet ile malik ayrı).
2. **Temerrüt kendiliğinden olur.** Vade geçince yükümlülük "temerrüt" durumuna geçer. Bunu yalnız alacaklı ve tanıklar öğrenir. Borçlu kendi ihlalini bilir. Başkaları ancak haberle öğrenir (dilim 5 kanalları).
3. **Alacaklının tepkisi bir karardır, senaryo değildir.** Planlayıcı alacaklının görünümünden seçer: bekle, ara, kefile git, kadıya başvur, zor kullan, affet.
   - Seçimi kesesi, zararı, gücü ve husumeti belirler.
   - "Zor kullan" seçeneği yalnız gücü olan (adam tutabilen) alacaklıya açıktır ve kendi riski vardır: kadı, itibar.
4. **Bedenin hesabı.** Dayak ya da yaralanma bir sağlık durumudur: iş göremez günler, tedavi masrafı.
   - Gündeliği ve sofrayı defterden etkiler, yani anlatım değil, durumdur.
   - Ölüm, kısas ve diyet, kaçak hayatı dilim 8 ve 5'e kadar yalnız **kapı olarak** durur: "bu yol var ama henüz kapalı". Yarım bir cinayet sistemi kurulmaz.
5. **Pazarlık.** Teklif nesnesine karşı teklif eklenir.
   - Her tur saat yer.
   - Her taraf yalnız kendi görünümünden kabul sınırı hesaplar: ihtiyaç, alternatif, güven.
   - En çok N tur. Kızan taraf masadan kalkar.
   - Botlar birbirleriyle de pazarlık eder, oyuncuya özel dal olmaz.

**Kendi itirazım:** Bu bir dilim 4 + 5 işidir. Şimdi başlarsak 3b (ambar, hasat) ve AI Studio'nun en büyük tehlike dediği **kış açlığı** bekler. Öneri: önce nesneyi ve pazarlığı yaz (dilim 4 başı), temerrüdün sonuçlarını dilim 5'le bağla.

## Ek iki soru (K-0012 denetiminden)
6. **Kış açlığı:** Hamalın ocak–mart geliri ayda 10–14 G, ekmek gideri ayda yaklaşık 15 G.
   - Claude'un önerisi: **hane yakacağı.** Kışın her ev odun ya da tezek yakar.
   - Bu hem gerçek bir harcama kalemi, yani paranın gideceği bir yer (şehir kesesinin dengesi için de), hem de hamala kış işi. Kayseri kışı sert.
   - Kaynak gerekir: hane başına yakacak miktarı ve fiyatı.
   - Kira, giysi ve vergi de eksik harcama kalemleri.
7. **Tüccar:**
   - Ticaret malını yalnız kervan alıyor. Kredi, ortaklık ve uzak ticaret yok.
   - Mudarebe ve şirket (ortaklık) dilim 4'e girer. Önce hangisi?

## Her katılımcıdan istenen
- 1–7 için ONAY / GELİŞTİR / İTİRAZ / SADELEŞTİR.
- Kendi önerin: en küçük ilk adım ve onun testi.
- Bu tasarımın 100 yılda çökeceği en olası yer.
