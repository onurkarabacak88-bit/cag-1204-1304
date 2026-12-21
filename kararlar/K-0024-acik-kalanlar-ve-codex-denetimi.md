# K-0024 · Açık kalanlar ve Codex'in K-0017…K-0023 denetimi

Tarih: 2026-12-21 · Durum: kabul (düzeltmeler); K-0022 askıda kalır

## Sorun
İki kaynak var.

**1) K-0023'ten açık kalanlar.** Fable denetiminde bulunmuş, düzeltilmemişti:
- Kapılar kapalıyken köyle alışveriş ve kervan gidiş-gelişi sürüyordu.
- Kanalsız bilgiler:
  - Fırıncı rakibin bugünkü fiyatını biliyordu.
  - Fırıncı başkalarının tercihini biliyordu.
  - Dokumacı hangi evde ip olduğunu biliyordu.
- G11'e göre görünümdeki her alanın kaynaklı olması gerekiyordu; kese ve takvim bunu karşılamıyordu.

**2) Codex'in denetimi (Y4).** Onay vermedi. Bulgularını bağımsız deneylerle gösterdi. Claude bunları yeniden ölçtü:

| Bulgu | Codex | Claude'un ölçümü |
|---|---|---|
| Aynı hamal aynı gün aynı ustadan üç gündelik alıyor | deney | Doğal koşuda 0. Çakışan niyet verilince mümkün; kodda engel yoktu → doğru |
| İşyerini terk eden işçinin üretimi işverenin yerine yazılıyor | deney | Kod okuması doğru |
| `carsi_kapanis=9` geçerli; gündelik işleme (10.00) bitmeden 08.00'de ödeniyor | deney | Kod okuması doğru |
| Kaydet-yükle para hareketlerini siliyor, durum izi değişmiyor | deney | 3.836 → 0, doğrulandı |
| Doğmamış kişi eylem yapabiliyor | deney | Doğrulandı |
| Ölüm tarihi geriye yazılabiliyor | deney | 10 → 8, doğrulandı |
| Kapalı kapıyı yalnız 'git' ile gelen görüyor; odun için giden görmüyor | deney | Kod okuması doğru |
| `test_bilgi_kaynagi_ve_zamani` sıfır bilgi kaydıyla geçiyor | sahte yeşil | Doğru |
| Kapı testi kapıya kimse gelmeden geçiyor | sahte yeşil | Doğru; sıkılaştırınca kırmızıya döndü |
| Ev emeği testi seçilen haneyi değil, şehirde herhangi bir ip eğirmeyi arıyor | sahte yeşil | Doğru |
| Küflü ekmek önce yeniyor, sonra küf denetleniyor | statik | Doğru |
| Biriken ham mal bir günde sınırsız işleniyor | statik | Doğru |
| Hane yarının ekmek parasını bütün fırınların en yüksek fiyatından ayırıyor (görmediği fiyatlar) | statik | Doğru |

## Seçenekler
**Kanalsız fiyat bilgisi için:**
- A) Dünkü gözlem.
- B) Satış geçmişi.
- C) Sorma eylemi.
- Codex'in itirazı: "Dünkü fiyatı kullan" tek başına çözüm değil; dün başka şehirde olan biri onu da bilemez.

**İşçi meselesi için:**
- (i) Tutulan işçinin bütün eylemlerini iş bitene dek durdurmak.
- (ii) Her şeyi serbest bırakıp yalnız ödeme anında yeri denetlemek.
- (iii) İş bitimine (işleme saati) kadar işçi işinin başındadır; ayrılmak işi bırakmaktır; evin ekmeğini evdeki biri alır.

## Karar
**Kapalı kapı.** `koy_yolu_acik()`: kapılar kapalıyken köyle hiçbir alışveriş olmaz.
- Kapsadığı alımlar: ham, un-buğday, odun, katık, yün ve köy alımı.
- Kervan gelip gidemez; ayrılış ertelenir.

**Kanalsız bilgi:**
- Rakip fiyatı dünkü ilandan okunur (`ilan_binde`, gün sonunda yazılır).
  - Bu A seçeneğidir, ama yalnız şehirde, tezgâhı her gün açık olan rakip için.
  - Codex'in itirazı haklı ve kabul edildi. Şehir dışına çıkan satıcı ilk kez dilim 4'te olacak; o zaman fiyat bir Bilgi kaydına bağlanır.
- Pay hesabı satış geçmişinden yapılır (B).
- Dokumacı ip eğiren evi çarşıda görerek öğrenir. Yalnız bildiği evden ip alır.
- Hane yarının ekmek parasını yalnız bulunduğu yerde gördüğü fırın tekliflerinden ayırır. Görmüyorsa olağan fiyattan ayırır.

**G11 sınıfları** (Codex önerdi, Claude uyguladı):
- **Kendi:** kese, ev, iş, yer. Görünüm alanları: `GORUNUM_KENDI`.
- **Kamusal:** gün düzeni, açık saatler. Görünüm alanları: `GORUNUM_KAMUSAL`.
- **Kaynaklı Bilgi:** `GORUNUM_BILGI`.
- Her görünüm alanı tam bir sınıfa girer.
- Codex'in uyarısı kayda geçti: uzaktaki kişinin evdeki keseyi ya da eşinin alışverişini bilmesi kendi sınıfı sayılmaz. Bu, kişi haneye bağlanınca ele alınacak.

