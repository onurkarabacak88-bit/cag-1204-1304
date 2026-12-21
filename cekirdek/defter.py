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

from .parametreler import PUL_G as PUL_PER_G  # 1 G = 100 pul (yapısal)
DIS = "dis"


def g_to_pul(g: float) -> int:
    return int(round(g * PUL_PER_G))


def pul_to_g(p: int) -> float:
    return p / PUL_PER_G


@dataclass
class Hareket:
    no: int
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
    sayac: int = 0    # son hareket kimliği

    def hesap_ac(self, hesap: str, pul: int = 0) -> None:
        if hesap in self.bakiye:
            raise ValueError(f"hesap zaten var: {hesap}")
        if pul < 0:
            raise ValueError("açılış bakiyesi eksi olamaz")
        self.bakiye[hesap] = pul

    def aktar(self, kaynak: str, hedef: str, pul: int, tur: str, gun: int, saat: int,
              aciklama: str = "", kismi: bool = False) -> int:
        """Aktarılan pul miktarını döner. kismi=True ise kaynakta ne varsa o kadarı gider."""
        if not tur:
            raise ValueError("her hareketin bir neden kodu olmalı (G8)")
        if not isinstance(pul, int) or isinstance(pul, bool) or pul <= 0 or kaynak == hedef:
            return 0
        if any(h != DIS and h not in self.bakiye for h in (kaynak, hedef)):
            return 0  # K-0006: bilinmeyen hesap hiçbir şeyi değiştirmez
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
        self.sayac += 1   # K-0024 (Codex): kimlik listenin uzunluğundan değil sayaçtan; yüklemeden sonra da devam eder
        self.hareketler.append(Hareket(self.sayac, gun, saat, kaynak, hedef, pul, tur, aciklama))
        return pul

    def islem(self, ayaklar: List[tuple], tur: str, gun: int, saat: int, aciklama: str = "") -> bool:
        """Birden çok aktarım ya hep birlikte olur ya hiç olmaz (D4). ayaklar: [(kaynak, hedef, pul), ...]"""
        gerek: Dict[str, int] = {}
        for k, h, p in ayaklar:
            if not isinstance(p, int) or isinstance(p, bool) or p < 0:
                return False
            if any(x != DIS and x not in self.bakiye for x in (k, h)):
                return False  # K-0006: yarıda kalan işlem yok
            if k != DIS:
                gerek[k] = gerek.get(k, 0) + p
        if any(self.bakiye[k] < p for k, p in gerek.items()):
            return False
        for k, h, p in ayaklar:
            self.aktar(k, h, p, tur, gun, saat, aciklama)
        return True

    def gun_sonu(self, hesap: str, gun: int) -> Dict[str, int]:
        """Gün sonu hesabı defterden türetilir (G8): açılış + gelen - giden = kapanış."""
        gelen = sum(h.pul for h in self.hareketler if h.gun == gun and h.hedef == hesap)
        giden = sum(h.pul for h in self.hareketler if h.gun == gun and h.kaynak == hesap)
        sonra = sum((h.pul if h.hedef == hesap else -h.pul) for h in self.hareketler
                    if h.gun > gun and hesap in (h.kaynak, h.hedef))
        kapanis = self.bakiye[hesap] - sonra
        return {"acilis": kapanis - gelen + giden, "gelen": gelen, "giden": giden, "kapanis": kapanis}

    def geri_yukle(self, bakiye: Dict[str, int], dis_net: int, hareketler=(), sayac: int = 0) -> None:
        """Yalnız kayıttan yüklerken (D1). Eksi bakiye kabul edilmez. K-0024 (Codex): hareket geçmişi ve kimlik
        sayacı da geri gelir; yüklemeden sonra gün sonu hesabı ve hareket kimlikleri kaybolmaz (G8)."""
        if any(v < 0 for v in bakiye.values()):
            raise ValueError("kayıtta eksi bakiye")
        self.bakiye = dict(bakiye)
        self.dis_net = dis_net
        self.hareketler = [Hareket(**h) for h in hareketler]
        self.sayac = max(sayac, max((h.no for h in self.hareketler), default=0))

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
