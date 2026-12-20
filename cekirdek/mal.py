"""Mal defteri — parti bazlı stok, paylı sahiplik ve koruma yasası (M3, G8).
Kayıtlı olmayan hiçbir mal hareketi ve kaynağı belirsiz stok yok."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Dict, List, Optional, Tuple


def _sahipleri_dogrula(sahipler: Dict[str, int]) -> Dict[str, int]:
    if not sahipler:
        raise ValueError("partinin en az bir sahibi olmalı")
    temiz: Dict[str, int] = {}
    for hesap, pay in sahipler.items():
        if not hesap or not isinstance(pay, int) or isinstance(pay, bool) or pay <= 0:
            raise ValueError(f"geçersiz pay: {hesap}={pay}")
        temiz[hesap] = pay
    if sum(temiz.values()) != 1000:
        raise ValueError(f"binde pay toplamı 1000 olmalı: {sum(temiz.values())}")
    return temiz


@dataclass
class Parti:
    no: int
    mal: str
    miktar: int
    sahipler: Dict[str, int]


@dataclass(frozen=True)
class MalHareket:
    no: int
    islem: str # "uret" | "donustur_girdi" | "donustur_cikti" | "tuket" | "kayip" | "bol"
    mal: str
    miktar: int
    parti_no: int
    tur: str
    gun: int
    saat: int


class MalDefteri:
    def __init__(self) -> None:
        self.partiler: Dict[int, Parti] = {}
        self.hareketler: List[MalHareket] = []
        self._sonraki_parti: int = 0
        self._sonraki_hareket: int = 0

    def _yeni_parti(self, sahipler: Dict[str, int], mal: str, miktar: int) -> Parti:
        self._sonraki_parti += 1
        p = Parti(no=self._sonraki_parti, mal=mal, miktar=miktar, sahipler=dict(sahipler))
        self.partiler[p.no] = p
        return p

    def _hareket_ekle(self, islem: str, mal: str, miktar: int, parti_no: int,
                      tur: str, gun: int, saat: int) -> None:
        self._sonraki_hareket += 1
        self.hareketler.append(MalHareket(
            no=self._sonraki_hareket,
            islem=islem,
            mal=mal,
            miktar=miktar,
            parti_no=parti_no,
            tur=tur,
            gun=gun,
            saat=saat,
        ))

    def uret(self, sahipler: Dict[str, int], mal: str, miktar: int,
             tur: str, gun: int, saat: int) -> int:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        if not mal:
            raise ValueError("mal adı boş olamaz")
        if miktar <= 0:
            raise ValueError("üretim miktarı pozitif olmalı")
        temiz_sahipler = _sahipleri_dogrula(sahipler)
        p = self._yeni_parti(temiz_sahipler, mal, miktar)
        self._hareket_ekle("uret", mal, miktar, p.no, tur, gun, saat)
        return p.no

    def donustur(self, girdiler: List[Tuple[int, int]], cikti_mal: str, cikti_miktar: int,
                 tur: str, gun: int, saat: int) -> Optional[int]:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        if not girdiler or not cikti_mal or cikti_miktar <= 0:
            return None

        gerek: Dict[int, int] = {}
        for parti_no, miktar in girdiler:
            if miktar <= 0 or parti_no not in self.partiler:
                return None
            gerek[parti_no] = gerek.get(parti_no, 0) + miktar

        for parti_no, toplam_miktar in gerek.items():
            if self.partiler[parti_no].miktar < toplam_miktar:
                return None

        ilk_sahipler = self.partiler[girdiler[0][0]].sahipler
        if any(self.partiler[parti_no].sahipler != ilk_sahipler for parti_no in gerek):
            return None

        for parti_no, miktar in girdiler:
            girdi_parti = self.partiler[parti_no]
            girdi_parti.miktar -= miktar
            self._hareket_ekle("donustur_girdi", girdi_parti.mal, miktar, parti_no, tur, gun, saat)

        cikti_parti = self._yeni_parti(ilk_sahipler, cikti_mal, cikti_miktar)
        self._hareket_ekle("donustur_cikti", cikti_mal, cikti_miktar, cikti_parti.no, tur, gun, saat)
        return cikti_parti.no

    def tuket(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        if miktar <= 0 or parti_no not in self.partiler:
            return 0
        p = self.partiler[parti_no]
        alinan = min(p.miktar, miktar)
        if alinan <= 0:
            return 0
        p.miktar -= alinan
        self._hareket_ekle("tuket", p.mal, alinan, parti_no, tur, gun, saat)
        return alinan

    def kayip(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        if miktar <= 0 or parti_no not in self.partiler:
            return 0
        p = self.partiler[parti_no]
        alinan = min(p.miktar, miktar)
        if alinan <= 0:
            return 0
        p.miktar -= alinan
        self._hareket_ekle("kayip", p.mal, alinan, parti_no, tur, gun, saat)
        return alinan

    def bol(self, parti_no: int, miktar: int, yeni_sahipler: Dict[str, int],
            tur: str = "devir", gun: int = 0, saat: int = 0) -> Optional[int]:
        if not tur:
            raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
        if parti_no not in self.partiler:
            return None
        p = self.partiler[parti_no]
        if miktar <= 0 or miktar > p.miktar:
            return None
        temiz_sahipler = _sahipleri_dogrula(yeni_sahipler)
        p.miktar -= miktar
        yeni = self._yeni_parti(temiz_sahipler, p.mal, miktar)
        self._hareket_ekle("bol", p.mal, miktar, yeni.no, tur, gun, saat)
        return yeni.no

    def miktar(self, hesap: str, mal: str) -> int:
        return sum(
            p.miktar
            for p in self.partiler.values()
            if p.mal == mal and p.sahipler == {hesap: 1000}
        )

    def denetle(self) -> Dict[str, int]:
        net: Dict[str, int] = {}
        for h in self.hareketler:
            if h.islem in ("uret", "donustur_cikti"):
                net[h.mal] = net.get(h.mal, 0) + h.miktar
            elif h.islem in ("donustur_girdi", "tuket", "kayip"):
                net[h.mal] = net.get(h.mal, 0) - h.miktar
        for p in self.partiler.values():
            net[p.mal] = net.get(p.mal, 0) - p.miktar
        return net

    def durum(self) -> dict:
        return {
            "sonraki_parti": self._sonraki_parti,
            "sonraki_hareket": self._sonraki_hareket,
            "partiler": [
                {"no": p.no, "mal": p.mal, "miktar": p.miktar, "sahipler": dict(p.sahipler)}
                for p in self.partiler.values()
            ],
            "hareketler": [asdict(h) for h in self.hareketler],
        }

    @classmethod
    def geri_yukle(cls, d: dict) -> "MalDefteri":
        m = cls()
        m._sonraki_parti = d["sonraki_parti"]
        m._sonraki_hareket = d["sonraki_hareket"]
        m.partiler = {
            p["no"]: Parti(no=p["no"], mal=p["mal"], miktar=p["miktar"], sahipler=dict(p["sahipler"]))
            for p in d["partiler"]
        }
        m.hareketler = [MalHareket(**h) for h in d["hareketler"]]
        return m
