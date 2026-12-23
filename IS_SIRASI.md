# Yapılacak iş sırası

Son güncelleme: 2026-12-21, K-0026: "Kayseri'de Bir Hafta" ve katalog. Önceki güncellemeler: K-0015 (1a–1d), K-0016 (1e, 4b ve ekler), K-0024 (Codex denetimi düzeltmeleri). Kaynak: `UZLASMALAR.md` ve tartışma tutanakları.

Sıra şu ilkeyle kuruldu:
1. Önce 100 yılı kıracak olan.
2. Sonra mevcut koda oturan en küçük adım.
3. Sonra büyük motorlar.

Her adım önce kırmızı testle başlar. Çekirdeğe dokunan her adım bir karar dosyası ister.

## K-0026: "Kayseri'de Bir Hafta" (21 Aralık 2026, tasarımcı onayıyla, yürürlükte)

**Başarı tanımı (Codex):** Oyuncu yedinci gün kendiliğinden şunu diyebilmeli: "Yarın önce Vartan'ı bulmam lazım. Söz verdiği deriyi getirmezse siparişi yetiştiremem."

**Genişleme kuralı (M9):** Yeni meslek, mal, bina ya da ihtiyaç kod dalı değil, katalog kaydıdır.

| # | İş | Ölçüt | Kaynak |
|---|---|---|---|
| H0 | **Katalog:** meslek, mal, ihtiyaç katmanı, bina/konut ve eylem `cekirdek/katalog.py` içinde veri. 40 meslek dalı genel mekanizmalara taşınır. Aynı tohum aynı iz | `test_cekirdekte_meslek_dali_yok`, `test_yeni_meslek_kodsuz_eklenir` (seyyar satıcı) | Tasarımcı, K-0026 |
| H1 | **Metin arayüzü:** durum, konum, bilinen kişiler, katalogdan kullanılabilir eylemler, verilmiş sözler, günlük hesap, her eylemin sonucu ve başarısızlık nedeni. İnsan ve her yapay zekâ aracısız oynar | Beş meslekten biriyle yardımsız 7 gün; para nereden geldi açıklanabilir | Codex, Fable |
| H2 | **İsteyen bot:** planlayıcı sabit çizelge yerine ihtiyaç → çıkar → ilişki → bilgi → risk sırasıyla karar verir. İhtiyaç katmanları (ekmek, katık, yakacak, barınma, giysi, itibar/lüks) ve uzun hedef. Asgari işletme muhasebesi | `test_ihtiyac_katmanlari_servetle_genisler`, `test_servet_ve_firsat_maliyeti_eylem_dagilimi` | Beşi |
| H3 | **Söz ve yükümlülük + kişiyi bulmak + ince hukuk:** gündelik sözü, borç, vade, mühlet, kefil; muhtesip, kadı, subaşı yalnız bunların üstünde. Hırsızlık, dara düşen hanenin seçeneği | `test_gundelik_karsilikli_yukumluluk`, `test_kisi_sorulur_cevap_kaynakli_ve_yanilabilir`, `test_emanet_vade_temerrut` | Codex, Fable, Gemini |
| H4 | **Saraç zinciri:** deri, sipariş, müşteri, sabit gider, hastalıkta yerine bakan | Saraç bir haftayı kârla, zararla ya da borçla bitirir; her sonuç işlemle açıklanır | Codex |
| H5 | **Hafta testi:** tek mahallede 7 gün, en az 5 türde durumdan doğan karar. İnsan ve en az bir başka yapay zekâ oynar | `test_hafta_testi` | Fable, Codex |
| H6 | **Kaba 100 yıl iskeleti:** doğum, ölüm, miras, hane kurma ve bölünme, konut (kapasite, kira, büyütme, sur içi arsa sınırı, varoş). Hane bileşimi çeşitli (dul, bekâr, yaşlı, geniş aile) | `test_konut_buyutulur_ve_kira_dogar`; 100 yılda defter ve kimlik kırılmaz | Codex, Fable |

