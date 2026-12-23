# K-0036 · Dükkân el değiştirir: usta batar, bina kalır, kiracı değişir

Tarih: 2026-12-23 · Durum: kabul (tasarımcı 23 Aralık 09:42: "evet çöz")

## Sorun
Batan ustanın fırını ya da değirmeni dünyadan siliniyor ve yerine kimse gelmiyor. Bu yüzden şehrin fırın sayısı yalnız azalıyor (K-0011'den beri açık, "öncelik 2").

Ölçüm (8 tohum, 1100 gün, 300. günde kıtlık): 4 fırın ve 2 değirmenle başlayan şehirlerin hepsi fırın kaybetti; sonunda 1–3 fırın, çoğunda tek değirmen kaldı. Kapanış günü dükkânsız hanelerin en zenginlerinde 2.600–8.900 pul vardı. **Eksik olan para değil, yol.** Kalan tek fırıncı 25–30 bin, tek değirmenci 40 bin pul biriktiriyor.

Tasarımcının ilkeleri: "piyasa el değiştirir", "oyunu çökertmemeli, onu batırmalı", "birileri uyanmalı".

## Seçenekler
1. **Batan ustayı korumak:** iflası zorlaştır. Kötü kararın sonucu kalkar.
2. **Şehir yeni fırın yaratır:** sayı düşünce sistem birini fırıncı yapar. Görünmez el; kimsenin kararı değildir.
3. **Dükkân kiralıktır:** bina kalır, boşaldığı duyurulur, isteyen devralır. Bot da oyuncu da aynı yoldan.

## Karar
Seçenek 3.
- **Bina işletmeciden ayrıdır.** Usta batınca ya da `dükkânı bırak` deyince dükkân boş dükkânlar listesine geçer. Tellal duyurur; herkes duyar.
- **`devral <no>`** çarşıda verilir, bir tur harcar. Dükkânı ya da makamı olan devralamaz (önce bırakır); saraç, debbağ gibi mesleği olan haneler şimdilik devralamaz.
- **Devir bedeli** eski ustaya ödenir: tekne, kürek, tezgâh ve müşterinin alışkanlığı için. Batan hane eli boş kalmaz, para şehirde kalır. Eski usta kendi dükkânını bedelsiz geri açabilir.
- **Mahallenin fırını:** bina kendi mahallesini hatırlar (açılışta oraya yakın oturan haneler; değirmende yakın fırınlar). Yeniden açılınca komşu önce oraya uğrar, pahalı ya da eksik bulursa gider. Yeni usta ilk günlerde az bilir, `acilis_somun` kadar pişirir.
- **Acemilik:** fırıncılık yapmamış usta bir süre hamuru daha sık şaşırır. Bu niyet değil iş kazasıdır; muhtesip yine tartar (K-0033).
- **Botun kararı** yalnız kendi bildiğinden doğar: dükkânın boş olduğunu duymuştur, kesesi devir bedelini ve sermayeyi karşılar, birkaç gün düşünmüştür. Gizli yönlendirme yoktur; kimse istemezse dükkân boş kalır.
- **Son fırın ve son değirmen koruması kalkar** (K-0016). Şehir birkaç gün fırınsız kalabilir.
- Dükkân sayısı artmaz: bu karar yeni bina yaptırmaz.
- `devir_acik=0` eski dünyayı verir; ölçüm bununla karşılaştırır.

## Neden
- Tasarımcının "hiçbir şey yapmayan sonucunu yaşar" ilkesi yukarı doğru da işlemeli: hamal çalışıp biriktirince ustalığa çıkabilmeli.
- **Tarih (ikincil kaynak):** Konya'daki Selçuklu vakfiyeleri üzerine bir makale, çarşıdaki esnafı bildiğimiz kayıtların çoğunun vakıf dükkânlarına ait olduğunu ve dükkânlarda kiracıların adlarının geçtiğini yazar (dergipark.org.tr, makale 1652051; yalnız arama özeti okundu, künye tamamlanacak). Sivas Darüşşifası'na Anadolu'nun çeşitli yerlerinden 108 dükkân vakfedilmişti (Yinanç, Belleten; belleten.gov.tr/tam-metin/1836). Kiracının değişip binanın kalması bununla uyumludur.
- Devir bedelinin eski ustaya ödenmesi, tutarı, acemilik ve bekleme süreleri için kaynak aranmadı; **tasarımdır** (K-0035, üçüncü basamak).

## Ölçüt
- `test_son_firinci_iflas_edebilir_firin_devredilebilir` (K-0016'dan beri bekliyordu)
- `test_batan_ustanin_dukkani_bos_kalir_ve_duyurulur`, `test_devralan_oder_ve_dukkani_acar`, `test_dukkani_olan_ikinciyi_devralamaz`, `test_eski_usta_bedelsiz_geri_acar`, `test_ayni_dukkani_iki_kisi_alamaz`, `test_oyuncu_dukkanini_birakir`, `test_rutin_dukkan_devralmaz`, `test_firinsiz_sehir_cokmez`, `test_devir_kapaliyken_eski_dunya`, `test_yeni_ustanin_tutunma_sansi_var`, `test_uzun_kosuda_dukkanlar_el_degistirir`
- Ekonomi: 10 yıl, aynı tohum, sakin ve kıtlık, devir açık ve kapalı.

## Ölçüm
On yıl, aynı tohum; kıtlık 1800. günde 180 gün sürer. Haksız açlık ve para sapması her koşuda sıfır.

| Tohum | Durum | Aç hane-gün: devirsiz → devirli | Fırın | Değirmen | Devir sayısı |
|---|---|---|---|---|---|
| 1 | sakin | %8,57 → %8,23 | 3 → 4 | 1 → 2 | 5 |
| 1 | kıtlık | %10,54 → %9,26 | 2 → 4 | 1 → 2 | 9 |
| 2 | sakin | %7,94 → %8,38 | 3 → 4 | 2 → 2 | 3 |
| 2 | kıtlık | %11,75 → %10,03 | 2 → 4 | 1 → 2 | 16 |

Kısa ve sert sınamada (altı tohum, 1100 gün, 300. günde kıtlık) devirli şehirlerin altısı da 4 fırın ve 2 değirmenle bitti; devirsizler 1–4 fırın ve tek değirmenle. Aç hane-gün ortalaması %8,8'den %8,1'e indi. İki on yıllık tohum kesin hüküm için azdır (O1).

## Kodlarken değişenler
1. **Döner kapı:** ilk sürümde yeni usta müşterisiz başlıyor, birikimini yaklaşık 25 günde yitiriyordu; bir şehirde üç yılda 43 devir oldu. Müşteri listesi yerine binanın mahallesi konunca devir 3–13'e indi.
2. **Çift hamle:** dükkânı tutan hane aynı turda "müşteri"den "dükkâncı"ya geçtiği için hamlesi iki kez işliyordu; `test_ayni_dukkani_iki_kisi_alamaz` yakaladı.
3. **Harç (K-0033 düzeltmesi):** muhtesip ve kadı geçinemiyor, şehrin aç günlerinin bir kısmını onlar yaşıyordu. Harç 6 puldan 4'e indi ama artık çarşıdaki her dükkândan alınıyor; zanaatkâr da öder.

## İtirazlar
- **Fable (sekiz rol raporu):** Devir, talep defteri olmadan ölçülemez. Cevap: Haklı olduğu yer oyuncu fırıncının kararlarıydı. Burada ölçülen dükkân sayısı ve açlıktır, ikisi de defterden okunur.
- **Codex (revizyon planı):** Yeni fırıncı eklemek var olan hataları örtebilir. Cevap: Yeni fırın eklenmiyor; var olan dükkân kiracısız kalmıyor. Batma nedenleri ayrıca kayıtta duruyor.
- **Claude, kendine:** Hamalın 5–8 bin pul biriktirmesi gerçek bir yoksul için çok yüksektir; devir bu parayı kullanır ama nedenini çözmez. Ayrı bir iştir (madde 10, işletme muhasebesi).
