# K-0037 · Muhtesip tamamlanır: narh kadının, iki pazar, bütün hileler, gözcü, insan koltuğu

Tarih: 2026-12-23 · Durum: kabul (tasarımcı 23 Aralık 11:42: "sorunları tek tek düzelt"; K-0033'ün kalan maddeleri)

## Sorun
K-0033'ün gövdesi kodlandı ama fiyat denetiminin kalbi eski kaldı: `_muhtesip` işlevi köy buğdayını ve bütün fiyatları okuyup narhı aynı sabah kendisi koyuyor. Ne kadı ilan ediyor, ne muhtesip haber getiriyor. Oysa K-0033 "narh ancak kadının kıtlık ilanıyla gelir" diyor. Ayrıca muhtesip tek pazar geziyor, dört hileden ikisi yok, gözcü, tehdit, uzlaştırma ve insan koltuğu yok.

## Seçenekler
1. Olduğu gibi bırak: ekonomi güvenli, ama makam süs.
2. Narhı bütünüyle insana bırak: kadı uyursa şehir kıtlıkta tavansız kalır. Bu bir sonuçtur, hata değildir.
3. Kadı uyursa sistem devreye girsin: "hiçbir şey yapmayan sonucunu yaşar" ilkesini bozar.

## Karar
Seçenek 2.
1. **Narh zinciri.** Muhtesip gezdiği pazarda fiyatları ve buğdayın kaça geldiğini görür; `bildir` ile kadıya yazar. Kadı `narh ilan` ya da `narh ekmek <pul>` der, `narh kaldır` ile kaldırır. Süresi dolan narh kendiliğinden düşer. Kadı yalnız önüne gelen raporu bilir. Bot muhtesip ve bot kadı aynı komutları kullanır; bu yüzden narh artık bir iki gün gecikir.
2. **Bot satıcı narha uyar, ama hepsi değil.** Eğri huylu ve sıkışan satıcı uymaz; muhtesip yakalarsa dosya açar.
3. **İki pazar:** çarşı ve han. Un handa satılır (değirmencilerin yeri orası). K-0033'teki üçüncü pazar önerisi düştü: ayrı bir un pazarı mekânı ekonomiyi böler ama denetime yeni bir şey katmaz. İhmal her pazar için ayrı sayılır; bu, tasarımcının "diğer pazarlara gitmiyorsa" dediği şeydir.
4. **Karışık un:** `karıştır 20` una arpa katar; arpa ucuzdur, somun esmerleşir. `karıştır 20 açık` bunu söyleyerek satmaktır, suç değildir. Rengi herkes görür; oyun "karışık" demez, "esmerdi" der.
5. **Bayatı taze diye satmak:** dünkü ekmeği taze fiyatına yakın satan suçludur; belirgin ucuza veren değildir.
6. **Gözcü:** `gözcü <kişi> <pazar>`. Gündeliği muhtesibin kesesinden çıkar. Gözcü akşam yalnız o pazarda gördüğünü anlatır; borçlu olduğu ya da sus payı aldığı kişiyi söylemez.
7. **Tehdit:** esnaf dosyası için `tehdit <dosya>` der. Bot muhtesip ancak karşısındaki onun bir sırrını biliyorsa boyun eğer.
8. **Uzlaştırma:** `hüküm <dosya> uzlaştır <pul>`. Esnaf kusurunu kabul etmişse ve bir şikâyetçi varsa zarar doğrudan ona ödenir, ceza kesilmez.
9. **Olağan düzen hile yapmaz.** Eskiden hafif gramaj, dükkânın olağan düzeninin içindeydi; eğri huylu bir haneyi rutinle oynayan insan, vermediği bir karar yüzünden dosya yiyebilirdi. Artık hile (gramaj, karışım, narhı aşmak) botun açıkça verdiği geçici bir karardır; bot, sahibinin bilerek koyduğu karara dokunmaz.
10. **İnsan koltuğu:** sunucuda Muhtesip ve Kadı da birer oyuncu anahtarı alır. Anahtar kişiye aittir, makama değil: azledilen oyuncu kendi hanesiyle oynamayı sürdürür.
11. **Vekil düşer** (K-0033 madde 10). Gelmeyen muhtesip zaten uyarı ve azil yaşar; vekil bu sonucu yumuşatırdı.

## Neden
- Fiyat sınırının yalnız kıtlıkta ve kadının ilanıyla geldiği ikincil kaynaktan bilinir (İ. Selçuk s. 62). Una başka un karıştırma ve gözcü Şeyzerî'de geçer (Buckley s. 23, 34, 47–48). Rapor usulü, arpa fiyatı, gözcü ücreti ve oranlar **tasarımdır** (K-0035).
- Narhın gecikmesi gerçek bir sonuç doğurur: uyanık muhtesip şehri doyurur, uykucu muhtesip fırıncıyı zengin eder.

## Ölçüt
`test_narhi_yalniz_kadi_ilan_eder`, `test_rapor_yoksa_kadi_bilmez`, `test_uyuyan_kadi_narhsiz_kitlik`, `test_kadi_narhi_elle_koyar_ve_kaldirir`, `test_egri_satici_narha_uymaz_yakalanir`, `test_iki_pazar_ayri_ihmal`, `test_karisik_un_ucuz_esmer_ve_suc`, `test_acik_soylenen_karisim_suc_degil`, `test_bayat_taze_fiyatina_suc_ucuza_degil`, `test_gozcu_yalniz_gordugunu_soyler`, `test_tehdit_ancak_koz_varsa_isler`, `test_uzlastirma_zarari_dogrudan_oder`, `test_makam_koltuguna_insan_oturur`, `test_bot_sahibinin_kararina_dokunmaz`, `test_bot_muhtesip_iki_pazari_da_gezer`, `test_yeni_duzen_kayitta_yasar`, `test_esmer_ekmegin_sikayeti_yedigi_ustaya_gider`, `test_muhtesip_unu_pahaliya_satan_degirmeni_de_yazar`.
Kodlanmayan (beklemede: dilim 5): huzurun kervana ve müşteriye etkisi, şehir kesesinin harcanması.
Ekonomi: 10 yıl, aynı tohum, sakin ve kıtlık (raporlar/2026-12-23-muhtesip-tamam-olcum.md): açlık sakinde %8,48 → %7,68, kıtlıklıda %11,12 → %10,95 (üç tohum ortalaması).

## İtirazlar
- **Claude, kendine:** Narhın gecikmesi kıtlıkta açlığı artırabilir. Ölçülecek; bot zinciri çok yavaşsa eşik değil, muhtesibin gezi sıklığı düzeltilir.
- **Claude, tasarımcıya:** İnsan kadı ile insan muhtesip anlaşırsa şehir haraca bağlanabilir. Üç emniyet ve sultanın kulağı bunun içindir; ilk insan oyununda özellikle buna bakılmalı.
