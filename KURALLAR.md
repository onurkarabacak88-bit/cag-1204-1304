# Çağ 1204–1304 · Anayasa (sert kurallar)

Bu belge yama yapmayı bitirmek için var. Buradaki her kural ya bir testle ya da bir CI adımıyla denetlenir.
Denetlenmeyen kural kural değildir; ya denetimi yazılır ya da kural silinir.

**Değişmezlik:** Bu dosya yalnız bir karar kaydıyla (`kararlar/K-xxxx-*.md`) değiştirilir. Kuralı gevşetmek de bir karardır.

Her yapay zekâ ve her insan bu depoda bu kurallarla çalışır.
`CLAUDE.md`, `AGENTS.md`, `GEMINI.md` bu dosyaya yönlendirir.

---

## A. Süreç: yama yok, karar var

| No | Kural | Denetim |
|---|---|---|
| S1 | `cekirdek/`, `motorlar/`, `anlatim/`, `esikler.toml` ya da `KURALLAR.md`'ye dokunan her commit mesajında bir karar numarası (`K-0001`) bulunur. Karar dosyası `kararlar/` altında vardır. | CI: `araclar/commit_denetimi.py` |
| S2 | Her karar dosyasında şu başlıklar zorunludur: **Sorun**, **Seçenekler**, **Karar**, **Neden**, **Ölçüt** (nasıl anlaşılacak ki işe yaradı), **İtirazlar** (en az bir yapay zekânın ya da insanın itirazı ve cevabı). | `test_kurallar.py::test_karar_dosyalari_tam` |
| S3 | Önce test, sonra kod. Yeni bir motor ya da kural, önce kırmızı (`xfail`) bir testle gelir. | Kısmi: karar ölçütü var olan bir test adını vermeli (`test_karar_olcutleri_var`); testin koddan önce yazıldığı otomatik denetlenmiyor (süreç ilkesi, AI Studio itirazı) |
| S4 | Testler kırmızıyken hiçbir şey ana dala girmez ve yayına çıkmaz. | GitHub Actions + Railway "Wait for CI" |
| S5 | Deneme serbesttir ama yalnız `deneme/` klasöründe. Ana kod oradan import edemez, yayına çıkmaz; deneme kendi testlerini kendi klasöründe çalıştırabilir. | `test_deneme_izole` ve Dockerfile'da `deneme/` kopyalanmaz |
| S6 | Prototip (`prototip/`) donmuştur: yalnız oyunu kıran hata düzeltilir, yeni özellik eklenmez. Yeni her şey yeni çekirdekte yapılır. Kırmayan hatalar README'de "bilinen hatalar" listesindedir. | CI: prototip değişen commit `[prototip-hata]` etiketi taşır |
| S7 | Henüz yazılmamış davranışın testi sahte yeşil olmaz: `xfail(strict=True, reason="dilim N")`. Kapanan dilime ait `xfail` kalamaz; dilimler `esikler.toml`'da kapanır. | `test_bekleyen_testler_dilimli` |

## B. Mimari: motorların sınırları

