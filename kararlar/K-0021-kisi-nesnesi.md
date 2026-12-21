# K-0021 · Kişi nesnesi, asgari sürüm (D7)

Tarih: 2026-12-21 · Durum: kabul (iş sırası 1d, asgari)

## Sorun
Fable ve Gemini (K-0015): çekirdekte kişi yok (`Hane.kisi` bir tam sayı), zaman kimseyi yaşlandırmıyor. Prototipte asılan adam 3 gün sonra dağdaydı. D7 anayasada ama karşılığı yoktu.

## Seçenekler
- A) Haneyi hemen kişilere bölmek: yaş, cinsiyet, çalışabilirlik. Yaş ve ebeveyn yaşı için kaynak yok (T4, doğrulanmadı); hanenin ihtiyacı ve emeği bunlara bağlanırsa bütün ölçümler değişir. Bu, iş sırası 3'ün (emek arzı) kendisi.
- B) Önce D7'nin değişmezlerini taşıyan kişi nesnesi; haneye bağlama iş sırası 3'te.

## Karar
B. `cekirdek/kisi.py`:
- `Kisi`: kimlik, doğum anı, ölüm anı, tereke durumu. Ölü kişi eylem yapamaz ve yükümlülük alamaz; tereke açıkken davada taraftır.
- `KisiDefteri`: kimlik tekildir, ikinci kez eklenemez (devredilmez); ölü ikinci kez ölemez; ölüm doğumdan önce olamaz.

## Neden
Kişiye bağlı her iş (emek arzı, yankesicinin taşınan keseye erişimi, ölüm, miras) bu değişmezlerin üstüne kurulur. Değişmezler önce testle sabitlenir (S3); kaynak bekleyen sayılar sonra gelir.

## Ölçüt
`test_olu_kisi_eylem_yapamaz` (bekleyenden çıktı).

## İtirazlar
- **Claude, kendine:** bu sürüm henüz dünyaya bağlı değil; haneler hâlâ kişi sayısıyla yaşıyor. Bağlama iş sırası 3'te (`test_hane_emek_arzi_kisi_sayisindan`, `test_kis_aclik_calisan_bagimli_orani`). `test_ayni_anda_is_ve_uretim_yok` da o zaman kişiye bağlanmalı (K-0017).
