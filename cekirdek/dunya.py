"""Dünya: 35 hane, ekmek zinciri, işçi pazarı, mekân, teklif, planlayıcı, mağdurun hafızası.

Dilim 1 kapıları (belirlenimcilik, korunum, haksız açlık) ve dilim 2 sözleşmeleri (K-0003) burada buluşur.
Gün eşzamanlı turlarla işler: her turda her hane listesindeki sıradaki niyeti yürütür. İşçi pazarı her turun
sonunda kapanır; böylece işveren ve işçi aynı turda aynı yerde olmalıdır (G10).
Oyuncu ile bot arasında tek fark niyetin kaynağıdır (M5).
"""
from __future__ import annotations

import copy
import hashlib
import json
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple

from . import planlayici
from .defter import DIS, Defter
from .mekan import EYLEM_YERI, YERLER, Mekan, acik_saatler, konum, yapabilir_mi
from .parametreler import BINDE, EN_ESKI_KAYIT, tur_saatleri, GUN_SAAT, IZ_UZUNLUK, KAYIT_SURUMU, VARSAYILAN, Parametreler
from .saat import Olay, Saat, Zar, alt_zar
from .mal import MalDefteri
from .teklif import Teklif, kabul
from .ticaret import satis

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



TURLER = ("hamal", "zanaat", "firinci", "degirmenci", "zengin")   # sayı ve keseler parametrede (hane_*, kese_*)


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
    p: Parametreler = VARSAYILAN                                                 # K-0008: bütün ayarlanabilir sayılar

    def __post_init__(self) -> None:
        p = self.p
        self.zar = Zar(self.tohum)
        self.mekan.p = p
        self.saat.saat = p.gun_basi
        i = 0
        for tur in TURLER:
            for _ in range(getattr(p, f"hane_{tur}")):
                h = Hane(i, f"{tur}-{i}", tur, kisi=self.zar.aralik(p.kisi_alt, p.kisi_ust))
                if tur == "firinci":
                    h.firin = {"fiyat": p.ekmek_fiyat, "tezgah": None}
                if tur in ("zanaat", "zengin", "firinci"):
                    h.isyeri = "carsi"
                if tur == "degirmenci":
                    h.isyeri = "han"
                self.haneler.append(h)
                self.defter.hesap_ac(h.hesap, getattr(p, f"kese_{tur}"))
                if p.acilis_ekmek:   # açılış bakiyesi gibi açılış stoğu
                    self.mal.uret({h.hesap: BINDE}, "ekmek", p.acilis_ekmek, "acilis_stogu", 0, p.gun_basi)
                i += 1
        self.baslangic = self.defter.toplam()

    # ── görünüm: aktör yalnız bunu bilir (A4) ──
    def gorunum(self, h: Hane) -> dict:
        return {
            "tur": self.meslek(h),
            "isyeri": h.isyeri,
            "firin": bool(h.firin),
            "isci_alir": self.meslek(h) == "esnaf" and self.defter.bakiye[h.hesap] >= self.p.gundelik * self.p.isci_alma_kat,
            "kese": self.defter.bakiye[h.hesap],
            "ekmek": self.ev_ekmegi(h),
            "konum": konum(self.mekan, h.id),
            "kapilar_kapali": self.mekan.kapilar_kapali,
            "bildikleri": {k: list(v) for k, v in self.inanc.get(h.id, {}).items()},
            "saatler": self.tur_saatleri(),                                         # K-0010: herkesin bildiği gün düzeni
            "acik": {y: acik_saatler(self.p, y) for y in ("carsi", "han", "bag")},
        }

    def tur_saatleri(self) -> List[int]:
        """K-0010: turlar gün başından sofraya eşit yayılır (P4 tutarlılığı her turun ayrı saat almasını sağlar)."""
        return tur_saatleri({a: getattr(self.p, a) for a in ("tur_sayisi", "ek_tur", "gun_basi", "sofra_saati")})

    def ihtiyac(self, h: Hane) -> int:
        return h.kisi * self.p.kisi_basi_ekmek

    # ── ekmek: tek kaynak mal defteri (K-0007) ──
    def tezgah(self, f: Hane) -> int:
        p = self.mal.partiler.get(f.firin["tezgah"]) if f.firin and f.firin["tezgah"] is not None else None
        return p.miktar if p is not None and p.sahipler == {f.hesap: BINDE} else 0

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
        g, p = self.saat.gun, self.p
        firinlar = [h for h in self.haneler if h.firin]
        degirmenler = [h for h in self.haneler if h.tur == "degirmenci"]
        self.kervan_isi = self.zar.aralik(p.kervan_isi_alt, p.kervan_isi_ust)
        self.teklifler = {}

        # fırınlar gece pişirir: un değirmenden, buğday dıştan
        for f in firinlar:
            kalan = self.tezgah(f)
            if kalan > 0:  # dünkü tezgâh ekmeği bayatlar (K-0007: mal defterinde kayıp)
                self.mal.kayip(f.firin["tezgah"], kalan, "bayatladi", g, p.firin_saati)
                self._kayit(f, "firin", "bayatladi", adet=kalan)
            f.firin["tezgah"] = None
            hedef = sum(self.ihtiyac(h) for h in self.haneler) // len(firinlar)
            d = self.zar.sec(degirmenler)
            fs = p.firin_saati
            # un ve buğday tek işlemde (D4): fırıncının ve değirmencinin karşılayabileceği kadar, artık pul yok
            adet = min(hedef, self.defter.bakiye[f.hesap] // p.un_fiyat,
                       (self.defter.bakiye[d.hesap] + hedef * p.un_fiyat) // p.bugday_fiyat)
            if adet > 0 and self.defter.islem([(f.hesap, d.hesap, adet * p.un_fiyat), (d.hesap, DIS, adet * p.bugday_fiyat)],
                                              "un_bugday", g, fs, f"{adet} somunluk"):
                bugday = self.mal.uret({d.hesap: BINDE}, "bugday", adet, "un_bugday", g, fs)   # köyden, bedeli dışarı
                un = self.mal.donustur([(bugday, adet)], "un", adet, "ogutme", g, fs)
                un_f = self.mal.bol(un, adet, {f.hesap: BINDE}, "un_bugday", g, fs)
                f.firin["tezgah"] = self.mal.donustur([(un_f, adet)], "ekmek", adet, "pisirme", g, fs)
                self._kayit(f, "firin", "pisirdi", adet=adet)

        # zanaatkâr ve tüccar: ham malı dıştan alır, işler, kervana satar (K-0005: her pulun mal karşılığı var)
        for h in self.haneler:
            if h.tur in ("zanaat", "zengin") and self.zar() < p.zanaat_uretim:
                if self.defter.bakiye[h.hesap] >= p.ham_fiyat and self.defter.islem([(h.hesap, DIS, p.ham_fiyat)], "ham_alim", g, p.ham_alim_saati):
                    ham = self.mal.uret({h.hesap: BINDE}, "ham", 1, "ham_alim", g, p.ham_alim_saati)
                    urun = self.mal.donustur([(ham, 1)], "zanaat_mali", 1, "isleme", g, p.isleme_saati)
                    fiyat = p.zanaat_satis if h.tur == "zanaat" else p.tuccar_satis
                    satis(self.defter, self.mal, h.hesap, DIS, urun, 1, fiyat, g, p.isleme_saati, "mal_satisi")

        listeler: Dict[int, List[dict]] = {}
        for h in self.haneler:  # niyet kimden gelirse gelsin aynı yol: dışarıdan verilmişse o, yoksa planlayıcı (M5)
            verilen = self.niyetler.get((g, h.id))
            listeler[h.id] = list(verilen) if verilen is not None else self.bot_niyeti(h)

        for tur, saat in enumerate(self.tur_saatleri()):
            self.saat.saat = saat
            self._pazar = {"isci": [], "isveren": []}
            sira = self.zar.karistir(list(range(len(self.haneler))))
            for kurulum in (True, False):   # K-0010: önce tezgâhlar kurulur, sonra alışveriş (aynı turdaki müşteri kaçırmaz)
                for i in sira:
                    h = self.haneler[i]
                    if tur < len(listeler[h.id]) and (listeler[h.id][tur]["e"] == "firin_isle") == kurulum:
                        self._uygula(h, listeler[h.id][tur], firinlar)
            for h, _ in self._isci_pazari():
                bos = [j for j in range(tur + 1, len(listeler[h.id])) if listeler[h.id][j]["e"] in planlayici.SERBEST]
                for j, adim in zip(bos, planlayici.yedek(h.id, self.gorunum(h))):   # yedek boş turlara yazılır, eklenmez
                    listeler[h.id][j] = adim

        # akşam: sofra
        for h in self.haneler:
            yenen = self._ekmek_dus(h, self.ihtiyac(h), False, "sofra", g, p.sofra_saati)
            if yenen < self.ihtiyac(h):
                h.aclik += 1
                ucuz = min((f.firin["fiyat"] for f in firinlar if self.tezgah(f) > 0), default=None)
                erisir = YERLER[konum(self.mekan, h.id)] or not self.mekan.kapilar_kapali
                haksiz = ucuz is not None and self.defter.bakiye[h.hesap] >= ucuz and erisir
                self.saat.yaz("aclik", h.id, eksik=self.ihtiyac(h) - yenen, haksiz=haksiz)
            else:
                h.aclik = 0
            artan = self.ev_ekmegi(h)
            if artan:
                bayat = self._ekmek_dus(h, artan - artan * p.ev_ekmegi_kalan // BINDE, True, "bayatladi", g, p.sofra_saati)
                self._kayit(h, "ekmek", "bayatladi", adet=bayat)
            if yapabilir_mi(self.mekan, h.id, "git", p.eve_donus_saati, yer="ev")[0]:
                self.mekan.tasi(h.id, "ev")
            else:
                self._kayit(h, "git", "disarida_kaldi", neden="kapılar kapalı")
        self.saat.gun += 1
        self.saat.saat = p.gun_basi

    def _isci_pazari(self) -> List[Tuple[Hane, str]]:
        """Tur sonunda: aynı yerdeki işverenler işçi seçer; mağdur bildiği faili almaz (G7). Alınamayanlar döner."""
        g, p = self.saat.gun, self.p
        ps = p.isci_pazari_saati
        isciler = list(self._pazar["isci"])
        for v in self._pazar["isveren"]:
            for w in isciler:
                if self.bilir(v.id, "hirsiz", w.id):
                    self._kayit(v, "isci_al", "reddetti", isci=w.id, neden="hirsiz")
            uygun = [w for w in isciler if yapabilir_mi(self.mekan, v.id, "isci_al", self.saat.saat, karsi=w.id)[0]
                     and not self.bilir(v.id, "hirsiz", w.id)]
            if not uygun or self.defter.bakiye[v.hesap] < p.gundelik:
                continue
            w = self.zar.sec(uygun)
            if self.defter.aktar(v.hesap, w.hesap, p.gundelik, "gundelik", g, ps, f"{v.ad} → {w.ad}"):
                isciler.remove(w)
                self._kayit(w, "is_ara", "isverene", veren=v.id)
        kalan = []
        for w in isciler:
            if konum(self.mekan, w.id) == "han" and self.kervan_isi > 0 and self.zar() < p.kervan_ise_alma:
                self.kervan_isi -= 1
                emek = self.mal.uret({w.hesap: BINDE}, "emek", 1, "emek", g, ps)
                satis(self.defter, self.mal, w.hesap, DIS, emek, 1, p.gundelik, g, ps, "kervan_gundelik")
                self._kayit(w, "is_ara", "kervan")
            else:
                self._kayit(w, "is_ara", "bos")
                kalan.append((w, "bos"))
        return kalan

    def _uygula(self, h: Hane, n: dict, firinlar) -> None:
        g, e, an, p = self.saat.gun, n["e"], self.saat.saat, self.p
        if e == "git":
            ok, neden = yapabilir_mi(self.mekan, h.id, "git", an, yer=n["yer"])
            if ok:
                self.mekan.tasi(h.id, n["yer"])
            else:
                self._kayit(h, "git", "olmadi", neden=neden)
            return
        if e == "bekle":
            return
        if e == "ekmek_al" and not h.firin and self.ihtiyac(h) <= self.ev_ekmegi(h):
            return                                                    # eksik yoksa çarşıya yürümez
        izinli = EYLEM_YERI.get(e)
        if izinli and konum(self.mekan, h.id) not in izinli:          # K-0010: eylem kendi yerine kendisi gider
            hedef_yer = sorted(izinli)[0] if e != "is_ara" and e != "isci_al" else "han"
            if yapabilir_mi(self.mekan, h.id, "git", an, yer=hedef_yer)[0]:
                self.mekan.tasi(h.id, hedef_yer)
        ok, neden = yapabilir_mi(self.mekan, h.id, e, an)
        if not ok:
            self._kayit(h, e, "olmadi", neden=neden)
            return
        if e == "is_ara":
            self._pazar["isci"].append(h)
        elif e == "isci_al":
            self._pazar["isveren"].append(h)
        elif e == "odun":
            odun = self.mal.uret({h.hesap: BINDE}, "odun", 1, "odun_toplama", g, an)
            satis(self.defter, self.mal, h.hesap, DIS, odun, 1, p.odun_geliri, g, an, "odun_satisi")
            self._kayit(h, "odun", "sattı")
        elif e == "firin_isle":
            if h.firin:
                eksik = self.ihtiyac(h) - self.ev_ekmegi(h)          # fırıncı önce evinin ekmeğini ayırır
                q = min(max(0, eksik), self.tezgah(h))
                if q > 0:
                    self.mal.bol(h.firin["tezgah"], q, {h.hesap: BINDE}, "kendi_tezgahi", g, an)
                self.teklifler[h.id] = Teklif(h.id, h.hesap, "ekmek", h.firin["fiyat"], self.tezgah(h), 1, g * GUN_SAAT + p.sofra_saati,
                                              parti=h.firin["tezgah"])
        elif e == "cebe_el":
            hedef = self.haneler[n["hedef"]]
            ok, neden = yapabilir_mi(self.mekan, h.id, "cebe_el", an, karsi=hedef.id)
            if not ok:
                self._kayit(h, e, "olmadi", neden=neden)
                return
            oz = alt_zar(self.tohum, g, h.id, an)  # ana akışı kaydırmaz
            if oz() < p.hirsizlik_basari:
                self.defter.aktar(hedef.hesap, h.hesap, p.hirsizlik_tutar, "hirsizlik", g, an, kismi=True)
            if oz() < p.hirsiz_yakalanma:
                self._ogren(hedef.id, "hirsiz", h.id)
                self._kayit(h, e, "yakalandi", hedef=hedef.id)
            else:
                self._kayit(h, e, "fark_edilmedi", hedef=hedef.id)
        elif e == "ekmek_al":
            eksik = self.ihtiyac(h) - self.ev_ekmegi(h)
            if h.firin and eksik > 0:  # fırıncı kendi tezgâhından alır (para yok, mal tezgâhtan evine)
                q = min(eksik, self.tezgah(h))
                if q > 0 and self.mal.bol(h.firin["tezgah"], q, {h.hesap: BINDE}, "kendi_tezgahi", g, an) is not None:
                    eksik -= q
                    if h.id in self.teklifler:
                        self.teklifler[h.id].miktar = self.tezgah(h)
            for f in sorted(firinlar, key=lambda f: f.firin["fiyat"]):
                if eksik <= 0:
                    break
                t = self.teklifler.get(f.id)
                if t is None or konum(self.mekan, f.id) != konum(self.mekan, h.id):
                    continue
                q, _ = kabul(self.defter, h.hesap, t, eksik, g * GUN_SAAT + an, g, an, md=self.mal)
                eksik -= q

    def calistir(self, gun: int) -> None:
        for _ in range(gun):
            self.gun_isle()

    # ── kayıt (D1, D2) ──
    def kaydet(self) -> dict:
        """Kayıt yalnız gün sınırında alınır (gün içi teklif ve pazar durumu taşınmaz)."""
        if self.saat.saat != self.p.gun_basi:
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
            "parametreler": self.p.kaydet(),
        }

    @classmethod
    def yukle(cls, k: dict) -> "Dunya":
        k = goc(k)
        d = cls(k["tohum"], p=Parametreler.yukle(k["parametreler"]))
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
        return hashlib.sha256(json.dumps(self.ozet(), sort_keys=True).encode()).hexdigest()[:IZ_UZUNLUK]

    def haksiz_aclik(self) -> int:
        """Fırında ekmek varken kesesi yeten hane aç kaldıysa sayılır (G3)."""
        return sum(1 for o in self.saat.gunluk if o.tur == "aclik" and o.veri.get("haksiz"))


# ── kayıt göçü (D2, K-0008): her eski sürüm bir adım yükselir; adım atlanmaz, veri kaybolmaz ──
def _goc_3_4(k: dict) -> dict:
    """v3 → v4: mal defteri yoktu; boş defterle başlar (v3'te mal hareketi kaydı tutulmuyordu)."""
    k["mal"] = {"partiler": [], "hareketler": [], "sayac": 0}
    return k


def _goc_4_5(k: dict) -> dict:
    """v4 → v5 (K-0007): hanenin ekmek sayacı ve fırının taze sayacı mal defterine parti olarak geçer."""
    mal = k["mal"]

    def parti(hesap: str, miktar: int) -> int:
        mal["sayac"] += 1
        no = mal["sayac"]
        mal["partiler"].append({"no": no, "mal": "ekmek", "miktar": miktar, "sahipler": {hesap: BINDE}})
        mal["hareketler"].append({"no": len(mal["hareketler"]) + 1, "tur": "goc_v5", "cins": "uretim", "parti": no,
                                  "mal": "ekmek", "miktar": miktar, "gun": k["gun"], "saat": k["saat"],
                                  "aciklama": "v4 kaydındaki ekmek sayacı"})
        return no

    for h in k["haneler"]:
        hesap = f"h{h['id']}"
        ekmek = h.pop("ekmek", 0)
        if ekmek > 0:
            parti(hesap, ekmek)
        if h.get("firin") is not None:
            taze = h["firin"].pop("taze", 0)
            h["firin"]["tezgah"] = parti(hesap, taze) if taze > 0 else None
    return k


def _goc_5_6(k: dict) -> dict:
    """v5 → v6 (K-0008): parametreler kayda girdi; v5 kayıtları varsayılan parametrelerle oynanmıştı."""
    k["parametreler"] = Parametreler().kaydet()
    return k


ADIMLAR = (_goc_3_4, _goc_4_5, _goc_5_6)   # sırayla: EN_ESKI_KAYIT → KAYIT_SURUMU
GOCLER = {EN_ESKI_KAYIT + i: f for i, f in enumerate(ADIMLAR)}
assert EN_ESKI_KAYIT + len(ADIMLAR) == KAYIT_SURUMU, "her sürüm artışı bir göç adımı ister (D2)"


def goc(k: dict) -> dict:
    """Kaydı güncel sürüme yükseltir. Bilinmeyen sürüm reddedilir (D2). Girdi değiştirilmez."""
    k = copy.deepcopy(k)
    while k.get("surum") != KAYIT_SURUMU:
        adim = GOCLER.get(k.get("surum"))
        if adim is None:
            raise ValueError(f"bilinmeyen kayıt sürümü: {k.get('surum')} (D2)")
        k = adim(k)
        k["surum"] += 1
    return k
