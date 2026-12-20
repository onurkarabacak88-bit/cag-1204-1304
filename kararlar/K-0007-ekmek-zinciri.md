# K-0007 · Ekmek zinciri mal defterinde: tek kaynak, çift sayaç yok

Tarih: 2026-12-20 · Durum: kabul

## Sorun
K-0005 hakemleri (Codex, Fable) ekonominin en önemli malının mal defterinin dışında kaldığını buldu. `Hane.ekmek` ve `firin["taze"]` ayrı sayaçlardı. Ekmekle ilgili bir hata olursa `denetle()` yine sıfır gösterirdi. Ayrıca `teklif.kabul` parayı taşıyordu ama malı taşımıyordu; mal ayrıca `h.ekmek += q` ile eleniyordu. Para ve mal aynı işlemde değildi (D4).

## Seçenekler
- A) AI Studio'nun iskeleti: mal defteri artı eski sayaçlar (`h.ekmek`, `firin["taze"]`) birlikte. Codex: "çift kayıt; parti bulunmasa da eski stok ve para ilerleyebiliyor."
- B) Yalnız mal defteri. Hanenin ekmeği, tek başına sahip olduğu ekmek partileridir. Fırının tezgâhı, `firin["tezgah"]` parti numarasıyla gösterilen partidir (sayaç değil, gösterge). Teklif partiye bağlıdır; kabul `ticaret.satis` üzerinden para ve malı birlikte taşır.

## Karar
B seçildi:
- Zincir: değirmenci buğdayı dıştan alır (`uret bugday`). Öğütür (`donustur → un`). Unu fırına verir (`bol`). Para ayakları her zamanki gibi tek `islem` ile yürür. Fırın unu ekmeğe dönüştürür, çıkan parti tezgâh olur.
- Gece satılmamış tezgâh ekmeği `kayip(bayatladi)` olarak düşer. Hanenin artan ekmeğinin yarısı `kayip(bayatladi)` olarak düşer. Sofra `tuket(sofra)` olarak kaydedilir.
- `Teklif` yeni bir `parti` alanı alır. `kabul(..., md=)` verilirse para ve mal `satis` ile birlikte el değiştirir, `t.miktar` partinin gerçek miktarıyla eşitlenir (G9: görünen = gerçek).
- Açılıştaki 4 ekmek `uret(acilis_stogu)` ile deftere girer. Açılış bakiyesi gibi bir açılış stoğudur.
- `Hane.ekmek` ve `firin["taze"]` kaldırıldı. `KAYIT_SURUMU` 5 oldu.
- `test_dilim2.test_kapasite`, `f.firin["taze"] >= 0` yerine tezgâh partisinin miktarını okur. Bu değişiklik testi gevşetmez, aynı koşulu yeni kaynaktan ölçer.

## Neden
Tek kaynak olmayan stok, denetimin göremediği bir para ve mal pompası demektir. Gösterge (parti numarası) saklamak serbesttir. Sayı saklamak yasaktır.

## Ölçüt
- `test_ekmek_yalniz_mal_defterinde`
- `test_teklif_kabulu_mali_da_tasir`
- `test_kapasite` (güncellendi)
- `test_dis_akisi_mal_karsiligi`
- Bütün dilim 1 testleri (haksız açlık, korunum)

## İtirazlar
- **Fable: "AI Studio'nun iskeletini al."** Alındı (buğday → un → bol → ekmek, bayatlama kayıp olarak). Çift sayaç ise alınmadı (Codex'in itirazı).
- **Olası itiraz: "Parti numarası da bir durumdur."** Evet, ama türetilebilir bir sayı değil, bir göstergedir. Partinin miktarı yalnız defterde durur. Gösterge yanlış partiyi işaret ederse bunu `satis` sahiplik denetimi yakalar.
