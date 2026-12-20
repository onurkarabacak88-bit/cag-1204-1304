"""Defter: oyundaki her para hareketi iki hesap arasında bir aktarımdır (Evvel'in tek defter ilkesi).

Kural:
  · Para tam sayı PUL olarak tutulur (1 G = 100 pul). Kayan nokta yok, sapma yok.
  · Hesap bakiyesini yalnız bu modül değiştirir. Başka hiçbir modül `bakiye`ye yazamaz.
  · Hiçbir hesap eksiye düşemez; borç ayrı bir kontrattır (kontrat modülü), defterde eksi bakiye değildir.
  · "dis" (dış dünya: kervanlar, uzak pazarlar) sınırsız bir hesaptır; şehre giren ve çıkan para orada izlenir.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional

PUL_PER_G = 100
DIS = "dis"


def g_to_pul(g: float) -> int:
    return int(round(g * PUL_PER_G))


def pul_to_g(p: int) -> float:
    return p / PUL_PER_G


@dataclass
class Hareket:
    gun: int
    saat: int
    kaynak: str
    hedef: str
    pul: int
    tur: str
    aciklama: str = ""


@dataclass
class Defter:
    bakiye: Dict[str, int] = field(default_factory=dict)
    hareketler: List[Hareket] = field(default_factory=list)
    dis_net: int = 0  # şehre dışarıdan giren - çıkan (pul)

    def hesap_ac(self, hesap: str, pul: int = 0) -> None:
        if hesap in self.bakiye:
            raise ValueError(f"hesap zaten var: {hesap}")
        if pul < 0:
            raise ValueError("açılış bakiyesi eksi olamaz")
        self.bakiye[hesap] = pul

    def aktar(self, kaynak: str, hedef: str, pul: int, tur: str, gun: int, saat: int,
              aciklama: str = "", kismi: bool = False) -> int:
        """Aktarılan pul miktarını döner. kismi=True ise kaynakta ne varsa o kadarı gider."""
        if pul <= 0 or kaynak == hedef:
            return 0
        if kaynak != DIS:
            mevcut = self.bakiye[kaynak]
            if mevcut < pul:
                if not kismi:
                    return 0
                pul = mevcut
            if pul <= 0:
                return 0
            self.bakiye[kaynak] = mevcut - pul
        else:
            self.dis_net += pul
        if hedef != DIS:
            self.bakiye[hedef] = self.bakiye[hedef] + pul
        else:
            self.dis_net -= pul
        self.hareketler.append(Hareket(gun, saat, kaynak, hedef, pul, tur, aciklama))
        return pul

    def toplam(self) -> int:
        return sum(self.bakiye.values())

    def denetle(self, baslangic_toplam: int) -> int:
        """Korunum sapması (pul). Doğru defterde her zaman 0."""
        return self.toplam() - baslangic_toplam - self.dis_net

    def tur_ozeti(self) -> Dict[str, int]:
        o: Dict[str, int] = {}
        for h in self.hareketler:
            o[h.tur] = o.get(h.tur, 0) + h.pul
        return o
