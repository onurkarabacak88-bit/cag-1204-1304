# Kış ölçümü (iş sırası madde 2): dört kol, sonra iki kol daha

Tarih: 2026-12-21 · Ölçen: Claude · Araç: `deneme/kis_olcumu.py` (S5: deneme klasörü, çekirdeğe girmez)

**Kurulum:**
- 4 tohum, 10 yıl. İlk yıl ısınma, ölçülmedi.
- Kış: aralık–mart.
- "Küçük": 5'ten az boğazlı hamal hanesi. "Büyük": 5 ve üstü.
- Kış açlığı: o hanelerin kış günlerinde aç kalma oranı.

| Kol | Kış açlığı (küçük) | Kış açlığı (büyük) | Toplam açlık | Haksız | Şehir kesesi | Köy |
|---|---|---|---|---|---|---|
| A mevcut | 0,134 | **0,614** | 0,132 | 0 | 3.054 G | 710 G |
| B ikinci kazanç (kalabalık evde ip, köy her ipi 40 pula alır) | 0,148 | **0,000** | 0,075 | 0 | 3.894 G | 556 G |
| C veresiye (fırıncı 3 günlük ekmek parasına kadar; **deneysel**) | 0,106 | 0,575 | 0,116 | 0 | 3.165 G | 617 G |
| D ihtiyat (hamal yazın kesesi hedefin altındaysa katık almaz) | 0,064 | 0,542 | 0,128 | 0 | 3.142 G | 685 G |
| **E ip dokumacıya** (kalabalık evde ip; dokumacı ham malını önce şehirden alır, alıcı sınırlı) | 0,091 | **0,113** | **0,072** | 0 | 3.579 G | 646 G |
| F ip her evde (3+ boğaz) | 0,000 | 0,392 | 0,087 | 0 | 3.580 G | 641 G |

B'nin ip fiyatına duyarlılığı (3 tohum):
- 20 pul: büyük 0,147.
- 30 pul: büyük 0,021.
- 40 pul: büyük 0,000.

Fiyat beşte birine inse bile etki sürüyor.