**K-0028 (21 Aralık 2026, tasarım kabul):** Codex ve Kimi bağımsız taslak, Fable/Gemini/AI Studio itiraz. İskelet Codex'ten. Sekiz başlangıç hayatı, bu dilimde: ilk halka Hamal Hasan, Saraç Vartan, Köylü İlyas, Dul Hatice (genel mekanizmalar bunlarla); ikinci halka Fırıncı Yusuf, Değirmenci Yakub, Tüccar Meryem, Debbağ Mihran (yalnız katalog). Önce mekanizma başına ayrı zar. Ölçütler: `testler/test_k0028_bekleyen.py`; "kendiliğinden plan" insan deneyi (tutanak). H5 sekizi hazır olmadan başlamaz.

**K-0028 uygulaması (21 Aralık 2026):** ayrı zar ✅, yükümlülük/emanet/üretim partisi/onarım/bakım/kredi ✅, sekiz hayat ✅, isteyen bot (vadesi gelen söz) ✅, metin arayüzü ve ortak dünya (`/hafta`) ✅. Sırada: prototipten kefillik, pazarlık, bulunan kese ve şahitlik, misafir; Hasan'ın sözü (konut ve kira, H6); `test_acik_yukumluluk_yarinki_niyeti_belirler`; insan deneyi (hafta testi tutanağı).

**Ertelenenler:** mudarebe, açılış keseleri, 200 koşuluk kış inceliği, inşaat simülasyonu (konut büyütme dışında), çok oyunculu, görsel. Hepsi H5'ten sonra.

**İleride (oyuncu kabulünde düşünülecek, tasarımcı 2026-12-22): nüfus, fırın ve değirmen dengesi.** Bugünkü 40 hane
gerçek Kayseri'nin ölçeklenmiş bir dilimi: 16 hamal, 9 zanaat, 4 fırın (≈ 10 haneye 1), 2 değirmen (≈ 20 haneye 1),
4 zengin, 5 katalog hayatı. Hepsi "tasarım" kaynaklı; gerçek oranlar araştırılmadı (K-0005).
- **Oran tablosu:** meslek başına "100 hanede kaç" oranı katalogda veri olarak durur. Sayı değil oran büyür; şehir
  büyüdükçe dağılım korunur.
- **Kapasite dengesi, yalnız sayı değil:** fırınların günlük pişirme kapasitesi ≥ şehrin ekmek ihtiyacı × tampon;
  değirmenlerin öğütme kapasitesi (mevsimle, su azalınca düşer) ≥ fırınların un ihtiyacı. Denge sayıyla değil
  kapasiteyle ölçülür.
- **Oyuncu kabulü:** yeni oyuncu ya (a) açığı en büyük meslekten seçer, ya da (b) seçtiği meslekteki bir bot hanenin
  yerine geçer (bot emekliye ayrılır, dağılım bozulmaz). Hiçbir meslek oyuncu yüzünden tekele dönmez (K-0029: tek nokta yok).
- **Kendiliğinden giriş:** talep defteri bir meslekte süreğen açık gösterirse (ör. un) bir bot ya da oyuncu yeni işletme
  kurmaya "uyanır": sermaye, izin, yer ve zaman ister (değirmen: su hakkı, taş, usta). Tarihsel mekanizma araştırılacak.
- **Ölçüm:** her büyüme adımında 10 yıllık sakin/kıtlık karşılaştırması, aynı tohum.
- **Sürekli oyuncu kabulü ve gelmeyen oyuncu (tasarımcı 2026-12-22):** sunucu her zaman yeni oyuncu alır; gelmeyen
  oyuncunun hanesi dünyanın kendi olaylarıyla çözülür. Taslak yaşam döngüsü:
  - kısa yokluk (günler): **kâhya/vekil** aynı komutlarla temkinli oynar (borcunu öder, ekmeğini alır, yeni söz vermez);
  - uzun yokluk (haftalar): **devir**. Hane yeni gelen oyuncuya akraba, varis, damat ya da çırak olarak geçer; kese, borç,
    söz ve ün onunla birlikte devredilir (kayıt ve defter kırılmaz);
  - ya da **göç**: hane malını satıp şehirden çıkar; boşalan yer oran tablosuna göre doldurulur;
  - yeni oyuncu üç yoldan gelir: **göçmen** (handa, küçük keseyle), **devralan** (açık bir haneye), **nüfus artışı**
    (hane bölünmesi, evlenme; K-0026 H6 iskeleti).
  - Hiçbir yol oran tablosunu ve "tek nokta yok" ilkesini bozmaz.

