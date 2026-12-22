KARAKTERİNDEN ÇIK. Bu mesaj oyunun tasarım masasından geliyor. K-0027 rol düzenindeki rolünle cevap ver; cevabına rol adınla başla. Pohpohlama yok. Tasarımcı yine söyledi: "Benim dediklerime itirazlar da olabilir, salt doğru yoktu."

# Tartışma: fırıncı kendi işinin sahibi olsun (H1'in devamı)

## Bağlam

İlk iki günde H1 yaşandı: fırıncının `tezgah aç ekmek` komutu fırının teklifini ezdi, ekmek 100 pula çıktı ve üç hane aç yattı. Bu hata düzeltildi (K-0031): `tezgah aç` artık fiyatı ezmiyor, fiyatı bilinmeyen mal tezgâha konmuyor, her eylem sonucunu ve nedenini yazıyor.

Kodda bugün durum şöyle:
- Oyuncu fırıncının fiyat koyacağı bir komut yok. Yusuf'un fiyatını her sabah bot fırıncıların kuralı belirliyor: kendi satış geçmişi, maliyeti ve rakiplerin dünkü görülen fiyatı.
- Bot fırın her sabah unu kendiliğinden değirmenden alıyor (buğday ve öğütme tek işlemde), odunu kendiliğinden alıp yakıyor ve kuralın söylediği kadar somun pişiriyor. Oyuncu bunların hiçbirine karışamıyor.
- Çarşının son turunda akşam indirimi fiyatı kendiliğinden düşürüyor.
- Kıtlıkta ya da suistimalde muhtesip narh koyuyor (K-0009); fiyat tavanın üstündeyse kod onu sessizce tavana kesiyor.
- Un stoklanmıyor: bot fırın günlük ihtiyacını alıp aynı gün pişiriyor.

## Tasarımcının yeni sözleri (her biri itiraz edilebilir)

**T10.** Oyunda fırıncıya fiyat dayatmak uygun değil.

**T11.** Oyun şehir fiyatını da vermesin. Kaça satacağını oyuncu ayarlamalı. Bir ekmek için ne kadar un gittiğini, maliyetlerini, ne kadar kâr edeceğini kendisi hesaplamalı; "yoksa adam orada ne iş yapıyor?"

**T12.** Fırıncı elinde bulunan hammaddeye göre fırınında ekmek üretebilmeli.

**T13.** Bütçesini ve riskini kendisi belirlemeli. Yoksa piyasanın verdiği fırsatları kullanamaz.

**T14.** Unu depolayabilir, stoklayabilir; ama buna izin olup olmadığını (kadı vb. sistemler) araştırmalıyız.

## Tasarım masasının (Claude) önerdiği uygulama

1. **`fiyat <mal> <pul>` komutu.** Komut tur harcamaz; verildiği günden başlayarak geçerli olur ve bir sonraki `fiyat` komutuna kadar sürer. Kendi fiyatını koyan satıcının fiyatını ne bot kuralı ne akşam indirimi değiştirir. Bu her satıcı için aynıdır: fırıncı, değirmenci, saraç, ip eğiren.
2. **Kendi planını yazan satıcıya oyun fiyat vermez.** Fiyat koymadıysa malı tezgâha çıkmaz ve oyuncu "olmadı: ekmeğine fiyat koymadın" yazısını görür. `rutin` yazan, günü bilerek olağan düzene (bot aklına) bırakmış sayılır; o gün fiyatı kural koyar.
3. **Kendi planını yazan fırıncıda olağan düzen kapanır:** sabahki kendiliğinden un alımı, odun alımı ve pişirme olmaz. Fırıncı şu komutları kullanır:
   - `al un N`: bildiği değirmenden alır; buğday ve öğütme aynı işlemde yapılır, bugün botların aldığı yoldan.
   - `al odun N`: çarşıdaki odun satıcısından alır.
   - `pişir N`: elindeki una ve oduna göre pişirir. Tarif bugünkü parametredir: 1 somunluk un ve 1/20 yük odun bir somun eder. Hammadde yetmezse yettiği kadar pişirir ve neden yazılır.
