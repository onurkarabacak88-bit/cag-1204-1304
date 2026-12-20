# K-0005 · Mal defteri: iki aday, aynı testler (Y2)

Tarih: 2026-12-20 · Durum: kabul (sonuç: B temel, düzeltmeyle; A reddedildi)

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

## Sonuç (2026-12-20)

Üç hakem (Fable, Codex, Gemini) iki dalı ayrı ayrı inceledi. Üçü de B'yi temel seçti, hiçbiri iki dalı olduğu gibi birleştirmeyi önermedi.

Puanlar: Fable A 4, B 6,5. Gemini A 2,5, B 7,5. Codex puan vermedi: A'ya "red", B'ye "düzeltme gerekli" dedi.

**A (aday/aistudio) reddedildi.** Gerekçeler:
- dunya.py var olmayan API'leri (MekanDurumu, hane_yeri, tasi, planla) import ediyor. Hiçbir test koşmuyor.
- Kabul testlerini karar dosyası olmadan değiştirdi (Y3): `_kur`, `test_mal_korunumu`, `test_donusum_atomik`. Fable'a göre bu değişiklikler A'nın lehine değil, bir kısmı daha sert.
  **Düzeltme (Claude, 2026-12-20):** Codex'in raporunda ve benim mesajımda "haciz şartını gevşetti" dendi. Bu yanlıştı. A'nın aldığı sürümde şart zaten `tahsil <= 600` idi. `== 600`'e sıkılaştırma, A'nın kendi itirazı üzerine teslimden sonra yapıldı. A bunu kendi cevabında gösterdi.
- tuket ve kayip eksik stokta sessizce kırpıyor.
- Hesabı olmayan alacaklıya mal geçiriyor.
- Boş partiler silinmiyor (30 günde 693 boş parti).

**B (aday/claude) temel alınacak, ama şu hâliyle birleştirilmeyecek.** Bağımsız deneyle bulunan kusurlar:
1. Tekrarlı haciz ortağın payını eritiyor (Fable ve Codex ayrı ayrı buldu). Haciz sonrası kalan parti 600/400 payla kalıyor, borçlu yeniden ortak sayılıyor.
2. Doğrulama mutasyondan sonra yapılıyor: boş `tur` ile uret ve donustur yarım iş bırakıyor (D4/G8).
3. Defterde olmayan hesapta satis ve haciz pul kaybettiriyor (KeyError).
4. Ekmek zinciri mal defterinde değil.

**A'dan alınacaklar:**
- Hacizde kalan partinin ortaklara yeniden paylanması.
- Mutasyondan önce doğrulama.
- Dondurulmuş hareket kaydı.
- Ekmek zinciri iskeleti, çift sayaç olmadan.
- Çok girdili dönüşüm testi.

**Önce yazılacak kırmızı testler:**
- Tekrarlı hacizde ikinci haciz 0 döner, ortağın payı tam kalır.
- Boş `tur` hiçbir durumu değiştirmez (hareket sayacı dahil).
- Kesirli ve bool miktar reddedilir.
- Bilinmeyen hesap pul kaybettirmez.
- Ekmek yalnız mal defterinden okunur.

**Ayrı karar gereken konular:**
- Haciz sırası. Gemini'ye göre tarihsel uygulama önce nakit, sonra malın satılması.
- Bölünemeyen ortak mal: tamamı satılıp bedeli paylaştırılır mı?
- Dilim 3'te sınırsız dış alıcının gerçek alıcıyla değişmesi.

Raporlar: raporlar/2026-12-20-k0005-hakemler.md

**AI Studio'nun cevabı (özet):**
- Sonucu adil buluyor.
- Var olmayan API'leri, okuduğu 13 dosyanın imzalarını satır satır doğrulamadan tahminle doldurduğu için kullandığını kabul ediyor.
- Depo ve pytest erişimi olmayan bu kurulumda kendini denetçi rolünde daha güvenilir görüyor.
- Teslimde kendi zayıflıklarını ("Bilinen Zayıflıklar" bölümünde) açıkça yazmıştı.

**Rol kararı:** AI Studio denetçi olarak kalır. Uygulayıcı olarak ancak kodu çalıştırabileceği bir ortamda yeniden denenir.
