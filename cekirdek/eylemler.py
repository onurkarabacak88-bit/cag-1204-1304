"""Çarşı düzeninin eylem ve kural TABLOLARI (K-0032, K-0033). Burada kod dalı yok, yalnız veri var.

Yeni bir eylem eklemek için: (1) buraya bir satır, (2) carsi_duzeni.py ya da usta.py içinde `_e_<ad>` yöntemi,
(3) arayuz/carsi_metin.py içinde komut ve cümleler. test_her_eylemin_isleyeni_ve_cumlesi_var eksik kalanı söyler.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Tuple


@dataclass(frozen=True)
class Eylem:
    ad: str
    sinif: str                      # "tur": günün bir turunu harcar · "karar": sabah verilir, tur harcamaz
    yer: Optional[str] = None       # yapıldığı yer (None: her yer)
    makam: Optional[str] = None     # yalnız bu makamın sahibi yapabilir
    hedef: bool = False             # başka bir haneyi hedefler


MUHTESIP, KADI = "muhtesip", "kadi"
MAKAMLAR = (MUHTESIP, KADI)
MAKAM_ADI = {MUHTESIP: "Muhtesip", KADI: "Kadı"}

_LISTE = (
    # dükkân sahibinin sabah kararları (K-0032)
    Eylem("fiyat", "karar"), Eylem("gramaj", "karar"), Eylem("un_al", "karar"), Eylem("odun_al", "karar"),
    Eylem("pisir", "karar"), Eylem("karistir", "karar"), Eylem("eve_ayir", "karar"),
    # dükkân el değiştirir (K-0036)
    Eylem("devral", "tur", "carsi"), Eylem("dukkan_birak", "tur"),
    # herkes
    Eylem("tart", "tur", "carsi", hedef=True), Eylem("sikayet", "tur", "carsi", hedef=True), Eylem("sor", "tur", hedef=True),
    Eylem("cevap", "tur"), Eylem("itiraz", "tur"), Eylem("teklif", "tur", hedef=True), Eylem("reddet", "tur"),
    # muhtesip
    Eylem("duzen", "karar", makam=MUHTESIP), Eylem("gez", "tur", None, MUHTESIP),
    Eylem("teftis", "tur", None, MUHTESIP, True), Eylem("bildir", "tur", makam=MUHTESIP),
    Eylem("gozcu", "tur", None, MUHTESIP, True), Eylem("sucla", "tur", makam=MUHTESIP, hedef=True),
    Eylem("hukum", "tur", makam=MUHTESIP), Eylem("beyan", "tur", makam=MUHTESIP),
    # kadı
    Eylem("hukmet", "tur", "carsi", KADI), Eylem("narh", "tur", "carsi", KADI),
)
TABLO: Dict[str, Eylem] = {e.ad: e for e in _LISTE}
KARARLAR = frozenset(e.ad for e in _LISTE if e.sinif == "karar")
MAKAM_EYLEMLERI = frozenset(e.ad for e in _LISTE if e.makam)

PAZARLAR: Tuple[str, ...] = ("carsi", "han")   # un handa satılır (K-0037); denetlenen pazarlar; yeni pazar buraya ve mekan.YERLER'e yazılır

# Dosya türü → kadının önünde bunu tek başına ispatlayan deliller. Söylenti hiçbir türde ispat değildir.
DOSYA_TURLERI: Dict[str, Tuple[str, ...]] = {
    "gramaj": ("tarti", "tanik"), "narh": ("ilan", "tanik"), "istif": ("depo", "tanik"),
    "karisim": ("hamur", "tanik"), "bayat": ("yas", "tanik"),
}
SEBEPLER = tuple(DOSYA_TURLERI) + ("haksizlik", "ihmal", "rusvet")
CEVAPLAR = ("kabul", "inkar")
HUKUMLER = ("birak", "ogut", "uyari", "ceza", "uzlastir")
KADI_HUKUMLERI = ("onayla", "boz")
TEKLIFLER = ("rusvet", "hatir", "tehdit", "sus_payi")     # iki kişi arasında, gizli; oneriler listesinde yaşar

# Makam sahibinin karşılaştığı basamaklar (K-0033, 7 ve 7b). Her kusur bir basamak çıkarır; ispatlı rüşvet sona atlatır.
BASAMAKLAR = ("haber", "uyari", "hesap", "azil")
KUSUR_ADI = {"ihmal": "pazarı boşlamak", "takinti": "sorunsuz dükkânı durmadan denetlemek", "haksizlik": "bozulan hükümler",
             "rusvet": "rüşvet", "bekleyen_dosya": "dosyaları bekletmek", "zulum": "delilsiz hüküm"}

SIRLAR = ("hafif", "rusvet")    # ağızdan ağıza geçen, sahibinin duyulmasını istemediği bilgi konuları