**Emek (iii):**
- Bir işçi günde bir işe tutulur.
- Tutulan işçi iş bitene (işleme saati) dek ikinci bir iş yapmaz ("calisiyor").
- 'git' işi bırakmaktır.
- İşleme anında iş başında olmayana gündelik ödenmez ve onun üretimi olmaz.
- İşçi işverenin işyerine gider.
- Kalabalık hanede ekmeği evdeki biri alır. Tek kişilik hanede alışveriş iş bitimine kalır.
- Gündelik asla işleme saatinden önce ödenmez. Çarşı erken kapanırsa sofradan önce ödenir.

**Kapasite:** `usta_gunluk_isleme` (1 adet/gün, tasarım). Biriken ham bir günde işlenemez. P6 → P7.

**Kayıt:**
- Para hareketleri ve kimlik sayacı kayda girer (KAYIT_SURUMU 11, göç `_goc_10_11`).
- Hareket kimliği listenin uzunluğundan değil sayaçtan gelir.

**Kişi:**
- Yaşam aralığı doğum dahil, ölüm hariç.
- Ölüm bir kez yazılır.

**Küf:**
- Küf yaşına gelmiş ekmek sofradan önce ayıklanır.
- `ev_ekmegi` yalnız bu akşam yenebilecek ekmeği sayar. Bu yapılmayınca fırıncı ailesine ekmek ayırmayı unutup aç kalıyordu (`test_haksiz_aclik_yok` yakaladı).

**Sahte yeşiller:**
- Bilgi testi en az bir kayıt ve bir 'gordu' ister.
- Kapı testi kapıya en az bir kişiyi zorla getirir ve 0 < gören < herkes ister.
- Ev emeği testi seçilen hanenin kendi yün alımını ve kendi ip partisini arar.

## Neden
- Hepsi D5, D6, G8, G10, G11 ve D7'nin açık ihlali. Sayıların çoğu deneyle doğrulandı.
- (i) seçilmedi: hamal işteyken evin ekmeği alınamazdı; erken kapanan çarşıda bu haksız açlık üretti (`test_haksiz_aclik_her_gecerli_parametrede`, carsi_kapanis=10 → 64 haksız aç gün).
- (ii) seçilmedi: işten sonra ekmek almaya giden işçi cezalanırdı.

## Ölçüt
Yeni testler:
- `test_kapali_kapidan_koy_ve_kervan_gecmez`
- `test_gorunum_alanlari_sinifli`
- `test_dokumaci_yalniz_bildigi_evden_ip_alir`
- `test_ayni_isci_cakisan_gundelik_alamaz`
- `test_isveren_ve_isci_konumlari_ayri_dogrulanir`
- `test_erken_kapanista_is_bitmeden_gundelik_yok`
- `test_birikmis_ham_mal_gunluk_kapasiteyi_asamaz`
- `test_kayit_sonrasi_hareket_kimligi_devam_eder`
- `test_kuf_esigindeki_ekmek_sofraya_giremez`
- `test_ayni_engel_ayni_gozlemi_uretir`
- `test_dogmamis_kisi_eylem_ve_borc_alamaz`
- `test_olum_ani_geriye_ve_ileriye_yazilamaz`

Sıkılaştırılan testler:
- `test_bilgi_kaynagi_ve_zamani`
- `test_gorunumde_kanalsiz_bilgi_yok`
- `test_hane_emek_arzi_kisi_sayisindan`

Ekonomi değiştiği için 10 yıllık ölçüm de yapıldı: 20 tohum, E kolu. Sonuç `raporlar/2026-12-21-kis-olcumu.md` K-0024 ekinde.

## İtirazlar
- **Codex (rakip fiyatı):** "Dünkü fiyat" bilginin erişilebilir olduğunu göstermez. Cevap: kabul. Şimdilik yalnız şehirde, her gün açık tezgâh için geçerli. Satıcı şehirden çıkınca Bilgi kaydı gerekecek (dilim 4).
- **Codex (zaman denetimi):** `zaman_sirasi_denetle` yalnız sırayı ölçüyor, nedenselliği ölçmüyor. Cevap: kabul. Bu turda nedensellik ayrı testlerle sınanıyor (gündelik ≥ işleme, işçi iş başında). Her sonucun önkoşul olayına bağlanması (`test_ekonomik_sonuc_onkosulundan_once_olamaz`) yükümlülük motoruyla, iş 4'te.
- **Codex (kış ölçütü):** 20 tohum keşif içindir, denge kararı O1 gereği 200 koşu ister. Güven aralığı tohum düzeyinde kümelenmeli. Kış ölçüm aracı 365 günlük yıl ile 360 günlük takvimi karıştırıyor. Veri olmayan grup 0 değil "gözlem yok" sayılmalı. Cevap: kabul, açık iş olarak IS_SIRASI'na yazıldı. K-0022 askıda kalır.
- **Claude → Codex:** "Üç gündelik" deneyi bot davranışında görülmüyor (20 günde 0). Hata yine de gerçek, çünkü oyuncu niyeti bunu yapabilir; G'nin "oyuncuya özel dal yok" kuralı gereği motor engellemeli.
