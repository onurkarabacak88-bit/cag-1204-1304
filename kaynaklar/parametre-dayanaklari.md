# Parametrelerin tarihsel dayanakları (K-0009 için tarama, 2026-12-20)

Bu dosya `cekirdek/parametreler.py`'deki sayıların nereden geldiğini gösterir. Kurallar:

- **Doğrudan kaynak yoksa "tarih" yazılmaz.** 1211 Kayseri için fiyat ve ücret dizisi yok. İbn Bîbî, Aksarâyî ve vakfiyeler kurumları anlatır, sayı dizisi vermez (AI Studio denetimi, K-0008).
- **Yeni kaynak türü: `kiyas`.** Aynı döneme yakın ve komşu bölgelerden (Memlûk Mısır'ı, Bizans, sonraki Osmanlı) türetilen oranlar bu türdür. Mutlak fiyat taşınmaz, **oran** taşınır: ücret kaç günlük geçim eder, ekmek buğdaydan kaç kat pahalıdır gibi. Para birimleri ve ölçüler bölgeden bölgeye değişir; oranlar daha sağlamdır.
- **Güven** sütunu: yüksek (doğrudan, birincil), orta (ikincil ya da kıyas), düşük (tek kaynak, uzak dönem).

## Kaynaklar

| Kısa ad | Eser | Ne veriyor |
|---|---|---|
| Turan 1948 | Osman Turan, "Selçuklu Devri Vakfiyeleri III: Celâleddin Karatay, Vakıfları ve Vakfiyeleri", *Belleten* XII/45 (1948). İkincil özet: turkishhan.org "Foundation Deeds". | Karatay Hanı (Kayseri yakını, 1240'lar) görevlilerine dirhem ve buğday ile ödeme. 1 müdd = 96 kg buğday ≈ 230 somun. Müşrif yılda 500 dirhem ve 500 müdd buğday alıyor. Selçuklu dirheminin değeri ve ayarı bilinmiyor, standart değil. |
| P&Ş 2014 | Ş. Pamuk ve M. Shatzmiller, "Plagues, Wages, and Economic Change in the Islamic Middle East, 700–1500", *J. Econ. Hist.* 74/1 (2014) 196–229. | Kişi başı yıllık geçim sepeti: 172 kg buğday, 20 kg bakla, 5 kg et, 8 kg zeytinyağı (günde yaklaşık 1.940 kalori). 4 kişilik aile ve yılda 250 iş günüyle geçim alt sınırı, iş günü başına 3,2–3,7 kg buğday karşılığı. 9–11. yüzyılda vasıfsız şehir işçisi günde 1–2 gümüş dirhem alıyor (ikincil özet). |
| Shatzmiller 2018 | M. Shatzmiller, "The Adoption of Paper in the Middle East, 700–1300", *JESHO* 61 (2018). | Vasıfsız ücretin satın alma gücü, Orta Çağ'ın çoğunda geçim düzeyinin 2–3 katı. |
| M&C 2002 | C. Morrisson ve J.-C. Cheynet, "Prices and Wages in the Byzantine World", A. Laiou (ed.), *Economic History of Byzantium* II (2002) 799–878. | Vasıfsız işçi 6.–13. yüzyıl boyunca ayda yaklaşık 1 nomisma alıyor. Olağan buğday fiyatı modios (12,8 kg) başına 1/12 nomisma. Kuşatma ve kıtlıkta fiyat 10 katına kadar çıkıyor. 1227 Dıraç: modios 1/7–1/8 hyperpyron. I. Basileios'un "olağan" fiyatı koruma siyaseti (s. 858). |
| Barkan; Göyünç | Ö. L. Barkan, "Tarihî demografi araştırmaları ve Osmanlı tarihi", *Türkiyat Mecmuası* X; N. Göyünç, "Hâne deyimi hakkında". | Hane katsayısı: Barkan 5 alıyor ama ilmî yolla bulunmadığını kendisi kabul ediyor; Göyünç 4 diyor. |
| Ö&P 1998 | S. Özmucur ve Ş. Pamuk, "Real Wages and Standards of Living in the Ottoman Empire, 1489–1914", *J. Econ. Hist.* | 16. yüzyıl İstanbul'unda vasıfsız inşaat işçisinin günlük ücreti yaklaşık 8 kg ekmek ediyor. Uzak dönem, düşük güven. |
| Balta | E. Balta, "The Bread in Greek Lands during the Ottoman Rule". | Ekmek fiyatı harman zamanındaki buğday fiyatına göre belirleniyor ve bir sonraki harmana kadar o fiyattan sabit kalıyor (narh). Değirmencinin payı undan yaklaşık %15–17 (30 okka undan 5 okka). Geç dönem, kıyas. |
| Baykara | T. Baykara, "Selçuklular devrinde iğdişlik ve kurumu", *Belleten*. | Altun-apa vakfiyesinde Konya'da "muhtesibü's-sultânî" (sultan muhtesibi) geçiyor. 13. yüzyıl Selçuklu şehrinde çarşı denetimi kurumu vardı (narh tasarımı için). |

## Somun birimi (bütün hesapların temeli)

- 1 somun ≈ 96 kg / 230 = **0,42 kg buğday** (Turan 1948). Kaynak türü: tarih, güven orta (ikincil özet). Birincil metin görülmeli.
- Bir somun yaklaşık 0,5 kg ekmektir. Bu, un/ekmek verimine dayanan bir **tahmin**.

## Parametre parametre

| Parametre | Bugün | Dayanak | Hesap | Önerilen | Kaynak türü | Güven |
|---|---|---|---|---|---|---|
| `kisi_alt`, `kisi_ust` | 2–6 | Barkan 5, Göyünç 4; P&Ş aileyi 4 kişi alıyor | Ortalama 4 | 2–6 (değişmez) | kiyas | orta |
| `kisi_basi_ekmek_binde` (eski `kisi_basi_ekmek`) | 2 somun → **1120 binde (1,12 somun)**, tasarımcı kararıyla katık ayrı mal oldu | P&Ş: kişi başı yılda 172 kg buğday (yalnız tahıl); bütün sepetin buğday karşılığıyla 4 kişilik aile yılda yaklaşık 860 kg | Yalnız ekmek: 0,47 kg/gün ≈ **1,12 somun**. Ekmek bütün geçimi temsil ederse 1,4 somun (Fable düzeltmesi: ilk taslakta bu ikisi karıştırılmıştı) | **1,12** (katık ayrı mal olursa) ya da **1,4** (ekmek tek mal kalırsa); tasarımcı kararı | kiyas | orta |
| `gundelik` | 100 pul | P&Ş: 1–2 dirhem/gün (9–11. yy); Karatay: ödeme dirhemle | 1 G = 1 dirhem kabulüyle gündelik 1 G. Mutlak değer önemsiz, oranlar önemli | 100 (değişmez) | kiyas | düşük–orta |
| `bugday_fiyat` | 3 pul/somun (öneri aralığı 5–8; Fable: M&C sağlaması 7–8 veriyor) | Shatzmiller: ücret, ailenin geçiminin 2–3 katı; P&Ş: aile geçimi 3,2–3,7 kg | Ücretin yaklaşık 2,4 kat geçim etmesi için 1 gündelik ≈ 8,3 kg buğday ≈ 20 somunluk buğday → somunluk buğday ≈ 5 pul | **5** | kiyas | orta |
| `un_fiyat` | 5 pul/somun | Balta: değirmenci payı %15–17; buna nakliye ve kâr eklenir | 5 × 1,2 ≈ 6 | **6** | kiyas | düşük–orta |
| `ekmek_fiyat` | 9 pul | Ö&P: 16. yy'da gündelik ≈ 8 kg ekmek; fırın emeği ve odun | 100 / 9 ≈ 11 somun ≈ 5,5 kg ekmek | 9 (değişmez) | kiyas | düşük |
| `katik_toptan`, `katik_fiyat`, `katik_kisi_binde` (yeni) | — | P&Ş sepeti: kişi başı yılda 20 kg bakla, 5 kg et, 8 kg yağ; sepetin buğday karşılığı ekmekten sonra yaklaşık %20 | 4 kişilik ailenin katığı günde yaklaşık 8 pul, ekmeği yaklaşık 40 pul (oran %17 ≈ P&Ş) | toptan **1**, perakende **2** pul/kişi-gün, ihtiyaç **1000 binde** | kiyas | düşük–orta |
| `kitlik_esik_binde` (yeni) | — | Sabra 2003 ("Prices are in God's Hands"; AI Studio önerdi, doğrulanacak): Memlûk muhtesibi kıtlıkta ve suistimalde müdahale ederdi; M&C 2002 kriz aralıkları | köy buğdayı olağanın 1,5 katı | **1500** | kiyas | düşük |
| `hane_*`, `kese_*` | tasarım | 35 hanelik sokak örneği, tarih değil | — | değişmez | tasarim | — |
| `kervan_*`, olasılıklar | tahmin | Kayseri'nin kervan kavşağı oluşu biliniyor, sayısı yok | — | tahmin olarak kalır | tahmin | — |
| `firin_saati` vd. | tasarım | Gece pişirme, sabah satış uygulaması ve namaz vakitlerine göre gün düzeni (genel bilgi) | — | tasarim | tasarim | — |
| Kıtlık çarpanı (yeni) | — | M&C: kuşatma ve kıtlıkta 10 katına kadar | Tavan 10× | **yeni parametre, üst sınır 10** | kiyas | orta |
| Narh (yeni) | — | Balta: harmanda buğday fiyatına bağlanıp yıl boyu sabit; Baykara: Selçuklu muhtesibi var; M&C: Bizans'ta "olağan fiyat" siyaseti | Yıllık narh = f(harman buğday fiyatı) | **yeni kurum** | kiyas | orta |

## Ölçüm (20 tohum × 30 gün, `araclar/duyarlilik.py` ölçütleri)

| Küme | Açlık oranı | Hamal kesesi | Haksız | Üst onda pay |
|---|---|---|---|---|
| Bugün | 0,099 | 8,31 G | 0 | 0,35 |
| Buğday 5, un 6 | 0,103 | 8,31 G | 0 | 0,30 |
| + kişi başı 1 somun | 0,023 | 19,42 G | 0 | 0,23 |
| + kişi başı 2 somun | 0,103 | 8,31 G | 0 | 0,30 |

Okuma: Önerilen 1,4 somun bu iki uç arasında kalır. Buğday ve un fiyatının kaynaklı değere çekilmesi açlığı neredeyse değiştirmiyor, ama serveti değirmenciden yeniden dağıtıyor (üst onda pay 0,35'ten 0,30'a iniyor). Kişi başı tüketim en güçlü parametre. Asıl belirsizlik orada ve kaynak taraması da en çok oraya yapılmalı.

## Tartışmadan sonra eklenenler
- 0,42 kg somunun buğday girdisidir, pişmiş ağırlığı değil (Codex).
- AI Studio'ya göre Turan'da Anadolu müddü 100–120 kg ve Karatay vakfiyesinde "24 müd buğday ≈ 200 dirhem" hesabı var. Bu, buğdayın dirhem fiyatını doğrudan verirdi (somun başına yaklaşık 3,6 pul). **Doğrulanmadı;** AI Studio aynı yanıtta başka şeyler de uydurdu. Birincil metin (Belleten XII/45) görülmeden kullanılmayacak.
- Ekmek/buğday fiyat oranımız yaklaşık 1,5; Fable'ın bildiği tarihsel oranlar 1–1,3 (doğrulanmadı).

## Açık sorular (tartışmaya)
1. Karatay vakfiyesinin birincil metni (Turan 1948) görülüp 230 somun ve dirhem ücretleri doğrulanmalı.
2. 13. yüzyıl Anadolu'sunda gündeliğin dirhem karşılığı bilinmiyor. Kıyas için Memlûk vakfiyelerindeki görevli maaşları kullanılabilir (Sabra, *Poverty and Charity*, s. 120 ve sonrası tablolar).
3. 1243 sonrası Moğol vergisi ve kıtlıklar için dönem değerleri (P6) gerekiyor: İbn Bîbî ve Aksarâyî olayları veriyor, sayı vermiyor. Çarpanlar M&C'nin kriz aralıklarından kıyasla kurulabilir.
