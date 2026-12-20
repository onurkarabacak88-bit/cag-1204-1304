"""Çağ çekirdeği — Dilim 2: mekân, planlayıcı, teklif, fırın/değirmen, mal defteri ve kayıt."""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional

from .defter import DIS, Defter, g_to_pul
from .mal import MalDefteri
from .mekan import MekanDurumu, hane_yeri, konum, tasi
from .planlayici import planla
from .saat import Saat, Zar
from .teklif import Teklif, kabul
from .ticaret import satis

GUNLUK_HARCAMA = 15
ODUN_GELIRI = 70
GUNDELIK = 90
BUGDAY_FIYAT = 3
UN_FIYAT = 5
KAYIT_SURUMU = 4


@dataclass
class Hane:
    id: int
    ad: str
    tur: str
    nufus: int
    hesap: str
    ekmek: int = 4
    aclik: int = 0
    ev_x: int = 0
    ev_y: int = 0
    rutin: List[dict] = field(default_factory=list)
    firin: Optional[dict] = None
    degirmen: Optional[dict] = None

    def ihtiyac(self) -> int:
        return max(1, (self.nufus + 1) // 2)


@dataclass
class Dunya:
    tohum: int
    saat: Saat = field(default_factory=Saat)
    zar: Zar = field(init=False)
    defter: Defter = field(default_factory=Defter)
    mal: MalDefteri = field(default_factory=MalDefteri)
    mekan: MekanDurumu = field(default_factory=MekanDurumu)
    haneler: List[Hane] = field(default_factory=list)
    teklifler: Dict[int, Teklif] = field(default_factory=dict)
    kayip: int = 0
    gunluk_kayit: List[dict] = field(default_factory=list)
    inanc: Dict[int, int] = field(default_factory=dict)
    kervan_isi: int = 0
    _firin_parti: Dict[int, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.zar = Zar(self.tohum)
        turler = (
            [("firin", 15.0)] * 2
            + [("degirmen", 20.0)] * 2
            + [("zanaat", 12.0)] * 4
            + [("zengin", 30.0)] * 3
            + [("isci", 2.0)] * 16
            + [("dul", 1.5)] * 8
        )
        for i, (tur, kese) in enumerate(turler):
            nufus = 1 if tur == "dul" else int(self.zar.aralik(2, 5))
            firin = {"kapasite": 40, "taze": 0, "fiyat": 12} if tur == "firin" else None
            deg = {"kapasite": 80} if tur == "degirmen" else None
            h = Hane(
                id=i, ad=f"Hane-{i}", tur=tur, nufus=nufus, hesap=f"h{i}",
                ev_x=(i % 7) * 2, ev_y=(i // 7) * 2,
                firin=firin, degirmen=deg,
            )
            self.haneler.append(h)
            self.defter.hesap_ac(h.hesap, g_to_pul(kese))
            self.mal.uret({h.hesap: 1000}, "ekmek", h.ekmek, "baslangic", 0, 5)
            self.mekan.konum[i] = "ev"
            self.inanc[i] = int(self.zar.aralik(30, 90))

    def calistir(self, gun: int) -> None:
        for _ in range(gun):
            self.gun_isle()

    def _kayit(self, h: Hane, e: str, sonuc: str, **ek) -> None:
        self.gunluk_kayit.append({"gun": self.saat.gun, "saat": self.saat.saat,
                                  "hane": h.id, "e": e, "sonuc": sonuc, **ek})

    def _yeni_teklif(self, h: Hane, miktar: int) -> Teklif:
        return Teklif(no=len(self.teklifler) + 1 + self.saat.gun * 100,
                      satici=h.hesap, mal="ekmek", miktar=miktar,
                      birim_pul=h.firin["fiyat"], gun=self.saat.gun, saat=self.saat.saat)

    def _hane_ekmek_cikar(self, h: Hane, adet: int, kayip_mi: bool, tur: str, gun: int, saat: int) -> None:
        kalan = adet
        firin_p = self._firin_parti.get(h.id)
        for p in self.mal.partiler.values():
            if kalan <= 0:
                break
            if p.no == firin_p or p.mal != "ekmek" or p.miktar <= 0 or p.sahipler != {h.hesap: 1000}:
                continue
            al = min(kalan, p.miktar)
            if kayip_mi:
                self.mal.kayip(p.no, al, tur, gun, saat)
            else:
                self.mal.tuket(p.no, al, tur, gun, saat)
            kalan -= al

    def gun_isle(self) -> None:
        g = self.saat.gun
        self.gunluk_kayit.clear()
        self.kervan_isi = 4 if g % 3 == 0 else 1

        # Gece fırın & değirmen üretimi (4'te; 5'te uyanmadan hazır)
        firinlar = [h for h in self.haneler if h.firin]
        degirmenler = [h for h in self.haneler if h.degirmen]
        self.teklifler.clear()
        for f in firinlar:
            if f.firin["taze"] > 0:
                fp = self._firin_parti.get(f.id)
                if fp is not None:
                    self.mal.kayip(fp, f.firin["taze"], "bayatladi", g, 4)
                self._kayit(f, "firin", "bayatladi", adet=f.firin["taze"])
            hedef = sum(h.ihtiyac() for h in self.haneler) // len(firinlar)
            d = self.zar.sec(degirmenler)
            adet = min(hedef, self.defter.bakiye[f.hesap] // UN_FIYAT,
                       (self.defter.bakiye[d.hesap] + hedef * UN_FIYAT) // BUGDAY_FIYAT)
            if adet > 0 and self.defter.islem([(f.hesap, d.hesap, adet * UN_FIYAT), (d.hesap, DIS, adet * BUGDAY_FIYAT)],
                                              "un_bugday", g, 4, f"{adet} somunluk"):
                pb = self.mal.uret({d.hesap: 1000}, "bugday", adet, "bugday_ithali", g, 4)
                pu = self.mal.donustur([(pb, adet)], "un", adet, "ogutme", g, 4)
                pf_un = self.mal.bol(pu, adet, {f.hesap: 1000}, tur="un_satisi", gun=g, saat=4)
                pe = self.mal.donustur([(pf_un, adet)], "ekmek", adet, "pisirme", g, 4)
                self._firin_parti[f.id] = pe
                f.firin["taze"] = adet
                self._kayit(f, "firin", "pisirdi", adet=adet)
            else:
                f.firin["taze"] = 0
                self._firin_parti.pop(f.id, None)

        # Her saatte planla & uygula (5..23)
        for an in range(5, 24):
            self.saat.saat = an
            if an == 7:
                for f in firinlar:
                    if f.firin["taze"] > 0:
                        self.teklifler[f.id] = self._yeni_teklif(f, f.firin["taze"])
            if an == 12:
                # zanaatkâr ve tüccar malını kervana satar
                for h in self.haneler:
                    if h.tur in ("zanaat", "zengin") and self.zar() < 0.7:
                        fiyat = g_to_pul(0.8 if h.tur == "zanaat" else 1.6)
                        mal_adi = "zanaat_mali" if h.tur == "zanaat" else "ticaret_mali"
                        p = self.mal.uret({h.hesap: 1000}, mal_adi, 1, "uretim", g, 12)
                        satis(self.defter, self.mal, h.hesap, DIS, p, 1, fiyat, g, 12, tur="mal_satisi")

            sirali = sorted(self.haneler, key=lambda x: x.id)
            for h in sirali:
                for eylem in planla(h, self.saat.saat, self.mekan, self.defter.bakiye[h.hesap], self.inanc[h.id]):
                    self._uygula(h, eylem)

            self._isci_pazari()

        # Akşam: yemek, geçim, açlık ve bayatlama
        for h in self.haneler:
            self.defter.aktar(h.hesap, DIS, GUNLUK_HARCAMA, "gecim", g, 20, kismi=True)
            yenen = min(h.ekmek, h.ihtiyac())
            if yenen > 0:
                self._hane_ekmek_cikar(h, yenen, False, "beslenme", g, 20)
            h.ekmek -= yenen
            if yenen == 0:
                h.aclik += 1
                self._kayit(h, "aclik", "ac", aclik=h.aclik)
                if h.aclik >= 3:
                    self.kayip += 1
                    h.aclik = 0
                    self._kayit(h, "aclik", "kayip")
            else:
                h.aclik = 0
            # ertesi güne kalan bayatlar: yarısı kayıp
            onceki = h.ekmek
            h.ekmek = h.ekmek // 2
            bayat_kayip = onceki - h.ekmek
            if bayat_kayip > 0:
                self._hane_ekmek_cikar(h, bayat_kayip, True, "bayatladi", g, 23)

        self.saat.gun += 1
        self.saat.saat = 5

    def _isci_pazari(self) -> None:
        g = self.saat.gun
        for w in self.haneler:
            if w.tur == "isci" and self.saat.saat == 17:
                if konum(self.mekan, w.id) == "han" and self.kervan_isi > 0 and self.zar() < 0.6:
                    self.kervan_isi -= 1
                    p = self.mal.uret({w.hesap: 1000}, "emek", 1, "emek", g, 17)
                    satis(self.defter, self.mal, w.hesap, DIS, p, 1, GUNDELIK, g, 17, tur="kervan_gundelik")
                    self._kayit(w, "is_ara", "kervan")

    def _uygula(self, h: Hane, eylem: dict) -> None:
        e = eylem["e"]
        g, an = self.saat.gun, self.saat.saat
        if e == "git":
            tasi(self.mekan, h.id, eylem["hedef"])
        elif e == "ibadet":
            tasi(self.mekan, h.id, "cami")
            self._kayit(h, "ibadet", "ok")
        elif e == "is":
            tasi(self.mekan, h.id, hane_yeri(h))
            self._kayit(h, "is", "calisti")
        elif e == "is_ara":
            tasi(self.mekan, h.id, "han")
        elif e == "odun":
            p = self.mal.uret({h.hesap: 1000}, "odun", 1, "odun_kesimi", g, an)
            satis(self.defter, self.mal, h.hesap, DIS, p, 1, ODUN_GELIRI, g, an, tur="odun_satisi")
            self._kayit(h, "odun", "sattı")
        elif e == "ekmek_al":
            eksik = max(0, h.ihtiyac() - h.ekmek)
            if h.firin and eksik > 0: # fırıncı kendi tezgâhından alır
                q = min(eksik, h.firin["taze"])
                if q > 0:
                    fp = self._firin_parti.get(h.id)
                    if fp is not None:
                        self.mal.bol(fp, q, {h.hesap: 1000}, tur="ekmek", gun=g, saat=an)
                    h.firin["taze"] -= q
                    if h.id in self.teklifler:
                        self.teklifler[h.id].miktar = h.firin["taze"]
                    h.ekmek += q
                    eksik -= q
            if eksik == 0:
                return
            for f in sorted((x for x in self.haneler if x.firin), key=lambda x: x.id):
                if konum(self.mekan, h.id) != hane_yeri(f):
                    continue
                t = self.teklifler.get(f.id)
                if t and t.miktar > 0:
                    al = kabul(self.defter, t, h.hesap, eksik, g, an)
                    if al > 0:
                        fp = self._firin_parti.get(f.id)
                        if fp is not None:
                            self.mal.bol(fp, al, {h.hesap: 1000}, tur="ekmek", gun=g, saat=an)
                        f.firin["taze"] -= al
                        h.ekmek += al
                        eksik -= al
                        self._kayit(h, "ekmek_al", "alindi", adet=al, satici=f.id)
                        return
            self._kayit(h, "ekmek_al", "yok" if not self.teklifler else "parasiz")

    def gorunum(self) -> dict:
        return {
            "gun": self.saat.gun, "saat": self.saat.saat, "kayip": self.kayip,
            "haneler": [{
                "id": h.id, "ad": h.ad, "tur": h.tur, "yer": konum(self.mekan, h.id),
                "ekmek": h.ekmek, "aclik": h.aclik, "pul": self.defter.bakiye[h.hesap],
            } for h in self.haneler],
        }

    def kaydet(self) -> dict:
        return {
            "surum": KAYIT_SURUMU,
            "tohum": self.tohum,
            "saat": self.saat.durum(),
            "zar": self.zar.durum(),
            "defter": self.defter.durum(),
            "mal": self.mal.durum(),
            "firin_parti": {str(k): v for k, v in self._firin_parti.items()},
            "mekan": {str(k): v for k, v in self.mekan.konum.items()},
            "haneler": [asdict(h) for h in self.haneler],
            "teklifler": {str(k): asdict(t) for k, t in self.teklifler.items()},
            "kayip": self.kayip,
            "gunluk_kayit": list(self.gunluk_kayit),
            "inanc": {str(k): v for k, v in self.inanc.items()},
            "kervan_isi": self.kervan_isi,
        }

    @classmethod
    def yukle(cls, k: dict) -> "Dunya":
        if k.get("surum") != KAYIT_SURUMU:
            raise ValueError(f"bilinmeyen kayıt sürümü: {k.get('surum')}")
        d = cls(k["tohum"])
        d.saat.yukle(k["saat"])
        d.zar.yukle(k["zar"])
        d.defter = Defter.geri_yukle(k["defter"])
        d.mal = MalDefteri.geri_yukle(k["mal"])
        d._firin_parti = {int(a): b for a, b in k["firin_parti"].items()}
        d.mekan.konum = {int(a): b for a, b in k["mekan"].items()}
        d.haneler = [Hane(**h) for h in k["haneler"]]
        d.teklifler = {int(a): Teklif(**t) for a, t in k["teklifler"].items()}
        d.kayip = k["kayip"]
        d.gunluk_kayit = list(k["gunluk_kayit"])
        d.inanc = {int(a): v for a, v in k["inanc"].items()}
        d.kervan_isi = k["kervan_isi"]
        return d

    def ozet(self) -> dict:
        return {
            "gun": self.saat.gun, "saat": self.saat.saat,
            "bakiye": dict(self.defter.bakiye),
            "ekmek": [h.ekmek for h in self.haneler],
            "aclik": [h.aclik for h in self.haneler],
            "kayip": self.kayip,
            "hareket": len(self.defter.hareketler),
            "mal_hareket": len(self.mal.hareketler),
            "mal_sapma": self.mal.denetle(),
        }

    def ozet_izi(self) -> str:
        return hashlib.sha256(json.dumps(self.ozet(), sort_keys=True).encode()).hexdigest()
