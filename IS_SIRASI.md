# Yapılacak iş sırası

Son güncelleme: 2026-12-20 (K-0014). Kaynak: `UZLASMALAR.md` ve tartışma tutanakları.

Sıra şu ilkeyle kuruldu:
1. Önce 100 yılı kıracak olan.
2. Sonra mevcut koda oturan en küçük adım.
3. Sonra büyük motorlar.

Her adım önce kırmızı testle başlar. Çekirdeğe dokunan her adım bir karar dosyası ister.

| # | İş | Kim önerdi | Ölçüt (test ya da ölçüm) | Dilim |
|---|---|---|---|---|
| 1 | **Bilgi sınırı anayasaya:** planlayıcı yalnız kendi görünümünden karar verir. S7 sanılıyordu, yazılı değildi | Codex | `KURALLAR.md`'de yeni kural ve onu zorlayan test | — |
| 2 | **Kış ölçümü:** aynı tohumlarla 10 yıl, dört kol: mevcut düzen, haneden ikinci kazanç, veresiye, yazdan kışlık ihtiyat. Ölçülenler: kış açlığı, borç, kış başı birikim, reel ücret, servet dağılımı | Fable (üç kol), Codex (dördüncü kol), Claude (kök neden) | Rapor; karar ölçüme göre | 3 |
| 3 | **Hanenin emek arzı** çalışabilir kişi sayısından türer: karısı ip eğirir, büyük oğlu çıraktır | Claude ölçümü (7 boğaz, tek kazanç) | `test_hane_emek_arzi_kisi_sayisindan`, `test_kis_aclik_aile_buyuklugunden_bagimsiz` | 3 |
| 4 | **Yükümlülük nesnesi**, ilk örneği **gündelik sözü** (sabah tutma, akşam ödeme). Türler: para, mal, emanet, hizmet. Kalan miktar tutulur. Temerrüt saatten doğar; mazeret ve kusur ayrı. Alacaklı ancak haberle ya da kendi görerek öğrenir | Claude; Fable (tür ayrımı), Codex (hizmet, iki yön, ilk adım), AI Studio (kalan miktar) | `test_gundelik_karsilikli_yukumluluk` | 4 |
| 5 | **Emanet ve senet** (tasarımcının vakası). Zilyet ile malik ayrı; emanetçi satamaz; emanet onun haczine girmez; vade + 1 saatte temerrüt; üçüncü hane bilmez | Fable, Gemini, Codex | `test_emanet_vade_temerrut` | 4 |
| 6 | **Tek karşı teklif**, fiyat ve vade üstünde ("8 saatte 40 pul, yarın sabaha 25"). Gündelik, taşıma, toptan; tezgâh ekmeği hariç. Botlar da kullanır | Dördü de; vade Codex'ten | `test_karsi_teklif_fiyat_ve_vade` | 4 |
| 7 | **Veresiye ve karz; kefil.** Kefil onaysız yazılmaz, ödeyince rücu doğar; aynı alacak iki kez tahsil edilmez. İlk tepkiler: bekle, iste, mühlet, kısmi ödeme, ibra | AI Studio (onay, rücu), Codex (çift tahsil, tepkiler), Fable | `test_kefil_onay_ve_rucu` | 4 |
| 8 | **Nakit ile alacak ayrı izlenir:** tahsil oranı, borç yaşı, kredi alamayan hane oranı. A→B→C→A zinciri herkesi kâğıt üstünde zengin, gerçekte parasız bırakmasın | Codex, Fable | `esikler.toml` bantları | 4 → 9 |
| 9 | **Dilim 3b:** ambar ve hasat; köyün mevsimlik arz stoğu (köy artık sınırsız mal kuyusu değil); ihtikârın maliyeti | AI Studio, Codex, Fable | Hasat şoku dışarıdan verilmez, hasattan doğar; `test_sok_sonumlenir_ve_geri_doner` ölçütü yeniden yazılır | 3 |
| 10 | **İşletme modeli:** ürün ve işçi kararı `tur`'dan değil işletmeden türer; yeni dükkân açma ve devralma; tekel izlenir | AI Studio, 10 yıllık ölçüm | Hamal dükkân açınca işçi alabilir | 4 |
| 11 | **Mudarebe** (emek ve sermaye ortaklığı): sermaye ayrı hesap, garantili getiri yok, zarar sermayedarda. Parasız hamalın yükseliş yolu. Şirket ondan sonra | Fable, Codex, Gemini | Zarar eden girişimde hayalî kâr dağıtılmaz | 4 |
| 12 | **Açılış keseleri** yeni dengeye. Eksik harcamalar (kira, giysi, vergi) eklenip kış düzelince yapılır | AI Studio (sıra), Fable (ölçüt) | `test_para_stogu_uzun_kosu` | 4 |
| 13 | **Hukuk:** kadı hükmeder, subaşı icra eder, muhtesip çarşıya bakar; tanıklık. "Zor kullanma", gasp (alacağı aşan haraç) ayrı fiil; yaralanma iş imkânını değiştirir, keseden para silmez | Dördü de; AI Studio (hüküm/icra), Codex (yaralanma) | Görmediği olaya tepki 0 | 5 |
| 14 | **Sönme:** husumet ve inanç zamanla ve kuşakla söner; ibra, sulh | Fable, Gemini, AI Studio | 100 yılda ağ kilitlenmez | 5 → 8 |
| 15 | **Ölüm ve miras:** borç terekeden önce ödenir; açık yükümlülükler tasfiye edilir; kısas, diyet, af bir yükümlülük olarak; borç yüzünden kölelik yok (H1'deki "esaret" borca bağlanmaz) | Fable, Gemini | Defter korunumu hane silinince bozulmaz | 8 |

## Yan işler (sırayı beklemez)
- **Tarih doğrulaması:** Hanefi doktrini maddeleri ve Karatay vakfiyesi (Turan 1948) birincil metinden. O zamana kadar `tahmin` ya da `kiyas`.
- **Kapalı geçen günler özetle geçer:** zindan, esaret ve hastalık oyuncuyu gerçek zamanda kilitlemez (tasarımcının zindan gözlemi).
- **Narhta ağırlık standardı** (Codex, K-0009).
- **Katık kararı planlayıcıya** taşınır.
- **Y4:** her kararı AI Studio denetler. Bundan sonra cevabı alıntıyla soru metnine karşı sınanır (K-0014'te uydurdu).
