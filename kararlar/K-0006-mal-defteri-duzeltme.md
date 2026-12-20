# K-0006 · Mal defteri: B adayının düzeltilmesi ve ana dala alınması

Tarih: 2026-12-20 · Durum: kabul

## Sorun
K-0005 yarışmasında hakemler (Fable, Codex, Gemini) B adayını (Claude) temel seçti. Ancak deneyle şu kusurlar bulundu:
1. Tekrarlı haciz ortağın payını eritiyor. Borçlunun payı ayrıldıktan sonra kalan parti eski paylarla (600/400) kalıyor, borçlu yeniden ortak sayılıyor.
2. Doğrulama durum değiştikten sonra yapılıyor. Boş neden koduyla `uret`/`donustur` hata veriyor ama stok değişmiş kalıyor (D4, G8).
3. Defterde olmayan hesap: `satis` ve `haciz` yarıda KeyError atıp pul kaybettiriyor. `Defter.islem` hedef hesabı denetlemiyor.
4. Kesirli ve bool miktar kabul ediliyor (`uret(..., 2.5)`, `True`).
5. Hareket kayıtları sonradan değiştirilebiliyor.
6. Haciz önce malı satıyor, borçlunun nakdine bakmıyor. Gemini: tarihsel sıra önce nakit, sonra taşınır malın satışı.
7. Ekmek zinciri mal defterinin dışında (bu karar kapsamında değil, aşağıya bkz.).

## Seçenekler
- A) B'yi olduğu gibi birleştirmek. Hakemlerin üçü de reddetti.
- B) A adayının (AI Studio) haciz algoritmasını almak. Kesirli payda hakkı ortağa kaydırıyor (Codex), 90 satır ve üç kopya dal (Fable).
- C) B temel; A'dan "kalanı ortaklara yeniden paylaştır" fikri, "önce doğrula", dondurulmuş hareket. Kesir için açık kural.

## Karar
C seçildi:
- `MalDefteri.pay_ayir(parti, hesap)` eklendi. Borçlunun hakkının tam sayı kısmı ayrı partiye geçer. Kalan partide paylar, herkesin hakkı (birim × binde) korunacak biçimde yeniden hesaplanır. Borçlunun küsurat hakkı kalan partide küçük bir pay olarak durur. Binde yuvarlama artığı ilk ortağa gider. Bu hareket `cins="paylasma"` (miktar 0) olarak kaydedilir.
- Bütün public yöntemler önce doğrular, sonra yazar: neden kodu, tam sayı miktar (bool değil), boş olmayan mal adı, geçerli paylar.
- `Defter.aktar` ve `Defter.islem` bilinmeyen hesapta hiçbir şey değiştirmeden 0/False döner.
- `satis` ve `haciz` bilinmeyen hesapta ve borçlu = alacaklı durumunda 0 döner.
- Haciz sırası: önce borçlunun nakdi, sonra tek sahipli malı, sonra ortak partideki tam sayı payı. Mal dış alıcıya (çarşıda açık artırma) satılır, bedel alacaklıya geçer.
- `MalHareketi` dondurulmuş (frozen).

## Neden
Hakemlerin ortak bulguları bunlar. "Sessiz hata yok" ilkesi gereği yarım işlem ya da sessiz kırpma kabul edilemez. Küsurat hakkını yok saymak, partnerin ya da borçlunun hakkını izinsiz değiştirir. Bu yüzden hak birim × binde düzeyinde korunur.

## Ölçüt
- `test_tekrarli_haciz_ortagi_eritmez`
- `test_kesirli_payda_hak_korunur`
- `test_bos_neden_hicbir_seyi_degistirmez`
- `test_kesirli_ve_bool_miktar_reddedilir`
- `test_bilinmeyen_hesap_pul_kaybettirmez`
- `test_haciz_once_nakit`
- `test_hareket_kaydi_degismez`
- Bekleyen (dilim 2, K-0007): `test_ekmek_yalniz_mal_defterinde`

## İtirazlar
- **Codex: "Bölünemeyen ortak mal tamamen satılıp bedeli paylaştırılmalı."** Kısmen kabul. Tamamını satmak ortağın malını onun rızası olmadan elden çıkarır, o yüzden yalnız tam sayı pay satılır. Küsurat hak ise kaybolmaz, payda kalır. Ortaklığın feshi (tamamını satıp bölüşme) ileride ayrı bir sözleşme eylemi olacak.
- **Fable: "A'nın ekmek iskeletini al."** Kabul, ama ayrı karar (K-0007). Bu iş `Teklif`/`kabul` yolunu da değiştiriyor, mal defteri düzeltmesiyle aynı commit'e sığmaz.
- **Gemini: "Haciz önce nakit."** Kabul edildi.
