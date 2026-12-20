"""Dünya: 35 hane, ekmek zinciri, işçi pazarı, mekân, teklif, planlayıcı, mağdurun hafızası.

Dilim 1 kapıları (belirlenimcilik, korunum, haksız açlık) ve dilim 2 sözleşmeleri (K-0003) burada buluşur.
Gün eşzamanlı turlarla işler: her turda her hane listesindeki sıradaki niyeti yürütür. İşçi pazarı her turun
sonunda kapanır; böylece işveren ve işçi aynı turda aynı yerde olmalıdır (G10).
Oyuncu ile bot arasında tek fark niyetin kaynağıdır (M5).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple

from . import planlayici
from .defter import DIS, Defter, g_to_pul
from .mekan import YERLER, Mekan, konum, yapabilir_mi
from .saat import Olay, Saat, Zar
from .mal import MalDefteri
from .teklif import Teklif, kabul
from .ticaret import satis

GUNDELIK = g_to_pul(1.00)
UN_FIYAT = g_to_pul(0.05)         # değirmenden fırına, somun başı
BUGDAY_FIYAT = g_to_pul(0.03)     # köyden (dış) değirmene, somun başı
ODUN_GELIRI = g_to_pul(0.30)
KAYIT_SURUMU = 5
HAM_FIYAT = g_to_pul(0.30)
EYLEMLER = {"git", "is_ara", "isci_al", "ekmek_al", "firin_isle", "cebe_el", "odun", "bekle"}


@dataclass
class Hane:
    id: int
    ad: str
    tur: str                      # başlangıç sınıfı; meslek bundan değil işyeri ve sözleşmeden türetilir
    kisi: int
    aclik: int = 0
    firin: Optional[dict] = None  # {"fiyat": pul, "tezgah": parti_no | None} — ekmek sayısı yalnız mal defterinde (K-0007)
    isyeri: Optional[str] = None  # sahip olunan ya da kiralanan işyerinin yeri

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
    mekan: Mekan = field(default_factory=Mekan)
    mal: MalDefteri = field(default_factory=MalDefteri)
    haneler: List[Hane] = field(default_factory=list)
    baslangic: int = 0
    niyetler: Dict[Tuple[int, int], List[dict]] = field(default_factory=dict)  # (gün, hane) -> niyet listesi
    inanc: Dict[int, Dict[str, List[int]]] = field(default_factory=dict)       # hane -> {"hirsiz": [fail...]}
    teklifler: Dict[int, Teklif] = field(default_factory=dict)                  # bugünkü tezgâh teklifleri
    gunluk_kayit: List[dict] = field(default_factory=list)                       # kim, ne, sonuç (ölçüm ve anlatım için)

    def __post_init__(self) -> None:
        self.zar = Zar(self.tohum)
        i = 0
        for tur, adet, kese in TURLER:
            for _ in range(adet):
                h = Hane(i, f"{tur}-{i}", tur, kisi=self.zar.aralik(2, 6))
                if tur == "firinci":
                    h.firin = {"fiyat": g_to_pul(0.09), "tezgah": None}
                if tur in ("zanaat", "zengin", "firinci"):
                    h.isyeri = "carsi"
                if tur == "degirmenci":
                    h.isyeri = "han"
                self.haneler.append(h)
                self.defter.hesap_ac(h.hesap, g_to_pul(kese))
                self.mal.uret({h.hesap: 1000}, "ekmek", 4, "acilis_stogu", 0, 5)   # açılış bakiyesi gibi açılış stoğu
                i += 1
        self.baslangic = self.defter.toplam()

    # ── görünüm: aktör yalnız bunu bilir (A4) ──
    def gorunum(self, h: Hane) -> dict:
        return {
            "tur": self.meslek(h),
            "isyeri": h.isyeri,
            "firin": bool(h.firin),
            "isci_alir": self.meslek(h) == "esnaf" and self.defter.bakiye[h.hesap] >= GUNDELIK * 3,
            "kese": self.defter.bakiye[h.hesap],
            "ekmek": self.ev_ekmegi(h),
            "konum": konum(self.mekan, h.id),
            "kapilar_kapali": self.mekan.kapilar_kapali,
            "bildikleri": {k: list(v) for k, v in self.inanc.get(h.id, {}).items()},
        }

    # ── ekmek: tek kaynak mal defteri (K-0007) ──
    def tezgah(self, f: Hane) -> int:
        p = self.mal.partiler.get(f.firin["tezgah"]) if f.firin and f.firin["tezgah"] is not None else None
        return p.miktar if p is not None and p.sahipler == {f.hesap: 1000} else 0

    def _ev_partileri(self, h: Hane) -> List[int]:
        tz = h.firin["tezgah"] if h.firin else None
        return [p.no for p in self.mal.tek_sahipli(h.hesap, "ekmek") if p.no != tz]

    def ev_ekmegi(self, h: Hane) -> int:
        return sum(self.mal.partiler[n].miktar for n in self._ev_partileri(h))

    def _ekmek_dus(self, h: Hane, adet: int, kayip: bool, tur: str, gun: int, saat: int) -> int:
        dusen = 0
        for n in self._ev_partileri(h):
            if dusen >= adet:
                break
            m = min(adet - dusen, self.mal.partiler[n].miktar)
            dusen += (self.mal.kayip if kayip else self.mal.tuket)(n, m, tur, gun, saat)
        return dusen

    def meslek(self, h: Hane) -> str:
        """Meslek saklanmaz, işyeri ve araçtan türetilir (K-0002 A2)."""
        if h.isyeri is None:
            return "hamal"
        if h.firin:
            return "firinci"
        if h.tur == "degirmenci":
            return "degirmenci"
        return "esnaf"

    def yapilabilir(self, h: Hane) -> List[str]:
        return sorted(EYLEMLER)

    def bot_niyeti(self, h: Hane) -> List[dict]:
        return planlayici.karar(h.id, self.gorunum(h))

    def niyet_ver(self, gun: int, hane: int, liste: List[dict], aktor: Optional[int] = None) -> None:
        """D3: aktör yalnız kendi hanesi adına, yalnız katalogdaki eylemlerle niyet verir."""
        if aktor is not None and aktor != hane:
            raise PermissionError(f"aktör {aktor}, hane {hane} adına niyet veremez (D3)")
        if any(n.get("e") not in EYLEMLER for n in liste):
            raise ValueError("katalogda olmayan eylem")
        for n in liste:
            if n["e"] == "cebe_el" and not (isinstance(n.get("hedef"), int) and 0 <= n["hedef"] < len(self.haneler) and n["hedef"] != hane):
                raise ValueError("geçersiz hedef")
            if n["e"] == "git" and n.get("yer") not in YERLER:
                raise ValueError("bilinmeyen yer")
        self.niyetler[(gun, hane)] = liste

    def bilir(self, kim: int, tur: str, fail: int) -> bool:
        return fail in self.inanc.get(kim, {}).get(tur, [])

    def _ogren(self, kim: int, tur: str, fail: int) -> None:
        k = self.inanc.setdefault(kim, {}).setdefault(tur, [])
        if fail not in k:
            k.append(fail)

    def _kayit(self, h: Hane, e: str, sonuc: str, **v) -> None:
        self.gunluk_kayit.append(dict(gun=self.saat.gun, hane=h.id, e=e, sonuc=sonuc, **v))

    # ── gün ──
    def gun_isle(self) -> None:
        g = self.saat.gun
        firinlar = [h for h in self.haneler if h.firin]
        degirmenler = [h for h in self.haneler if h.tur == "degirmenci"]
        self.kervan_isi = self.zar.aralik(4, 10)
        self.teklifler = {}

        # fırınlar gece pişirir: un değirmenden, buğday dıştan
        for f in firinlar:
            kalan = self.tezgah(f)
            if kalan > 0:  # dünkü tezgâh ekmeği bayatlar (K-0007: mal defterinde kayıp)
                self.mal.kayip(f.firin["tezgah"], kalan, "bayatladi", g, 4)
                self._kayit(f, "firin", "bayatladi", adet=kalan)
            f.firin["tezgah"] = None
            hedef = sum(h.ihtiyac() for h in self.haneler) // len(firinlar)
            d = self.zar.sec(degirmenler)
            # un ve buğday tek işlemde (D4): fırıncının ve değirmencinin karşılayabileceği kadar, artık pul yok
            adet = min(hedef, self.defter.bakiye[f.hesap] // UN_FIYAT,
                       (self.defter.bakiye[d.hesap] + hedef * UN_FIYAT) // BUGDAY_FIYAT)
            if adet > 0 and self.defter.islem([(f.hesap, d.hesap, adet * UN_FIYAT), (d.hesap, DIS, adet * BUGDAY_FIYAT)],
                                              "un_bugday", g, 4, f"{adet} somunluk"):
                bugday = self.mal.uret({d.hesap: 1000}, "bugday", adet, "un_bugday", g, 4)   # köyden, bedeli dışarı
                un = self.mal.donustur([(bugday, adet)], "un", adet, "ogutme", g, 4)
                un_f = self.mal.bol(un, adet, {f.hesap: 1000}, "un_bugday", g, 4)
                f.firin["tezgah"] = self.mal.donustur([(un_f, adet)], "ekmek", adet, "pisirme", g, 4)
                self._kayit(f, "firin", "pisirdi", adet=adet)

        # zanaatkâr ve tüccar: ham malı dıştan alır, işler, kervana satar (K-0005: her pulun mal karşılığı var)
        for h in self.haneler:
            if h.tur in ("zanaat", "zengin") and self.zar() < 0.7:
                if self.defter.bakiye[h.hesap] >= HAM_FIYAT and self.defter.islem([(h.hesap, DIS, HAM_FIYAT)], "ham_alim", g, 7):
                    ham = self.mal.uret({h.hesap: 1000}, "ham", 1, "ham_alim", g, 7)
                    urun = self.mal.donustur([(ham, 1)], "zanaat_mali", 1, "isleme", g, 10)
                    fiyat = g_to_pul(1.1 if h.tur == "zanaat" else 1.9)
                    satis(self.defter, self.mal, h.hesap, DIS, urun, 1, fiyat, g, 12, "mal_satisi")

        listeler: Dict[int, List[dict]] = {}
        for h in self.haneler:  # niyet kimden gelirse gelsin aynı yol: dışarıdan verilmişse o, yoksa planlayıcı (M5)
            verilen = self.niyetler.get((g, h.id))
            listeler[h.id] = list(verilen) if verilen is not None else self.bot_niyeti(h)

        for tur in range(planlayici.TUR + 3):
            self.saat.saat = 5 + tur
            self._pazar = {"isci": [], "isveren": []}
            for i in self.zar.karistir(list(range(len(self.haneler)))):
                h = self.haneler[i]
                if tur < len(listeler[h.id]):
                    self._uygula(h, listeler[h.id][tur], firinlar)
            for h, _ in self._isci_pazari():
                kalan = listeler[h.id][tur + 1:]
                listeler[h.id] = listeler[h.id][:tur + 1] + planlayici.yedek(h.id, self.gorunum(h)) + kalan

        # akşam: sofra
        for h in self.haneler:
            yenen = self._ekmek_dus(h, h.ihtiyac(), False, "sofra", g, 20)
            if yenen < h.ihtiyac():
                h.aclik += 1
                ucuz = min((f.firin["fiyat"] for f in firinlar if self.tezgah(f) > 0), default=None)
                erisir = YERLER[konum(self.mekan, h.id)][0] or not self.mekan.kapilar_kapali
                haksiz = ucuz is not None and self.defter.bakiye[h.hesap] >= ucuz and erisir
                self.saat.yaz("aclik", h.id, eksik=h.ihtiyac() - yenen, haksiz=haksiz)
            else:
                h.aclik = 0
            artan = self.ev_ekmegi(h)
            if artan:
                bayat = self._ekmek_dus(h, artan - artan // 2, True, "bayatladi", g, 20)
                self._kayit(h, "ekmek", "bayatladi", adet=bayat)
            if yapabilir_mi(self.mekan, h.id, "git", 21, yer="ev")[0]:
                self.mekan.tasi(h.id, "ev")
            else:
                self._kayit(h, "git", "disarida_kaldi", neden="kapılar kapalı")
        self.saat.gun += 1
        self.saat.saat = 5

    def _isci_pazari(self) -> List[Tuple[Hane, str]]:
        """Tur sonunda: aynı yerdeki işverenler işçi seçer; mağdur bildiği faili almaz (G7). Alınamayanlar döner."""
        g = self.saat.gun
        isciler = list(self._pazar["isci"])
        for v in self._pazar["isveren"]:
            for w in isciler:
                if self.bilir(v.id, "hirsiz", w.id):
                    self._kayit(v, "isci_al", "reddetti", isci=w.id, neden="hirsiz")
            uygun = [w for w in isciler if yapabilir_mi(self.mekan, v.id, "isci_al", self.saat.saat, karsi=w.id)[0]
                     and not self.bilir(v.id, "hirsiz", w.id)]
            if not uygun or self.defter.bakiye[v.hesap] < GUNDELIK:
                continue
            w = self.zar.sec(uygun)
            if self.defter.aktar(v.hesap, w.hesap, GUNDELIK, "gundelik", g, 17, f"{v.ad} → {w.ad}"):
                isciler.remove(w)
                self._kayit(w, "is_ara", "isverene", veren=v.id)
        kalan = []
        for w in isciler:
            if konum(self.mekan, w.id) == "han" and self.kervan_isi > 0 and self.zar() < 0.6:
                self.kervan_isi -= 1
                emek = self.mal.uret({w.hesap: 1000}, "emek", 1, "emek", g, 17)
                satis(self.defter, self.mal, w.hesap, DIS, emek, 1, GUNDELIK, g, 17, "kervan_gundelik")
                self._kayit(w, "is_ara", "kervan")
            else:
                self._kayit(w, "is_ara", "bos")
                kalan.append((w, "bos"))
        return kalan

    def _uygula(self, h: Hane, n: dict, firinlar) -> None:
        g, e, an = self.saat.gun, n["e"], self.saat.saat
        if e == "git":
            ok, neden = yapabilir_mi(self.mekan, h.id, "git", an, yer=n["yer"])
            if ok:
                self.mekan.tasi(h.id, n["yer"])
            else:
                self._kayit(h, "git", "olmadi", neden=neden)
            return
        if e == "bekle":
            return
        ok, neden = yapabilir_mi(self.mekan, h.id, e, an)
        if not ok:
            self._kayit(h, e, "olmadi", neden=neden)
            return
        if e == "is_ara":
            self._pazar["isci"].append(h)
        elif e == "isci_al":
            self._pazar["isveren"].append(h)
        elif e == "odun":
            odun = self.mal.uret({h.hesap: 1000}, "odun", 1, "odun_toplama", g, an)
            satis(self.defter, self.mal, h.hesap, DIS, odun, 1, ODUN_GELIRI, g, an, "odun_satisi")
            self._kayit(h, "odun", "sattı")
        elif e == "firin_isle":
            if h.firin:
                self.teklifler[h.id] = Teklif(h.id, h.hesap, "ekmek", h.firin["fiyat"], self.tezgah(h), 1, g * 24 + 20,
                                              parti=h.firin["tezgah"])
        elif e == "cebe_el":
            hedef = self.haneler[n["hedef"]]
            ok, neden = yapabilir_mi(self.mekan, h.id, "cebe_el", an, karsi=hedef.id)
            if not ok:
                self._kayit(h, e, "olmadi", neden=neden)
                return
            oz = Zar((self.tohum * 1000003) ^ (g * 7919) ^ (h.id * 104729) ^ an)  # ana akışı kaydırmaz
            if oz() < 0.5:
                self.defter.aktar(hedef.hesap, h.hesap, g_to_pul(0.20), "hirsizlik", g, an, kismi=True)
            if oz() < 0.8:
                self._ogren(hedef.id, "hirsiz", h.id)
                self._kayit(h, e, "yakalandi", hedef=hedef.id)
            else:
                self._kayit(h, e, "fark_edilmedi", hedef=hedef.id)
        elif e == "ekmek_al":
            eksik = h.ihtiyac() - self.ev_ekmegi(h)
            if h.firin and eksik > 0:  # fırıncı kendi tezgâhından alır (para yok, mal tezgâhtan evine)
                q = min(eksik, self.tezgah(h))
                if q > 0 and self.mal.bol(h.firin["tezgah"], q, {h.hesap: 1000}, "kendi_tezgahi", g, an) is not None:
                    eksik -= q
                    if h.id in self.teklifler:
                        self.teklifler[h.id].miktar = self.tezgah(h)
            for f in sorted(firinlar, key=lambda f: f.firin["fiyat"]):
                if eksik <= 0:
                    break
                t = self.teklifler.get(f.id)
                if t is None or konum(self.mekan, f.id) != konum(self.mekan, h.id):
                    continue
                q, _ = kabul(self.defter, h.hesap, t, eksik, g * 24 + an, g, an, md=self.mal)
                eksik -= q

    def calistir(self, gun: int) -> None:
        for _ in range(gun):
            self.gun_isle()

    # ── kayıt (D1, D2) ──
    def kaydet(self) -> dict:
        """Kayıt yalnız gün sınırında alınır (gün içi teklif ve pazar durumu taşınmaz)."""
        if self.saat.saat != 5:
            raise ValueError("kayıt yalnız gün başında alınır")
        return {
            "surum": KAYIT_SURUMU, "tohum": self.tohum, "zar": self.zar.d, "gun": self.saat.gun, "saat": self.saat.saat,
            "haneler": [asdict(h) for h in self.haneler],
            "bakiye": dict(self.defter.bakiye), "dis_net": self.defter.dis_net, "baslangic": self.baslangic,
            "konum": {str(k): v for k, v in self.mekan.konum.items()}, "kapilar_kapali": self.mekan.kapilar_kapali,
            "inanc": {str(k): v for k, v in self.inanc.items()},
            "mal": self.mal.kaydet(),
            "olaylar": [asdict(o) for o in self.saat.gunluk], "gunluk_kayit": list(self.gunluk_kayit),
            "niyetler": [[g, h, l] for (g, h), l in sorted(self.niyetler.items())],
        }

    @classmethod
    def yukle(cls, k: dict) -> "Dunya":
        if k.get("surum") != KAYIT_SURUMU:
            raise ValueError(f"bilinmeyen kayıt sürümü: {k.get('surum')} (D2)")
        d = cls(k["tohum"])
        d.zar.d = k["zar"]
        d.saat.gun, d.saat.saat = k["gun"], k["saat"]
        d.haneler = [Hane(**h) for h in k["haneler"]]
        d.defter.geri_yukle(k["bakiye"], k["dis_net"])
        d.baslangic = k["baslangic"]
        d.mekan.konum = {int(a): b for a, b in k["konum"].items()}
        d.mekan.kapilar_kapali = k["kapilar_kapali"]
        d.inanc = {int(a): b for a, b in k["inanc"].items()}
        d.saat.gunluk = [Olay(**o) for o in k["olaylar"]]
        d.mal = MalDefteri.yukle(k["mal"])
        d.gunluk_kayit = list(k["gunluk_kayit"])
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
            "inanc": sorted((k, t, sorted(v)) for k, d in self.inanc.items() for t, v in d.items()),
            "mal": sorted((p.mal, p.miktar, sorted(p.sahipler.items())) for p in self.mal.partiler.values() if p.miktar),
        }

    def ozet_izi(self) -> str:
        return hashlib.sha256(json.dumps(self.ozet(), sort_keys=True).encode()).hexdigest()[:16]

    def haksiz_aclik(self) -> int:
        """Fırında ekmek varken kesesi yeten hane aç kaldıysa sayılır (G3)."""
        return sum(1 for o in self.saat.gunluk if o.tur == "aclik" and o.veri.get("haksiz"))
