# K-0023 · Fable'ın K-0017…K-0022 denetimi: gündelik akşam, işçi işyerinde, tellal ertesi gün, ip yünden

Tarih: 2026-12-21 · Durum: kabul (düzeltmeler); K-0022 askıda kalır

## Sorun
Fable denetledi (Y4), onay vermedi: raporlar/2026-12-21-fable-denetim-k0017-k0022.md. Claude üç ana iddiayı ölçerek doğruladı:
- Gündeliğin hepsi sabah 05'te, iş yapılmadan ödeniyor; hamal 06'da o parayla ekmek alıyor (D6'yı K-0017'den sonra da çiğniyordu).
- İşçi üretimi handa, 05'te, kayıtsız yapılıyor. `test_ayni_anda_is_ve_uretim_yok` bunu görmüyordu, yani sahte yeşildi.
- "Tellal ertesi sabah" fiilen sıfır gecikme. `test_gorunumde_kanalsiz_bilgi_yok` `>=` ile geçiyordu, yani sahte yeşildi.

Ayrıca:
- İp yoktan üretiliyordu.
- Kış raporu yeniden üretilemiyordu: "A mevcut" artık ev emeğini içeriyordu.

## Seçenekler
- A) K-0022'yi geri almak.
- B) Doğrulanan hataları düzeltmek, testleri iddialarını ölçer hale getirmek, K-0022'yi 200 koşu ve AI Studio denetimine kadar askıda tutmak.

## Karar
B.
- **Gündelik:** işçi pazarında yalnız söz verilir. Gündelik, iş görüldükten sonra, çarşının son turunda ödenir (`_gundelik_ode`).
  - Ustanın işçisi o zaman üretir, kaydıyla birlikte.
  - Kervan işi bütçeden ayrılır, akşam ödenir.
  - Ödeyemeyen işveren ödemez ("odenmedi"); borç yükümlülük motoruyla (iş 4).
- **Tellal:** kapı haberi olaydan sonraki gün başında duyurulur. Kapının kapandığı gün yalnız kapıya gelen görür.
- **Parametre tutarlılığı:** fırın ≤ gün başı ≤ ham alım ≤ işleme ≤ sofra. Bir eski test kümesi (`gun_basi: 2`) `firin_saati: 1` ile geçerli tutuldu.
- **Ev emeği:**
  - İp ancak köyden alınan yünden eğrilir (`yun_fiyat` 15 pul, `tahmin`). Getiri ip ile yün arasındaki fark.
  - Tutarlılık kuralı: yün ipten ucuz.
  - Eğiren hane o akşam evde olmalı.
- **Testler iddialarını ölçer hale getirildi:**
  - Gündelik işleme saatinden önce yok.
  - Bütün işlemeler kayıtlı ve işleme saatinde.
  - Tellal gecikmesi 0'dan büyük, ilk gün yalnız gören bilir.
  - Ev emeği gerçekten ip eğirir.
  - "Her satış" testinin kapsamı dürüstçe yazıldı (yalnız çarşı perakendesi).
  - Kullanılmayan bekleyen işaretleri kaldırıldı.
- **Kış ölçümü:** taban kol ev emeği kapalı kurulur. Sonuçlar her hane büyüklüğü için ayrı, hamal ve hamal dışı ayrı, 20 tohum havuzlu.

## Neden
Y3 ve Y4: denetçinin doğrulanan bulguları düzeltilir. Sahte yeşil bir test, olmayan bir güvence verir; kuralın kendisinden kötüdür.

## Ölçüt
`test_gelecek_gelir_sabahtan_harcanamaz` ve `test_ayni_anda_is_ve_uretim_yok` sıkılaştırıldı. `test_gorunumde_kanalsiz_bilgi_yok` yeniden yazıldı. `test_hane_emek_arzi_kisi_sayisindan` emeği ölçüyor. `test_parametreler_arasi_tutarlilik` yeni kuralı kapsıyor.

## İtirazlar
- **Fable 1.5:** kapalı kapıdan köy ve kervan işlemleri geçiyor. Köy ve kervan bugün bir mekân değil; köy yolu ve köyün mevsimlik stoğu dilim 3b'de. Açık.
- **Fable 2.2:** kanalsız bilgi var: rakibin bugünkü fiyatı, başkalarının tercihleri, hangi evde ip olduğu. Açık, iş 1b'nin devamı.
- **Fable 2.3:** kese ve takvim `Bilgi` taşımıyor. G11 ya "kendi ve kamusal" kaynağıyla genişler ya daraltılır; karar ister.
- **Fable 4.6 ve Codex ölçütü:** tek tohumla ölçmek gürültü. Fable "geçim oranı" ölçütü önerdi (çalışan × iş bulma olasılığı × getiri ÷ ekmek maliyeti, ≥20 tohum, güven aralığı). Kabul, ölçüt yeniden yazılacak; test beklemede.
- **O1:** denge kararı 200 koşu ister. Kış ölçümü şimdilik 20 tohumla. K-0022 askıda.
- **Fable kendi tezini geri aldı:** "yaz fazlası kışı örter" kalabalık hanede yanlış; yaz fazlası %1,6.
