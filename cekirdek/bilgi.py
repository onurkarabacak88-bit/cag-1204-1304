"""Bilgi kaydı (G11, K-0020): her aktör yalnız kendi görünümünden karar verir; görünümdeki her bilgi bir kaynak ve
bir öğrenme anı taşır. Öğrenme anı olayın anından önce olamaz. Söylenti ayrı bir kaynaktır ve yanlış olabilir.

Anlar mutlak saattir: gün × GUN_SAAT + saat.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Union

KAYNAKLAR = ("gordu", "duydu", "soylenti", "kendi", "eski_kayit")


@dataclass(frozen=True)
class Bilgi:
    konu: str                      # ör. "hirsiz", "kapilar"
    deger: Union[int, bool, str]   # ör. failin hane kimliği, kapıların kapalı olması
    kaynak: str                    # KAYNAKLAR'dan biri
    olay_an: int                   # olayın gerçekleştiği an
    ogrenme_an: int                # aktörün öğrendiği an

    def __post_init__(self):
        if self.kaynak not in KAYNAKLAR:
            raise ValueError(f"bilinmeyen bilgi kaynağı: {self.kaynak}")
        if self.ogrenme_an < self.olay_an:
            raise ValueError("bilgi olaydan önce öğrenilemez (G11)")
