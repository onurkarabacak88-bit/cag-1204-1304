"""Dilim 1 dünyası: 35 hane, ekmek zinciri, gündelik iş. Oyuncu ile bot aynı eylemleri kullanır.

Bu dosya prototipin (prototip/index.html) ekonomisini birebir taşımaz; çekirdeğin doğru kurulduğunu
kanıtlayan en küçük dilimdir. "Bitti" ölçütü (MIMARI.md, dilim 1):
  · aynı tohum + aynı niyetler → aynı özet (yeniden oynatma)
  · 60 günde para sapması tam 0 pul
  · fırında ekmek varken kesesi yeten hiçbir hane aç kalmaz
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from .defter import DIS, Defter, g_to_pul
from .saat import Saat, Zar

GUNDELIK = g_to_pul(1.00)
EKMEK_MALIYET = g_to_pul(0.06)    # fırının somun başı un+odun maliyeti
UN_FIYAT = g_to_pul(0.05)         # değirmenden fırına, somun başı
BUGDAY_FIYAT = g_to_pul(0.03)     # köyden (dış) değirmene, somun başı
KAYIT_SURUMU = 1


@dataclass
class Hane:
    id: int
    ad: str
    tur: str                      # hamal | zanaat | firinci | degirmenci | zengin
    kisi: int
    ekmek: int = 0
    aclik: int = 0
    firin: Optional[dict] = None  # {"fiyat": pul, "taze": adet}

    @property
    def hesap(self) -> str:
        return f"h{self.id}"

    def ihtiyac(self) -> int:
        return self.kisi * 2


TURLER: List[Tuple[str, int, int]] = [  # (tür, adet, açılış kesesi G)
    ("hamal", 16, 3), ("zanaat", 9, 15), ("firinci", 4, 15), ("degirmenci", 2, 20), ("zengin", 4, 60)]


@dataclass
class Dunya:
    tohum: int
    zar: Zar = field(init=False)
    saat: Saat = field(default_factory=Saat)
    defter: Defter = field(default_factory=Defter)
    haneler: List[Hane] = field(default_factory=list)
    baslangic: int = 0
    oyuncu: Optional[int] = None  # niyet-kaynagi
    niyetler: Dict[Tuple[int, int], List[dict]] = field(default_factory=dict)  # (gün, hane) -> niyet listesi

    def __post_init__(self) -> None:
        self.zar = Zar(self.tohum)
        i = 0
        for tur, adet, kese in TURLER:
            for _ in range(adet):
                h = Hane(i, f"{tur}-{i}", tur, kisi=self.zar.aralik(2, 6), ekmek=4)
                if tur == "firinci":
                    h.firin = {"fiyat": g_to_pul(0.09), "taze": 0}
                self.haneler.append(h)
                self.defter.hesap_ac(h.hesap, g_to_pul(kese))
                i += 1
        self.baslangic = self.defter.toplam()

    # ── eylemler: oyuncu ve bot aynı listeyi kullanır ──
    def yapilabilir(self, h: Hane) -> List[str]:
        e = ["ekmek_al", "bekle"]
        if h.tur == "hamal":
            e.append("is_ara")
        if h.firin:
            e.append("firin_isle")
        return e

    def bot_niyeti(self, h: Hane) -> List[dict]:
        n: List[dict] = []
        if "firin_isle" in self.yapilabilir(h):
            n.append({"e": "firin_isle"})
        if "is_ara" in self.yapilabilir(h):
            n.append({"e": "is_ara"})
        n.append({"e": "ekmek_al"})
        return n

    def niyet_ver(self, gun: int, hane: int, liste: List[dict], aktor: Optional[int] = None) -> None:
        """D3: aktör yalnız kendi hanesi adına niyet verir. aktor verilmezse hanenin kendisi sayılır."""
        if aktor is not None and aktor != hane:
            raise PermissionError(f"aktör {aktor}, hane {hane} adına niyet veremez (D3)")
        if any(n.get("e") not in self.yapilabilir(self.haneler[hane]) for n in liste):
            raise ValueError("katalogda olmayan eylem")
        self.niyetler[(gun, hane)] = liste

    # ── gün ──
    def gun_isle(self) -> None:
        g = self.saat.gun
        firinlar = [h for h in self.haneler if h.firin]
        degirmenler = [h for h in self.haneler if h.tur == "degirmenci"]
        isverenler = [h for h in self.haneler if h.tur in ("zanaat", "zengin")]
        kervan_isi = self.zar.aralik(4, 10)

        # fırınlar sabah pişirir: un değirmenden, buğday dıştan
        for f in firinlar:
            hedef = sum(h.ihtiyac() for h in self.haneler) // len(firinlar)
            d = self.zar.sec(degirmenler)
            un = self.defter.aktar(f.hesap, d.hesap, hedef * UN_FIYAT, "un", g, 4, kismi=True)
            adet = un // UN_FIYAT
            self.defter.aktar(d.hesap, DIS, adet * BUGDAY_FIYAT, "bugday", g, 4, kismi=True)
            f.firin["taze"] = adet

        # zanaatkâr ve tüccar malını kervana satar (dilim 2'de gerçek alıcılarla değişecek)
        for h in isverenler:
            gelir = g_to_pul(0.8 if h.tur == "zanaat" else 1.6) if self.zar() < 0.7 else 0
            if gelir:
                self.defter.aktar(DIS, h.hesap, gelir, "mal_satisi", g, 12)

        sira = self.zar.karistir(list(range(len(self.haneler))))
        for i in sira:
            h = self.haneler[i]
            liste = self.niyetler.get((g, i)) if i == self.oyuncu else None  # niyet-kaynagi
            for n in (liste if liste is not None else self.bot_niyeti(h)):
                self._uygula(h, n, firinlar, isverenler, kervan_isi)

        # akşam: sofra
        for h in self.haneler:
            yenen = min(h.ekmek, h.ihtiyac())
            h.ekmek -= yenen
            if yenen < h.ihtiyac():
                h.aclik += 1
                ucuz = min((f.firin["fiyat"] for f in firinlar if f.firin["taze"] > 0), default=None)
                haksiz = ucuz is not None and self.defter.bakiye[h.hesap] >= ucuz
                self.saat.yaz("aclik", h.id, eksik=h.ihtiyac() - yenen, haksiz=haksiz)
            else:
                h.aclik = 0
            h.ekmek = h.ekmek // 2  # bayatlayan yarısı atılır
        self.saat.gun += 1

    def _uygula(self, h: Hane, n: dict, firinlar, isverenler, kervan_isi) -> None:
        g, e = self.saat.gun, n["e"]
        if e == "is_ara":
            adaylar = [x for x in isverenler if self.defter.bakiye[x.hesap] >= GUNDELIK * 3]
            if self.zar() < 0.5 and adaylar:
                v = self.zar.sec(adaylar)
                self.defter.aktar(v.hesap, h.hesap, GUNDELIK, "gundelik", g, 17)
                self.saat.yaz("is", h.id, veren=v.id)
            elif self.zar() < 0.6:
                self.defter.aktar(DIS, h.hesap, GUNDELIK, "kervan", g, 17)
                self.saat.yaz("is", h.id, veren="kervan")
        elif e == "ekmek_al":
            eksik = h.ihtiyac() - h.ekmek
            if h.firin and eksik > 0:  # fırıncı kendi tezgâhından alır, para kendine dönmez
                q = min(eksik, h.firin["taze"])
                h.firin["taze"] -= q
                h.ekmek += q
                eksik -= q
            for f in sorted(firinlar, key=lambda f: f.firin["fiyat"]):
                if eksik <= 0:
                    break
                q = min(eksik, f.firin["taze"], self.defter.bakiye[h.hesap] // f.firin["fiyat"])
                if q > 0 and self.defter.aktar(h.hesap, f.hesap, q * f.firin["fiyat"], "ekmek", g, 18):
                    f.firin["taze"] -= q
                    h.ekmek += q
                    eksik -= q
        elif e == "firin_isle":
            pass  # pişirme sabah toplu yapılıyor; dilim 2'de fırıncının kararı olacak
        # "bekle": hiçbir şey

    def calistir(self, gun: int) -> None:
        for _ in range(gun):
            self.gun_isle()

    # ── kayıt (D1, D2) ──
    def kaydet(self) -> dict:
        return {
            "surum": KAYIT_SURUMU, "tohum": self.tohum, "zar": self.zar.d, "gun": self.saat.gun, "saat": self.saat.saat,
            "oyuncu": self.oyuncu,  # niyet-kaynagi
            "haneler": [dict(id=h.id, ad=h.ad, tur=h.tur, kisi=h.kisi, ekmek=h.ekmek, aclik=h.aclik,
                             firin=dict(h.firin) if h.firin else None) for h in self.haneler],
            "bakiye": dict(self.defter.bakiye), "dis_net": self.defter.dis_net, "baslangic": self.baslangic,
            "hareket_sayisi": len(self.defter.hareketler),
            "niyetler": [[g, h, l] for (g, h), l in sorted(self.niyetler.items())],
        }

    @classmethod
    def yukle(cls, k: dict) -> "Dunya":
        if k.get("surum") != KAYIT_SURUMU:
            raise ValueError(f"bilinmeyen kayıt sürümü: {k.get('surum')} (D2)")
        d = cls(k["tohum"])
        d.zar.d = k["zar"]
        d.saat.gun, d.saat.saat = k["gun"], k["saat"]
        d.oyuncu = k["oyuncu"]  # niyet-kaynagi
        d.haneler = [Hane(**h) for h in k["haneler"]]
        d.defter.geri_yukle(k["bakiye"], k["dis_net"])
        d.baslangic = k["baslangic"]
        d.niyetler = {(g, h): l for g, h, l in k["niyetler"]}
        return d

    # ── ölçüm ──
    def ozet(self) -> dict:
        return {
            "gun": self.saat.gun,
            "bakiye": [self.defter.bakiye[h.hesap] for h in self.haneler],
            "aclik": [h.aclik for h in self.haneler],
            "sapma": self.defter.denetle(self.baslangic),
            "zar": self.zar.d,
        }

    def ozet_izi(self) -> str:
        return hashlib.sha256(json.dumps(self.ozet(), sort_keys=True).encode()).hexdigest()[:16]

    def haksiz_aclik(self) -> int:
        """Fırında ekmek varken kesesi yeten hane aç kaldıysa sayılır (dilim 1 ölçütü)."""
        return sum(1 for o in self.saat.gunluk if o.tur == "aclik" and o.veri.get("haksiz"))
