# K-0031 · Kayıt sözleşmesi ve sessiz başarısızlık yasağı

Tarih: 2026-12-22 · Durum: kabul (tasarımcı: "önerileri kabul et, kodlamaya başla"; revizyon planı 1–3. maddeler)

## Sorun
Sekiz yapay zekânın iki günü (raporlar/2026-12-22-sekiz-yapay-zeka-bir-hafta.md):
- `ekmek al` bazı hanelerde ekmek almadan döndü ve hiçbir kayıt bırakmadı (İlyas üç kez, Meryem, Mihran). Oyuncu nedenini
  öğrenemedi; hane aç yattı.
- Fırıncının `tezgah aç ekmek` komutu fırının günlük teklifini ezdi; fiyat, malın bilinmeyen fiyatı için konmuş yedek değere
  (`gundelik` = 100 pul) düştü (H1).
- Mal adı taşımayan bir kayıt ekranı ve sunucuyu düşürdü (H3, arayüzde düzeltildi).
Yedi rolün yedisi "her komut ya olur ya da nedenini söyler" dedi; Gemini kök nedeni tek koydu: boş ya da örtük alanlar
geçerli sayılıyor.

## Seçenekler
1. Her hatayı ayrı yamamak.
2. Sözleşme: her eylem adımı en az bir kayıt bırakır; başarısızlık nedenini taşır; her kayıt ekranda bir cümleye döner;
   bunu bütün komutlar × bütün hayatlar rastgele bir hafta oynatan test zorlar.

## Karar
Seçenek 2. Bu dilimde:
- `ekmek al` sonucunu kaydeder: kaç ekmek alındı, kaç eksik kaldı ve neden (burada açık fırın yok / fırınlar boş / para
  yetmedi); eksik yoksa "gerek yok".
- `tezgah aç`, hanenin zaten açık olan teklifini (fırının ekmeği gibi) ezmez; "zaten açık, tanesi N pul" kaydı bırakır.
- Fiyatı bilinmeyen mal tezgâha konmaz (yedek 100 pul kalkar); "olmadı: fiyatı bilinmeyen mal" kaydı.
- Test sözleşmesi: rastgele planlı bir haftada hiçbir eylem sessiz kalmaz, her kayıt ekranda boş olmayan bir cümleye döner,
  sunucu düşmez, para ve mal mutabakatı bozulmaz.

Ertelenen (ayrı kararlar): `fiyat <mal> N` komutu ve tek alım yolu (`al <mal> N`; katık da tezgâh malı) işyeri/tarif
genelleştirmesiyle (fırın ve bakkal katalog kaydına geçerken); görünürlük; talep defteri.

## Neden
Oyuncu ve bot aynı kurallarla oynar (M5): sessiz başarısızlık botu da aç bırakıyordu. Nedeni yazılan her başarısızlık,
oyuncunun ertesi gün planını değiştirmesine izin verir (Codex: "motor hatası kimsenin kaderini belirlememeli").

## Ölçüt
- `test_ekmek_al_sonucu_kaydedilir_ve_nedeni_yazilir`
- `test_tezgah_ac_firin_teklifini_ezmez`
- `test_fiyati_bilinmeyen_mal_tezgaha_konmaz`
- `test_rastgele_hafta_sessiz_eylem_yok_ve_ekran_dusmez` (bütün komutlar × sekiz hayat, 7 gün, iki tohum)
- Piyasa davranışı değişmez: `ekmek al` yalnız kayıt ekler; `tezgah aç` yalnız fırıncının kendi teklifini korur (10 yıllık
  koşuda bot fırınlar `tezgah aç` kullanmaz; ölçüm farkı beklenmez, yine de koşulur).

## İtirazlar
- Gemini: kayıt sözleşmesi tek şema olsun (aktör, eylem, mal, miktar, fiyat, yer, saat, sonuç, neden). Cevap: bu dilimde
  zorunlu alanlar sonuç ve (başarısızlıkta) neden; tam şema, kayıtları "Dün" dışında da kullanan görünürlük işiyle gelir.
- AI Studio: korunum kapısı yalnız para değil mal için de. Cevap: rastgele hafta testi her malın mutabakatını denetler.