| No | Kural | Denetim |
|---|---|---|
| M1 | `cekirdek/` yalnız Python standart kütüphanesini ve kendini import eder; arayüz, sunucu, motor tanımaz. Çekirdekte ve motorlarda dosya, ağ, ortam değişkeni ve alt süreç yok. Bir kütüphane gerçekten gerekirse o gün karar yazılır (K-0002: önceden gevşetilmez). | `test_cekirdek_bagimliligi` + `test_yasakli_modul_yok` |
| M2 | `motorlar/` birbirinin iç (`_` ile başlayan) işlevini kullanamaz; yalnız çekirdeği ve diğer motorların dışa açık işlevini kullanır. | `test_motor_ic_cagri_yok` |
| M3 | Para (ve dilim 2'den itibaren mal) yalnız defterden hareket eder; tam sayı pul. `bakiye` yalnız `defter.py` içinde yazılır. Malın sahibi parti düzeyinde tutulur. | `test_bakiye_yalniz_defterde` + `test_para_sapmasi_sifir` |
| M4 | Simülasyonda rastgelelik ve zaman yalnız `Zar` ve `Saat` üzerinden. `random`, `time`, `datetime.now`, `uuid` çekirdekte ve motorlarda yasak. | `test_yasakli_modul_yok` |
| M5 | Oyuncuya özel alan ya da dal yok. Dışarıdan verilen niyet her hane için aynı yoldan okunur; çekirdek ve motor kodunda `oyuncu` adında değişken, alan, parametre ya da anahtar bulunmaz (muafiyet yorumu yok). | `test_oyuncu_ozel_dal_yok` (AST) |
| M6 | Anlatım saf işlevdir: durum okur, durum yazmaz. `anlatim/` hiçbir şeyi değiştiremez. | `test_anlatim_saf` (anlatımdan önce ve sonra dünya izi aynı) |
| M7 | Her motorun klasöründe dört şey bulunur: `KURAL.md` (ne yapar, ne yapmaz), veri tablosu, değişmez testleri, ölçümü (eşikleriyle). | `test_motor_dort_parca` |
| M8 | Tarih sabittir. Tarihî olaylar `tarih/` altında veridir; hiçbir motor bir tarihî olayı iptal edemez ya da kaydıramaz. | `test_tarih_degismez` (dilim 5'te yazılacak) |
| M9 | Genişleyebilirlik (K-0026): meslek, mal, bina, ihtiyaç katmanı ve eylem **veri kaydıdır** (`cekirdek/katalog.py`); çekirdekte meslek ya da mal adıyla dal yazılmaz. Yeni bir meslek (seyyar satıcı, asker), mal, bina ya da lüks katmanı çekirdeğe kod dalı olarak değil, katalog kaydı ve gerekiyorsa genel bir mekanizma (motor) olarak eklenir. Meslek adı geçen sabit sayısı yalnız azalabilir (cırcır). | `test_meslek_dali_artmaz` + `test_cekirdekte_meslek_dali_yok` (dilim 4) |

## C. Oyun gerçekliği: saçmalık yasağı

| No | Kural | Denetim |
|---|---|---|
| G1 | Durumda karşılığı olmayan cümle yazılmaz. Her şablon hangi durum alanını okuduğunu bildirir. Bir kişinin sözü yanlış ya da yanıltıcı olabilir; oyunun kendi koyduğu bir zorunluluğun ise dünyada uygulanabilir bir yolu vardır (K-0016). | `test_sablon_durum_okur` (dilim 4) + `test_zorunlu_islemin_uygulanabilir_yolu_var` (dilim 4) |
| G2 | Çelişki sıfır: küs kişi dostça konuşmaz, çocuk yokken "küçükler" denmez, "adam topluyor" denirken iş yok denmez. | Çelişki dedektörü, 200 koşu (dilim 4) |
| G3 | Haksız ölüm sıfır: fırında ekmek varken kesesi yeten kimse aç kalmaz. | `test_haksiz_aclik_yok` |
| G4 | Her fırsat durumdan türer (bir hanenin gerçek borcu, gerçek malı). Yoktan fırsat üretilmez. | `test_firsat_kaynakli` (dilim 3) |
| G5 | Tek itibar sayısı yok. Görüş, her hanenin inancından hesaplanır. | Kod incelemesi + `test_rep_yok` |
| G6 | Sohbet oyuncu adına karar vermez, söz veremez, borçlanamaz; her bağlayıcı karar bir seçimdir. Hane talimatı yalnız kendi sınırında uygulanır. | `test_sohbet_karar_vermez` (dilim 4) |
| G7 | Mağdurun hafızası: bir olayın doğrudan mağduru, faili tanıyabildiyse, failin sonraki teklifine (iş, borç, kefalet, ortaklık) kendi inancına göre cevap verir. Anlatım ve karar aynı inanç kaydından okur. Olayın kendi zarı ana akışı kaydırmaz. | `test_magdur_ikiz_tohum` (iş için; borç ve kefalet dilim 4) |
| G8 | Her hareketin kimliği ve neden kodu vardır; gün sonu hesabı defterden türetilir; açıklanmayan pul ve mal sıfırdır. Hane, işletme ve kurum kasaları dahil. Her hareket, ilgili hanenin gördüğü hesapta tam bir kez yer alır; gösterilmeyen hareket sıfırdır (K-0015). | `test_her_hareketin_nedeni_var` + `test_gun_sonu_hesabi_defterden` + `test_gorunum_defter_birebir` (dilim 4) |
| G9 | Görünen = gerçek: teklif bir nesnedir (kimlik, fiyat, miktar, asgari miktar, son geçerlilik anı). Kabul edilen nesne aynen icra edilir; koşul değişirse teklif düşer ve söylenir; para yetmezse karşılanabilen en büyük miktar satılır. | `test_teklif_nesnesi` |
| G10 | Mekân tutarlılığı: her niyet ve işçi pazarı `yapabilir_mi`'den geçer; bulunmayan karşı tarafla işlem ve kapalı kapıdan geçiş sıfırdır; kapılar kapanınca dışarıdaki dışarıda kalır. | `test_mekan_tutarliligi` |
| G11 | Bilgi sınırı: her aktör yalnız kendi görünümünden karar verir. Görünümdeki her bilgi bir kaynak ve bir öğrenme anı taşır; öğrenme anı olayın anından önce olamaz. Söylenti ayrı bir türdür ve yanlış olabilir (K-0015). Aktörün kendi durumu (kesesi, evi, işi, yeri) ve herkesin bildiği gün düzeni kamusaldır; görünümün geri kalan her alanı kaynaklı bir bilgiden gelir (K-0024). Anlatım da bu sınıra uyar: karakterin öğrenmediği gizli nedeni açıklayamaz; gözlenen davranış ile gerçek neden ayrıdır (K-0016). | `test_bilgi_kaynagi_ve_zamani` + `test_gorunumde_kanalsiz_bilgi_yok` (dilim 3) + `test_anlatim_bilinmeyen_nedeni_aciklamaz` (dilim 4) + `test_gorunum_alanlari_sinifli` |
| G12 | Geçici olayların yaşam döngüsü: cevap isteyen her olay bir başlangıç ve bir son an taşır. Muhatap cevap veremezse (uyku, başka yer) dünya durmaz; başka biri çözebilir ya da olay düşer. Çözülmüş olay ikinci kez sonuç vermez (K-0016, Codex). | `test_suresi_dolan_olay_tekrar_cozulmez` + `test_baska_aktor_olayi_cozebilir` + `test_uyuyan_aktor_dunyayi_durdurmaz` (dilim 4) |

## D. Dünyanın bütünlüğü

| No | Kural | Denetim |
|---|---|---|
| D1 | Aynı sürüm + tohum + niyet akışı = aynı durum izi. N adım + kaydet + yükle + M adım, N+M kesintisiz koşuyla aynı izi verir; iz zar durumunu kapsar. | `test_kaydet_yukle_ayni_iz` |
| D2 | Kayıt şeması sürümlüdür; bilinmeyen sürüm reddedilir. Her sürüm artışı bir göç adımı ister; eski kayıt örnekleri (`testler/veri/`) her zaman yüklenebilir. | `test_bilinmeyen_surum_reddedilir` + `test_eski_kayit_goc_eder` |
| D3 | Yetki: aktör yalnız kendi hanesi ya da işletmesi adına, yalnız katalogdaki eylemlerle niyet verir. Vekâlet ve ortaklık payı dilim 4'te. | `test_yetki_yalniz_kendi_hanesi` |
| D4 | İşlem bütünlüğü: başarısız işlem yarım para, mal ya da hak aktarımı bırakmaz. Hiçbir alacak kalanından fazla tahsil edilmez; rehin mahsup edilir, fazlası döner; borç kapanınca güvence serbest kalır (K-0015). | `test_islem_butunlugu` + `test_rehin_mahsup_ve_fazla_iadesi` (dilim 4) |
| D5 | Kapasite: bir kişi aynı anda iki yerde olamaz; aynı mal iki alıcıya satılamaz; bir fırın pişirdiğinden fazlasını satamaz. Araç kapasitesi dilim 3'te. | `test_kapasite` |
| D6 | Nedensel zaman sırası: bir olayın ekonomik, fiziksel ya da bilgi sonucu gerçekleşme anından önce kullanılamaz; defter ve mal hareketleri anlarına göre sırayla işlenir; aynı andaki işlemlerin sırası belirli ve açıktır (K-0015, Codex). | `test_defter_zaman_sirasi` + `test_gelecek_gelir_sabahtan_harcanamaz` + `test_ayni_anda_is_ve_uretim_yok` (dilim 3) |
| D7 | Kişi sürekliliği: kişinin kimliği tekildir ve devredilmez; ölü kişi eylem yapamaz, yeni yükümlülük altına giremez; terekesi tasfiye edilene kadar tereke adına dava sürer (K-0015). | `test_olu_kisi_eylem_yapamaz` (dilim 3) |
| E1 | Para pompası yok: kredi durumdan türer; dış dünyaya dokunmayan hiçbir kapalı al-sat ya da borç döngüsü toplam serveti artırmaz. Keyfî işlem sayısı sınırı konmaz. | `test_para_pompasi_yok` |

## E. Ölçüm: hiçbir şey hisle onaylanmaz

| No | Kural | Denetim |
|---|---|---|
| O1 | Denge kararları en az 200 koşuyla verilir. Oranlar kota değil bozukluk bandıdır: bir parametre bandın içine girsin diye ayarlanmaz; uç bant dışı CI'da kırmızı, arası inceleme başlatır ve kök neden karar dosyasına yazılır. | `test_esikler_tek_dosyada` + ölçüm çıktısı karar dosyasında |
| O2 | Yapay zekâ oyuncu raporu tek başına ölçü değildir. Dilim 2'den itibaren ölçülür: gün başına gerçek karar sayısı, rutinin baskın olduğu gün oranı; dilim 4'ten itibaren yeni şablon ve tekrar oranı. | Ölçüm aracı (dilim 2) |
| O3 | Her dilimin "bitti" ölçütü `MIMARI.md`'de yazılıdır; ölçüt geçmeden sonraki dilime geçilmez. | Karar dosyası + CI + S7 |
| O4 | Bütün eşikler tek dosyada (`esikler.toml`); bu dosyadaki her değişiklik karar numarası ister. | CI: `araclar/commit_denetimi.py` |
| O5 | Test sayısı azalamaz; azalıyorsa karar numarası gerekir. | CI: `araclar/commit_denetimi.py` |

## F. Yapay zekâlarla çalışma: en iyi araç, ölçülerek seçilir

| No | Kural | Denetim |
|---|---|---|
| Y1 | Hiçbir yapay zekânın ve tasarımcının sözü doğru kabul edilmez. Her öneri: mantıklıysa geliştirilir, mantıksızsa itiraz edilir. Pohpohlama yok. | Karar dosyasında "İtirazlar" zorunlu (S2) |
| Y2 | Bir işi hangi yapay zekânın yapacağına alışkanlık değil sonuç karar verir. Şüphede aynı iş iki yapay zekâya verilir; ikisinin çıktısı aynı testlerden ve ölçümlerden geçirilir; kazanan birleştirilir. | Karar dosyasında "Seçenekler" bölümüne karşılaştırma yazılır |
| Y3 | Hangi yapay zekâ yazarsa yazsın kod aynı kapılardan geçer. Hiçbir yapay zekâ kapıyı atlayamaz, testi silemez, eşiği gevşetemez; bunlar ancak bir kararla olur. | CI + S1 |
| Y4 | Bir yapay zekâ başka birinin denetimi olmadan kendi işini onaylayamaz. Büyük kararlar en az bir başka yapay zekâya denetletilir. | Karar dosyası "İtirazlar" |
| Y5 | Hiçbir yapay zekâ şifre, anahtar ya da kimlik bilgisi girmez ve depoya koymaz. | `test_gizli_bilgi_yok` |


## G. Parametreler ve hayatın gerçekliği (K-0008)

Bu oyun 100 yıl sürecek. Uzun soluklu simülasyonları kod değil, kimsenin neden o değerde olduğunu hatırlamadığı sayılar bozar.

| No | Kural | Denetim |
|---|---|---|
| P1 | Kural modüllerinde (`cekirdek/`, `motorlar/`) 0 ve 1 dışında çıplak sayı yoktur. Ayarlanabilir her sayı `cekirdek/parametreler.py` sicilindedir; birim tanımları ve algoritma sabitleri orada YAPISAL olarak adlandırılır. | `test_cekirdekte_ciplak_sayi_yok` |
| P2 | Her parametrenin kimliği vardır: birim, izinli aralık, kaynak (`tarih` / `olcum` / `tahmin` / `tasarim`), açıklama. `tarih` bir esere ve sayfaya, `olcum` bir karar dosyasına atıf yapar. Dayanağı olmayan sayı açıkça `tahmin` yazılır. | `test_parametre_kimlikleri_tam` |
| P3 | Tanımlı ama okunmayan parametre yoktur. | `test_parametre_kullaniliyor` |
| P4 | Parametre kümesi değişmezdir. Bilinmeyen ad, aralık dışı değer ve yanlış tip reddedilir. Varsayılan değer değişikliği bir karardır (S1). | `test_parametre_dogrulama` |
| P5 | Bir dünya bir parametre kümesiyle kurulur; değişen değerler kayda girer, yükleme aynı izi sürdürür. Her parametre değişikliği öncesi ve sonrası duyarlılık ölçümüyle karar dosyasına yazılır; hiçbir şeyi oynatmayan parametre "etkisiz" işaretlenir ve ya silinir ya da beklediği motor yazılır. | `test_parametre_etkili_ve_kayitta` + `araclar/duyarlilik.py` raporu |
| P6 | 100 yıl boyunca bir parametre ancak tarih kaydıyla değişir (dönem değeri: kıtlık, savaş, yol kesilmesi). Elle "denge ayarı" dönem değeri değildir. | `test_donem_parametresi_tarihten_gelir` (dilim 6) |
| H1 | Hayatın gerçekliği ölçülür, hissedilmez. Uzun koşuda şu bantlar `esikler.toml`'da tutulur: yükselme (hamaldan dükkân sahipliğine geçiş küçük ama sıfır değil), düşme (iflas, borç batağı, esaret), servetin kuşaklar içinde el değiştirmesi, kıtlığın yoksulu daha çok vurması. Bir parametre ya da motor değişikliği bandın dışına çıkarsa kırmızıdır. | `test_gerceklik_bantlari` (dilim 8) |

---

Kural eklemek kolaydır; asıl iş denetimini yazmaktır. Henüz yazılmamış denetimler `xfail(strict=True, reason="dilim N")` olarak durur (S7); ilgili dilim kapanmadan kapanamaz.

Son değişiklik: K-0008 (parametre sicili, hayatın gerçekliği, kayıt göçü).