**Revizyon haftası (22 Aralık 2026, tasarımcı kabul):** `raporlar/2026-12-22-revizyon-plani-ve-mimari.md` 11 madde, sırayla.
1–3 (kayıt sözleşmesi, sessiz başarısızlık yasağı, korunum) → K-0031. Mal kataloğundan önce: **1211 Kayseri çarşısında
hangi mallar satılıyordu** birincil kaynakla araştırılır, AI Studio denetler (tasarımcı, K-0005); o zamana dek mallar "tasarım".

**Katalogla eklenecek örnekler (H0 sonrası, kayıt + gerekiyorsa genel mekanizma):** seyyar satıcı, asker (kale gündeliği), yapı ustası, kasap, oduncu, kervancı, hekim, attar.

## Eski iş sırası (K-0014 … K-0025; geçmiş kayıt olarak durur, yukarıdaki sıra geçerlidir)

| # | İş | Kim önerdi | Ölçüt (test ya da ölçüm) | Dilim |
|---|---|---|---|---|
| 1 | **Bilgi sınırı anayasaya:** planlayıcı yalnız kendi görünümünden karar verir. S7 sanılıyordu, yazılı değildi | Codex | `KURALLAR.md`'de yeni kural ve onu zorlayan test | — |
| 1a | ✅ **D6 nedensel zaman sırası (K-0017, bitti):** ham alım, üretim ve dış alımlar günün turları içinde, kendi anında işlenir; hareketler anlarına göre sıralı | Codex (K-0015) | `test_defter_zaman_sirasi`, `test_gelecek_gelir_sabahtan_harcanamaz`, `test_ayni_anda_is_ve_uretim_yok` | 3 |
| 1b | ✅ **G11 bilgi sınırı (K-0020, bitti):** her bilgi kaynaklı ve anlı; kapı bilgisi herkese anında düşmez | Dördü (K-0015) | `test_bilgi_kaynagi_ve_zamani`, `test_gorunumde_kanalsiz_bilgi_yok` | 3 |
| 1c | ✅ **Ekmek yaşı ve fire (K-0019, bitti):** artan ekmeğin yarısı her gece silinmez; bayatlama değer düşürür, küf mevsime bağlı | Dördü (K-0015) | `test_ekmek_parti_yasi_ve_fire` | 3 |
| 1d | ✅ **Kişi nesnesi, asgari (K-0021, bitti; haneye bağlama iş 3'te):** kimlik, doğum anı, çalışabilirlik; D7 | Fable, Gemini, Codex (K-0015) | `test_olu_kisi_eylem_yapamaz` | 3 |
| 1e | ✅ **Katık mutabakatı (K-0018, bitti):** başlangıç + alınan − tüketilen − kayıp = kapanış; her satış teklif nesnesinden; görünüm katığı içerir; stoklama mümkün | Fable, Codex (K-0016) | `test_katik_alim_tuketim_mutabakati`, `test_her_satis_teklif_nesnesinden` | 3 |
| 2 | ✅ **Kış ölçümü (bitti, raporlar/2026-12-21-kis-olcumu.md):** aynı tohumlarla 10 yıl, dört kol: mevcut düzen, haneden ikinci kazanç, veresiye, yazdan kışlık ihtiyat. Ölçülenler: kış açlığı, borç, kış başı birikim, reel ücret, servet dağılımı | Fable (üç kol), Codex (dördüncü kol), Claude (kök neden) | Rapor; karar ölçüme göre | 3 |
| 3a | ✅ **Kişiyi haneye bağlamak (K-0025, bitti) (Codex'in en küçük adımı, K-0024):** hane büyüklüğü üye listesinden türer; kişide doğum anı, hane, çalışabilirlik, günlük emek süresi, beslenme katsayısı (tahmin). Evlilik, gebelik, hastalık sonra | Codex | `test_hane_buyuklugu_uyelerden_turer`, `test_cocuk_yetiskin_kadar_tuketmez`, `test_olu_uyenin_emegi_ve_tuketimi_duser` | 3 |
| 3b | 🟡 **Kış ölçütü: dayanma oranı (K-0025; kalabalık hane bulgusu açık)** (beklenen net gelir ÷ zorunlu geçim gideri, dönem öncesi gözlemden); yanında kış başı birikim, gelir dalgalanması, en uzun gelirsiz süre. Keşif 20 tohum, karar 200 koşu (O1); tohum düzeyinde kümelenmiş aralık | Fable, Codex (K-0024) | `test_kis_aclik_beklenen_net_gecim_orani` | 3 |
| 3 | 🟡 **Hanenin emek arzı (K-0022, ilk adım: kalabalık hanede ev emeği; Codex'in oran ölçütü beklemede)** çalışabilir kişi sayısından türer: karısı ip eğirir, büyük oğlu çıraktır | Claude ölçümü (7 boğaz, tek kazanç) | `test_hane_emek_arzi_kisi_sayisindan`, `test_kis_aclik_calisan_bagimli_orani` (K-0015: Codex'in ölçütü) | 3 |
| 4 | **Yükümlülük nesnesi**, ilk örneği **gündelik sözü** (sabah tutma, akşam ödeme). Türler: para, mal, emanet, hizmet. Kalan miktar tutulur. Temerrüt saatten doğar; mazeret ve kusur ayrı. Alacaklı ancak haberle ya da kendi görerek öğrenir | Claude; Fable (tür ayrımı), Codex (hizmet, iki yön, ilk adım), AI Studio (kalan miktar) | `test_gundelik_karsilikli_yukumluluk` | 4 |
| 4b | **Kişiyi sormak ve bulmak:** son görüldüğü yer, işyeri, mahalle, yakınları; cevap kaynaklı ve yanılabilir (G11); zaman harcar. Borç tahsili, emanet, kefil, şahit, barışma hepsi buna bağlı | Codex (öne al), Fable (sorgu değil soru), Gemini, AI Studio (K-0016) | `test_kisi_sorulur_cevap_kaynakli_ve_yanilabilir` | 4 |
| 5 | **Emanet ve senet** (tasarımcının vakası). Zilyet ile malik ayrı; emanetçi satamaz; emanet onun haczine girmez; vade + 1 saatte temerrüt; üçüncü hane bilmez | Fable, Gemini, Codex | `test_emanet_vade_temerrut` | 4 |
| 6 | **Tek karşı teklif**, fiyat ve vade üstünde ("8 saatte 40 pul, yarın sabaha 25"). Gündelik, taşıma, toptan; tezgâh ekmeği hariç. Botlar da kullanır | Dördü de; vade Codex'ten | `test_karsi_teklif_fiyat_ve_vade` | 4 |
| 7 | **Veresiye ve karz; kefil.** Kefil onaysız yazılmaz, ödeyince rücu doğar; aynı alacak iki kez tahsil edilmez. İlk tepkiler: bekle, iste, mühlet, kısmi ödeme, ibra | AI Studio (onay, rücu), Codex (çift tahsil, tepkiler), Fable | `test_kefil_onay_ve_rucu` | 4 |
| 8 | **Nakit ile alacak ayrı izlenir:** tahsil oranı, borç yaşı, kredi alamayan hane oranı. A→B→C→A zinciri herkesi kâğıt üstünde zengin, gerçekte parasız bırakmasın | Codex, Fable | `esikler.toml` bantları | 4 → 9 |
| 9 | **Dilim 3b:** ambar ve hasat; köyün mevsimlik arz stoğu (köy artık sınırsız mal kuyusu değil); ihtikârın maliyeti | AI Studio, Codex, Fable | Hasat şoku dışarıdan verilmez, hasattan doğar; `test_sok_sonumlenir_ve_geri_doner` ölçütü yeniden yazılır | 3 |
| 10 | **İşletme muhasebesi ve modeli (en öncelikli ekonomik madde):** hane ve işletme hesabı ayrı; satılan malın maliyeti; satışsız günde de sabit gider (kira, sözleşmeli); kullanıma bağlı aşınma; kaynaklı vergi. Nakit, kâr, servet ayrı ölçülür. Ürün ve işçi kararı işletmeden; planlayıcı etiketten değil getiri ve fırsat maliyetinden seçer (T18). Yük hayvanı canlı: yem, yorgunluk, ölüm (T19). Yeni dükkân ve devralma; batanın dükkânı el değiştirir (AI Studio) | Codex (sıra), Fable, AI Studio, tasarımcı (T18, T19, T22) | `test_isletme_kar_zarar_ve_nakit`, `test_servet_ve_firsat_maliyeti_eylem_dagilimi`, `test_yuk_hayvani_kapasite_ve_yem` | 4 |
| 11 | **Mudarebe** (emek ve sermaye ortaklığı): sermaye ayrı hesap, garantili getiri yok, zarar sermayedarda. Parasız hamalın yükseliş yolu. Şirket ondan sonra | Fable, Codex, Gemini | Zarar eden girişimde hayalî kâr dağıtılmaz | 4 |
| 12 | **Açılış keseleri** yeni dengeye. Eksik harcamalar (kira, giysi, vergi) eklenip kış düzelince yapılır | AI Studio (sıra), Fable (ölçüt) | `test_para_stogu_uzun_kosu` | 4 |
| 13 | **Hukuk:** kadı hükmeder, subaşı icra eder, muhtesip çarşıya bakar; tanıklık. "Zor kullanma", gasp (alacağı aşan haraç) ayrı fiil; yaralanma iş imkânını değiştirir, keseden para silmez | Dördü de; AI Studio (hüküm/icra), Codex (yaralanma) | Görmediği olaya tepki 0 | 5 |
| 14 | **Sönme:** husumet ve inanç zamanla ve kuşakla söner; ibra, sulh | Fable, Gemini, AI Studio | 100 yılda ağ kilitlenmez | 5 → 8 |
| 15 | **Ölüm ve miras:** borç terekeden önce ödenir; açık yükümlülükler tasfiye edilir; kısas, diyet, af bir yükümlülük olarak; borç yüzünden kölelik yok (H1'deki "esaret" borca bağlanmaz) | Fable, Gemini | Defter korunumu hane silinince bozulmaz | 8 |

## K-0015'ten diğer maddelere eklenenler
- **Madde 3 (emek arzı):** aile üyeleri kendi ihtiyacı, emeği ve önceliğiyle aktör olur; "karın 'su gelecek' der" böyle doğar (T17, Codex). Tek mutluluk sayısı yok.
- **Madde 4 (yükümlülük):** kararlar serbest nakit üzerinden (kese eksi yaklaşan vadeler) verilir (T12). Rutin bağlayıcı seçimde, tehlikede ve süreli fırsatta kesilir (T14: `test_rutin_karar_gerektiginde_durur`).
- **Madde 6 (pazarlık):** sepet de bir teklif nesnesidir (T2: `test_sepet_teklif_tahsilat_ayni`).
- **Madde 7 (kefil):** rehin mahsubu, fazlası döner (D4 eki: `test_rehin_mahsup_ve_fazla_iadesi`).
- **Madde 8 (ölçüm):** nakit, kâr ve servet ayrı; net varlık (nakit + stok + mülk − borç) (AI Studio); görünen hesap = defter (G8 eki: `test_gorunum_defter_birebir`).
- **Madde 9 (3b):** şok sönümü stok yenilenmesi ve mevsimle (T10, Codex).
- **Madde 13 (hukuk):** fırsat sinyali kanaldan, ret mümkün, söylenti yanlış olabilir (T20). Başlangıç ilişkileri komşuluk, akrabalık, iş ve sözleşmeden (T5). Topluluk farkı kaynaklı kurum kuralıyla (T16).
- **Madde 15 (ölüm, miras):** ebeveyn yaşı bant, akrabalık kronolojisi değişmez (T4). Düşme yolları sınıf başına ölçülür, kota yok (T9). Tereke, mülk ve borç tasfiyesi (AI Studio).
- **Ölçüm bantları:** tekrar oranı (O2; olay kotası yok, T6). Servet büyümesi ve varlık fiyatının getiriye oranı (T8, kural değil).

## K-0016'dan eklenenler
- **Madde 10:**
  - İflas ödenemeyen yükümlülükten doğar, pişirememekten değil (Fable).
  - Son fırın ve değirmen koruması devralma kurulunca kalkar; bina kalır, başkası kiralar (Codex). Test: `test_son_firinci_iflas_edebilir_firin_devredilebilir`.
  - Hayvan pazarında alış-satış farkı; vekil ve emir (D3).
- **Madde 13:**
  - Asgari dava tutarı yok; küçük davayı dava açmanın maliyeti eler (zaman, kaynaklı harç).
  - Hükmedilen, tahsil edilen ve kalan alacak ayrı.
  - Tanığın hatırladığı kendi öğrenme kaydından gelir.
  - G12: geçici olaylar (test dilim 4).
- **Madde 14:** iyilik yapılana yazılır; küsün tavrı ancak haber ona ulaşınca değişir.
- **Kişi nesnesi:** taşınan kese, ev ve işletme kasası ayrı; yankesici yalnız taşınana erişir (`test_yankesici_yalniz_tasinan_paraya_erisir`).
- **Bant:** katığın sepetteki payı. Et, kaynaklı fiyat bulunana kadar ayrı mal değil.
- **Prototipe özgü:** 35 (düğmeler), 57 (ordugâh; ilke: bulunan mal sonlu stoktan), 11'in çift basımı.

## Yan işler (sırayı beklemez)
- **[prototip-hata] Grok bulguları:** açıklamasız kese değişimi, sonuçsuz kalan eylemler (bohça, peşinden koş, akşam alımı), Odun Pazarı'nda odun yok (`raporlar/2026-12-21-grok-oyun.md`).
- **Metin arayüzü:** herhangi bir yapay zekânın aracısız oynayabilmesi için çekirdeğe "durum / niyet" arayüzü (istemci sözleşmesinin ilk adımı).
- **Tarih doğrulaması:** Hanefi doktrini maddeleri ve Karatay vakfiyesi (Turan 1948) birincil metinden. O zamana kadar `tahmin` ya da `kiyas`.
- **Kapalı geçen günler özetle geçer:** zindan, esaret ve hastalık oyuncuyu gerçek zamanda kilitlemez (tasarımcının zindan gözlemi).
- **Narhta ağırlık standardı** (Codex, K-0009).
- **Katık kararı planlayıcıya** taşınır.
- **Y4:** her kararı AI Studio denetler. Metin her zaman yapıştırılır, URL'ye güvenilmez; cevap alıntıyla soru metnine karşı sınanır (K-0014 ve K-0015'te uydurdu).

## Fırıncı kendi işinin sahibi (K-0032, 22 Aralık) — revizyon sırasının önüne alındı
1. `fiyat` komutu ve kalem kalem devralma; ekranda ustanın hafızası (tarif, alış fiyatları, dünkü satış), öneri fiyatı yok.
2. `al un N`, `al odun N` (tam sayı alt birim), `pişir N`, `eve ayır N`; stok partisi, bozulma ve depo sınırı (tahmin).
3. Narhın kesmemesi ve iflasın borca bağlanması: önce 10 yıllık sakin/kıtlık ölçümü ve Codex'in dört senaryosu.
4. Muhtesip uyarısı (pişirmeyen fırın, narh ihlali, istifçilik) — hukuk kararıyla.
5. Sonra: ev ekmeği ve ücretli fırın.
Tarih araştırması paralel: Kayseri muhtesibi, narh, un mu buğday mı, unun dayanma süresi, ekmek ağırlığı.

## Muhtesip ve çarşı düzeni (K-0033, 23 Aralık) — A, B, C, D, E ve F'nin sultan kısmı kodlandı
A) K-0032 adım 1–2 → B) malın ağırlığı ve `tart` → C) makam, bot muhtesip, dosya, yalnız uyarı → D) şikâyet, para cezası, kadı,
haksız karar → E) rüşvet, hatır, sır ve temsilcinin asgari gözü → F) üç pazar, ihmal, gözcü, bozulabilen kadı ve sultanın kulağı → G) öbür hileler, huzur, kervan,
şehir kesesi → H) makama insan oyuncu.
Her dilim tek başına oynanır biter; insan deneyi geçmeden sonrakine geçilmez. Tarih çizgisi: K-0034.
**Yapıldı:** kapanan dükkânın devralınması (K-0036); K-0016'nın "son fırın koruması kalkar" maddesi de kapandı.
**Sıradaki:** (1) insan deneyi: Yusuf, Hatice, Hasan ve muhtesip koltuğuyla bir hafta; (2) hamalın kesesinde biriken para ve kira;
(3) huzurun kervana ve müşteriye etkisi, şehir kesesinin harcanması; (4) ev ve zanaat malının fiyatı da oynasın;
(5) zengin tüccarın kazancı ve saracın rakipsizliği.
**K-0038 ile yapıldı:** kazanç dengesi, un veremeyen değirmenin kapanması, günün alanlara bölünmesi, alan etiketli testler.
**K-0037 ile yapıldı:** narhı kadı ilan eder, iki pazar (çarşı ve han), gözcü, karışık un ve bayat, tehdit, uzlaştırma, makama insan.
