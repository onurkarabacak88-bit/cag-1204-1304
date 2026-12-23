"""Mekân: her niyetin tek ön koşul kapısı (G10, D5).

`yapabilir_mi(mekan, aktor, eylem, an, yer=None, karsi=None)` → (bool, sebep)
  · aktör bulunduğu yerde iş yapar; karşı taraf da orada olmalı
  · yer açık saatte olmalı
  · surların dışına/içine geçiş, kapılar kapalıyken yapılamaz
Konum tek değerdir: bir kişi aynı anda iki yerde olamaz (D5).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional, Tuple

from .eylemler import TABLO
from .parametreler import GUN_SAAT, VARSAYILAN, Parametreler

# yer → sur içinde mi (yapısal: şehrin biçimi). Açılış ve kapanış saatleri parametredir (K-0008).
YERLER: Dict[str, bool] = {
    "ev": True,
    "carsi": True,
    "han": True,
    "kapi": True,
    "bag": False,   # Talas yolundaki bağlar: sur dışı
}


def acik_saatler(p: Parametreler, yer: str) -> Tuple[int, int]:
    if yer in ("carsi", "han", "bag"):
        return getattr(p, f"{yer}_acilis"), getattr(p, f"{yer}_kapanis")
    return 0, GUN_SAAT

# eylem → hangi yerlerde yapılabilir (None: her yerde)
EYLEM_YERI: Dict[str, Optional[set]] = {
    "is_ara": {"han", "kapi"},
    "isci_al": {"han", "kapi"},
    "ekmek_al": {"carsi"},
    "firin_isle": {"carsi"},
    "cebe_el": {"han", "carsi"},
    "odun": {"bag"},
    "bekle": None,
    "git": None,
    # K-0028: hayat eylemleri. Söz ve kabul karşı tarafla aynı yerde olur (eylemin içinde denetlenir).
    "al": {"carsi"}, "tezgah_ac": {"carsi"}, "topla": {"carsi"}, "onarim_birak": {"carsi"},
    "ode": None, "talep": None, "kabul": None, "uret": None, "kulak_ver": None,
    **{e.ad: {e.yer} if e.yer else None for e in TABLO.values()},   # K-0032, K-0033
}


@dataclass
class Mekan:
    konum: Dict[int, str] = field(default_factory=dict)
    kapilar_kapali: bool = False
    p: Parametreler = VARSAYILAN

    def tasi(self, aktor: int, yer: str) -> None:
        if yer not in YERLER:
            raise ValueError(f"bilinmeyen yer: {yer}")
        self.konum[aktor] = yer


def konum(mekan: Mekan, aktor: int) -> str:
    return mekan.konum.get(aktor, "ev")


def yapabilir_mi(mekan: Mekan, aktor: int, eylem: str, an: int, yer: Optional[str] = None,
                 karsi: Optional[int] = None) -> Tuple[bool, str]:
    burasi = konum(mekan, aktor)
    if eylem == "git":
        if yer not in YERLER:
            return False, "bilinmeyen yer"
        if YERLER[burasi] != YERLER[yer] and mekan.kapilar_kapali:
            return False, "kapılar kapalı"
        return True, ""
    izinli = EYLEM_YERI.get(eylem, set())
    if izinli is not None and burasi not in izinli:
        return False, f"{eylem} burada yapılmaz ({burasi})"
    acilis, kapanis = acik_saatler(mekan.p, burasi)
    if not (acilis <= an < kapanis):
        return False, f"{burasi} şu an kapalı"
    if karsi is not None and konum(mekan, karsi) != burasi:
        return False, "karşı taraf burada değil"
    return True, ""
