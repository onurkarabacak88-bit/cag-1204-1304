# K-0032 · Fiyat satıcının kararıdır; oyun oyuncuya fiyat dayatmaz

Tarih: 2026-12-22 · Durum: kabul (yön; rollerle tartışıldı: raporlar/2026-12-22-firinci-tartisma-sonuc.md)

## Sorun
Tasarımcı (22 Aralık, 17:00): "Oyunda fırıncıya fiyat dayatımı bence uygun değil."

Kodda gerçekten dayatılıyor:
- Oyuncunun fiyat koyacağı bir komut yok. Yusuf'un ekmek fiyatını her gün bot fırıncıların kuralı (`piyasa.yeni_fiyat`) onun yerine belirliyor. Aynı kural değirmencinin ve katalog mesleklerinin (ip, koşum, deri) fiyatını da belirliyor.
- Çarşının son turunda akşam indirimi oyuncunun fiyatını kendiliğinden düşürüyor.
- Kıtlıkta muhtesibin narhı fiyatı sessizce tavana kesiyor (`_fiyat_guncelle`).

K-0009 ve K-0011 "fiyat satıcının kararı" diyordu, ama yalnız bot satıcı için karar vardı; oyuncu satıcı bu kararı veremiyordu. İki günlük denemede (H1) sekiz yapay zekânın sekizi de "fiyat yalnız `fiyat` komutuyla değişsin" dedi; bu iş işyeri genelleştirmesine (revizyonun 7. maddesi) ertelenmişti.

## Seçenekler
1. **Sınırsız serbest fiyat:** satıcı istediği fiyatı koyar. Sonucunu piyasa (satamamak, müşterinin başka fırına gitmesi, talep defterinde "pahalı buldu") ve ileride muhtesip ve kadı (ceza, ya da gözden kaçırma) belirler.
2. **Bantlı serbest fiyat:** satıcı fiyat koyar ama oyun bir taban ve tavan uygular. Kimi, örneğin, son üç günün ortancasının üç katını önerdi; Gemini [en az, en çok] bandını önerdi.
3. **Bugünkü gibi:** kural fiyatı koyar, oyuncu yalnız tezgâh açar.

## Karar
Seçenek 1.
- Yeni komut: `fiyat <mal> <pul>`. Komut tur harcamaz; bir karardır, günün başında geçerli olur. Bir sonraki `fiyat` komutuna kadar geçerli kalır.
- Satıcı kendi fiyatını koyduysa ne bot kuralı ne akşam indirimi ne de narh o fiyatı değiştirir.
- Narhın üstündeki fiyat kesilmez; `narh_ihlali` olarak kaydedilir. İhlalin sonucu (muhtesibin uyarısı, cezası ya da gözden kaçırması) ayrı bir kararla gelecek (hukuk, IS_SIRASI 13).
- Fiyat koymayan satıcıda, botlarda da oyuncularda da, bugünkü kural "olağan düzen" olarak sürer. Bot kendi kuralıyla karar verir; oyuncu isterse aynı kurala bırakır, isterse kendi koyar. Oyuncuya özel bir kod dalı yoktur: komut, `niyet_ver` yoluyla bot ya da insan her haneye açıktır.
- Satıcı olmayan hane `fiyat` derse ya da satmadığı malın fiyatını koymaya çalışırsa sonuç "olmadı: neden" diye yazılır (K-0031).

## Neden
- Fiyat, fırıncının en önemli kararıdır. Onu elinden alan oyun, iki gün boyunca Yusuf'u seyirci bıraktı (H2, F cevapları).
- "Kötü oyun oyuncuyu batırır, oyunu çökertmez" (K-0029). Fahiş fiyat koyan fırıncı satamaz ve batar. Şehri koruyan şey bant değil; öbür fırınlar ve talep defteri korur.
- Tasarımcının ilkesi (UZLASMALAR, 22 Aralık): "kadı/muhtesip fahiş fiyata müdahale eder, cezalandırır ya da gözden kaçırır." Bu, bir insanın vereceği bir karardır, kodun dayattığı bir sınır değildir. Bant (seçenek 2) bunu otomatik bir yasağa çevirirdi.
- Tarih: İslam şehirlerinde muhtesibin fırıncıyı denetlediği biliniyor. Narhın 1211 Kayseri'sinde ekmeğe ne ölçüde uygulandığı ise birincil kaynakla doğrulanmadı. Narh ilk kez K-0009'da ve "kıtlık ve suistimal" sınırıyla gelmişti. Bu karar narhı kaldırmıyor; onu "sessizce kesen kod" olmaktan çıkarıp "görülen ve hükme bağlanan ihlal" yapıyor. Tarih araştırması (çarşı malları araştırmasıyla birlikte) narhın biçimini netleştirecek.

## Tartışmadan sonra (22 Aralık, 17:15): rollerin düzeltmeleri ve tasarımcının kararları

Yedi rolün yedisi T10–T13'e katıldı; T11 ve T14'e koşulla katıldılar. Aşağıdakiler yukarıdaki "Karar" bölümünün yerini alır; çeliştiği yerde bu bölüm geçerlidir.

