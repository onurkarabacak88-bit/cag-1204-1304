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
from .parametreler import AY_GUN, BINDE, EN_ESKI_KAYIT, YIL_AY, tur_saatleri, GUN_SAAT, IZ_UZUNLUK, KAYIT_SURUMU, VARSAYILAN, Parametreler
from .saat import Olay, Saat, Zar, alt_zar
from .mal import MalDefteri
from . import piyasa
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
    firin: Optional[dict] = None    # satıcı durumu (K-0011): fiyat_binde, tezgah (parti), uyum, geçmiş — sayı yalnız mal defterinde
    isyeri: Optional[str] = None    # sahip olunan ya da kiralanan işyerinin yeri
    degirmen: Optional[dict] = None # değirmenci: un fiyatı ve geçmişi (K-0011)
    bakkal: Optional[dict] = None   # katık satan tüccar: fiyat, tezgâh partileri, geçmiş (K-0011)
    tercih: Dict[str, int] = field(default_factory=dict)   # mal → alıştığı satıcı (müşteri seçimi, K-0011)
    sadakat_binde: int = 0                                  # bu hanenin alıştığı satıcıya bağlılığı (kişiden kişiye değişir)

    @property
    def hesap(self) -> str:
        return f"h{self.id}"



KOY = "koy"   # çevre köylerin ortak hesabı (K-0012)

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
    olaylar: List[dict] = field(default_factory=list)                           # dışarıdan verilen şoklar (kıtlık), K-0011
    fiyat_gecmisi: List[Tuple[int, int]] = field(default_factory=list)          # (gün, ortalama sabah ekmek fiyatı binde)
    narh: Dict[str, int] = field(default_factory=dict)                          # {"ekmek": tavan, "un": tavan, "bitis": gün}
    kervanlar: List[dict] = field(default_factory=list)                         # handaki kervanlar (K-0012)
    kervan_sayac: int = 0

    def _satici(self, fiyat: int) -> dict:
        p = self.p
        return {"fiyat_binde": fiyat * BINDE, "uyum_binde": self.zar.aralik(p.uyum_alt_binde, p.uyum_ust_binde),
                "gecmis": [], "bugun": self._bos_gun(), "sabah_gecmisi": []}

    @staticmethod
    def _bos_gun() -> dict:
        return {"satildi": 0, "pisirildi": 0, "mal_kalmadi": 0, "pahali_buldu": 0}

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
                    h.firin = dict(self._satici(p.ekmek_fiyat), tezgah=None)
                if tur == "degirmenci":
                    h.degirmen = self._satici(p.un_fiyat)
                if tur == "zengin":
                    h.bakkal = dict(self._satici(p.katik_fiyat), tezgah=[])
                if tur in ("zanaat", "zengin", "firinci"):
                    h.isyeri = "carsi"
                if tur == "degirmenci":
                    h.isyeri = "han"
                self.haneler.append(h)
                self.defter.hesap_ac(h.hesap, getattr(p, f"kese_{tur}"))
                if p.acilis_ekmek:   # açılış bakiyesi gibi açılış stoğu
                    self.mal.uret({h.hesap: BINDE}, "ekmek", p.acilis_ekmek, "acilis_stogu", 0, p.gun_basi)
                i += 1
        for h in self.haneler:   # herkesin bir mahalle fırını, bakkalı; her fırının bir değirmeni var (Fable: sürü olmasın)
            h.sadakat_binde = self.zar.aralik(p.sadakat_alt_binde, p.sadakat_ust_binde)
            for mal in (("un",) if h.firin else ("ekmek",)) + ("katik",):
                adaylar = [x for x, _ in self._saticilar(mal) if x.id != h.id]
                if adaylar:
                    h.tercih[mal] = self.zar.sec(adaylar).id
        self.defter.hesap_ac(KOY, p.koy_kese)   # K-0012: köy gerçek bir hesaptır; şehre satar, şehirden alır
        self.baslangic = self.defter.toplam()

    # ── görünüm: aktör yalnız bunu bilir (A4) ──
    def gorunum(self, h: Hane) -> dict:
        return {
            "tur": self.meslek(h),
            "isyeri": h.isyeri,
            "firin": bool(h.firin),
            "isci_alir": self.isci_gerekli(h),
            "odun_dolu": self._odun_stogu(h) >= self.p.odun_stok_siniri,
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

    def _odun_stogu(self, h) -> int:
        return sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "odun"))

    def isci_gerekli(self, h: Hane) -> bool:
        """K-0012: usta işçiyi ancak iş varsa tutar: üreten esnaf, satılacak yer var (stok sınırın altında),
        bir birimin kârı gündeliği karşılıyor, kesesi yetiyor. Fırın ve değirmenin kapasitesi yok: işçi tutmaz (dilim 3b)."""
        p = self.p
        if self.meslek(h) != "esnaf" or h.tur not in ("zanaat", "zengin"):
            return False
        fiyat = p.zanaat_satis if h.tur == "zanaat" else p.tuccar_satis
        stok = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, self._urun(h)))
        return (stok + 1 < p.zanaat_stok_siniri and fiyat - p.ham_fiyat > p.gundelik
                and self.defter.bakiye[h.hesap] >= p.gundelik * p.isci_alma_kat)

    def ihtiyac(self, h: Hane) -> int:
        return -(-h.kisi * self.p.kisi_basi_ekmek_binde // BINDE)    # yukarı yuvarlanır: yarım somun alınmaz

    def katik_ihtiyac(self, h: Hane) -> int:
        return -(-h.kisi * self.p.katik_kisi_binde // BINDE)

    def katik_stogu(self, b: Hane) -> int:
        return sum(self.mal.partiler[n].miktar for n in b.bakkal["tezgah"] if n in self.mal.partiler)

    def ev_katigi(self, h: Hane) -> int:
        tz = set(h.bakkal["tezgah"]) if h.bakkal else set()
        return sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "katik") if x.no not in tz)

    def koy_bugday(self) -> int:
        """Köyün bugünkü buğday fiyatı (pul/somun): olağan fiyat × etkin kıtlık şoku (3b'de hasat motoru)."""
        g, carpan = self.saat.gun, 1
        for o in self.olaylar:
            if o["tur"] == "kitlik" and o["gun"] <= g and (not o["sure"] or g < o["gun"] + o["sure"]):
                carpan = max(carpan, o["carpan"])
        return self.p.bugday_fiyat * carpan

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

    # ── piyasa yardımcıları (K-0011) ──
    def _saticilar(self, mal: str) -> List[Tuple[Hane, dict]]:
        alan = {"ekmek": "firin", "un": "degirmen", "katik": "bakkal"}[mal]
        return [(h, getattr(h, alan)) for h in self.haneler if getattr(h, alan)]

    def _fiyat_guncelle(self, h: Hane, durum: dict, maliyet_binde: int, mal: str) -> None:
        """Satıcı yarınki fiyatına kendi görünümüyle karar verir (piyasa.yeni_fiyat); narh varsa tavanı aşamaz."""
        p, gecmis = self.p, durum["gecmis"]
        durum["maliyet_binde"] = maliyet_binde
        if gecmis:
            gor = {k: piyasa.ortalama([x[k] for x in gecmis]) for k in ("satildi", "pisirildi", "mal_kalmadi", "pahali_buldu")}
            gor.update(fiyat_binde=durum["fiyat_binde"], maliyet_binde=maliyet_binde, uyum_binde=durum["uyum_binde"],
                       rakip_binde=[d["fiyat_binde"] for x, d in self._saticilar(mal) if x.id != h.id])
            durum["fiyat_binde"] = piyasa.yeni_fiyat(gor, p)
        tavan = self.narh.get(mal)
        if tavan and durum["fiyat_binde"] > tavan:
            durum["fiyat_binde"] = tavan
        if tavan and durum["fiyat_binde"] < maliyet_binde:
            self.saat.yaz("maliyet_alti", h.id, fiyat=durum["fiyat_binde"], maliyet=maliyet_binde, gerekce="narh")

    def _satici_sec(self, alici: Hane, mal: str, adaylar: List[Tuple[Hane, dict]], kayit: bool = False,
                    degistir: bool = True) -> Hane:
        """Müşteri alıştığı satıcıya gider; en ucuzdan sadakat payı kadar pahalıysa bırakır (Fable: ne en ucuza koşma
        ne rastgele). Bırakılan satıcı 'pahalı buldu' sinyali alır."""
        en_ucuz = min(adaylar, key=lambda a: (a[1]["fiyat_binde"], a[0].id))
        eski = next((a for a in adaylar if a[0].id == alici.tercih.get(mal)), None)
        if eski and eski[1]["fiyat_binde"] * BINDE <= en_ucuz[1]["fiyat_binde"] * (BINDE + alici.sadakat_binde):
            return eski[0]
        if not degistir:      # aynı alışverişte sıradaki satıcıya bakmak alışkanlığı değiştirmez
            return en_ucuz[0]
        if eski and kayit:
            eski[1]["bugun"]["pahali_buldu"] += 1
        alici.tercih[mal] = en_ucuz[0].id
        return en_ucuz[0]

    def _muhtesip(self, g: int, koy: int, firinlar: List[Hane], degirmenler: List[Hane]) -> None:
        """Narh yalnız kıtlıkta ve suistimalde (tasarımcı kararı, K-0009); süresi dolunca kalkar."""
        p = self.p
        if self.narh and g >= self.narh["bitis"]:
            self.saat.yaz("narh", -1, bitti=True)
            self.narh = {}
        un_ort = piyasa.ortalama([d.degirmen["fiyat_binde"] for d in degirmenler])
        if self.narh:   # narh yenileme (Fable): girdi maliyeti tavanı aştıysa muhtesip tavanı yükseltir, yoksa üretim durur
            if self.narh["un"] < koy * BINDE:
                un = piyasa.narh_tavani(koy * BINDE, p)
                self.narh.update(un=un, ekmek=piyasa.narh_tavani(un, p))
                self.saat.yaz("narh", -1, yenilendi=True, ekmek=self.narh["ekmek"], un=un)
            return
        acik = [f.firin["fiyat_binde"] for f in firinlar if f.firin["gecmis"] and f.firin["gecmis"][-1]["pisirildi"]]
        neden = piyasa.narh_gerekli_mi(koy, p.bugday_fiyat, acik, un_ort, p)
        if neden:
            un = piyasa.narh_tavani(koy * BINDE, p)
            self.narh = {"un": un, "ekmek": piyasa.narh_tavani(un, p), "bitis": g + p.narh_suresi}
            self.saat.yaz("narh", -1, basladi=True, neden=neden, ekmek=self.narh["ekmek"], un=un)

    def _gun_sonu_piyasa(self) -> None:
        p = self.p
        for mal in ("ekmek", "un", "katik"):
            for _, durum in self._saticilar(mal):
                durum["gecmis"] = (durum["gecmis"] + [durum["bugun"]])[-p.gecmis_gun:]
                durum["bugun"] = self._bos_gun()

    def _bos_dondu(self, satici: Hane, durum: dict, h: Hane, eksik: int) -> None:
        """Mal kalmadığı için eli boş dönen müşteri satıcıya günde bir kez sayılır (aynı kişi iki kez denese de)."""
        anahtar = [satici.id, h.id]
        if anahtar not in self._bos_donenler:
            self._bos_donenler.append(anahtar)
            durum["bugun"]["mal_kalmadi"] += eksik

    def _alisveris(self, h: Hane, an: int) -> None:
        """Ekmek önce, sonra katık (kesesi kalırsa). Müşteri satıcı seçer; tükenmiş satıcı 'mal kalmadı' sinyali alır."""
        g = self.saat.gun
        burasi = konum(self.mekan, h.id)
        eksik = self.ihtiyac(h) - self.ev_ekmegi(h)
        firinlar = [(f, f.firin) for f in self.haneler
                    if f.firin and f.id != h.id and f.id in self.teklifler and konum(self.mekan, f.id) == burasi]
        ilk = True
        while eksik > 0 and firinlar:
            f = self._satici_sec(h, "ekmek", firinlar, kayit=ilk, degistir=ilk)   # alışkanlık günde bir kez, hepsi görülürken
            ilk = False
            t = self.teklifler[f.id]
            q, _ = kabul(self.defter, h.hesap, t, eksik, g * GUN_SAAT + an, g, an, md=self.mal)
            if q:
                f.firin["bugun"]["satildi"] += q
                eksik -= q
                asil = next((x for x in self.haneler if x.id == h.tercih.get("ekmek") and x.firin), None)
                if asil is not None and asil.id != f.id:
                    if asil.firin["bugun"]["pisirildi"] == 0:
                        h.tercih["ekmek"] = f.id  # alıştığı fırın bugün hiç açılmadı: ekmeği bulduğu fırına geçer
                    elif self.tezgah(asil) == 0:
                        self._bos_dondu(asil, asil.firin, h, q)   # fırını erken tükendi: müdavim kaybı, fırın öğrenir
            if eksik > 0:
                firinlar = [a for a in firinlar if a[0].id != f.id]   # parası yetmediyse ya da tükendiyse sıradaki fırına
        if eksik > 0:   # eli boş döndü: gerçek kıtlık sinyali, alıştığı fırına (başka fırından alabildiyse sinyal yok)
            asil = next((x for x in self.haneler if x.id == h.tercih.get("ekmek") and x.firin), None)
            if asil is not None and self.tezgah(asil) == 0:
                self._bos_dondu(asil, asil.firin, h, eksik)
        k_eksik = self.katik_ihtiyac(h) - self.ev_katigi(h)
        ekmek_fiyati = max([t.fiyat for t in self.teklifler.values()] or [piyasa.pul(self.p.ekmek_fiyat * BINDE)])
        ayrilan = self.ihtiyac(h) * ekmek_fiyati      # yarının ekmek parası ayrılır; katık ondan sonra (yoksul hane önce ekmeği düşünür)
        bakkallar = [(b, b.bakkal) for b in self.haneler if b.bakkal and b.id != h.id and konum(self.mekan, b.id) == burasi]
        ilk = True
        while k_eksik > 0 and bakkallar:
            b = self._satici_sec(h, "katik", bakkallar, kayit=ilk, degistir=ilk)
            ilk = False
            fiyat = piyasa.pul(b.bakkal["fiyat_binde"])
            for n in list(b.bakkal["tezgah"]):
                if k_eksik <= 0 or n not in self.mal.partiler:
                    continue
                q = min(k_eksik, self.mal.partiler[n].miktar, max(0, self.defter.bakiye[h.hesap] - ayrilan) // fiyat)
                if q > 0 and satis(self.defter, self.mal, b.hesap, h.hesap, n, q, fiyat, g, an, "katik"):
                    b.bakkal["bugun"]["satildi"] += q
                    k_eksik -= q
            if k_eksik > 0 and self.katik_stogu(b) == 0 and h.tercih.get("katik") == b.id:
                self._bos_dondu(b, b.bakkal, h, k_eksik)
            bakkallar = [a for a in bakkallar if a[0].id != b.id]
            if self.defter.bakiye[h.hesap] - ayrilan < fiyat:
                break

    def _aksam_indirimi(self) -> None:
        """Çarşının son açık turunda fırın bayatlayacak ekmeği ucuzlatır (yalnız o turda; Fable)."""
        for f, durum in self._saticilar("ekmek"):
            t = self.teklifler.get(f.id)
            if t is None or self.tezgah(f) == 0:
                continue
            yeni = piyasa.aksam_fiyati(durum["fiyat_binde"], self.p)
            t.fiyat = piyasa.pul(yeni)
            if yeni < durum.get("maliyet_binde", 0):
                self.saat.yaz("maliyet_alti", f.id, fiyat=yeni, maliyet=durum["maliyet_binde"], gerekce="bayatlama")

    # ── dış dünya (K-0012): köy ve kervan gerçek hesaplardır ──
    @staticmethod
    def _urun(h: Hane) -> str:
        return "zanaat_mali" if h.tur == "zanaat" else "ticaret_mali"

    def ay(self) -> int:
        return (self.p.baslangic_ayi - 1 + self.saat.gun // AY_GUN) % YIL_AY + 1

    def _kervan_gidis_gelis(self, g: int) -> None:
        """Kalışı biten kervan kalan parası ve malıyla gider; mevsime göre yeni kervan gelir. Kese açıklamasız yenilenmez."""
        p, an = self.p, self.p.gun_basi
        for k in [k for k in self.kervanlar if k["ayrilis"] <= g]:
            for x in self.mal.tek_sahipli(k["hesap"]):
                self.mal.tuket(x.no, x.miktar, "kervan_gidisi", g, an)          # malı da yanında götürür
            kalan = self.defter.bakiye[k["hesap"]]
            if kalan:
                self.defter.aktar(k["hesap"], DIS, kalan, "kervan_gidisi", g, an)
            self.kervanlar.remove(k)
            self.saat.yaz("kervan", -1, gitti=k["hesap"], kalan=kalan)
        mevsim = p.kervan_mevsim_bas <= self.ay() <= p.kervan_mevsim_son
        olasilik = p.kervan_gelis_yaz_binde if mevsim else p.kervan_gelis_kis_binde
        if self.zar() * BINDE < olasilik:
            self.kervan_sayac += 1
            hesap = f"kervan{self.kervan_sayac}"
            butce = self.zar.aralik(p.kervan_butce_alt, p.kervan_butce_ust)
            self.defter.hesap_ac(hesap, 0)
            self.defter.aktar(DIS, hesap, butce, "kervan_gelisi", g, an)
            luks = butce // p.luks_fiyat
            if luks:
                self.mal.uret({hesap: BINDE}, "luks", luks, "kervan_gelisi", g, an)   # getirdiği mal: dış paranın karşılığı
            is_butce = butce * p.kervan_is_payi_binde // BINDE
            self.kervanlar.append({"hesap": hesap, "ayrilis": g + self.zar.aralik(p.kervan_kalis_alt, p.kervan_kalis_ust),
                                   "is_butce": is_butce, "mal_butce": butce - is_butce, "is_kalan": 0})
            self.saat.yaz("kervan", -1, geldi=hesap, butce=butce)
        for k in self.kervanlar:
            k["is_kalan"] = self.zar.aralik(p.kervan_isi_alt, p.kervan_isi_ust)

    def _stoktan_al(self, alici: str, mal: str, saticilar: List[Hane], fiyat: int, butce: int, tur: str, g: int, an: int) -> int:
        """Alıcı (köy ya da kervan) satıcıların stoğundan bütçesi kadar alır; harcanan pul döner."""
        harcanan = 0
        for h in self.zar.karistir(list(saticilar)):
            for x in list(self.mal.tek_sahipli(h.hesap, mal)):
                q = min(x.miktar, (butce - harcanan) // fiyat)
                if q > 0 and satis(self.defter, self.mal, h.hesap, alici, x.no, q, fiyat, g, an, tur):
                    harcanan += q * fiyat
            if butce - harcanan < fiyat:
                break
        return harcanan

    def _dis_alimlar(self, g: int) -> None:
        """Köy kesesinin bir payıyla zanaat malı alır; kervanlar mal bütçesiyle zanaat ve ticaret malı alır; zengin lüks alır."""
        p, an = self.p, self.p.isleme_saati
        zanaat = [h for h in self.haneler if h.tur == "zanaat"]
        tuccar = [h for h in self.haneler if h.tur == "zengin"]
        koy_butce = self.defter.bakiye[KOY] * p.koy_harcama_binde // BINDE
        self._stoktan_al(KOY, "zanaat_mali", zanaat, p.zanaat_satis, koy_butce, "koy_alimi", g, an)
        for x in self.mal.tek_sahipli(KOY):
            self.mal.tuket(x.no, x.miktar, "koy_tuketimi", g, an)            # köy aldığını kullanır
        for k in self.kervanlar:
            for mal, sat, fiyat in (("zanaat_mali", zanaat, p.zanaat_satis), ("ticaret_mali", tuccar, p.tuccar_satis)):
                k["mal_butce"] -= self._stoktan_al(k["hesap"], mal, sat, fiyat, k["mal_butce"], "mal_satisi", g, an)
            for h in self.haneler:                                             # lüks: kesesi eşiği aşan her hane (K-0012)
                fazla = self.defter.bakiye[h.hesap] - p.luks_esik
                q = max(0, fazla) * p.luks_payi_binde // BINDE // p.luks_fiyat
                for x in self.mal.tek_sahipli(k["hesap"], "luks"):
                    if q <= 0:
                        break
                    alinan = satis(self.defter, self.mal, k["hesap"], h.hesap, x.no, min(q, x.miktar), p.luks_fiyat, g, an, "luks_alimi")
                    q -= alinan   # AI Studio: satılan adet satışın kendi dönüşünden okunur (parti yerinde küçülür)
                for y in self.mal.tek_sahipli(h.hesap, "luks"):   # alınan lüks o gün tüketilir
                    self.mal.tuket(y.no, y.miktar, "luks_tuketimi", g, an)

    def _yakit(self, f: Hane, somun: int, g: int, an: int) -> None:
        """Fırın odunu önce hamalların stoğundan, kalanını köyden alır ve yakar (K-0012: odun şehrin içinde)."""
        p = self.p
        lazim = -(-somun * p.odun_somun_binde // BINDE)
        for h in self.zar.karistir([x for x in self.haneler if x.id != f.id]):
            for x in list(self.mal.tek_sahipli(h.hesap, "odun")):
                q = min(lazim, x.miktar, self.defter.bakiye[f.hesap] // p.odun_geliri)
                if q > 0 and satis(self.defter, self.mal, h.hesap, f.hesap, x.no, q, p.odun_geliri, g, an, "odun_satisi"):
                    lazim -= q
            if lazim <= 0:
                break
        q = min(lazim, self.defter.bakiye[f.hesap] // p.odun_koy_fiyat)
        if q > 0 and self.defter.aktar(f.hesap, KOY, q * p.odun_koy_fiyat, "odun_alim", g, an):
            self.mal.uret({f.hesap: BINDE}, "odun", q, "odun_alim", g, an)
        for x in list(self.mal.tek_sahipli(f.hesap, "odun")):
            self.mal.tuket(x.no, x.miktar, "yakit", g, an)
        if lazim - q > 0:
            self.saat.yaz("yakitsiz", f.id, eksik=lazim - q)

    # ── gün ──
    def gun_isle(self) -> None:
        g, p = self.saat.gun, self.p
        firinlar = [h for h in self.haneler if h.firin]
        degirmenler = [h for h in self.haneler if h.degirmen]
        self._kervan_gidis_gelis(g)
        self.teklifler = {}
        self._bos_donenler: List[List[int]] = []

        # ── sabah piyasası (K-0011): muhtesip, değirmen, fırın, bakkal kendi fiyatına karar verir ──
        fs = p.firin_saati
        koy = self.koy_bugday()
        self._muhtesip(g, koy, firinlar, degirmenler)
        for d in degirmenler:
            self._fiyat_guncelle(d, d.degirmen, koy * BINDE, "un")
        for f in firinlar:
            kalan = self.tezgah(f)
            if kalan > 0:  # dünkü tezgâh ekmeği bayatlar (K-0007: mal defterinde kayıp)
                self.mal.kayip(f.firin["tezgah"], kalan, "bayatladi", g, fs)
                self._kayit(f, "firin", "bayatladi", adet=kalan)
            f.firin["tezgah"] = None
            d = self._satici_sec(f, "un", [(x, x.degirmen) for x in degirmenler], kayit=True)
            maliyet = d.degirmen["fiyat_binde"] + p.odun_geliri * p.odun_somun_binde   # yenileme maliyeti: un + odun (Codex)
            self._fiyat_guncelle(f, f.firin, maliyet, "ekmek")
            f.firin["sabah_gecmisi"] = (f.firin["sabah_gecmisi"] + [[g, f.firin["fiyat_binde"]]])[-p.narh_suresi:]
            pay = sum(self.ihtiyac(h) for h in self.haneler   # müdavimleri ve kendi evi (fırıncılar kendi tezgâhından yer)
                      if (h.tercih.get("ekmek") == f.id and not h.firin) or h.id == f.id)
            hedef = max(piyasa.pisirilecek(f.firin["gecmis"], pay, p), self.ihtiyac(f))   # en az kendi evine yetecek kadar
            # un ve buğday tek işlemde (D4). Değirmenci buğdayı kendi sermayesiyle alır (defter mahsup yapmaz);
            # alıştığı değirmenin sermayesi yetmezse fırın kalanını öbür değirmenlerden alır.
            unlar, toplam = [], 0
            sira = [d] + sorted((x for x in degirmenler if x.id != d.id), key=lambda x: (x.degirmen["fiyat_binde"], x.id))
            for dg in sira:
                kalan_ihtiyac = hedef - toplam
                un_pul = piyasa.pul(dg.degirmen["fiyat_binde"])
                adet = min(kalan_ihtiyac, self.defter.bakiye[f.hesap] // un_pul, self.defter.bakiye[dg.hesap] // koy)
                if adet <= 0:
                    continue
                if self.defter.islem([(f.hesap, dg.hesap, adet * un_pul), (dg.hesap, KOY, adet * koy)],
                                     "un_bugday", g, fs, f"{adet} somunluk"):
                    bugday = self.mal.uret({dg.hesap: BINDE}, "bugday", adet, "un_bugday", g, fs)   # köyden, bedeli dışarı
                    un = self.mal.donustur([(bugday, adet)], "un", adet, "ogutme", g, fs)
                    unlar.append((self.mal.bol(un, adet, {f.hesap: BINDE}, "un_bugday", g, fs), adet))
                    toplam += adet
                    dg.degirmen["bugun"]["satildi"] += adet
                    dg.degirmen["bugun"]["pisirildi"] += adet
                    if un_pul < koy:
                        self.saat.yaz("maliyet_alti", dg.id, fiyat=dg.degirmen["fiyat_binde"], maliyet=koy * BINDE,
                                      gerekce="narh" if self.narh else "nakit_sikisikligi")
                if toplam >= hedef:
                    break
            if toplam:
                f.firin["tezgah"] = self.mal.donustur(unlar, "ekmek", toplam, "pisirme", g, fs)
                f.firin["bugun"]["pisirildi"] = toplam
                f.firin["pisiremedi"] = 0
                self._yakit(f, toplam, g, fs)
                self._kayit(f, "firin", "pisirdi", adet=toplam)
        for f in firinlar:   # girdi alamayan fırın iflas eder: dükkân kapanır, hane gündelikçiliğe düşer (düşüş yolu)
            if not f.firin["bugun"]["pisirildi"]:
                f.firin["pisiremedi"] = f.firin.get("pisiremedi", 0) + 1
                if f.firin["pisiremedi"] >= p.iflas_gun and sum(1 for x in self.haneler if x.firin) > 1:   # şehrin son fırını kapanmaz
                    self.saat.yaz("iflas", f.id, meslek="firinci", kese=self.defter.bakiye[f.hesap])
                    self._kayit(f, "iflas", "dukkan_kapandi")
                    f.firin, f.isyeri = None, None
        for dg in degirmenler:   # K-0012: un satamayan ve buğday alamayan değirmen de kapanır (aynı düşüş yolu)
            if dg.degirmen["bugun"]["satildi"] or self.defter.bakiye[dg.hesap] >= koy:
                dg.degirmen["satamadi"] = 0
                continue
            dg.degirmen["satamadi"] = dg.degirmen.get("satamadi", 0) + 1
            if dg.degirmen["satamadi"] >= p.iflas_gun and sum(1 for x in self.haneler if x.degirmen) > 1:   # son değirmen kapanmaz
                self.saat.yaz("iflas", dg.id, meslek="degirmenci", kese=self.defter.bakiye[dg.hesap])
                self._kayit(dg, "iflas", "degirmen_kapandi")
                dg.degirmen, dg.isyeri = None, None
        firinlar = [h for h in self.haneler if h.firin]
        ort = piyasa.ortalama([f.firin["fiyat_binde"] for f in firinlar])
        self.fiyat_gecmisi.append((g, ort))
        bakkallar = [h for h in self.haneler if h.bakkal]
        for b in bakkallar:   # bakkal katığı köyden toptan alır, çarşıda perakende satar
            self._fiyat_guncelle(b, b.bakkal, p.katik_toptan * BINDE, "katik")
            b.bakkal["tezgah"] = [n for n in b.bakkal["tezgah"] if n in self.mal.partiler]
            pay = sum(self.katik_ihtiyac(h) for h in self.haneler if h.tercih.get("katik") == b.id or h.id == b.id)
            istek = max(0, piyasa.pisirilecek(b.bakkal["gecmis"], pay, p) - self.katik_stogu(b))
            adet = min(istek, self.defter.bakiye[b.hesap] // p.katik_toptan)
            if adet > 0 and self.defter.aktar(b.hesap, KOY, adet * p.katik_toptan, "katik_alim", g, fs):
                b.bakkal["tezgah"].append(self.mal.uret({b.hesap: BINDE}, "katik", adet, "katik_alim", g, fs))
            b.bakkal["bugun"]["pisirildi"] = self.katik_stogu(b)

        # zanaatkâr ve tüccar: ham malı köyden alır, işler, STOKLAR; köy ve kervan stoktan alır (K-0012)
        for h in self.haneler:
            if h.tur in ("zanaat", "zengin") and self.zar() < p.zanaat_uretim:
                mal_adi = self._urun(h)
                stok = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, mal_adi))
                if (stok < p.zanaat_stok_siniri and self.defter.bakiye[h.hesap] >= p.ham_fiyat
                        and self.defter.aktar(h.hesap, KOY, p.ham_fiyat, "ham_alim", g, p.ham_alim_saati)):
                    ham = self.mal.uret({h.hesap: BINDE}, "ham", 1, "ham_alim", g, p.ham_alim_saati)
                    self.mal.donustur([(ham, 1)], mal_adi, 1, "isleme", g, p.isleme_saati)
        self._dis_alimlar(g)

        listeler: Dict[int, List[dict]] = {}
        for h in self.haneler:  # niyet kimden gelirse gelsin aynı yol: dışarıdan verilmişse o, yoksa planlayıcı (M5)
            verilen = self.niyetler.get((g, h.id))
            listeler[h.id] = list(verilen) if verilen is not None else self.bot_niyeti(h)

        acilis, kapanis = acik_saatler(p, "carsi")
        carsi_turlari = [t for t, s in enumerate(self.tur_saatleri()) if acilis <= s < kapanis]
        for tur, saat in enumerate(self.tur_saatleri()):
            self.saat.saat = saat
            self._pazar = {"isci": [], "isveren": []}
            if carsi_turlari and tur == carsi_turlari[-1]:
                self._aksam_indirimi()
            sira = self.zar.karistir(list(range(len(self.haneler))))
            # K-0010: önce tezgâhlar kurulur; K-0012: sonra müşteriler, en son dükkâncılar (müşterisine baktıktan sonra
            # kendi alışverişini yapar; yoksa aynı turda eline geçen para sofrada boşa kalır)
            kese_sonra: Dict[int, int] = {}
            for evre in ("kurulum", "musteri", "dukkanci"):
                for i in sira:
                    h = self.haneler[i]
                    if tur >= len(listeler[h.id]):
                        continue
                    adim = listeler[h.id][tur]
                    bu = "kurulum" if adim["e"] == "firin_isle" else ("dukkanci" if (h.firin or h.bakkal) else "musteri")
                    if bu == evre:
                        self._uygula(h, adim, firinlar)
                        kese_sonra[h.id] = self.defter.bakiye[h.hesap]
            if carsi_turlari and tur == carsi_turlari[-1]:
                # K-0012 kapanış alt evresi: kendi alışverişinden SONRA aynı turda eline para geçen (satış yapan dükkâncı)
                # ekmeği eksikse bir kez daha dener. Parası artmayan tekrar etmez (AI Studio: çift eylem ve çift kayıt yok).
                for i in sira:
                    h = self.haneler[i]
                    if (tur < len(listeler[h.id]) and listeler[h.id][tur]["e"] == "ekmek_al"
                            and self.defter.bakiye[h.hesap] > kese_sonra.get(h.id, self.defter.bakiye[h.hesap])
                            and self.ev_ekmegi(h) < self.ihtiyac(h)):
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
                ucuz = min((self.teklifler[f.id].fiyat if f.id in self.teklifler else piyasa.pul(f.firin["fiyat_binde"])
                            for f in firinlar if self.tezgah(f) > 0), default=None)
                erisir = YERLER[konum(self.mekan, h.id)] or not self.mekan.kapilar_kapali
                haksiz = ucuz is not None and self.defter.bakiye[h.hesap] >= ucuz and erisir
                self.saat.yaz("aclik", h.id, eksik=self.ihtiyac(h) - yenen, haksiz=haksiz)
            else:
                h.aclik = 0
            self._katik_sofrasi(h, g)
            artan = self.ev_ekmegi(h)
            if artan:
                bayat = self._ekmek_dus(h, artan - artan * p.ev_ekmegi_kalan // BINDE, True, "bayatladi", g, p.sofra_saati)
                self._kayit(h, "ekmek", "bayatladi", adet=bayat)
            if yapabilir_mi(self.mekan, h.id, "git", p.eve_donus_saati, yer="ev")[0]:
                self.mekan.tasi(h.id, "ev")
            else:
                self._kayit(h, "git", "disarida_kaldi", neden="kapılar kapalı")
        self._gun_sonu_piyasa()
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
                # K-0012: işçi üretir: ustanın ham malıyla bir birim daha işlenir
                if (v.tur in ("zanaat", "zengin") and self.defter.bakiye[v.hesap] >= p.ham_fiyat
                        and self.defter.aktar(v.hesap, KOY, p.ham_fiyat, "ham_alim", g, ps)):
                    ham = self.mal.uret({v.hesap: BINDE}, "ham", 1, "ham_alim", g, ps)
                    self.mal.donustur([(ham, 1)], self._urun(v), 1, "isleme", g, ps)
        kalan = []
        for w in isciler:
            kv = next((k for k in self.kervanlar if k["is_kalan"] > 0 and k["is_butce"] >= p.gundelik), None)
            if konum(self.mekan, w.id) == "han" and kv is not None and self.zar() < p.kervan_ise_alma:
                kv["is_kalan"] -= 1
                emek = self.mal.uret({w.hesap: BINDE}, "emek", 1, "emek", g, ps)
                if satis(self.defter, self.mal, w.hesap, kv["hesap"], emek, 1, p.gundelik, g, ps, "kervan_gundelik"):
                    kv["is_butce"] -= p.gundelik
                    self.mal.tuket(self.mal.tek_sahipli(kv["hesap"], "emek")[-1].no, 1, "kervan_isi", g, ps)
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
        if e == "ekmek_al" and self.ihtiyac(h) <= self.ev_ekmegi(h) and self.katik_ihtiyac(h) <= self.ev_katigi(h):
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
            if self._odun_stogu(h) >= p.odun_stok_siniri:   # K-0012: satılmayan odun birikmez
                self._kayit(h, "odun", "stok_dolu")
            else:
                self.mal.uret({h.hesap: BINDE}, "odun", 1, "odun_toplama", g, an)   # fırınlara satılmak üzere stok
                self._kayit(h, "odun", "topladi")
        elif e == "firin_isle":
            if h.firin:
                eksik = self.ihtiyac(h) - self.ev_ekmegi(h)          # fırıncı önce evinin ekmeğini ayırır
                q = min(max(0, eksik), self.tezgah(h))
                if q > 0:
                    self.mal.bol(h.firin["tezgah"], q, {h.hesap: BINDE}, "kendi_tezgahi", g, an)
                fiyat = piyasa.pul(h.firin["fiyat_binde"])
                if self.narh.get("ekmek") and fiyat > piyasa.pul(self.narh["ekmek"]):
                    self.saat.yaz("narh_ihlali", h.id, fiyat=fiyat, narh=self.narh["ekmek"])
                self.teklifler[h.id] = Teklif(h.id, h.hesap, "ekmek", fiyat, self.tezgah(h), 1, g * GUN_SAAT + p.sofra_saati,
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
            self._alisveris(h, an)

    def _katik_sofrasi(self, h: Hane, g: int) -> None:
        """Katık ekmeğin yanındadır; yoksa aç kalınmaz ama 'katıksız gün' kaydı düşer (sağlık motoru dilim 8)."""
        p, lazim = self.p, self.katik_ihtiyac(h)
        tz = set(h.bakkal["tezgah"]) if h.bakkal else set()
        partiler = [x.no for x in self.mal.tek_sahipli(h.hesap, "katik") if x.no not in tz]
        if h.bakkal:   # bakkal evi kendi tezgâhından yer
            partiler += [n for n in h.bakkal["tezgah"] if n in self.mal.partiler]
        for n in partiler:
            if lazim <= 0:
                break
            if n in self.mal.partiler:
                lazim -= self.mal.tuket(n, min(lazim, self.mal.partiler[n].miktar), "sofra", g, p.sofra_saati)
        if lazim > 0:
            self.saat.yaz("katiksiz", h.id, eksik=lazim)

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
            "soklar": list(self.olaylar), "fiyat_gecmisi": [list(x) for x in self.fiyat_gecmisi], "narh": dict(self.narh),
            "kervanlar": [dict(k) for k in self.kervanlar], "kervan_sayac": self.kervan_sayac,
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
        d.olaylar = list(k["soklar"])
        d.fiyat_gecmisi = [tuple(x) for x in k["fiyat_gecmisi"]]
        d.narh = dict(k["narh"])
        d.kervanlar = [dict(x) for x in k["kervanlar"]]
        d.kervan_sayac = k["kervan_sayac"]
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
            "fiyat": [(m, h.id, d["fiyat_binde"]) for m in ("ekmek", "un", "katik") for h, d in self._saticilar(m)],
            "narh": sorted(self.narh.items()),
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


def _goc_6_7(k: dict) -> dict:
    """v6 → v7 (K-0011): fırın fiyatı binde-pul ve satıcı geçmişi; değirmen ve bakkal satıcı durumu; şoklar ve narh."""
    p = Parametreler.yukle(k["parametreler"])

    def satici(fiyat_binde: int) -> dict:
        return {"fiyat_binde": fiyat_binde, "uyum_binde": p.uyum_ust_binde, "gecmis": [],
                "bugun": Dunya._bos_gun(), "sabah_gecmisi": []}

    for h in k["haneler"]:
        if h.get("firin") is not None:
            h["firin"] = dict(satici(h["firin"].pop("fiyat") * BINDE), tezgah=h["firin"].get("tezgah"))
        h["degirmen"] = satici(p.un_fiyat * BINDE) if h["tur"] == "degirmenci" else None
        h["bakkal"] = dict(satici(p.katik_fiyat * BINDE), tezgah=[]) if h["tur"] == "zengin" else None
        h.setdefault("tercih", {})
    k.update(soklar=[], fiyat_gecmisi=[], narh={})
    return k


def _goc_7_8(k: dict) -> dict:
    """v7 → v8 (K-0012): köy hesabı (göçte kesesiz açılır; köy şehre sattıkça kazanır), kervan listesi."""
    k["bakiye"].setdefault(KOY, 0)
    k.update(kervanlar=[], kervan_sayac=0)
    return k


ADIMLAR = (_goc_3_4, _goc_4_5, _goc_5_6, _goc_6_7, _goc_7_8)   # sırayla: EN_ESKI_KAYIT → KAYIT_SURUMU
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
