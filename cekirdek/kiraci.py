"""Dükkân el değiştirir (K-0036): bina kalır, kiracı değişir. Dünyaya karışım (mixin) olarak girer.

Bina iki şey taşır ve kiracıyla gitmez: "bina" numarası ve "mahalle" (açılışta o dükkâna yakın oturanlar; değirmende
yakın fırınların bina numaraları). Boş dükkân bir kayıttır: {"no", "tur", "eski", "gun", "bina", "mahalle"}. Kapanış ve bırakma AYNI yoldan geçer (_dukkan_bosalt);
açılış da tek yoldan (_e_devral). Yeni bir devredilebilir dükkân türü için DUKKANLAR'a bir satır yazılır.
"""
from __future__ import annotations

from typing import Dict, List, Optional

from . import piyasa
from .parametreler import BINDE
from .planlayici import acik_turlar

# tür → (hanedeki alan, sattığı mal, işyeri, açılış fiyatının parametresi, kapanış kaydı)
DUKKANLAR: Dict[str, tuple] = {
    "firin": ("firin", "ekmek", "carsi", "ekmek_fiyat", "dukkan_kapandi"),
    "degirmen": ("degirmen", "un", "han", "un_fiyat", "degirmen_kapandi"),
}


def devral_ekle(plan: List[dict], g: Dict) -> List[dict]:
    """Botun kararı (saf, S7): duyduğu boş dükkânı, kesesi yetiyorsa ve düşünmüşse işten sonra çarşıda devralır."""
    b = g.get("bos_dukkanlar")
    if not b or not b["alabilir"]:
        return plan
    aday = next((x for x in b["liste"] if x["gun_gecti"] >= b["temkin"] and g["kese"] >= x["bedel"] + b["sermaye"]), None)
    if aday is None or not b["hevesli"]:
        return plan
    t = next((t for t in acik_turlar(g, "carsi") if plan[t]["e"] in ("bekle", "kulak_ver") and g["saatler"][t] > b["is_bitis"]), None)
    if t is not None:
        plan[t] = {"e": "devral", "dukkan": aday["no"]}
    return plan


