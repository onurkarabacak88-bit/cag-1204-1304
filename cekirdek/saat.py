"""Saat ve günlük: tek zaman adımı, tohumlu rastgelelik, eklemeli olay günlüğü.

Kural:
  · Simülasyonun içinde `random` modülü ya da `Math.random` kullanılmaz; yalnız `Zar`.
  · Aynı tohum + aynı niyet listesi = aynı dünya (yeniden oynatma bunun üstüne kurulur).
  · Günlük yalnız eklenir; geçmiş kayıt değiştirilmez.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any, Dict, List, Sequence, TypeVar

from .parametreler import VARSAYILAN

T = TypeVar("T")


class Zar:
    """mulberry32 — prototiptekiyle aynı aile; hızlı, tohumlu, taşınabilir."""

    def __init__(self, tohum: int):
        self.d = tohum & 0xFFFFFFFF

    def __call__(self) -> float:
        self.d = (self.d + 0x6D2B79F5) & 0xFFFFFFFF
        t = self.d
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296

    def aralik(self, a: int, b: int) -> int:
        return a + int(self() * (b - a + 1))

    def sec(self, dizi: Sequence[T]) -> T:
        return dizi[int(self() * len(dizi))]

    def karistir(self, dizi: List[T]) -> List[T]:
        d = list(dizi)
        for i in range(len(d) - 1, 0, -1):
            j = int(self() * (i + 1))
            d[i], d[j] = d[j], d[i]
        return d


def alt_zar(*anahtar) -> Zar:
    """Ana akışı kaydırmayan, anahtardan türeyen ayrı zar (yan olaylar: hırsızlık vb.). Algoritma sabitleri yapısaldır."""
    d = 0
    anahtar = tuple(int.from_bytes(hashlib.sha256(k.encode()).digest()[:4], "big") if isinstance(k, str) else k
                    for k in anahtar)   # K-0028: mekanizma adı da anahtar olabilir (akış zarı)
    for k, carpan in zip(anahtar, (1000003, 7919, 104729, 1)):
        d ^= k * carpan
    return Zar(d)


@dataclass
class Olay:
    gun: int
    saat: int
    tur: str
    aktor: Any
    veri: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Saat:
    gun: int = 0
    saat: int = VARSAYILAN.gun_basi
    gunluk: List[Olay] = field(default_factory=list)

    def yaz(self, tur: str, aktor: Any, **veri: Any) -> Olay:
        o = Olay(self.gun, self.saat, tur, aktor, veri)
        self.gunluk.append(o)
        return o