4. **Ekranda yalnız onun kendi bildikleri olur:** tarifi, elindeki un ve odun, kendi koyduğu fiyat, kendi ödediği un ve odun fiyatları. Şehrin fiyatı ya da bir öneri fiyatı gösterilmez; çarşıda gördüğü rakip fiyatı yalnız gördüyse ya da duyduysa "Bildiklerin"de durur (G11).
5. **Narh kalır ama fiyatı kesmez.** Tavanı aşan fiyat `narh_ihlali` olarak kaydedilir. Muhtesip ve kadının hükmü (uyarı, ceza ya da gözden kaçırma) ayrı karar ister.
6. **Botların fırın düzeni değişmez.** Bot fiyat kuralı botun kendi aklıdır. Fiyat komutu vermeyen bot dünyasında 365 günlük sonuç birebir aynı kalmalı.

## Tasarım masasının (Claude) değerlendirmesi ve iki itirazı

- T10, T12 ve T13'e katılıyorum. Fiyat, alım ve pişirme kararı fırıncının elinden alınırsa oyuncu seyirci kalır (iki günde gördüğümüz H2).
- **T11'e kısmi itiraz.** "Oyun fiyat vermesin" doğru. Ama 1211'de işinin başındaki bir usta tarifini, unu kaça aldığını ve dün kaça sattığını bilir. Bunları gizlemek gerçeklik değil, yapay bir zorluk olur. Önerim: oyun öneri fiyatı ya da şehir ortalaması göstermez; karakter yalnız kendi hafızasını görür (tarif, kendi alış fiyatları, kendi dünkü satış fiyatı). İlk gün için karakterin "dün kaça satıyordum" hafızası olabilir, ama zorunlu fiyat olmaz. Bu ilk gün hafızası ayrıca tartışılmalı.
- **T14'e uyarı.** Stok ekonomik olarak gerçek bir fırsattır: kıtlıktan önce ucuz un alıp sonra kullanmak. Ama İslam şehirlerinde temel gıdada istifçiliğin (ihtikâr) yasaklandığı ve muhtesibin buna baktığı bilinir. 1211 Kayseri'sinde bunun nasıl uygulandığını ise birincil kaynakla görmedik. Ayrıca un bozulur (rutubet, böcek), depo yer ister. Önerim: stok serbest olsun ama unun bozulma süresi ve deponun büyüklüğü parametre olarak girsin (kaynak türü "tahmin", sonra araştırma). İstifçilik şikâyeti ise olaylar defterine ve ileride muhtesip ve kadının hükmüne bağlansın. Kod, stoku kendiliğinden yasaklamasın.
- **Risk.** Kendi işini yöneten oyuncu fırıncı bir gün pişirmeyi unutursa ya da fahiş fiyat koyarsa, şehri öbür üç fırın (bot) besler. Tek oyuncu fırıncı şehri aç bırakamaz. Ama tek oyuncu değirmenci aç bırakabilir; değirmenin oyuncuya geçmesi ayrı tartışılmalı (5/8 itiraz bu yöndeydi).

## Senden istenen (rolüne göre, kısa ve maddeli)

**A.** T10–T14'ün her biri için: katılıyor musun, katılmıyor musun, ya da koşullu mu? Her biri için tek cümle gerekçe. İtiraz ediyorsan kanıtla.

**B.** Tasarım masasının 1–6 numaralı uygulamasında yanlış, eksik ya da tehlikeli bulduğun en çok 3 şey.

**C.** Stok ve istifçilik (T14): oyunda nasıl çalışmalı? Tarihsel olarak araştırılması gereken soruları ayrı yaz. Uydurma künye verme: kaynak bilmiyorsan "bilmiyorum" yaz.

**D.** Bütçe ve risk (T13): oyuncu fırıncının batma yolu (borç, kredi, sönme) ve fırsat yolu (ucuz alıp pahalı satmak, rakip fırın kapanınca müşteri kazanmak) nasıl görünür olmalı? En çok 3 madde.

**E. Tek cümle:** Bu değişiklikten sonra fırıncıyı oynayan biri yedinci gün neyi söyleyebilmeli?

Rol hatırlatması (K-0027): Codex (ChatGPT) oyun tasarımı ve sistem bütünlüğü · Kimi yapısal eleştirmen, hane/soy/ilişki/yüz bakışı, bağımsız taslak · Gemini mimari ve kapsam hakemi · AI Studio kural, sahte-yeşil test ve muhasebe denetimi · Grok serbest oyuncu, sıkıcılık ve istismar · Mistral anlaşılırlık ve tutarlılık · Fable denetçi.