class KiraciMixin:
    def _kiraci_baslat(self) -> None:
        self.bos_dukkanlar: List[dict] = []
        self.dukkan_sayac: int = 0

    def _mahalleleri_kur(self) -> None:
        """Açılıştaki alışkanlık yakınlıktır (Fable: herkesin bir mahalle fırını var); binaya yazılır, kiracıya değil."""
        sahipler = [h for h in self.haneler if h.firin or h.degirmen]
        for no, h in enumerate(sahipler):
            (h.firin or h.degirmen)["bina"] = no
        for h in sahipler:
            if h.firin:
                h.firin["mahalle"] = [x.id for x in self.haneler if x.tercih.get("ekmek") == h.id]
            else:
                h.degirmen["mahalle"] = [x.firin["bina"] for x in self.haneler if x.firin and x.tercih.get("un") == h.id]

    def _komsular(self, tur: str, mahalle: List[int]) -> list:
        """Dükkânın bugünkü komşuları: fırında mahallenin haneleri, değirmende yakın fırınların bugünkü ustaları."""
        if tur == "firin":
            return [self.haneler[i] for i in mahalle if not self.haneler[i].firin]
        return [x for x in self.haneler if x.firin and x.firin.get("bina") in mahalle]

    def dukkan_turu(self, h) -> Optional[str]:
        return next((t for t, (alan, *_) in DUKKANLAR.items() if getattr(h, alan)), None)

    def _kapanabilir(self, tur: str) -> bool:
        """Devir varken son dükkân da kapanabilir (K-0016): bina kalır. Devir yoksa şehir son fırınını yitirmez."""
        alan = DUKKANLAR[tur][0]
        return bool(self.p.devir_acik) or sum(1 for x in self.haneler if getattr(x, alan)) > 1

    def _iflas(self, h, tur: str) -> None:
        self.saat.yaz("iflas", h.id, meslek=f"{tur}ci", kese=self.defter.bakiye[h.hesap])
        self._kayit(h, "iflas", DUKKANLAR[tur][-1])
        self._dukkan_bosalt(h, tur)

    def _dukkan_bosalt(self, h, tur: str) -> None:
        alan, mal, *_ = DUKKANLAR[tur]
        durum = getattr(h, alan)
        setattr(h, alan, None)
        h.isyeri = None
        if not self.p.devir_acik:
            return
        self.dukkan_sayac += 1
        d = {"no": self.dukkan_sayac, "tur": tur, "eski": h.id, "gun": self.saat.gun,
             "bina": durum.get("bina", -1),   # eski kayıtta mahalle yazılmamıştı: o günkü müşterileri sayılır
             "mahalle": durum.get("mahalle", [x.id for x in self.haneler if x.tercih.get(mal) == h.id and x.id != h.id])}
        self.bos_dukkanlar.append(d)
        for x in self.haneler:   # tellal çarşıda duyurur
            self._ogren(x.id, "bos_dukkan", d["no"], "duydu", self.an())

    def _devir_bedeli(self, d: dict, hane: int) -> int:
        return 0 if d["eski"] == hane else self.p.devir_bedeli

    def _devralamaz(self, h) -> str:
        """Neden devralamayacağı; engel yoksa boş."""
        if h.firin or h.degirmen or h.bakkal or h.tur in ("zanaat", "zengin"):
            return "zaten bir dükkânın var"
        if self.makami(h.id):
            return "makam sahibi dükkân işletemez"
        if self.katalog_meslegi(h) is not None:
            return "kendi mesleğin sürüyor"
        return ""

    def bos_dukkan_gorunumu(self, h) -> dict:
        """G11: tellaldan duyduğu, hâlâ boş duran dükkânlar ve kendi engeli."""
        if not self.bos_dukkanlar:
            return {}
        p, g = self.p, self.saat.gun
        return {"liste": [{"no": d["no"], "tur": d["tur"], "eski": d["eski"], "bedel": self._devir_bedeli(d, h.id),
                           "gun_gecti": g - d["gun"]} for d in self.bos_dukkanlar if self.bilir(h.id, "bos_dukkan", d["no"])],
                "alabilir": not self._devralamaz(h), "sermaye": p.devir_sermaye, "temkin": p.devir_temkin_gun,
                "hevesli": self._hevesli(h.id, g), "is_bitis": p.isleme_saati}

    def _hevesli(self, hane: int, g: int) -> bool:
        from .saat import alt_zar
        return alt_zar(self.tohum, "heves", g, hane)() * BINDE < self.p.devir_heves_binde

    def _e_devral(self, h, n: dict) -> None:
        d = next((x for x in self.bos_dukkanlar if x["no"] == n.get("dukkan")), None)
        engel = "o dükkân boş değil, başkası tuttu ya da hiç yoktu" if d is None else self._devralamaz(h)
        if engel:
            return self._kayit(h, "devral", "olmadi", neden=engel)
        bedel = self._devir_bedeli(d, h.id)
        if bedel and not self.defter.aktar(h.hesap, self.haneler[d["eski"]].hesap, bedel, "devir_bedeli", self.saat.gun, self.saat.saat):
            return self._kayit(h, "devral", "olmadi", neden=f"devir bedeli {bedel} pul, kesen yetmiyor")
        alan, mal, yer, fiyat, _ = DUKKANLAR[d["tur"]]
        self.bos_dukkanlar.remove(d)
        rakip = [x["fiyat_binde"] for _, x in self._saticilar(mal)]
        durum = self._satici(getattr(self.p, fiyat), self.akis("devir"))
        if rakip:   # çarşıda gördüğü fiyattan başlar
            durum["fiyat_binde"] = durum["ilan_binde"] = piyasa.ortalama(rakip)
        if d["tur"] == "firin":
            durum["tezgah"] = None
            if h.tur != "firinci":
                durum["acemi"] = self.saat.gun + self.p.acemilik_gun
        durum.update(devir_gun=self.saat.gun, bina=d["bina"], mahalle=d["mahalle"])
        setattr(h, alan, durum)
        h.isyeri = yer
        for x in self._komsular(d["tur"], d["mahalle"]):   # mahallenin dükkânı yeniden açıldı: komşu önce ona uğrar
            if x.id != h.id:
                x.tercih[mal] = h.id
        if d["tur"] == "firin":
            yakin = next((x for x in self.haneler if x.degirmen and d["bina"] in x.degirmen.get("mahalle", ())), None)
            if yakin is not None:
                h.tercih["un"] = yakin.id
        self.saat.yaz("devir", h.id, dukkan=d["tur"], eski=d["eski"], bos_gun=self.saat.gun - d["gun"])
        self._kayit(h, "devral", "aldi", tur=d["tur"], muhatap=d["eski"], pul=bedel)
        if d["eski"] != h.id:
            self._kayit(self.haneler[d["eski"]], "devral", "devredildi", tur=d["tur"], muhatap=h.id, pul=bedel)

    def _e_dukkan_birak(self, h, n: dict) -> None:
        tur = self.dukkan_turu(h)
        if tur is None or not self.p.devir_acik:
            return self._kayit(h, "dukkan_birak", "olmadi", neden="bırakacak bir fırının ya da değirmenin yok")
        self.teklifler.pop(h.id, None)
        self._dukkan_bosalt(h, tur)
        self._kayit(h, "dukkan_birak", "birakti", tur=tur)