## Ne gösterdi
1. **Kalabalık hamal hanesinin kış açlığının nedeni tek kazanç sahibi** (Claude'un teşhisi doğrulandı).
   - Yalnız ikinci kazanç kolu (B, E) bu açlığı kaldırıyor.
   - Veresiye (C) borcu büyütüp açlığı çok az kısıyor: 10 yıl sonunda açık veresiye 17 G.
   - İhtiyat (D) küçük haneleri iyileştiriyor (0,134 → 0,064), büyükleri neredeyse hiç: kenara koyacak fazla yok.
   - Fable'ın "yaz fazlası kışı örter" tezi küçük haneler için kısmen doğru, büyükler için değil.
2. **B gerçekçi değil:** köy her ipi alıyor. E'de ipin alıcısı şehirdeki dokumacı ve talebi üretimi kadar. Etkinin çoğu korunuyor (büyük 0,614 → 0,113).
3. **Rekabet önemli (F):** herkes ip eğirince sınırlı talep küçük hanelere dağılıyor; kalabalık hanelerin kış açlığı 0,392'de kalıyor. Ev emeği bir pazar; kimin satacağını talep belirliyor.
4. **Codex'in ölçütü henüz tutmuyor:** `test_kis_aclik_calisan_bagimli_orani` aynı çalışan/kişi oranındaki hanelerin aynı riski taşımasını istiyor. 3 kişilik tek kazançlı hane ile 6 kişilik iki kazançlı hane aynı oranda (1/3). Ama ikincinin ikinci kazancı (ip, 30 pul) hamal gündeliğinin (100 pul) üçte biri. Sonuç: tohum 1'de 1/3 grubunda kış açlığı 0 ile 0,42 arasında.
   - Gerçekte de evde ip eğiren kadının kazancı bir erkeğin gündeliğinden azdı (doğrulanmadı).
   - Ölçütün kendisi tartışılmalı: oran, kazanç gücüyle tartılmalı mı? Test beklemede kaldı.

## Çekirdeğe ne girdi (K-0022)
E kolu.
- `ev_emegi_esik` (5 boğaz, `tahmin`): kalabalık hanede ikinci bir çalışan akşam evde ip eğirir.
- `ev_emegi_stok` (5): stok sınırı.
- Dokumacı ham malını önce şehirde, aynı sur içindeki evlerden `ham_fiyat`'a alır (G10); bulamazsa köyden.
- Ölçüm çekirdekte de aynı: toplam açlık 0,132 → 0,072, kalabalık hanenin kış açlığı 0,614 → 0,113, haksız 0, sapma 0.

---

## DÜZELTME (K-0023, Fable denetiminden sonra): yukarıdaki E sonucu abartılıydı

Fable'ın gösterdiği üç hata:
- "A mevcut" kolu çekirdekteki ev emeğini de içeriyordu; rapor yeniden üretilemiyordu.
- İp yoktan üretiliyordu.
- 4 tohum ve ortalama, hane büyüklüğü uçurumunu gizliyordu.

Yeni koşu:
- Taban kolda ev emeği kapalı.
- İp yünden eğriliyor (15 pul).
- Gündelik akşam ödeniyor.
- **20 tohum**, 10 yıl. Kış açlığı her büyüklükte ayrı, tohumlar havuzlu.

| Hane | A taban (ev emeği yok) | E çekirdek (ip, yün) |
|---|---|---|
| hamal 2 | 0,00 | 0,00 |
| hamal 3 | 0,01 | 0,00 |
| hamal 4 | 0,20 | 0,18 |
| hamal 5 | **0,49** | **0,22** |
| hamal 6 | **0,62** | **0,49** |
| diğer 5 | 0,28 | 0,24 |
| diğer 6 | 0,32 | 0,28 |
| **Toplam açlık** | 0,101 | 0,076 |
| Haksız açlık | 0 | 0 |

**Sonuç:**
- Ev emeği yardım ediyor, ama ilk raporda söylendiği kadar değil. Kalabalık hamal hanesinin kış açlığı 0,535'ten 0,309'a iniyor; ilk raporda 0,113 deniyordu.
- 6 kişilik hamal hanesi hâlâ kışın gündüzlerinin yarısında aç.
- Hamal olmayan kalabalık haneler (zanaatkâr, batan fırıncı) da kışın %24–28 aç; ilk rapor bunlara hiç bakmamıştı.
- Sorun çözülmedi; K-0022 askıda.
- Asıl çözüm kişi nesnesinin haneye bağlanması ve emeğin gerçek getirisi (iş 3'ün devamı). Ayrıca hamal dışı hanelerin kış geliri (zanaat satışı kervana bağlı).

## EK (K-0024): Codex denetimi düzeltmelerinden sonra

Ölçüm aracı da düzeltildi (Codex):
- Yıl, 365 gün yerine çekirdeğin takvimiyle 360 gün sayılıyor.
- Grup oranları havuzlanarak hesaplanıyor.
- Güven aralığı tohum düzeyinde kümelenerek veriliyor.
- Gözlemi olmayan grup 0 değil "gözlem_yok" yazılıyor.

Bu yüzden sayılar önceki tabloyla birebir aynı takvimde değil.

`python3 deneme/kis_olcumu.py 20 10 E` (20 tohum, 10 yıl, E çekirdek kolu):

| Ölçü | K-0023 | K-0024 |
|---|---|---|
| Toplam açlık | 0,076 | 0,069 |
| Kış açlığı, küçük hamal | — | 0,045 (±0,018) |
| Kış açlığı, kalabalık hamal | 0,309 | 0,295 (±0,049) |
| Haksız açlık | 0 | 0 |
| Defter sapması | 0 | 0 |
| Şehir kesesi | ~3.300 G | 3.456 G |

Hane büyüklüğü kırılımı (havuzlu):

| Hane | 2 kişi | 3 kişi | 4 kişi | 5 kişi | 6 kişi |
|---|---|---|---|---|---|
| Hamal | 0,00 | 0,00 | 0,12 | 0,19 | 0,47 |
| Diğer | 0,01 | 0,07 | 0,10 | 0,24 | 0,27 |

Okuma:
- Tek iş, iş başında olma ve usta kapasitesi ekonomiyi kırmadı.
- Altı kişilik hamal hanesinin kış açlığı hâlâ yarıya yakın.
- Asıl sorun (kalabalık hanenin tek kazancı) yerinde duruyor. Bu, kişiyi haneye bağlama işinin (iş 3a) ve geçim oranı ölçütünün (3b) işidir.
- Denge kararı için 200 koşu (O1) yapılmadı.

## EK (K-0025): kişi haneye bağlandıktan sonra

Değişenler:
- Çocuk, yetişkinin %60'ı kadar yiyor.
- Emek yaşla geliyor.
- İp eğirme hanenin kendi kesesi eriyince başlıyor.

`python3 deneme/kis_olcumu.py 20 10 E`:

| Ölçü | K-0024 | K-0025 |
|---|---|---|
| Toplam açlık | 0,069 | 0,064 |
| Kış açlığı, küçük hamal | 0,045 (±0,018) | 0,006 (±0,005) |
| Kış açlığı, kalabalık hamal | 0,295 (±0,049) | 0,294 (±0,040) |
| Haksız açlık / defter sapması | 0 / 0 | 0 / 0 |
| Şehir kesesi | 3.456 G | 3.465 G |

Hane büyüklüğüne göre (havuzlu):

| Hane | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| Hamal | 0,00 | 0,00 | 0,02 | 0,25 | 0,37 |
| Diğer | 0,03 | 0,09 | 0,09 | 0,24 | 0,25 |

Okuma:
- 4 kişilik hamal hanesi neredeyse kurtuldu (0,12 → 0,02). 6 kişilik hamal hanesi 0,47'den 0,37'ye indi.
- 5–6 kişilik hanelerde kış açlığı hâlâ dörtte bir ile üçte bir arasında. Nedeni K-0025'te: kış geliri yaza göre düşüyor ve büyük hane bu düşüşü kaldıramıyor.
- Bu bir hata değil, ekonomik gerçeklik. Çaresi de ekonomiden gelmeli: veresiye ve karz (iş 7), akraba ve vakıf yardımı.
