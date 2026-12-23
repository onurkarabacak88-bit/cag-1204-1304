# K-0038 · Kazanç yapılan işe göre dengelenir

Tarih: 2026-12-23 · Durum: kabul (tasarımcı 23 Aralık 14:32: "kazancı dengeleme yapılan işe göre önemli değil midir, eksiklikleri tamamla")

## Sorun
İki yıllık koşuda (tohum 1) ölçüldü:
- **Fırıncı** ekmeğini çıkardıktan sonra günde 2–4 pul kazanıyor; vasıfsız hamal 8. Sermaye ve ustalık isteyen iş, istemeyenden az kazandırıyor.
- **Değirmen:** fiyatlar eşitken herkes küçük numaralı değirmene gidiyor. Biri 20 bin pul biriktirirken öbürü dört ayda batıyor. Sınırsız un öğütebildiği için ikincisine ihtiyaç doğmuyor.
- **Zengin tüccar** günlerin beşte birinde aç: kervan önce zanaat malını alıp bütçesini bitiriyor, ticaret malı elde kalıyor.
- **Dul Hatice** günlerin yüzde 73'ünde aç, evinde 66 ip var. Dokumacı ipi saat 7'de arıyor, Hatice'nin tezgâhı aynı saatte ama ondan sonra açılıyor.
- **Tüccar Meryem** günlerin yüzde 71'inde aç, elinde 8 koşum var. Köyün günlük alet bütçesi (yaklaşık 290 pul) bir koşuma (420 pul) hiçbir gün yetmiyor. Meryem de bütün sermayesini koşuma yatırıyor.
- Aç kalan esnaf, elinde iş yapacak yetişkin varken tezgâhın başında bekliyor.

## Seçenekler
1. Mesleklere gelir tavanı ya da destek koymak: kolay, ama kuralın arkasında bir neden yok.
2. Her dengesizliğin nedenini bulup dünyada düzeltmek.

## Karar
Seçenek 2. Meslek başına maaş, tavan ya da destek yok.
1. **Değirmen taşının günlük gücü sınırlı** (`degirmen_gunluk`). Fiyat eşitse müşteri o gün daha az satmış olana gider, numarası küçük olana değil.
2. **Bir fırının ihtiyacı kadar buğday alamayan değirmen** un satamadıysa kapanır; birkaç pulla ayakta görünmez.
3. **Fırıncının kâr payı ayrı parametredir** (`kar_payi_firin_binde`): odun, fire ve gece emeği onun üstünde. Somunun olağan fiyatı 9 yerine 10 puldur; eski fiyatta fırıncının bütün kârı satılmayan ekmekti.
4. **Köy ve kervan satıcı ayırmaz:** hangi maldan ve kimden önce alacağı her gün değişir. Köy pahalı alet için para biriktirir: bütçesi yetmiyorsa payı kadar olasılıkla alır.
5. **Dokumacı ipi tezgâhlar kurulduktan sonra arar** (`ham_alim_saati` 7 → 8).
6. **Aracı bütün parasını tek mala yatırmaz:** satılmamış maldan elinde sınır kadar varken yenisini almaz.
7. **Darda kalan esnaf gündeliğe çıkar:** kesesi birkaç günlük ekmeğe yetmiyorsa ve hanede çalışacak yetişkin varsa o gün handa iş arar. Tek başına çocuk bakan ev emekçisi bunun dışındadır.
8. **Haksız açlık ölçüsü düzelir:** çarşı kapandıktan sonra ödenen gündelikle o gün ekmek alınamazdı; bu para "cebinde parası vardı" sayılmaz.
9. **Kira şimdi eklenmez.** Hamalın kazancı yediğinin yaklaşık 1,2 katı; kaynaktaki 2–3 katın altında. Biriken para fazla kazançtan değil, giyim ve kira gibi giderlerin yokluğundan. Kira tek başına eklenirse hamalı aç bırakır; giyimle birlikte ve ücretle beraber ayrı kararda ele alınır.
10. **Narhın tabanı vardır:** kadı ekmeğe un ve odun maliyetinin altında tavan koyamaz. Yoksa insan kadı tek komutla bütün fırınları batırırdı (mantık taraması).
11. **Günün akışı alanlara bölünür** (`cekirdek/gun.py`): `gun_isle` yalnız sırayı söyler. Testler alan etiketi taşır; tek alan `python -m pytest -m carsi testler` ile denetlenir. Davranış değişmez, defter özeti aynıdır.

## Neden
Vasıfsız ücretin geçimin 2–3 katı olduğu ikincil kaynaktan bilinir (Shatzmiller 2018); ustanın ve sermaye koyanın ondan fazla kazanması beklenir. Oranların kendisi tasarımdır (K-0035).

## Ölçüt
`test_usta_vasifsizdan_az_kazanmaz`, `test_hicbir_meslek_surekli_ac_kalmaz`, `test_esit_fiyatta_musteri_bolunur`, `test_degirmenin_gunluk_gucu_sinirli`, `test_dul_ipini_dokumaciya_satar`, `test_darda_kalan_esnaf_gundelige_cikar`, `test_narh_esnafi_zararina_satisa_zorlayamaz`, `test_ekler_ses_uyumuna_uyar`, `test_defter_kodlarinin_adi_var_ve_ekran_tekrar_etmez`.
Ekonomi: 10 yıl, aynı tohum (raporlar/2026-12-23-kazanc-ve-mantik-taramasi.md): açlık sakinde %7,68 → %1,31, kıtlıklıda %10,95 → %4,48 (üç tohum ortalaması).

## İtirazlar
- **Claude, tasarımcıya:** Tam eşitlik dengeli değildir. Usta hamaldan, tüccar ustadan fazla kazanmalı; tüccar batabilmeli de. Hedef, hiçbir işin sürekli açlık getirmemesi ve sıralamanın emekle uyuşmasıdır.
- **Claude, kendine:** Ekmek pahalanırsa hamalın birikimi azalır, ama kıtlıkta açlık artabilir. 10 yıllık ölçüm buna bakar.
