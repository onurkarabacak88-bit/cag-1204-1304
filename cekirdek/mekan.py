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

# yer: (sur içinde mi, açılış saati, kapanış saati)
YERLER: Dict[str, Tuple[bool, int, int]] = {
    "ev": (True, 0, 24),
    "carsi": (True, 6, 20),
    "han": (True, 5, 20),
    "kapi": (True, 0, 24),
    "bag": (False, 5, 19),   # Talas yolundaki bağlar: sur dışı
}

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
}


@dataclass
class Mekan:
    konum: Dict[int, str] = field(default_factory=dict)
    kapilar_kapali: bool = False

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
        if YERLER[burasi][0] != YERLER[yer][0] and mekan.kapilar_kapali:
            return False, "kapılar kapalı"
        return True, ""
    izinli = EYLEM_YERI.get(eylem, set())
    if izinli is not None and burasi not in izinli:
        return False, f"{eylem} burada yapılmaz ({burasi})"
    _, acilis, kapanis = YERLER[burasi]
    if not (acilis <= an < kapanis):
        return False, f"{burasi} şu an kapalı"
    if karsi is not None and konum(mekan, karsi) != burasi:
        return False, "karşı taraf burada değil"
    return True, ""
