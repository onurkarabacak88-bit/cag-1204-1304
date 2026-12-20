"""Teklif nesnesi (G9): görünen = gerçek.

Kabul edilen nesne aynen icra edilir. Son geçerlilik anı geçtiyse teklif düşer ve sebebi söylenir.
Para yetmezse karşılanabilen en büyük miktar satılır (asgari miktarın altına düşmeden).
Satılan miktar teklifin kalanından düşer; aynı mal iki alıcıya satılamaz (D5).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

from .defter import Defter
from .parametreler import BINDE, SONSUZ_AN


@dataclass
class Teklif:
    no: int
    satici: str      # defter hesabı
    mal: str
    fiyat: int       # birim, pul
    miktar: int      # kalan
    asgari: int = 1
    son_an: int = SONSUZ_AN   # mutlak saat (gün × GUN_SAAT + saat)
    parti: Optional[int] = None   # K-0007: mal defterindeki parti; verilirse miktar oradan okunur

    def metin(self) -> str:
        asg = f", en az {self.asgari}" if self.asgari > 1 else ""
        return f"{self.mal}: tanesi {self.fiyat} pul, {self.miktar} adet{asg}"


def kabul(defter: Defter, alici: str, t: Teklif, istenen: int, an: int, gun: int, saat: int,
          md=None) -> Tuple[int, str]:
    """(satılan adet, sebep) döner. Para ve mal aynı işlemde el değiştirir (D4).
    md (mal defteri) verilirse teklif partiye bağlıdır: kalan miktar partinin gerçek miktarıdır ve satış
    ticaret.satis ile yürür (K-0007)."""
    if md is not None:
        p = md.partiler.get(t.parti) if t.parti is not None else None
        t.miktar = p.miktar if p is not None and p.sahipler == {t.satici: BINDE} else 0
    if istenen <= 0:
        return 0, "istenen miktar yok"
    if t.fiyat < 0 or t.miktar < 0:
        raise ValueError("geçersiz teklif")
    if an > t.son_an:
        return 0, "teklifin süresi doldu"
    if t.miktar <= 0:
        return 0, "mal kalmadı"
    karsilanir = defter.bakiye[alici] // t.fiyat if t.fiyat > 0 else istenen
    q = min(istenen, t.miktar, karsilanir)
    if q < t.asgari:
        return 0, f"en az {t.asgari} adet satılır" if karsilanir >= t.asgari else "para yetmiyor"
    if md is not None:
        from .ticaret import satis
        if not satis(defter, md, t.satici, alici, t.parti, q, t.fiyat, gun, saat, t.mal):
            return 0, "işlem tamamlanamadı"
    elif not defter.islem([(alici, t.satici, q * t.fiyat)], t.mal, gun, saat, f"teklif {t.no}"):
        return 0, "işlem tamamlanamadı"
    t.miktar -= q
    return q, ""
