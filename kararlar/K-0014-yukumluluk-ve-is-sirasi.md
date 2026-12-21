# K-0014 · Yükümlülük, vade, temerrüt, pazarlık; kış açlığı; iş sırası

Tarih: 2026-12-20 · Durum: kabul (iş sırası). Tasarımcı: "dördünün ortak çıkardıklarını ve güzel fikirleri derleyerek yapılacak iş sırasına al."

## Sorun
- Tasarımcı prototipte bir senet götürme işini kabul etti. Pazarlık edemedi. Senedi götürmeseydi neredeyse hiçbir şey olmayacaktı: vade, karşılık ve sonuç zinciri yok.
- 10 yıllık ölçümde kışın hamal açlığı %9–20. Kök neden ölçüldü: her haneye tek kazanç sahibi düşüyor. 7 boğazlı hanenin ekmeği hamalın bütün yıllık gelirini aşıyor.
- Tartışma: raporlar/2026-12-20-k0014-tartisma-istegi.md, raporlar/2026-12-20-k0014-tartisma.md.

## Seçenekler
- A) Tasarımcının senaryolarını (haraç, dayak, cinayet, kaçış) tek tek yazmak. Dördü de reddetti: 100 yılı taşımaz, botlar yaşayamaz, birbirleriyle çelişir.
- B) **Genel kurallar ve birbirine bağlanan sonuçlar** (Claude önerisi, dördü de geliştirdi). Türlü tek yükümlülük nesnesi, saatten temerrüt, alacaklının kararı, tek karşı teklif. Şiddet ve ölüm, motorları gelene kadar kapı olarak durur.
- C) Önce yakacak eklemek. Fable, Codex ve Gemini itiraz etti: ölçülmeden eklenmez. Ölçüm de gösterdi ki açığın nedeni yakacak değil, hanenin emek arzı.

## Karar
B. İş sırası `IS_SIRASI.md`'de; özeti:
1. Anayasaya bilgi sınırı kuralı (Codex): planlayıcı yalnız görünümden karar verir. S7 sanılıyordu, yazılı değildi.
2. Kış ölçümü: aynı tohumlarla 10 yıl, dört kol: mevcut, ikinci kazanç, veresiye, kışlık ihtiyat (Fable, Codex, Claude).
3. Hanenin emek arzı çalışabilir kişi sayısından türer (ölçüm sonucuna göre karar).
4. Yükümlülük nesnesi; ilk örnek **gündelik sözü** (Codex: mevcut işçi pazarında iki yönü de sınar).
   - Türler: para, mal, emanet, hizmet.
   - Kalan miktar tutulur.
   - Temerrüt saatten kendiliğinden doğar; mazeret ve kusur ayrı değerlendirilir.
5. Emanet ve senet (Fable, Gemini). Zilyet ile malik ayrı; emanet, emanetçinin haczine girmez (Codex).
6. Tek karşı teklif, fiyat ve vade üstünde: gündelik, taşıma, toptan. Tezgâh ekmeğine girmez.
7. Veresiye ve karz; kefil onayı ve rücu (AI Studio). İlk tepkiler: bekle, iste, mühlet, kısmi ödeme, ibra.
8. Sonra 3b (ambar, hasat, köyün arz stoğu), 4 (işletme, dükkân açma, mudarebe, açılış keseleri), 5 (kadı hüküm verir, subaşı icra eder; zor kullanma, gasp, yaralanma), 8 (tereke, ibra, sulh, kısas, diyet, af).

## Neden
Uzlaşma dördünde de ortak: senaryo değil kural. Çöküş riski temizlenmeyen borç ve husumet grafiğinde; bu yüzden nakit ve alacak ayrı izlenir, sönme kuralları baştan planlanır. Kış açlığı önce gelir, çünkü 100 yıllık koşuda nüfusun yarısını oluşturan sınıfı kırar (AI Studio).

## Ölçüt
- `test_kis_aclik_calisan_bagimli_orani` (K-0015: Codex'in ölçütü), `test_hane_emek_arzi_kisi_sayisindan` (beklemede: dilim 3)
- `test_gundelik_karsilikli_yukumluluk`, `test_emanet_vade_temerrut`, `test_karsi_teklif_fiyat_ve_vade`, `test_kefil_onay_ve_rucu` (beklemede: dilim 4)
- 100 yıl bantları (`esikler.toml`, dilim 9): açık yükümlülük stoğu, kimseden kredi alamayan hane oranı, tahsil oranı, borç yaşı.

## İtirazlar
- **Codex, Fable'a:** "iste → haciz" olmaz; `haciz` tahsil aracıdır, mahkeme değildir. Kabul: kadı kararı dilim 5'te ayrı.
- **Codex, Fable'a:** kapı kapalı her durumda mazeret sayılmaz; yedi saat oyalanan, mazeretli sayılmaz. Kabul: kusur ayrı değerlendirilir.
- **Fable ve Gemini, Codex'e:** ilk adım emanet olmalı, tasarımcının vakası o. Karar: gündelik sözü önce gelir, çünkü yeni içerik istemez ve aynı nesneyi kurar; emanet hemen ardından.
- **AI Studio'nun cevabı** soru metninde olmayan bölümlere atıf yaptı (uydurma; kayıtta). Somut önerileri (kalan miktar, kefil onayı, rücu) ayrıca doğrulanıp alındı.
- **Tarih:** Hanefi doktrini maddeleri (vedia, kefalet, borç hapsi ve aciz, kısas/diyet/af, mudarebede zararın sermayedarda kalması, borcun terekeden önce ödenmesi) dört yapay zekâda da "doğrulanmadı". Birincil metin görülmeden `tarih` yazılmaz (K-0005).
