"""Mal defteri (K-0005): mal da defterde, sahiplik parti düzeyinde (M3, G8).

Bir parti: tek tür mal, miktar, sahipler (binde pay, toplam 1000). Ortaklık bir partinin birden çok sahibi olmasıdır;
borçlunun payı ile ortağın payı hiçbir zaman karışmaz.

Hareket türleri (K-0002 A3): uretim (doğal üretim, alım), donusum_girdi, donusum_cikti, tuketim, kayip, bolme.
Korunum: her mal için üretim + dönüşüm çıktısı − dönüşüm girdisi − tüketim − kayıp = eldeki (denetle() → 0).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class Parti:
    no: int
    mal: str
    miktar: int
    sahipler: Dict[str, int]  # hesap -> binde pay


@dataclass
class MalHareketi:
    no: int
    tur: str          # neden kodu (G8)
    cins: str         # uretim | donusum_girdi | donusum_cikti | tuketim | kayip | bolme
    parti: int
    mal: str
    miktar: int
    gun: int
    saat: int
    aciklama: str = ""


def _gecerli_paylar(s: Dict[str, int]) -> bool:
    return bool(s) and all(isinstance(v, int) and v > 0 for v in s.values()) and sum(s.values()) == 1000


@dataclass
class MalDefteri:
    partiler: Dict[int, Parti] = field(default_factory=dict)
    hareketler: List[MalHareketi] = field(default_factory=list)
    _sayac: int = 0

    def _yeni_no(self) -> int:
        self._sayac += 1
        return self._sayac

    def _yaz(self, tur, cins, parti, mal, miktar, gun, saat, aciklama="") -> None:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        self.hareketler.append(MalHareketi(len(self.hareketler) + 1, tur, cins, parti, mal, miktar, gun, saat, aciklama))

    def uret(self, sahipler: Dict[str, int], mal: str, miktar: int, tur: str, gun: int, saat: int, aciklama: str = "") -> int:
        if miktar <= 0 or not _gecerli_paylar(sahipler):
            raise ValueError("geçersiz üretim")
        p = Parti(self._yeni_no(), mal, miktar, dict(sahipler))
        self.partiler[p.no] = p
        self._yaz(tur, "uretim", p.no, mal, miktar, gun, saat, aciklama)
        return p.no

    def _azalt(self, parti_no: int, miktar: int, tur: str, cins: str, gun: int, saat: int) -> int:
        p = self.partiler.get(parti_no)
        if p is None or miktar <= 0 or p.miktar < miktar:
            return 0
        p.miktar -= miktar
        self._yaz(tur, cins, parti_no, p.mal, miktar, gun, saat)
        if p.miktar == 0:
            del self.partiler[parti_no]  # boşalan parti budanır; hareketleri defterde kalır
        return miktar

    def tuket(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        return self._azalt(parti_no, miktar, tur, "tuketim", gun, saat)

    def kayip(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        return self._azalt(parti_no, miktar, tur, "kayip", gun, saat)

    def bol(self, parti_no: int, miktar: int, yeni_sahipler: Dict[str, int], tur: str = "aktarim", gun: int = 0, saat: int = 0) -> Optional[int]:
        """Partiden miktar ayırıp yeni sahiplere geçirir. Toplam miktar değişmez."""
        p = self.partiler.get(parti_no)
        if p is None or miktar <= 0 or p.miktar < miktar or not _gecerli_paylar(yeni_sahipler):
            return None
        p.miktar -= miktar
        if p.miktar == 0:
            del self.partiler[parti_no]
        y = Parti(self._yeni_no(), p.mal, miktar, dict(yeni_sahipler))
        self.partiler[y.no] = y
        self._yaz(tur, "bolme", y.no, p.mal, miktar, gun, saat, f"{parti_no} → {y.no}")
        return y.no

    def donustur(self, girdiler: List[Tuple[int, int]], cikti_mal: str, cikti_miktar: int, tur: str, gun: int, saat: int) -> Optional[int]:
        """Atomik: bütün girdilerin sahipleri aynı olmalı, hepsi yetmeli; yoksa hiçbir şey değişmez (D4)."""
        if not girdiler or cikti_miktar <= 0:
            return None
        sahip = None
        gerek: Dict[int, int] = {}
        for no, m in girdiler:
            p = self.partiler.get(no)
            if p is None or m <= 0:
                return None
            if sahip is None:
                sahip = p.sahipler
            elif p.sahipler != sahip:
                return None
            gerek[no] = gerek.get(no, 0) + m
        if any(self.partiler[no].miktar < m for no, m in gerek.items()):
            return None
        for no, m in gerek.items():
            self._azalt(no, m, tur, "donusum_girdi", gun, saat)
        y = Parti(self._yeni_no(), cikti_mal, cikti_miktar, dict(sahip))
        self.partiler[y.no] = y
        self._yaz(tur, "donusum_cikti", y.no, cikti_mal, cikti_miktar, gun, saat)
        return y.no

    def miktar(self, hesap: str, mal: str) -> int:
        """Hesabın tek başına sahibi olduğu partilerdeki miktar (ortak partiler sayılmaz)."""
        return sum(p.miktar for p in self.partiler.values() if p.mal == mal and p.sahipler == {hesap: 1000})

    def tek_sahipli(self, hesap: str, mal: str) -> List[Parti]:
        return [p for p in sorted(self.partiler.values(), key=lambda p: p.no)
                if p.mal == mal and p.sahipler == {hesap: 1000} and p.miktar > 0]

    def denetle(self) -> Dict[str, int]:
        hesap: Dict[str, int] = {}
        for h in self.hareketler:
            isaret = {"uretim": 1, "donusum_cikti": 1, "donusum_girdi": -1, "tuketim": -1, "kayip": -1, "bolme": 0}[h.cins]
            hesap[h.mal] = hesap.get(h.mal, 0) + isaret * h.miktar
        for p in self.partiler.values():
            hesap[p.mal] = hesap.get(p.mal, 0) - p.miktar
        return hesap

    def kaydet(self) -> dict:
        return {"partiler": [asdict(p) for p in self.partiler.values()], "hareketler": [asdict(h) for h in self.hareketler], "sayac": self._sayac}

    @classmethod
    def yukle(cls, k: dict) -> "MalDefteri":
        md = cls()
        md.partiler = {p["no"]: Parti(**p) for p in k["partiler"]}
        md.hareketler = [MalHareketi(**h) for h in k["hareketler"]]
        md._sayac = k["sayac"]
        return md
