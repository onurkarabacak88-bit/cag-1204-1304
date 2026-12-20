# K-0013 · K-0012 denetimi (AI Studio): düzeltmeler, ölçütün geri konması, etkisiz parametre gerekçeleri

Tarih: 2026-12-20 · Durum: kabul

## Sorun
Y4 gereği K-0012'yi Google AI Studio denetledi (raporlar/2026-12-20-aistudio-k0012.md). Doğrulanan bulgular:
- Lüks satışında alınan adet, satıştan sonra küçülmüş partiden okunuyordu (yanlış adet).
- Son çağrı tekrarı parası artmayana da ikinci eylem veriyordu (tur başına tek eylem bozuluyordu).
- `test_dis_ticaret_hesabi` kervan kesesinin ikinci kez yenilenmesini yakalamıyordu.
- `test_para_stogu_uzun_kosu` ölçütünün gevşetilmesi sorunu saklıyordu.
- `ETKISIZ_GEREKCE` yoktu; `test_etkisiz_parametre_yok` bu yüzden bekliyordu.

## Seçenekler
- A) Ölçütü gevşek bırakıp açılış keselerini hemen dengeye çekmek. Ama denge, eksik harcama kalemleri (kira, yakacak, giysi, vergi) ve kış geliri yüzünden yanlış bir dengedir; ona kalibre etmek hatayı sabitler (AI Studio da aynı sırayı önerdi).
- B) **Fable'ın ölçütünü geri koymak** (strict bekleyen, dilim 4), kaçmama ve çökmemeyi ayrı bir testle ölçmek; bulguları düzeltmek.

## Karar
B:
- Lüks: satılan adet `satis`'ın dönüşünden okunur; alınan lüks partilerinin hepsi o gün tüketilir.
- Kapanış alt evresi: çarşının son turunda yalnız kendi eyleminden sonra kesesi artan ve ekmeği eksik olan bir kez daha dener.
- `dis_hesap`: her kervan bir kez gelir, en çok bir kez gider, gittiyse kesesi 0; test en az bir kervanın gelip gittiğini de ister.
- `test_para_stogu_uzun_kosu` Fable'ın ilk ölçütüne döndü ve dilim 4'e kadar bekliyor. Yeni `test_para_stogu_kacmaz`: ilk yıldan sonra 9 yıl, ilk yıl sonundaki kesenin yarısı ile iki katı arasında. "Deflasyon yok" koşulu kaldırıldı (kıtlıkta para kaybı yasaklanmaz).
- `ETKISIZ_GEREKCE` sicile yazıldı: 10 etkisiz parametrenin her biri için neden. Damgalar davranış değiştirmez; hırsızlık dilim 5'e ertelendi; üç eşik ölçülen aralıkta bağlayıcı değil.

## Neden
Y3: eşik düşürülerek sorun örtülmez. Denetçinin bulduğu kod hataları doğrulandıktan sonra düzeltilir; nedeni ölçümle tutmayan iddia düzeltilmez, kayda geçer.

## Ölçüt
- `test_dis_ticaret_hesabi` (sıkılaştırıldı), `test_para_stogu_kacmaz`, `test_etkisiz_parametre_yok` (bekleyenden çıktı).
- `test_para_stogu_uzun_kosu` beklemede: dilim 4.
- Duyarlılık raporu: raporlar/2026-12-20-k0013-duyarlilik.md.

## İtirazlar
- **AI Studio:** ilk yıl sıçramasının nedeni lüks eşiğinin yüksek olması. **Claude:** ölçüldü, tutmadı. Eşik 40 G'den 3 G'ye inince ilk yıl sonu 2.657 G'den 2.199 G'ye iniyor; sıçrama (523 G'den) sürüyor. Hamalın 2. yıl hesabı neredeyse başa baş (+4 G/yıl); para ilk yaz kervanlarla giriyor ve dengeye kadar birikiyor. Gerçek neden harcama kalemlerinin eksikliği; K-0014 tartışmasına (hane yakacağı) taşındı.
- **AI Studio:** `isci_gerekli` meslek yerine `h.tur`'a bakıyor. Kabul, dilim 4'te ürün işletmeden türeyecek; şimdi düzeltmek yarım bir işletme modeli demek.
- **AI Studio:** köy sınırsız mal kuyusu. Kabul, dilim 3b (köyün mevsimlik arz stoğu).