1. **Kalem kalem devralma** (Fable, Codex, AI Studio, Kimi): fiyat, un alımı ve pişirme ayrı ayrı devralınır. `fiyat` yazan yalnız fiyatı, `pişir` yazan yalnız pişirmeyi devralır. Ekranın başında hangi kalemin kimde olduğu yazar. `rutin` yalnız boş turları doldurur, oyuncunun kararını ezmez. Geri vermek için açık komut: `fiyat ekmek olağan`.
2. **Oyun öneri fiyatı ya da şehir ortalaması vermez; ama ustanın kendi hafızası görünür** (yedi rol): tarifi, kendi alış fiyatları, dünkü satışı, eve kalan bayat, ilan edilmiş narh. İlk gün karakter dünkü kendi fiyatını hatırlar; bu bir anıdır, zorunlu fiyat değildir. Bir kez konan fiyat kalıcıdır ve her sabah ekranda görünür.
3. **Fiyat sabah verilir, gün boyu tektir** (Grok, Codex). Gün içinde değiştirmek tezgâh başında bir tur ister ve yalnız sonraki satışlara uygulanır.
4. **Eldeki hammaddeyle pişirme** (yedi rol): `al un N`, `al odun N`, `pişir N`, `eve ayır N`. Bugünkü "aldığı bütün unu aynı sabah pişir" ve "bütün odunu yak" davranışı yalnız olağan düzende kalır. Odun tam sayı alt birimle tutulur, kesir kalmaz (AI Studio).
5. **Stok serbest** (yedi rol): un partisi alış günü ve fiyatıyla tutulur; bozulma süresi ve depo sınırı parametredir (kaynak türü "tahmin", araştırma sürüyor). Kod stoku yasaklamaz.
6. **Narh (tasarımcı kararı, 22 Aralık):** narh kimseyi kesmez. Narh çarşıda ilan edilir ve herkes görür; tavanı aşan satıcı, bot ya da oyuncu, eşit biçimde `narh_ihlali` olarak kaydedilir; sonucunu muhtesip ve kadı hükmü belirler. Gerekçe: Şeyzerî "muhtesip fiyat koymaz" der (Buckley çevirisi s. 37); Fable, AI Studio ve Gemini yalnız botları kesmenin bir istismar yolu olduğunu gösterdi. Bu, bot ekonomisini değiştirir; 10 yıllık sakin/kıtlık koşusuyla ölçülmeden yüklenmez.
7. **Günlük pişirme (tasarımcı kararı):** fırıncı "bugün pişirmiyorum" diyebilir. Pişirmediği günler kayda geçer; tekrarında muhtesip uyarır, sonra ceza gelir (hüküm kararıyla). Şeyzerî'de her fırın günde belirli miktar pişirmekle yükümlüdür (s. 48).
8. **İflas** (Fable, Codex): "bugün pişirmedi" sayacından çıkar, borca ve girdi alamamaya bağlanır. Fırının sönmesi ile mülkiyetin kaybı ayrı olaylardır. Bot ekonomisini değiştirir; 6. maddeyle birlikte ölçülür.
9. **Ölçüt değişti** (AI Studio, Gemini, Codex): "bot dünyası 365 gün birebir aynı" yalnız fiyat komutu kullanılmadığında hiçbir şeyin değişmediğinin sınamasıdır. Asıl ölçüt korunum ve Codex'in dört senaryosudur: Yusuf hiç pişirmez; sürekli 100 pula satar; erişilebilir unun çoğunu alır; Yusuf ve bir bot fırın aynı gün durur.
10. **Ev ekmeği (tasarımcı kararı):** pek çok aile ekmeğini evde ya da hamurunu çarşı fırınına ücretle vererek pişiriyordu (Özgüdenli ve Uzunağaç 2014, s. 50–52; Şeyzerî'de ücretli fırın bölümü, s. 49). Fırıncı işinden sonra ayrı bir iş olarak sıraya girer.

## Ölçüt
beklemede: dilim 5 (rollerle tartışma bitince testler yazılır). Planlanan testler:
- test_firinci_kendi_fiyatini_koyar_kural_ezmez: kendi fiyatını koyan fırıncının teklifi o fiyatta açılır. Fiyat ertesi gün de aynı kalır ve akşam indirimiyle düşmez.
- test_fiyat_narhla_kesilmez_ihlal_kaydedilir: narh yürürlükteyken tavan üstüne konan fiyat kesilmez ve `narh_ihlali` kaydı düşer.
- test_satici_olmayan_fiyat_koyamaz_nedeni_yazilir: hamalın `fiyat ekmek 5` komutu "olmadı" sonucunu ve nedenini kaydeder.
- test_fiyat_komutu_tur_harcamaz: `fiyat ekmek 12; git çarşı` planında ilk tur `git` olur.
- Ekonomi ölçümü: fiyat komutu vermeyen bot dünyasında 365 günlük bakiye ve açlık eskisiyle birebir aynı kalır (aynı tohum). Komut yalnız onu kullanan haneyi değiştirir.

## İtirazlar
- **Kimi (2. tur), Gemini (1. ve 2. tur):** "Fiyat bandı olmazsa tek oyuncu şehri aç bırakır." Cevap: H1'de şehri aç bırakan fiyatın kendisi değildi; oyunun fırının teklifini ezmesi ve müşterinin başka fırına geçememesiydi. K-0031 ezmeyi kaldırdı. Müşteri artık bütün açık tezgâhlara bakabiliyor; talep defteri (revizyonun 6. maddesi) pahalı fırını kaydeder. Tek fırıncının şehri aç bırakması artık tek nokta değil. Bu, 6. maddenin 10 yıllık sakin/kıtlık koşusunda ölçülecek.
- **Mistral (1. tur):** "Bedros aynı komutlarla oynarsa fiyat savaşı çıkar." Cevap: fiyat savaşı piyasanın kendisidir. Rakibin fiyatı yalnız görülürse ya da duyulursa bilinir (G11).
- **Claude:** Narhı tümden yok saymak, tarihsel bir kurumu (muhtesip) silmek olur. Bu yüzden narh kalıyor; yalnız uygulanışı "kayıt ve hüküm" biçimine geçiyor. Hükmün kendisi ayrı karar bekliyor. O karar gelene kadar narhı aşan oyuncu ceza görmez; bu geçici bir boşluktur ve burada açıkça yazılıdır.
