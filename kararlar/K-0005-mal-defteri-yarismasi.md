# K-0005 · Mal defteri: iki aday, aynı testler (Y2)

Tarih: 2026-12-20 · Durum: önerildi (yarışma sürüyor)

## Sorun
Dilim 2'nin iki açığı mal defteri olmadan kapanmıyor: ortaklıkta ortağın malı kişisel borca sayılıyor (Fable'ın para basma bulgusu)
ve dış dünyadan gelen paranın mal karşılığı yok (AI Studio bulgusu). Tasarımcı, işi Google AI Studio'ya yaptırıp Fable, Codex ve Gemini'nin
karşılaştırmasıyla karar verilmesini istedi.

## Seçenekler
- Aday A: Google AI Studio, sözleşme ve testlere göre `cekirdek/mal.py`, `cekirdek/ticaret.py` ve Dunya entegrasyonunu yazar (dal `aday/aistudio`).
- Aday B: Claude aynı sözleşmeye göre yazar (dal `aday/claude`).
- İki aday da aynı testlerden geçirilir: `testler/test_mal_defteri.py` + mevcut bütün testler + kural testleri.
- Fable, Codex ve Gemini iki dalı karşılaştırır: testler, okunabilirlik, kurallara uyum, gizli açık, genişletilebilirlik.

## Karar
Bekliyor. Kazanan dal ana dala birleştirilir; kaybedenin iyi fikirleri ayrı bir karar dosyasıyla alınabilir.

## Neden
KURALLAR Y2: işi kimin yapacağına alışkanlık değil sonuç karar verir. Y4: kimse kendi işini onaylamaz; Claude da aday olduğu için
hakem değildir, yalnız testleri çalıştırır ve sonuçları aynen aktarır.

## Ölçüt
`test_mal_parti_sahipligi`, `test_mal_korunumu`, `test_satis_atomik`, `test_donusum_atomik`, `test_dis_akisi_mal_karsiligi` yeşil;
mevcut testlerin hiçbiri kırmızıya dönmez; test sayısı azalmaz (O5).

## İtirazlar
- **Claude'un kendi itirazı:** aday olan biri testleri de yazdı; testler Claude'un tasarımını kayırabilir. Karşılık: hakemlerden
  testlerin de tarafsız olup olmadığını değerlendirmeleri istenecek; AI Studio'ya da testleri değiştirmeden itiraz hakkı verilecek.
