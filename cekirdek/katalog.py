"""Katalog (K-0026 M9, K-0028): meslekler ve başlangıç hayatları VERİDİR, çekirdekte kod dalı değildir.

Bir meslek kaydı *ne* yapıldığını söyler; *nasıl* yapıldığını genel mekanizmalar (cekirdek/hayat.py) bilir:
  · isleme   — girdiyi (tezgâhtan ya da köyden) alır, süre boyunca işler (üretim partisi, girdi kilitli), çıktıyı satar
  · dogal    — dış dünyadan (tarla, orman, sürü) getirir; getirdiği miktar aletine (koşum) bağlıdır
  · ev_emegi — evde, bakım saatinden artan saatle girdiyi çıktıya çevirir
  · araci    — başkasının çıktısını tezgâhtan alır, kervana ya da köye satar; sipariş için avans verir
Sayılar burada yazılmaz (P1): her sayısal alan parametre sicilindeki bir adın kendisidir, ya da tam sayıdır
(oyun dışı eklemeler, ör. testteki seyyar satıcı).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple, Union

Sayi = Union[int, str]   # tam sayı ya da parametre adı


@dataclass(frozen=True)
class Meslek:
    ad: str
    girdi: Optional[str]                 # girdi malı (None: girdisi yok)
    cikti: str                           # ürettiği mal
    yer: str                             # işyeri ve satış yeri
    hane_sayisi: Sayi
    kese: Sayi
    tip: str = "isleme"                  # isleme | dogal | ev_emegi | araci
    girdi_birim: Sayi = 1                # bir çıktı için girdi
    sure: Sayi = 0                       # üretim süresi (gün); 0: aynı gün
    fiyat: Sayi = 0                      # açılış satış fiyatı (pul); sonra piyasadan
    girdi_kaynak: str = "tezgah"         # tezgah | koy
    girdi_fiyat: Sayi = 0                # köyden alımda birim bedel
    alici: Tuple[str, ...] = ("tezgah",) # çıktıyı kim alır: tezgah (şehirli), koy, kervan
    kisi: Optional[Sayi] = None          # hane büyüklüğü (None: genel aralık)
    yetiskin: Optional[Sayi] = None      # açılış yetişkini (None: genel parametre)
    acilis_stok: Tuple[Tuple[str, Sayi], ...] = ()
    yan_cikti: Tuple[Tuple[str, Sayi], ...] = ()   # doğal üretimde ikinci mal (köylünün yünü)
    alet: Optional[str] = None           # yıpranan alet malı (köylünün koşumu)
    alet_omur: Sayi = 0
    hizmet: Optional[str] = None         # onarım hizmeti verdiği alet malı (saraç: koşum)
    hizmet_ucret: Sayi = 0
    toplar: Tuple[str, ...] = ()         # aracı: tezgâhtan topladığı mallar
    gunluk: Sayi = 1                     # bir günde başlatılabilen üretim partisi (kapasite)
    kendi_ekmegi: bool = False           # ekmeğini kendi tarlasından ve fırınından yer (köylü): şehirden almaz
    kaynak: str = "tasarim"


@dataclass(frozen=True)
class Hayat:
    """Başlangıç hayatı: oyuncunun doğabileceği adlı bir hane. Bot da aynı haneyi aynı kurallarla yaşatır (M5)."""
    ad: str
    meslek: str
    lakap: str


@dataclass
class Katalog:
    meslekler: Dict[str, Meslek] = field(default_factory=dict)
    hayatlar: List[Hayat] = field(default_factory=list)

    def ekle(self, kayit) -> None:
        if isinstance(kayit, Meslek):
            if kayit.ad in self.meslekler:
                raise ValueError(f"meslek zaten katalogda: {kayit.ad}")
            self.meslekler[kayit.ad] = kayit
        elif isinstance(kayit, Hayat):
            self.hayatlar.append(kayit)
        else:
            raise TypeError("katalog yalnız Meslek ve Hayat kaydı alır")

    def kaydet(self) -> dict:
        return {"meslekler": [asdict(m) for m in self.meslekler.values()], "hayatlar": [asdict(h) for h in self.hayatlar]}

    @classmethod
    def yukle(cls, k: dict) -> "Katalog":
        kat = cls()
        for m in k["meslekler"]:
            kat.ekle(Meslek(**{a: tuple(tuple(x) if isinstance(x, list) else x for x in v) if isinstance(v, list) else v
                               for a, v in m.items()}))
        for h in k["hayatlar"]:
            kat.ekle(Hayat(**h))
        return kat

    @classmethod
    def ilk_halka(cls) -> "Katalog":
        k = cls()
        for m in ILK_HALKA_MESLEKLER:
            k.ekle(m)
        for h in HAYATLAR:
            if h.meslek in k.meslekler or h.meslek in ESKI_MESLEKLER:
                k.ekle(h)
        return k

    @classmethod
    def varsayilan(cls) -> "Katalog":
        k = cls.ilk_halka()
        for m in IKINCI_HALKA_MESLEKLER:
            k.ekle(m)
        for h in HAYATLAR:
            if h.meslek in (m.ad for m in IKINCI_HALKA_MESLEKLER):
                k.ekle(h)
        return k


# Eski çekirdek türlerinden türeyen meslekler (dunya.meslek): bunlar katalog kaydı olmadan da yaşar (cırcır, M9).
ESKI_MESLEKLER = ("hamal", "firinci", "degirmenci")

ILK_HALKA_MESLEKLER = (
    Meslek(ad="sarac", girdi="deri", cikti="kosum", yer="carsi", hane_sayisi="hane_sarac", kese="kese_sarac",
           girdi_birim="deri_kosum", sure="sarac_gun", fiyat="kosum_fiyat", alici=("koy", "kervan", "tezgah"),
           acilis_stok=(("deri", "acilis_deri"),), hizmet="kosum", hizmet_ucret="onarim_ucret", kaynak="tahmin"),
    Meslek(ad="koylu", girdi=None, cikti="odun", yer="carsi", hane_sayisi="hane_koylu", kese="kese_koylu", tip="dogal",
           girdi_birim="koylu_odun", fiyat="odun_geliri", yan_cikti=(("yun", "koylu_yun"),),
           alet="kosum", alet_omur="kosum_omur", kendi_ekmegi=True, acilis_stok=(("kosum_yipranmis", 1),), kaynak="tahmin"),   # Codex: koşumu yıpranmış başlar
    Meslek(ad="dul", girdi="yun", cikti="ham", yer="carsi", hane_sayisi="hane_dul", kese="kese_dul", tip="ev_emegi",
           fiyat="ip_satis", girdi_kaynak="tezgah", girdi_fiyat="yun_fiyat", kisi="kisi_dul", yetiskin="yetiskin_dul",
           acilis_stok=(("yun", "acilis_yun"),), kaynak="tahmin"),
)

IKINCI_HALKA_MESLEKLER = (
    Meslek(ad="debbag", girdi="ham_deri", cikti="deri", yer="carsi", hane_sayisi="hane_debbag", kese="kese_debbag",
           sure="tabaklama_gun", fiyat="deri_fiyat", girdi_kaynak="koy", gunluk="debbag_gunluk", girdi_fiyat="ham_deri_fiyat",
           acilis_stok=(("ham_deri", "acilis_ham_deri"),), kaynak="tahmin"),
    Meslek(ad="tuccar", girdi=None, cikti="ticaret_mali", yer="carsi", hane_sayisi="hane_tuccar", kese="kese_tuccar",
           tip="araci", toplar=("ham", "kosum"), alici=("kervan", "koy"), kaynak="tahmin"),   # deri saracın girdisi: tüccar onu kapmaz
)

HAYATLAR = (
    Hayat("Hasan", "hamal", "Hamal Hasan"),
    Hayat("Vartan", "sarac", "Saraç Vartan"),
    Hayat("İlyas", "koylu", "Köylü İlyas"),
    Hayat("Hatice", "dul", "Dul Hatice"),
    Hayat("Yusuf", "firinci", "Fırıncı Yusuf"),
    Hayat("Yakub", "degirmenci", "Değirmenci Yakub"),
    Hayat("Meryem", "tuccar", "Tüccar Meryem"),
    Hayat("Mihran", "debbag", "Debbağ Mihran"),
)
