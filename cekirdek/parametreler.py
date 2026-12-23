"""Parametre sicili (K-0008): oyunun bütün ayarlanabilir sayıları burada, kimlikleriyle birlikte.

Kurallar (KURALLAR.md P1–P6):
  · Kural modüllerinde çıplak sayı yok; sayı ya buradaki bir parametredir ya da YAPISAL bir sabittir.
  · Her parametrenin birimi, izin verilen aralığı, kaynağı ve açıklaması vardır.
      kaynak: "tarih"  → atif bir belgeyi gösterir (eser, sayfa)
              "olcum"  → atif bir karar numarasıdır (K-xxxx), ölçümle ayarlanmıştır
              "kiyas"  → komşu bölge ya da dönemden oran; atif kaynaklar/parametre-dayanaklari.md satırına
              "tahmin" → henüz dayanağı yok; ilk ölçüm ya da tarih taramasında değiştirilecek
              "tasarim"→ tarihsel değil, oyun ritmi için seçilmiş (gün planı, tur sayısı)
  · Bir dünya bir Parametreler nesnesiyle kurulur; değişen değerler kayda yazılır (D1, D2).
  · Varsayılan değeri değiştirmek bir karardır (S1: bu dosya cekirdek/ altında).
Bu modül yalnız veridir: dosya okumaz, ağ kullanmaz (M1).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Dict, Tuple, Union

Sayi = Union[int, float]

KAYNAKLAR = ("tarih", "kiyas", "olcum", "tahmin", "tasarim")   # kiyas: komşu bölge/dönemden oran (K-0009)
BIRIMLER = ("pul", "adet", "kisi", "saat", "tur", "olasilik", "binde", "kat", "gun", "ay", "yil")

# Yapısal sabitler: ayarlanamaz, değişirse anlamları değişir (birim tanımları, algoritma sınırları).
BINDE = 1000          # pay birimi: bir partinin tamamı 1000
PUL_G = 100           # 1 G = 100 pul
GUN_SAAT = 24
SONSUZ_AN = 10 ** 9   # süresiz teklifin son anı
IZ_UZUNLUK = 16       # durum izinin onaltılık hane sayısı
KAYIT_SURUMU = 14      # dünya kaydının şeması (D2); her artış bir göç adımı ister
EN_ESKI_KAYIT = 3     # göçle hâlâ okunabilen en eski kayıt sürümü
AY_GUN = 30           # takvim sadeleştirmesi: bir ay 30 gün (mevsim hesabı için)
YIL_AY = 12


@dataclass(frozen=True)
class Param:
    ad: str
    deger: Sayi
    birim: str
    alt: Sayi
    ust: Sayi
    kaynak: str
    atif: str
    aciklama: str
    grup: str


def _p(grup, ad, deger, birim, alt, ust, kaynak, aciklama, atif=""):
    return Param(ad, deger, birim, alt, ust, kaynak, atif, aciklama, grup)


TANIM: Tuple[Param, ...] = (
    # ── fiyat ve ücret (pul) ──
    _p("fiyat", "gundelik", 100, "pul", 20, 400, "tahmin", "işverenin ve kervanın hamala günlük ödediği"),
    _p("fiyat", "un_fiyat", 6, "pul", 1, 30, "kiyas", "değirmencinin açılış fiyatı, bir somunluk un (sonra piyasadan doğar)",
       "kaynaklar/parametre-dayanaklari.md: un_fiyat (Balta, değirmenci payı)"),
    _p("fiyat", "bugday_fiyat", 5, "pul", 1, 30, "kiyas", "köyün olağan buğday fiyatı, bir somunluk (0,42 kg)",
       "kaynaklar/parametre-dayanaklari.md: bugday_fiyat (P&Ş 2014, Shatzmiller 2018, M&C 2002)"),
    _p("fiyat", "ekmek_fiyat", 10, "pul", 2, 60, "kiyas", "fırının açılış somun fiyatı (sonra piyasadan doğar)",
       "kaynaklar/parametre-dayanaklari.md: ekmek_fiyat (Ö&P 1998, düşük güven)"),
    _p("fiyat", "katik_toptan", 1, "pul", 1, 20, "kiyas", "köyden bir kişi-günlük katık (bakla, yağ, et) toptan fiyatı",
       "kaynaklar/parametre-dayanaklari.md: katik (P&Ş 2014 sepeti)"),
    _p("fiyat", "katik_fiyat", 2, "pul", 1, 40, "kiyas", "bakkalın açılış katık fiyatı, kişi-günlük pay",
       "kaynaklar/parametre-dayanaklari.md: katik (P&Ş 2014 sepeti)"),
    _p("fiyat", "odun_geliri", 30, "pul", 5, 200, "tahmin", "bağlardan toplanan bir yük odunun dışarıya satışı"),
    _p("fiyat", "ham_fiyat", 30, "pul", 5, 300, "tahmin", "zanaatkârın dıştan aldığı bir birim ham mal"),
    _p("fiyat", "zanaat_satis", 180, "pul", 20, 1000, "tahmin",
       "zanaat malının köye ve kervana satışı; beceri primi gündeliğin yaklaşık 1,5 katı kâr bırakır (K-0012, kaynak aranacak)"),
    _p("fiyat", "tuccar_satis", 190, "pul", 20, 2000, "tahmin", "tüccarın (zengin hane) malı kervana satışı"),
    _p("fiyat", "hirsizlik_tutar", 20, "pul", 1, 500, "tahmin", "yankesicinin bir denemede çekebildiği en çok"),
    # ── başlangıç nüfusu ve kese ──
    _p("nufus", "hane_hamal", 16, "adet", 0, 200, "tasarim", "Kayseri 1211 prototipindeki hamal hanesi sayısı"),
    _p("nufus", "hane_zanaat", 9, "adet", 0, 200, "tasarim", "zanaatkâr hanesi sayısı"),
    _p("nufus", "hane_firinci", 4, "adet", 1, 50, "tasarim", "fırıncı hanesi sayısı (en az bir fırın)"),
    _p("nufus", "hane_degirmenci", 2, "adet", 1, 20, "tasarim", "değirmenci hanesi sayısı (en az bir değirmen)"),
    _p("nufus", "hane_zengin", 4, "adet", 0, 50, "tasarim", "tüccar/zengin hane sayısı"),
    _p("nufus", "kese_hamal", 300, "pul", 0, 10000, "tahmin", "hamal hanesinin açılış kesesi"),
    _p("nufus", "kese_zanaat", 1500, "pul", 0, 50000, "tahmin", "zanaatkâr hanesinin açılış kesesi"),
    _p("nufus", "kese_firinci", 1500, "pul", 0, 50000, "tahmin", "fırıncının açılış kesesi"),
    _p("nufus", "kese_degirmenci", 2000, "pul", 0, 50000, "tahmin", "değirmencinin açılış kesesi"),
    _p("nufus", "kese_zengin", 6000, "pul", 0, 500000, "tahmin", "zengin hanenin açılış kesesi"),
    _p("nufus", "kisi_alt", 2, "kisi", 1, 10, "tahmin", "hane büyüklüğünün alt sınırı"),
    _p("nufus", "kisi_ust", 6, "kisi", 1, 20, "tahmin", "hane büyüklüğünün üst sınırı"),
    _p("dis", "usta_gunluk_isleme", 1, "adet", 1, 20, "tasarim",
       "bir ustanın bir günde kendi eliyle işleyebildiği ham mal (Codex: biriken ham bir günde işlenemez)"),
    _p("nufus", "yetiskin_yasi", 15, "yil", 8, 25, "tahmin",
       "bu yaştan küçük kişi çocuk sayılır: yetişkin kadar yemez (K-0025; 1211 Kayseri için doğrulanmadı)"),
    _p("nufus", "calisma_yasi", 12, "yil", 5, 25, "tahmin",
       "bu yaştan itibaren kişi hanenin emeğine katılır: çırak, ip eğiren kız (K-0025; doğrulanmadı)"),
    _p("nufus", "ilk_cocuk_yas", 10, "yil", 0, 25, "tahmin",
       "açılışta hanenin en büyük çocuğunun yaşı; sonrakiler cocuk_arasi_yil küçük (K-0025; doğrulanmadı)"),
    _p("nufus", "acilis_yetiskin", 2, "kisi", 1, 4, "tahmin",
       "açılışta hanedeki yetişkin sayısı (karı-koca); gerisi çocuk (K-0025; doğrulanmadı)"),
    _p("nufus", "cocuk_arasi_yil", 2, "yil", 1, 6, "tahmin", "açılışta çocuklar arası yaş farkı (K-0025; doğrulanmadı)"),
    _p("tuketim", "cocuk_tuketim_binde", 600, "binde", 200, 1000, "tahmin",
       "çocuğun ekmek ve katık tüketimi, yetişkinin bindesi (K-0025; doğrulanmadı)"),
    _p("nufus", "gecim_bakis_gun", 30, "gun", 3, 365, "tasarim",
       "hane kendi kesesinin bu kadar günlük gidişine bakar; eriyorsa ikinci el ev emeğine döner (K-0025)"),
    _p("nufus", "ev_emegi_stok", 5, "adet", 1, 100, "tasarim", "evde satılmamış bu kadar ip varken yenisi eğrilmez"),
    _p("fiyat", "yun_fiyat", 15, "pul", 1, 300, "tahmin",
       "bir günlük eğirmeye yetecek yünün köydeki fiyatı; ev emeğinin getirisi ip ile yün arasındaki fark (Fable; doğrulanmadı)"),
    _p("nufus", "acilis_ekmek", 0, "adet", 0, 40, "tasarim",
       "her hanenin açılış ekmek stoğu (K-0028, Fable: 4 iken 1. gün kimse almıyor, fırın 2. gün pişirmiyor, 31 hane aç)"),
    # ── tüketim ──
    _p("tuketim", "kisi_basi_ekmek_binde", 1120, "binde", 500, 3000, "kiyas", "kişi başı günlük somun ihtiyacı (binde somun)",
       "kaynaklar/parametre-dayanaklari.md: kisi_basi_ekmek (P&Ş 2014: yılda 172 kg buğday)"),
    _p("tuketim", "katik_kisi_binde", 1000, "binde", 0, 3000, "kiyas", "kişi başı günlük katık payı (binde pay)",
       "kaynaklar/parametre-dayanaklari.md: katik (P&Ş 2014 sepeti)"),
    _p("tuketim", "ekmek_kuf_yaz_gun", 3, "gun", 1, 30, "tahmin", "sıcak aylarda evdeki ekmeğin küflendiği yaş (gün); doğrulanmadı"),
    _p("tuketim", "ekmek_kuf_kis_gun", 6, "gun", 1, 60, "tahmin", "soğuk aylarda evdeki ekmeğin küflendiği yaş (gün); doğrulanmadı"),
    _p("tuketim", "sicak_ay_bas", 5, "ay", 1, 12, "tasarim", "sıcak mevsimin ilk ayı (küf hızı)"),
    _p("tuketim", "sicak_ay_son", 9, "ay", 1, 12, "tasarim", "sıcak mevsimin son ayı"),
    # ── piyasa (K-0011): fiyat satıcının kararı, narh yalnız kıtlıkta ve suistimalde ──
    _p("piyasa", "kar_payi_binde", 200, "binde", 0, 1000, "tahmin", "satıcının maliyet üstüne hedeflediği kâr"),
    _p("piyasa", "kar_payi_firin_binde", 330, "binde", 0, 1000, "tahmin", "fırıncının un ve odun üstüne hedeflediği kâr: fire, gece emeği ve kendi geçimi (K-0038)"),
    _p("piyasa", "degirmen_gunluk", 110, "adet", 10, 10000, "tahmin", "bir değirmen taşının günde öğütebildiği un, somunluk (K-0038)"),
    _p("piyasa", "fiyat_adim_binde", 100, "binde", 10, 500, "tasarim", "bir günde fiyatın en çok değişebileceği oran"),
    _p("piyasa", "uyum_alt_binde", 30, "binde", 1, 500, "tasarim", "en yavaş satıcının günlük uyum hızı"),
    _p("piyasa", "uyum_ust_binde", 100, "binde", 1, 500, "tasarim", "en hızlı satıcının günlük uyum hızı"),
    _p("piyasa", "olu_bant_binde", 100, "binde", 0, 500, "tasarim", "satıcının tepki vermediği küçük sinyal (Fable)"),
    _p("piyasa", "gecmis_gun", 3, "gun", 1, 30, "tasarim", "satıcının ortalamasına baktığı gün sayısı (Fable)"),
    _p("piyasa", "firin_tampon_binde", 100, "binde", 0, 1000, "tahmin", "fırının beklenen talebin üstüne pişirdiği pay"),
    _p("piyasa", "sadakat_alt_binde", 30, "binde", 0, 1000, "tahmin", "en az bağlı müşterinin katlandığı pahalılık"),
    _p("piyasa", "sadakat_ust_binde", 300, "binde", 0, 1000, "tahmin", "en çok bağlı müşterinin katlandığı pahalılık"),
    _p("piyasa", "aksam_indirim_binde", 600, "binde", 100, 1000, "tahmin", "kapanış turunda bayatlayacak malın fiyat oranı"),
    _p("piyasa", "kitlik_esik_binde", 1500, "binde", 1000, 10000, "kiyas", "köy buğdayı olağanın bu katına çıkınca muhtesip narh koyar",
       "kaynaklar/parametre-dayanaklari.md: narh (Sabra 2003; M&C 2002 kriz aralığı)"),
    _p("piyasa", "suistimal_esik_binde", 2000, "binde", 1000, 10000, "tahmin", "açık satıcının fiyatı girdi maliyetinin bu katını aşınca narh"),
    _p("piyasa", "narh_kar_binde", 500, "binde", 0, 2000, "tahmin", "narhın girdi maliyeti üstüne bıraktığı pay (emek, odun, kâr)"),
    _p("piyasa", "iflas_gun", 3, "gun", 1, 60, "tahmin", "girdi alamayan satıcının dükkânı kapatıp gündelikçiliğe düştüğü gün"),
    _p("piyasa", "narh_suresi", 30, "gun", 1, 365, "tahmin", "ilan edilen narhın geçerli kaldığı gün"),
    # ── olasılıklar ──
    _p("olasilik", "zanaat_uretim", 0.7, "olasilik", 0, 1, "tahmin", "zanaatkârın/tüccarın o gün mal işleyip satma olasılığı"),
    _p("olasilik", "kervan_ise_alma", 0.6, "olasilik", 0, 1, "tahmin", "handa iş arayana kervanın iş verme olasılığı"),
    _p("olasilik", "hirsizlik_basari", 0.5, "olasilik", 0, 1, "tahmin", "yankesicinin keseye ulaşma olasılığı"),
    _p("olasilik", "hirsiz_yakalanma", 0.8, "olasilik", 0, 1, "tahmin", "mağdurun faili fark etme olasılığı"),
    _p("is", "kervan_isi_alt", 4, "adet", 0, 50, "tahmin", "bir kervanın handa günlük hamal işinin alt sınırı"),
    _p("is", "kervan_isi_ust", 10, "adet", 0, 50, "tahmin", "bir kervanın handa günlük hamal işinin üst sınırı"),
    # ── dış dünya (K-0012): köy ve kervan gerçek hesaplardır ──
    _p("dis", "baslangic_ayi", 7, "ay", 1, 12, "tasarim", "oyunun başladığı ay (Temmuz 1211)"),
    _p("dis", "koy_kese", 50000, "pul", 0, 10000000, "tahmin", "çevre köylerin şehirle alışverişe ayırdığı açılış kesesi"),
    _p("dis", "koy_harcama_binde", 20, "binde", 0, 1000, "tahmin", "köyün kesesinden her gün şehir malına harcadığı pay"),
    _p("dis", "kervan_mevsim_bas", 4, "adet", 1, 12, "tahmin", "kervan mevsiminin ilk ayı (Gemini: Kayseri mevsimlik kavşak)"),
    _p("dis", "kervan_mevsim_son", 10, "adet", 1, 12, "tahmin", "kervan mevsiminin son ayı"),
    _p("dis", "kervan_gelis_yaz_binde", 250, "binde", 0, 1000, "tahmin", "mevsimde bir günde kervan gelme olasılığı"),
    _p("dis", "kervan_gelis_kis_binde", 30, "binde", 0, 1000, "tahmin", "mevsim dışında bir günde kervan gelme olasılığı"),
    _p("dis", "kervan_butce_alt", 3000, "pul", 0, 1000000, "tahmin", "bir kervanın şehirde harcayabileceği en az para"),
    _p("dis", "kervan_butce_ust", 12000, "pul", 0, 1000000, "tahmin", "bir kervanın şehirde harcayabileceği en çok para"),
    _p("dis", "kervan_kalis_alt", 2, "gun", 1, 60, "tahmin", "kervanın handa en az kalışı"),
    _p("dis", "kervan_kalis_ust", 5, "gun", 1, 60, "tahmin", "kervanın handa en çok kalışı"),
    _p("dis", "kervan_is_payi_binde", 400, "binde", 0, 1000, "tahmin", "kervan bütçesinin hamal işine ayrılan payı (Fable, Codex: ayrı bütçe)"),
    _p("dis", "luks_esik", 4000, "pul", 0, 1000000, "tahmin", "zengin hanenin lüks almaya başladığı kese"),
    _p("dis", "luks_payi_binde", 20, "binde", 0, 1000, "tahmin", "eşik üstü kesenin günde lükse giden payı"),
    _p("dis", "luks_fiyat", 200, "pul", 1, 100000, "tahmin", "kervanın getirdiği bir birim lüks malın fiyatı"),
    _p("dis", "odun_somun_binde", 50, "binde", 0, 1000, "tahmin", "bir somun pişirmek için yakılan odun (binde yük)"),
    _p("dis", "odun_koy_fiyat", 40, "pul", 1, 1000, "tahmin", "fırının köyden aldığı bir yük odunun fiyatı"),
    _p("dis", "zanaat_stok_siniri", 5, "adet", 0, 100, "tahmin", "zanaatkârın satılmamış mal stoğu bu kadarsa ham mal almaz"),
    _p("dis", "odun_stok_siniri", 3, "adet", 1, 100, "tahmin", "hamal elinde bu kadar satılmamış odun varken yenisini toplamaz"),
    _p("is", "isci_alma_kat", 3, "kat", 1, 30, "tahmin", "esnaf, kesesi bu kadar gündeliğe yetiyorsa işçi alır"),
    # ── K-0028: Kayseri'de Bir Hafta — sekiz hayatın yeni meslekleri (katalog kayıtları bu adlara başvurur) ──
    _p("hayat", "hane_sarac", 1, "adet", 0, 20, "tasarim", "saraç hanesi (K-0028 ilk halka: Vartan)"),
    _p("hayat", "hane_koylu", 1, "adet", 0, 20, "tasarim", "şehre mal getiren köylü hanesi (K-0028 ilk halka: İlyas)"),
    _p("hayat", "hane_dul", 1, "adet", 0, 20, "tasarim", "tek yetişkinli, ip eğiren dul hane (K-0028 ilk halka: Hatice)"),
    _p("hayat", "hane_tuccar", 1, "adet", 0, 20, "tasarim", "küçük tüccar: deri ve ip toplayıp kervana satar (K-0028: Meryem)"),
    _p("hayat", "hane_debbag", 1, "adet", 0, 20, "tasarim", "debbağ: ham deriyi tabaklar (K-0028: Mihran)"),
    _p("hayat", "kese_sarac", 600, "pul", 0, 50000, "tahmin", "saracın açılış kesesi (doğrulanmadı)"),
    _p("hayat", "kese_koylu", 150, "pul", 0, 50000, "tahmin", "köylünün açılış kesesi (doğrulanmadı)"),
    _p("hayat", "kese_dul", 120, "pul", 0, 50000, "tahmin", "dul hanenin açılış kesesi (doğrulanmadı)"),
    _p("hayat", "kese_tuccar", 2500, "pul", 0, 500000, "tahmin", "küçük tüccarın açılış kesesi (doğrulanmadı)"),
    _p("hayat", "kese_debbag", 600, "pul", 0, 50000, "tahmin", "debbağın açılış kesesi (doğrulanmadı)"),
    _p("hayat", "kisi_dul", 3, "kisi", 1, 10, "tasarim", "dul hanenin kişi sayısı: bir yetişkin ve çocukları (Codex: iki çocuk)"),
    _p("hayat", "yetiskin_dul", 1, "kisi", 1, 4, "tasarim", "dul hanenin yetişkin sayısı"),
    _p("hayat", "ham_deri_fiyat", 25, "pul", 1, 1000, "tahmin", "köyden alınan bir ham derinin fiyatı (doğrulanmadı)"),
    _p("hayat", "deri_fiyat", 70, "pul", 1, 2000, "tahmin", "debbağın tabaklanmış bir deriyi açılış satış fiyatı"),
    _p("hayat", "kosum_fiyat", 300, "pul", 1, 5000, "tahmin", "saracın bir koşum takımı (ya da eşdeğer işi) satış fiyatı"),
    _p("hayat", "onarim_ucret", 60, "pul", 1, 2000, "tahmin", "saracın yıpranmış bir koşumu onarma ücreti"),
    _p("hayat", "ip_satis", 40, "pul", 1, 300, "tahmin", "bir birim eğrilmiş ipin şehirde satış fiyatı (ham_fiyat ile aynı mal)"),
    _p("hayat", "tuccar_kar_binde", 1400, "binde", 1000, 5000, "tahmin", "küçük tüccarın aldığı malı kervana satarken çarpanı"),
    _p("hayat", "araci_stok", 3, "adet", 1, 100, "tasarim", "aracı, satılmamış bu kadar malı varken aynı maldan almaz (K-0038)"),
    _p("hayat", "darlik_gun", 3, "gun", 0, 60, "tasarim", "kesesi bu kadar günlük ekmeğe yetmeyen esnaf o gün gündelik arar (K-0038)"),
    _p("hayat", "debbag_gunluk", 2, "adet", 1, 20, "tahmin", "debbağın bir günde çukura koyabildiği ham deri partisi"),
    _p("hayat", "tabaklama_gun", 3, "gun", 1, 60, "tahmin", "ham derinin tabaklanma süresi (Codex; 1211 için doğrulanmadı)"),
    _p("hayat", "sarac_gun", 1, "gun", 1, 30, "tahmin", "bir koşum işinin süresi"),
    _p("hayat", "deri_kosum", 2, "adet", 1, 20, "tahmin", "bir koşum için gereken tabaklanmış deri"),
    _p("hayat", "kosum_omur", 12, "gun", 1, 365, "tahmin", "köylünün koşumunun yıpranmadan dayandığı yük günü"),
    _p("hayat", "koylu_odun", 2, "adet", 1, 20, "tahmin", "sağlam koşumla köylünün bir günde getirdiği odun yükü"),
    _p("hayat", "koylu_yun", 2, "adet", 0, 20, "tahmin", "köylünün bir günde getirdiği yün (eğirmelik)"),
    _p("hayat", "egirme_saat", 3, "saat", 1, 24, "tahmin", "bir birim ip eğirmek için gereken saat"),
    _p("hayat", "bakim_saat_cocuk", 2, "saat", 0, 12, "tahmin", "küçük bir çocuğun günlük bakım saati (Codex: Hatice)"),
    _p("hayat", "kucuk_cocuk_yas", 11, "yil", 0, 15, "tahmin", "bu yaştan küçük çocuk bakım ister (doğrulanmadı)"),
    _p("hayat", "kredi_taban", 150, "pul", 0, 100000, "tasarim", "tanıdığa açılan veresiyenin başlangıç sınırı (G5: sayı değil, olaylardan türer)"),
    _p("hayat", "kredi_artis", 60, "pul", 0, 100000, "tasarim", "tutulan her sözün sınıra kattığı"),
    _p("hayat", "kredi_dusus", 150, "pul", 0, 100000, "tasarim", "bozulan her sözün sınırdan düştüğü"),
    _p("hayat", "veresiye_gun", 3, "gun", 1, 60, "tasarim", "veresiyenin olağan vadesi"),
    _p("hayat", "avans_binde", 500, "binde", 0, 1000, "tasarim", "siparişte peşin verilen pay"),
    _p("hayat", "koy_alet_binde", 6, "binde", 0, 1000, "tahmin",
       "köyün kesesinden her gün alet, koşum ve ip gibi katalog mallarına ayırdığı ayrı pay (K-0028; zanaat payından ayrı)"),
    _p("hayat", "soylenti_derinlik", 20, "adet", 1, 1000, "tasarim", "kulak verilen kişinin son bu kadar söz bilgisi konuşulur"),
    _p("hayat", "acilis_deri", 2, "adet", 0, 50, "tasarim", "saracın açılış deri stoğu"),
    _p("hayat", "acilis_ham_deri", 2, "adet", 0, 50, "tasarim", "debbağın açılışta çukurda bekleyen ham derisi"),
    _p("hayat", "acilis_yun", 2, "adet", 0, 50, "tasarim", "dul hanenin açılış yünü"),
    # ── gün planı (saat) ──
    _p("takvim", "gun_basi", 5, "saat", 0, 12, "tasarim", "günün ilk turunun saati; kayıt da bu saatte alınır"),
    _p("takvim", "firin_saati", 4, "saat", 0, 23, "tasarim", "fırınların gece pişirdiği saat"),
    _p("takvim", "ham_alim_saati", 8, "saat", 0, 23, "tasarim", "zanaatkârın ham mal aldığı saat"),
    _p("takvim", "isleme_saati", 10, "saat", 0, 23, "tasarim", "ham malın işlendiği saat"),
    _p("takvim", "sofra_saati", 20, "saat", 0, 23, "tasarim", "akşam sofrası; teklifler de bu saatte düşer"),
    _p("takvim", "eve_donus_saati", 21, "saat", 0, 23, "tasarim", "hanelerin eve döndüğü saat"),
    _p("takvim", "tur_sayisi", 9, "tur", 1, 24, "tasarim", "günlük niyet turu sayısı; turlar gün başından sofraya eşit yayılır (K-0010)"),
    _p("takvim", "ek_tur", 3, "tur", 0, 12, "tasarim", "yedek plan ve son çağrı için eklenen tur"),
    _p("mekan", "carsi_acilis", 6, "saat", 0, 23, "tahmin", "çarşının açıldığı saat"),
    _p("mekan", "carsi_kapanis", 20, "saat", 1, 24, "tahmin", "çarşının kapandığı saat"),
    _p("mekan", "han_acilis", 5, "saat", 0, 23, "tahmin", "hanın açıldığı saat"),
    _p("mekan", "han_kapanis", 20, "saat", 1, 24, "tahmin", "hanın kapandığı saat"),
    _p("mekan", "bag_acilis", 5, "saat", 0, 23, "tahmin", "bağlarda çalışmanın başladığı saat"),
    _p("mekan", "bag_kapanis", 19, "saat", 1, 24, "tahmin", "bağlardan dönüş saati"),
    # ── K-0032: dükkân sahibinin kararları ──
    _p("usta", "un_omur_gun", 60, "gun", 5, 400, "tahmin", "unun depoda bozulmadan dayandığı gün (doğrulanmadı)"),
    _p("usta", "un_depo", 400, "adet", 20, 10000, "tasarim", "bir fırının deposuna sığan un (somunluk)"),
    _p("usta", "gramaj_alt_binde", 500, "binde", 100, 1000, "tasarim", "somun bundan hafif kesilemez: somun olduğu belli olmaz"),
    _p("usta", "hamur_sapma_binde", 40, "binde", 0, 200, "tahmin", "dürüst ustanın somunundaki doğal eksilme payı (hamur, fire, terazi)"),
    _p("usta", "kotu_hamur_binde", 40, "binde", 0, 1000, "tahmin", "dürüst ustanın da hamurunun ya da terazisinin şaştığı günlerin payı"),
    _p("usta", "kotu_hamur_sapma", 120, "binde", 0, 400, "tahmin", "şaşan günde somunun eksik kalan ağırlığı: masum eksik de vardır (K-0033 madde 1)"),
    _p("usta", "arpa_unu_fiyat", 3, "pul", 1, 300, "tahmin", "bir somunluk arpa ununun köydeki fiyatı; buğday ununun yaklaşık yarısı"),
    _p("usta", "karisim_ust_binde", 600, "binde", 0, 1000, "tasarim", "una bundan çok arpa katılmaz: hamur tutmaz"),
    _p("carsi", "esmer_binde", 100, "binde", 1, 1000, "tasarim", "somunun gözle görülür biçimde esmerleştiği arpa payı"),
    _p("carsi", "bot_karisim_binde", 250, "binde", 0, 1000, "tasarim", "sıkışan ve dürüst olmayan bot ustanın una kattığı arpa"),
    _p("carsi", "bot_narh_asim_binde", 1200, "binde", 1000, 5000, "tasarim", "sıkışan ve dürüst olmayan bot satıcının narhın üstüne koyduğu fiyat"),
    _p("carsi", "bayat_ucuz_binde", 800, "binde", 1, 1000, "tasarim", "bayat ekmek taze fiyatının bu payından ucuza verilirse hile sayılmaz"),
    _p("carsi", "gozcu_ucret", 60, "pul", 0, 1000, "tasarim", "gözcünün bir günlük ücreti (muhtesibin kesesinden)"),
    _p("carsi", "rapor_gun", 5, "gun", 1, 60, "tasarim", "aynı darlık için muhtesibin yeniden rapor yazmadığı gün; bundan eski gözlem rapora girmez"),
    # ── K-0036: dükkân el değiştirir. 0 ise batan dükkân kapanır ve kimse devralmaz (eski dünya) ──
    _p("usta", "devir_acik", 1, "adet", 0, 1, "tasarim", "boşalan fırın ve değirmen devralınabilir mi"),
    _p("usta", "devir_bedeli", 300, "pul", 0, 20000, "tasarim", "devralanın eski ustaya ödediği: tekne, kürek, tezgâh, müşteri"),
    _p("usta", "devir_sermaye", 1500, "pul", 0, 50000, "tasarim", "bot bedelin üstüne bu kadar işletme parası yoksa dükkâna girmez"),
    _p("usta", "devir_temkin_gun", 4, "gun", 0, 120, "tasarim", "botun boş dükkânı duyduktan sonra düşündüğü gün"),
    _p("usta", "devir_heves_binde", 100, "binde", 0, 1000, "tasarim", "koşulları tutan bot hanenin bir günde harekete geçme payı"),
    _p("usta", "acilis_somun", 25, "adet", 1, 500, "tasarim", "satışını henüz bilmeyen yeni ustanın pişirdiği en az somun"),
    _p("usta", "acilis_gun", 7, "gun", 1, 120, "tasarim", "yeni ustanın müşterisini tanıyana kadar bu tabanı koruduğu gün"),
    _p("usta", "acemilik_gun", 60, "gun", 0, 2000, "tasarim", "fırıncılık yapmamış ustanın hamuru daha sık şaşırdığı süre"),
    _p("usta", "acemi_hamur_binde", 120, "binde", 0, 1000, "tasarim", "acemi ustanın hamurunun şaştığı günlerin payı"),
    # ── K-0033: çarşı düzeni. Makam 0 ise o kurum yoktur ve dünya eskisi gibi işler (karşılaştırma ölçümü bununla yapılır) ──
    _p("carsi", "makam_muhtesip", 1, "adet", 0, 1, "tasarim", "şehirde muhtesip makamı var mı"),
    _p("carsi", "makam_kadi", 1, "adet", 0, 1, "tasarim", "şehirde kadı makamı var mı"),
    _p("carsi", "kisi_makam", 2, "kisi", 1, 20, "tasarim", "makam sahibi hanenin kişi sayısı"),
    _p("carsi", "kese_makam", 1500, "pul", 0, 100000, "tahmin", "makam sahibinin açılış kesesi"),
    _p("carsi", "makam_kese_alt", 1000, "pul", 0, 100000, "tasarim", "boşalan makama aday olmak için gereken kese (görünür ölçüt)"),
    _p("carsi", "harc_pul", 4, "pul", 0, 200, "tasarim", "çarşıdaki her dükkândan ve açık tezgâhtan günlük alınan harç"),
    _p("carsi", "harc_makam_binde", 550, "binde", 0, 1000, "tasarim", "harçtan muhtesibin kesesine kalan pay; gerisi hazineye"),
    _p("carsi", "kadi_ucret", 40, "pul", 0, 1000, "tasarim", "kadının hazineden aldığı günlük; hazinede ne varsa o kadar"),
    _p("carsi", "olcu_tolerans_binde", 80, "binde", 0, 500, "tasarim", "eksik sayılmayan ağırlık farkı (hamur payı)"),
    _p("carsi", "doyum_tolerans_binde", 60, "binde", 0, 500, "tasarim", "sofranın eksikliği fark etmediği pay"),
    _p("carsi", "bayat_doyum_binde", 100, "binde", 0, 500, "tasarim", "bayat somunun doyurmadaki eksiği: hafif ekmekle aynı cümleyi üretir"),
    _p("carsi", "guven_kaybi_adet", 5, "adet", 1, 30, "tasarim", "müşterinin bir ustayı bırakması için bir dönemde gözüyle göreceği eksik tartı"),
    _p("carsi", "sofra_bakis_gun", 7, "gun", 1, 60, "tasarim", "hanenin sofrasını hatırladığı gün"),
    _p("carsi", "sofra_supheli", 2, "adet", 1, 30, "tasarim", "bot hane bu kadar kez doymadan kalkınca ekmeği tarttırır"),
    _p("carsi", "istif_un", 150, "adet", 10, 10000, "tasarim", "fırın yanmazken depoda bu kadar un varsa inceleme istif dosyasına döner"),
    _p("carsi", "dosya_cevap_gun", 1, "gun", 1, 30, "tasarim", "hüküm verilmeden önce esnafa tanınan cevap süresi"),
    _p("carsi", "dosya_omur_gun", 5, "gun", 2, 60, "tasarim", "hüküm verilmeyen dosyanın düştüğü süre (G12)"),
    _p("carsi", "itiraz_gun", 2, "gun", 1, 30, "tasarim", "cezaya itiraz süresi; bu sürede para emanettedir"),
    _p("carsi", "ceza_birim", 60, "pul", 1, 5000, "tasarim", "ilk para cezası; tekrarında katlanır (Ladik belgesi: ihlal başına para cezası, tutar tasarım)"),
    _p("carsi", "ceza_ust", 240, "pul", 1, 20000, "tasarim", "bir cezanın üst sınırı: üstünü tahsil edecek kimse yok"),
    _p("carsi", "ceza_donem_ust", 480, "pul", 1, 50000, "tasarim", "bir hanenin bir dönemde ödeyebileceği cezaların toplamı"),
    _p("carsi", "ceza_kese_binde", 250, "binde", 1, 1000, "tasarim", "bir cezanın alabileceği kese payı: ceza kimseyi batırmaz (ölçülü tazir)"),
    _p("carsi", "agir_eksik_binde", 130, "binde", 0, 900, "tasarim", "bot muhtesip bundan az eksiği kaza sayar: uyarır, ceza kesmez"),
    _p("carsi", "ceza_donem_gun", 30, "gun", 1, 365, "tasarim", "ceza toplamının ve sabıkanın bakıldığı dönem"),
    _p("carsi", "kadi_gunluk", 2, "adet", 1, 50, "tasarim", "bot kadının bir günde baktığı dosya"),
    _p("carsi", "kadi_bekleme_gun", 7, "gun", 1, 60, "tasarim", "itirazın kadı önünde bekleyebileceği süre; aşılırsa kadının kusurudur"),
    _p("carsi", "defter_gun", 14, "gun", 3, 120, "tasarim", "temsilcinin makam defterinde geriye baktığı gün"),
    _p("carsi", "ihmal_gun", 10, "gun", 2, 120, "tasarim", "bir pazara bu kadar gün uğranmaması ihmaldir"),
    _p("carsi", "takinti_adet", 4, "adet", 2, 50, "tasarim", "şikâyetsiz aynı dükkâna bu kadar sonuçsuz teftiş takıntıdır"),
    _p("carsi", "bozulan_adet", 2, "adet", 1, 50, "tasarim", "bu kadar bozulan hüküm haksızlık kusurudur"),
    _p("carsi", "basamak_ara_gun", 7, "gun", 1, 60, "tasarim", "iki basamak arasında düzelmek için tanınan süre"),
    _p("carsi", "basamak_sonme_gun", 60, "gun", 7, 1000, "tasarim", "bu kadar gün kusursuz geçince bir basamak iner"),
    _p("carsi", "makam_cezasi", 200, "pul", 0, 10000, "tasarim", "hesap basamağında makam sahibinin hazineye ödediği"),
    _p("carsi", "sultan_yol_gun", 6, "gun", 1, 60, "tahmin", "haberin sultana varma süresi"),
    _p("carsi", "sorusturma_gun", 4, "gun", 1, 60, "tasarim", "sultanın görevlisinin şehirde tanık dinlediği süre"),
    _p("carsi", "zulum_adet", 3, "adet", 1, 50, "tasarim", "sultanın görevli göndermesi için gereken ayrı haksızlık haberi"),
    _p("carsi", "zulum_magdur", 2, "adet", 1, 50, "tasarim", "haberin en az bu kadar ayrı haneden gelmesi (tek kişinin husumeti yetmez)"),
    _p("carsi", "bot_hile_binde", 850, "binde", 500, 1000, "tasarim", "sıkışan ve dürüst olmayan bot ustanın kestiği somun ağırlığı"),
    _p("carsi", "durust_esik_binde", 400, "binde", 0, 1000, "tasarim", "huyu bunun altında kalan bot sıkışınca hileye, rüşvete yatkındır"),
    _p("carsi", "korku_gun", 45, "gun", 0, 365, "tasarim", "yakalanan botun yeniden hileye kalkmadığı gün"),
    _p("carsi", "dinlenme_gun", 3, "gun", 2, 30, "tasarim", "bot muhtesibin düzeninde pazara çıkmadığı gün aralığı"),
    _p("carsi", "teftis_gunluk", 1, "adet", 1, 20, "tasarim", "bot muhtesibin bir günde yaptığı teftiş"),
    _p("carsi", "hafta_gun", 7, "gun", 1, 30, "tasarim", "muhtesibin düzeninin döndüğü gün sayısı"),
)

TANIM_SURUMU = "P10"   # tanım kümesi (adlar, birimler) değişince artar; değerler değişince artmaz
# eski tanım → (yeni tanım, {eski_ad: yeni_ad ya da None = silindi}); D2
TANIM_GOCLERI: Dict[str, Tuple[str, dict]] = {
    "P1": ("P2", {"firinci_bekleme": None, "mal_satis_saati": None}),   # K-0010: saati bilen planlayıcı
    "P2": ("P3", {"kisi_basi_ekmek": ("kisi_basi_ekmek_binde", BINDE)}),  # K-0011: binde birimine (değer × BINDE)
    "P3": ("P4", {}),                                                      # K-0012: yalnız yeni parametreler
    "P5": ("P6", {}),                                                      # K-0022: ev emeği (yalnız yeni)
    "P6": ("P7", {}),                                                      # K-0024: usta günlük kapasitesi (yalnız yeni)
    "P7": ("P8", {"ev_emegi_esik": None}),                                 # K-0025: boğaz eşiği yerine geçim açığı
    "P8": ("P9", {}),                                                      # K-0028: sekiz hayat (yalnız yeni)
    "P9": ("P10", {}),                                                     # K-0033: çarşı düzeni (yalnız yeni)
    "P4": ("P5", {"isci_pazari_saati": None,                               # K-0017 (D6): gündelik iş görüldüğü turda ödenir
                  "ev_ekmegi_kalan": None}),                               # K-0019: ekmek yaşla küflenir, yarısı silinmez
}

def tur_saatleri(d) -> list:
    """K-0010: turlar gün başından sofraya eşit yayılır. Tek kaynak: dünya da buradan okur."""
    n = d["tur_sayisi"] + d["ek_tur"]
    return [d["gun_basi"] + t * (d["sofra_saati"] - d["gun_basi"]) // n for t in range(n)]


def _turda_acik(d, yer) -> bool:
    return any(d[f"{yer}_acilis"] <= s < d[f"{yer}_kapanis"] for s in tur_saatleri(d))


# Parametreler arası tutarlılık (K-0008, AI Studio): tek tek aralıkta olup birlikte çelişen kümeler reddedilir.
# Fiyat koşulları sabit fiyat dönemi içindir: fiyat piyasadan doğunca (dilim 3) marj kuralı motorun işi olur.
# P5 (K-0013): duyarlılık ölçümünde hiçbir ölçütü oynatmayan parametreler ve neden durdukları. Gerekçesiz etkisiz
# parametre kalmaz (`test_etkisiz_parametre_yok`); motor gelince gerekçe silinir, parametre etkili olmalı.
ETKISIZ_GEREKCE = {
    "hirsizlik_tutar": "botların hırsızlığı dilim 5'e ertelendi (tasarımcı kararı); yalnız oyuncu niyetiyle çalışır",
    "hirsizlik_basari": "aynı: hırsızlık motoru dilim 5'te kadıyla",
    "hirsiz_yakalanma": "aynı: hırsızlık motoru dilim 5'te kadıyla",
    "isci_alma_kat": "bağlayıcı değil: işçi gereken esnafın kesesi ölçülen aralıkta hep eşiğin üstünde (K-0019'da bir ölçümde etkili, K-0022'de yine etkisiz: sınırda)",
    "firin_saati": "yalnız defter ve mal hareketinin zaman damgası; davranış değiştirmez",
    "han_kapanis": "bağlayıcı değil: han işi sabah turlarında aranır; ölçülen aralıkta (10–24) kapanıştan önce biter",
    "bag_kapanis": "bağlayıcı değil: odun yedeği gün ortası turlarına yazılır; ölçülen aralıkta kapanıştan önce biter",
    "usta_gunluk_isleme": "güvenlik sınırı (K-0024): botlar her gün işyerinde işler, ham birikmez; yalnız gelmeyen usta ya da oyuncu birikimi bağlar (test_birikmis_ham_mal_gunluk_kapasiteyi_asamaz)",
    "cocuk_arasi_yil": "ilk yıllarda bağlamaz (K-0025): ilk 5 yılda hiçbir çocuk yetişkin yaşına varmaz, ev emeği için iki yetişkin zaten yeter; 3 yıl × 5 tohumda açlık 0,0503 / 0,0503. Etkisi doğum-ölüm motoruyla (dilim 8)",
}

TUTARLILIK = (
    (lambda d: d["firin_saati"] <= d["gun_basi"] <= d["ham_alim_saati"] <= d["isleme_saati"] <= d["sofra_saati"],
     "gün içi işlerin sırası bozuk (D6: fırın ≤ gün başı ≤ ham alım ≤ işleme ≤ sofra)"),
    (lambda d: d["ekmek_kuf_yaz_gun"] <= d["ekmek_kuf_kis_gun"], "ekmek sıcakta soğuktan geç küfleniyor"),
    (lambda d: d["sicak_ay_bas"] <= d["sicak_ay_son"], "sıcak mevsim ters"),
    (lambda d: d["kisi_alt"] <= d["kisi_ust"], "hane büyüklüğü aralığı ters"),
    (lambda d: d["yetiskin_dul"] <= d["kisi_dul"], "dul hanede kişiden çok yetişkin"),
    (lambda d: d["ham_deri_fiyat"] < d["deri_fiyat"], "debbağ açılışta her deride zarar ediyor"),
    (lambda d: d["ceza_birim"] <= d["ceza_ust"] <= d["ceza_donem_ust"], "ceza sınırları ters (K-0033)"),
    (lambda d: d["hamur_sapma_binde"] <= d["doyum_tolerans_binde"] <= d["olcu_tolerans_binde"],
     "dürüst somun eksik sayılıyor (K-0033: hamur payı ≤ sofra payı ≤ ölçü payı)"),
    (lambda d: d["dosya_cevap_gun"] < d["dosya_omur_gun"], "dosya cevap süresinden önce düşüyor (K-0033)"),
    (lambda d: d["deri_kosum"] * d["deri_fiyat"] < d["kosum_fiyat"], "saraç açılışta her koşumda zarar ediyor"),
    (lambda d: d["yun_fiyat"] < d["ip_satis"], "ip yünden ucuz: eğirmek zarar ettirir"),
    (lambda d: d["calisma_yasi"] <= d["yetiskin_yasi"], "çalışma yaşı yetişkinlikten büyük (K-0025)"),
    (lambda d: d["yun_fiyat"] < d["ham_fiyat"], "yün ipten pahalı: ev emeği zarar ettirir"),
    (lambda d: d["kervan_isi_alt"] <= d["kervan_isi_ust"], "kervan işi aralığı ters"),
    (lambda d: d["carsi_acilis"] < d["carsi_kapanis"], "çarşı açılmadan kapanıyor"),
    (lambda d: d["han_acilis"] < d["han_kapanis"], "han açılmadan kapanıyor"),
    (lambda d: d["bag_acilis"] < d["bag_kapanis"], "bağ açılmadan kapanıyor"),
    (lambda d: d["gun_basi"] + d["tur_sayisi"] + d["ek_tur"] <= d["sofra_saati"], "turlar sofradan sonra bitiyor"),
    (lambda d: d["sofra_saati"] <= d["eve_donus_saati"] < GUN_SAAT, "eve dönüş sofradan önce ya da gün dışında"),
    (lambda d: _turda_acik(d, "carsi"), "çarşı hiçbir turda açık değil: kimse ekmek alamaz (K-0010)"),
    (lambda d: _turda_acik(d, "han"), "han hiçbir turda açık değil: işçi pazarı kurulamaz (K-0010)"),
    (lambda d: d["bugday_fiyat"] < d["un_fiyat"], "değirmenci açılışta her somunda zarar ediyor"),
    (lambda d: d["un_fiyat"] < d["ekmek_fiyat"], "fırıncı açılışta her somunda zarar ediyor"),
    (lambda d: d["katik_toptan"] < d["katik_fiyat"], "bakkal açılışta her payda zarar ediyor"),
    (lambda d: d["uyum_alt_binde"] <= d["uyum_ust_binde"], "uyum hızı aralığı ters"),
    (lambda d: d["sadakat_alt_binde"] <= d["sadakat_ust_binde"], "sadakat aralığı ters"),
    (lambda d: d["kervan_butce_alt"] <= d["kervan_butce_ust"], "kervan bütçesi aralığı ters"),
    (lambda d: d["kervan_kalis_alt"] <= d["kervan_kalis_ust"], "kervan kalışı aralığı ters"),
    (lambda d: d["kervan_mevsim_bas"] <= d["kervan_mevsim_son"], "kervan mevsimi ters"),
)


class Parametreler:
    """Değişmez parametre kümesi. Parametreler(gundelik=120) yalnız tanımlı adları, aynı tipte ve aralık içinde kabul eder."""

    __slots__ = ("_d", "_degisen")

    def __init__(self, **degisen: Sayi) -> None:
        tanim = {p.ad: p for p in TANIM}
        d: Dict[str, Sayi] = {p.ad: p.deger for p in TANIM}
        for ad, v in degisen.items():
            p = tanim.get(ad)
            if p is None:
                raise ValueError(f"bilinmeyen parametre: {ad}")
            if isinstance(v, bool) or not isinstance(v, (int, float)) or (isinstance(p.deger, int) and not isinstance(v, int)):
                raise ValueError(f"{ad} için tip yanlış: {v!r} ({p.birim})")
            if not (p.alt <= v <= p.ust):
                raise ValueError(f"{ad}={v} izinli aralığın dışında [{p.alt}, {p.ust}] {p.birim}")
            d[ad] = v
        for kosul, neden in TUTARLILIK:
            if not kosul(d):
                raise ValueError(f"tutarsız parametreler: {neden}")
        object.__setattr__(self, "_d", d)
        object.__setattr__(self, "_degisen", {a: d[a] for a in sorted(degisen) if d[a] != tanim[a].deger})

    def __getattr__(self, ad: str) -> Sayi:
        try:
            return self._d[ad]
        except KeyError:
            raise AttributeError(f"bilinmeyen parametre: {ad}") from None

    def __setattr__(self, ad, v) -> None:
        raise AttributeError("parametreler değişmez; yeni bir Parametreler nesnesi kur")

    def degisen(self) -> Dict[str, Sayi]:
        """Varsayılandan farklı olanlar (kayda bunlar yazılır)."""
        return dict(self._degisen)

    def iz(self) -> str:
        return hashlib.sha256(json.dumps([TANIM_SURUMU, sorted(self._d.items())]).encode()).hexdigest()[:IZ_UZUNLUK]

    def kaydet(self) -> dict:
        return {"tanim": TANIM_SURUMU, "degisen": self.degisen()}

    @classmethod
    def yukle(cls, k: dict) -> "Parametreler":
        tanim, degisen = k.get("tanim"), dict(k.get("degisen", {}))
        while tanim != TANIM_SURUMU:
            if tanim not in TANIM_GOCLERI:
                raise ValueError(f"bilinmeyen parametre tanımı: {tanim} (D2)")
            tanim, ad_haritasi = TANIM_GOCLERI[tanim]
            yeni = {}
            for a, v in degisen.items():
                hedef = ad_haritasi.get(a, a)
                if isinstance(hedef, tuple):             # (yeni ad, çarpan): birim değişikliği
                    hedef, v = hedef[0], v * hedef[1]
                if hedef is not None:
                    yeni[hedef] = v
            degisen = yeni
        return cls(**degisen)


VARSAYILAN = Parametreler()
