"""Çarşı düzeni (K-0033): makamlar, dosya, teklif, sır, temsilci ve sultanın kulağı. Dünyaya karışım olarak girer.

İlkeler:
  · Kural hukuktur, kod değil: muhtesip yanılabilir, kayırabilir, delilsiz ceza kesebilir. Kod engellemez, KAYDEDER.
    Kodda yalnız üç emniyet vardır: ceza sınırı (tutar, dönem, kese payı), itiraz edilen paranın emanette beklemesi, dükkânı kapatamamak.
  · Kimse her şeyi bilmez (G11): muhtesip gezip gördüğünü, kadı dosyadakini, temsilci defteri ve şikâyeti, sultan yoldan
    gelen haberi bilir. Hiçbir ceza doğrudan ölçümden doğmaz; önünde bir haber vardır.
  · Hiçbir şey yapmamak da sonuç doğurur: cevapsız dosyaya hüküm verilir, gezilmeyen pazar ihmaldir, bakılmayan itiraz
    kadının kusurudur (test_hicbir_sey_yapmayan_*).
  · Para yalnız Defter.aktar ile. "emanet" ve "hazine" gerçek hesaplardır; kapalı devredir: şehre dışarıdan para girmez, basılmaz.

Dosyanın yaşamı:  acik → (cevap | teklif) → hüküm → kapandi | ceza → (süre dolar → kesinleşir | itiraz → kadı) ; bakılmazsa dustu
Değiştirme haritası: eylem ve basamak listeleri eylemler.py · sayılar parametreler.py (grup "carsi") · botların kararı
carsi_planlayici.py · cümleler arayuz/carsi_metin.py. Bu dosyada yalnız mekanizma vardır.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple

from . import carsi_planlayici as bot
from .eylemler import (BASAMAKLAR, CEVAPLAR, DOSYA_TURLERI, HUKUMLER, KADI, KADI_HUKUMLERI, MAKAMLAR, MUHTESIP, PAZARLAR,
                       SEBEPLER, SIRLAR, TABLO, TEKLIFLER)
from .mekan import konum
from .parametreler import BINDE, GUN_SAAT
from .saat import alt_zar

HAZINE, EMANET = "hazine", "emanet"


@dataclass
class Dosya:
    no: int
    tur: str                 # DOSYA_TURLERI
    sanik: int
    acan: int                # dosyayı açan makam sahibi
    acilis: int              # gün
    deliller: List[dict] = field(default_factory=list)   # {"tur", "kim", "deger", "gun"}
    sikayetci: Optional[int] = None
    durum: str = "acik"      # acik | ceza | itiraz | kapandi | dustu
    cevap: str = ""
    teklif: bool = False     # dosya başına tek teklif (Fable: eşik denenerek bulunmasın)
    teklif_reddedildi: bool = False
    goz_yumuldu: bool = False
    karar: str = ""
    hukum_gun: int = -1
    ceza: int = 0
    tahsil: int = 0          # emanete giren
    itiraz_gun: int = -1
    haksiz: str = ""         # "" | delilsiz | bekletildi  (dünya kaydı; sanık kendi masumluğunu bilir)
    arz: bool = False        # haksızlığın haberi yola çıktı mı

    def ispatli(self) -> bool:
        return any(d["tur"] in DOSYA_TURLERI[self.tur] for d in self.deliller)


class CarsiMixin:
    # ── kuruluş ──
    def _carsi_baslat(self) -> None:
        self._kiraci_baslat()
        self.makamlar: Dict[str, int] = {}
        self.sicil: Dict[str, dict] = {}
        self.dosyalar: List[Dosya] = []
        self.sikayetler: List[dict] = []
        self.makam_defteri: List[dict] = []      # muhtesibin yazdığı; temsilci bunu okur
        self.arzlar: List[dict] = []             # sultana giden haberler
        self.sorusturma: Optional[dict] = None
        self.huylar: Dict[int, int] = {}
        self.korkular: Dict[int, int] = {}       # hane → bu güne kadar uslu durur (botun kendi korkusu)
        self.sofra_izi: Dict[int, List[int]] = {}
        self.son_sofra: Dict[int, list] = {}     # hane → [gün, yenen, doyuldu mu]: herkes kendi sofrasını bilir
        self.susanlar: List[List[int]] = []      # [bilen, fail]
        self.duzen: Dict[str, str] = {}
        self.azledilenler: List[int] = []

    def _makamlari_kur(self, i: int) -> int:
        """Makam sahipleri ayrı hanelerdir ve EN SON kurulur: ana zar akışında öbür haneleri kaydırmazlar."""
        from .dunya import Hane
        p = self.p
        for makam in MAKAMLAR:
            if not getattr(p, f"makam_{makam}"):
                continue
            if not self.makamlar:
                for hesap in (HAZINE, EMANET):
                    self.defter.hesap_ac(hesap, 0)
            h = Hane(i, f"{makam}-{i}", "makam", isyeri="carsi")
            self._uyeleri_kur(h, p.kisi_makam, 0)
            self.haneler.append(h)
            self.defter.hesap_ac(h.hesap, p.kese_makam)
            self._makama_oturt(makam, h, None)
            i += 1
        if self.makamlar:
            self.huylar = {h.id: self.akis("huy").aralik(0, BINDE) for h in self.haneler}
        return i

    def _makama_oturt(self, makam: str, h, eski_isyeri: Optional[str]) -> None:
        self.makamlar[makam] = h.id
        self.sicil[makam] = {"basamak": 0, "son": self.saat.gun, "atama": self.saat.gun, "eski_isyeri": eski_isyeri}
        h.isyeri = "carsi"

    def makami(self, hane: int) -> Optional[str]:
        return next((m for m, x in self.makamlar.items() if x == hane), None)

    def _egri(self, hane: int) -> bool:
        return self.huylar.get(hane, BINDE) < self.p.durust_esik_binde

    def _dosya(self, no) -> Optional[Dosya]:
        return next((d for d in self.dosyalar if d.no == no), None)

    # ── niyet denetimi (niyet_ver kapısında: bozuk niyet dünyaya giremez) ──
    def eylem_denetle(self, hane: int, n: dict) -> None:
        t = TABLO[n["e"]]
        h = n.get("hedef")
        if t.hedef and not (isinstance(h, int) and 0 <= h < len(self.haneler) and h != hane):
            raise ValueError("geçersiz hedef")
        for alan in ("adet", "pul", "binde"):
            v = n.get(alan)
            if v is not None and (not isinstance(v, int) or isinstance(v, bool) or v < 0):
                raise ValueError(f"{alan} sıfır ya da pozitif tam sayı olmalı")
        for alan, izinli in (("sebep", SEBEPLER), ("cevap", CEVAPLAR)):
            if n["e"] == ("sikayet" if alan == "sebep" else "cevap") and n.get(alan) not in izinli:
                raise ValueError(f"geçersiz {alan}")
        izinli = {"hukum": ("karar", HUKUMLER), "hukmet": ("karar", KADI_HUKUMLERI), "teklif": ("tur", TEKLIFLER),
                  "sucla": ("tur", tuple(DOSYA_TURLERI))}.get(n["e"])
        if izinli and n.get(izinli[0]) not in izinli[1]:
            raise ValueError(f"geçersiz {izinli[0]}")

    def _carsi_eylem(self, h, n: dict) -> None:
        t = TABLO[n["e"]]
        if t.makam and self.makamlar.get(t.makam) != h.id:
            return self._kayit(h, n["e"], "olmadi", neden="bu makam sende değil")
        if t.hedef and n["e"] not in ("teklif", "sikayet") and self.haneler[n["hedef"]] is None:
            return self._kayit(h, n["e"], "olmadi", neden="böyle biri yok")
        getattr(self, f"_e_{n['e']}")(h, n)

    # ── görünüm (G11: kendi durumu ve makamının gördüğü) ──
    def carsi_gorunumu(self, h) -> dict:
        if not self.makamlar:
            return {}
        p, g = self.p, self.saat.gun
        bilgi = self._yeni_bilgiler(h.id, p.sofra_bakis_gun)
        taze = {}
        for b in bilgi:
            if b.konu == "tarti":
                usta, _, olcu = (int(x) for x in b.deger.split(":"))
                taze[usta] = olcu < BINDE - p.olcu_tolerans_binde
        tuttu = {borclu for (kim, borclu), (t, b) in self._kanaat.items() if kim == h.id and t > b}
        return {
            "makam": self._makam_gorunumu(h), "muhtesip": self.makamlar.get(MUHTESIP), "kadi": self.makamlar.get(KADI),
            "egri": self._egri(h.id), "dostlar": sorted(tuttu),
            "dosyalarim": [self._dosya_gorunumu(d) for d in self.dosyalar if d.sanik == h.id
                           and (d.durum in ("acik", "ceza", "itiraz") or (d.haksiz and not d.arz))],
            "doymadi": sum(1 for x in self.sofra_izi.get(h.id, ()) if g - x <= p.sofra_bakis_gun),
            "supheli": p.sofra_supheli, "ekmekci": h.tercih.get("ekmek"), "taze_tarti": taze,
            "duyulan": sorted({int(b.deger.split(":")[0]) for b in bilgi if b.konu == "hafif"}),
            "gordugu_rusvet": any(b.konu == "rusvet" and b.kaynak == "gordu" for b in bilgi),
            "sikayetim": [s["hedef"] for s in self.sikayetler if s["kim"] == h.id and g - s["gun"] <= p.sofra_bakis_gun],
            "ceza_birim": p.ceza_birim, "ceza_ust": p.ceza_ust, "is_bitis": p.isleme_saati,
        }

    def _dosya_gorunumu(self, d: Dosya) -> dict:
        g = self.saat.gun
        return {"no": d.no, "tur": d.tur, "sanik": d.sanik, "durum": d.durum, "cevap": d.cevap, "teklif": d.teklif,
                "delil": d.ispatli(), "deliller": [dict(x) for x in d.deliller], "ceza": d.ceza, "gun": d.acilis,
                "haksiz": d.haksiz, "arz": d.arz, "itiraz_son": d.hukum_gun + self.p.itiraz_gun,
                "hukme_hazir": d.durum == "acik" and self._hukme_hazir(d, g)}

    def _makam_gorunumu(self, h) -> Optional[dict]:
        ad, p, g = self.makami(h.id), self.p, self.saat.gun
        if ad is None:
            return None
        s = self.sicil[ad]
        ortak = {"ad": ad, "basamak": BASAMAKLAR[s["basamak"] - 1] if s["basamak"] else "", "atama": s["atama"]}
        if ad == KADI:
            return {**ortak, "kadi_gunluk": p.kadi_gunluk,
                    "dosyalar": [self._dosya_gorunumu(d) for d in self.dosyalar if d.durum == "itiraz"]}
        son = {}
        for k in self.makam_defteri:
            if k["e"] in ("teftis", "hukum") and k["hane"] is not None:
                son[k["hane"]] = k["gun"]
        dukkan = s.get("dukkanlar", [])   # son gezişinde gördüğü dükkânlar
        return {**ortak, "pazar": PAZARLAR[0], "teftis_gunluk": p.teftis_gunluk,
                "gezi_gunu": bot.gezi_gunu(g, p.dinlenme_gun, alt_zar(self.tohum, "duzen", g, h.id)()),
                "duzen": self.duzen.get(str(g % p.hafta_gun)), "dukkanlar": [(x, son.get(x, -1)) for x in dukkan],
                "sikayetler": [dict(s, asilsiz=self._asilsiz(s["kim"])) for s in self.sikayetler
                               if s["merci"] == MUHTESIP and s["durum"] == "acik"],
                "dosyalar": [dict(self._dosya_gorunumu(d), goz_yumuldu=d.goz_yumuldu, hafif_eksik=self._hafif_eksik(d), sabika=self._sabika(d),
                                  teklif_reddedildi=d.teklif_reddedildi) for d in self.dosyalar if d.durum == "acik"]}

    def _yeni_bilgiler(self, kim: int, gun: int) -> list:
        """Son `gun` günde öğrenilenler. Bilgiler öğrenme sırasıyla dizilidir; geriden okunup eskide durulur (hız, uzun koşu)."""
        cik, sinir = [], (self.saat.gun - gun) * GUN_SAAT
        for b in reversed(self.bilgiler.get(kim, [])):
            if b.ogrenme_an < sinir:
                break
            cik.append(b)
        return cik[::-1]

    def _asilsiz(self, kim: int) -> int:
        return sum(1 for s in self.sikayetler if s["kim"] == kim and s["durum"] == "asilsiz")

    def _hafif_eksik(self, d: Dosya) -> bool:
        return all(x["deger"] > BINDE - self.p.agir_eksik_binde for x in d.deliller if x["tur"] == "tarti")

    def _sabika(self, d: Dosya) -> int:
        return sum(1 for x in self.dosyalar if x.sanik == d.sanik and x.no != d.no and x.karar in ("uyari", "ceza")
                   and d.acilis - x.acilis <= self.p.ceza_donem_gun)

    @staticmethod
    def carsi_plani(plan: List[dict], gorunum: dict) -> List[dict]:
        return bot.plan_ekle(plan, gorunum)

    def olagan_plan(self, h) -> List[dict]:
        """Hanenin gündelik düzeni (rutin, gelmeyenin evi): ekmeği, işi, borcu yürür; ama kimsenin yerine şikâyet
        yazılmaz, rüşvet alınmaz, pazar gezilmez, hüküm verilmez. Bunlar karardır (G6; tasarımcı: tur asla otomatik değil)."""
        return [{"e": "bekle"} if n["e"] in TABLO else n for n in self.bot_niyeti(h)]

    def _bot_gramaji(self, f) -> int:
        iz = f.kese_izi[-self.p.sofra_bakis_gun:]
        eriyor = len(iz) > 1 and iz[-1] < iz[0]
        return bot.bot_gramaji(self._egri(f.id), eriyor, self.saat.gun < self.korkular.get(f.id, 0), BINDE, self.p.bot_hile_binde)

    # ── sofra: hile burada hissedilir, adı konmaz (K-0033 madde 2) ──
    def _sofra(self, h, g: int) -> Tuple[int, int]:
        """(yenen somun, doyuran tam somun). Hafif ya da bayat somun az doyurur; hane yalnız doymadığını bilir."""
        p, lazim = self.p, self.ihtiyac(h)
        kalan, doyuran = lazim, 0
        for n in self._ev_partileri(h):
            if kalan <= 0:
                break
            x = self.mal.partiler[n]
            q = min(kalan, x.miktar)
            doyuran += q * (x.agirlik - (p.bayat_doyum_binde if self.ekmek_yasi(n) > 1 else 0))
            kalan -= q
        yenen = self._ekmek_dus(h, lazim, False, "sofra", g, p.sofra_saati)
        self.son_sofra[h.id] = [g, yenen, yenen >= lazim]
        if not self.makamlar or yenen < lazim:
            return yenen, yenen
        eksik = lazim * BINDE - doyuran
        if eksik > lazim * p.doyum_tolerans_binde:
            self.sofra_izi[h.id] = [x for x in self.sofra_izi.get(h.id, []) if g - x <= p.sofra_bakis_gun] + [g]
            self.son_sofra[h.id][-1] = False
            self._kayit(h, "sofra", "doymadi", adet=yenen)
        return yenen, lazim - eksik // BINDE if eksik > 0 else lazim

    # ── tartı, soru, şikâyet (herkes) ──
    def _tezgah_partisi(self, hane: int):
        t = self.teklifler.get(hane)
        return self.mal.partiler.get(t.parti) if t is not None and t.parti is not None else None

    def _eksik_mi(self, olcu: int) -> bool:
        return olcu < BINDE - self.p.olcu_tolerans_binde

    def _ogrenir(self, kim: int, konu: str, deger, kaynak: str, olay_an: Optional[int] = None) -> None:
        if not self.bilir(kim, konu, deger):
            self._ogren(kim, konu, deger, kaynak, self.an() if olay_an is None else olay_an)

    def _tarti_goruldu(self, kim: int, usta: int, olcu: int, kaynak: str) -> None:
        g = self.saat.gun
        if self._eksik_mi(olcu):
            self._ogrenir(kim, "hafif", f"{usta}:{g}:{olcu}", kaynak)
            self._ekmekci_degistir(self.haneler[kim], usta)
        elif not any(b.konu == "tartisi_dogru" and b.deger.startswith(f"{usta}:")
                     for b in self._yeni_bilgiler(kim, self.p.ceza_donem_gun)):   # aynı sözü her gün yeniden öğrenmez
            self._ogrenir(kim, "tartisi_dogru", f"{usta}:{g}", kaynak)

    def _ekmekci_degistir(self, h, usta: int) -> None:
        """Müşteri bir kazayı affeder, tekrarını affetmez: gözüyle birkaç kez (guven_kaybi_adet) gören başka fırına alışır.
        Ölçüm (K-0033): ilk eksikte topluca gidilince dört fırından ikisi bir yılda batıyordu."""
        p = self.p
        gorulen = sum(1 for b in self._yeni_bilgiler(h.id, p.ceza_donem_gun) if b.konu == "hafif" and b.kaynak == "gordu"
                      and b.deger.startswith(f"{usta}:"))
        if h.tercih.get("ekmek") != usta or gorulen < p.guven_kaybi_adet:
            return
        adaylar = [f for f in self.haneler if f.firin and f.id not in (usta, h.id)
                   and not any(b.konu == "hafif" and b.deger.startswith(f"{f.id}:") for b in self.bilgiler.get(h.id, []))]
        if adaylar:
            dogru = {b.deger.split(":")[0] for b in self.bilgiler.get(h.id, []) if b.konu == "tartisi_dogru"}
            h.tercih["ekmek"] = min(adaylar, key=lambda f: (str(f.id) not in dogru, f.firin["fiyat_binde"], f.id)).id

    def _e_tart(self, h, n: dict) -> None:
        x, usta = self._tezgah_partisi(n["hedef"]), n["hedef"]
        if x is None:
            return self._kayit(h, "tart", "olmadi", hedef=usta, neden="tezgâhında tartılacak mal yoktu")
        self._ogrenir(h.id, "tarti", f"{usta}:{self.saat.gun}:{x.agirlik}", "kendi")
        self._tarti_goruldu(h.id, usta, x.agirlik, "gordu")
        self._kayit(h, "tart", "tartti", hedef=usta, mal=x.mal, olcu=x.agirlik)

    def _e_sor(self, h, n: dict) -> None:
        o = n["hedef"]
        if not self._yaninda(o, h.id):
            return self._kayit(h, "sor", "bulamadi", muhatap=o)
        for b in reversed(self.bilgiler.get(o, [])[-self.p.soylenti_derinlik:]):
            if self._sirri_soyler(o, h.id, b) and not self.bilir(h.id, b.konu, b.deger):
                self._sir_duyuldu(h.id, o, b)
                return self._kayit(h, "sor", "anlatti", muhatap=o, konu=b.konu, deger=b.deger, kaynak=b.kaynak)
        self._kayit(h, "sor", "bilmiyor", muhatap=o)

    def _e_sikayet(self, h, n: dict) -> None:
        """Şikâyet çarşıda kâtibe adıyla yazdırılır. Merci hedeften bulunur: esnaf → muhtesip, muhtesip → temsilci, kadı → sultan."""
        g, hedef, sebep = self.saat.gun, n["hedef"], n["sebep"]
        makam = self.makami(hedef)
        merci = {None: MUHTESIP, MUHTESIP: "temsilci", KADI: "sultan"}[makam]
        if merci == MUHTESIP and (MUHTESIP not in self.makamlar or sebep not in DOSYA_TURLERI):
            return self._kayit(h, "sikayet", "olmadi", neden="bu şikâyete bakacak bir makam yok")
        if any(s["kim"] == h.id and s["hedef"] == hedef and s["sebep"] == sebep and s["dosya"] == n.get("dosya")
               and g - s["gun"] < self.p.sofra_bakis_gun for s in self.sikayetler):
            return self._kayit(h, "sikayet", "zaten", hedef=hedef)
        self.sikayetler.append({"no": len(self.sikayetler) + 1, "kim": h.id, "hedef": hedef, "sebep": sebep, "gun": g,
                                "merci": merci, "dosya": n.get("dosya"), "durum": "acik", "gordu": self._gozuyle_gordu(h.id, hedef, sebep)})
        if merci == "sultan":
            self._arz_et(h.id, n.get("dosya"), "dilekçe")
        self._kayit(h, "sikayet", "yazdirdi", hedef=hedef, sebep=sebep, merci=merci)

    def _gozuyle_gordu(self, kim: int, hedef: int, sebep: str) -> str:
        """Şikâyetin dayanağı: "gordu" (tanık), "celiski" (defterde temiz yazan dükkânı kendisi eksik tartmış) ya da ""."""
        for b in self._yeni_bilgiler(kim, self.p.defter_gun):
            if b.kaynak not in ("gordu", "kendi"):
                continue
            parca = str(b.deger).split(":")
            if sebep == "gramaj" and b.konu == "hafif" and parca[0] == str(hedef):
                return "gordu"
            if sebep == "rusvet" and b.konu == "rusvet" and parca[0] == str(hedef):
                return "gordu"
            if sebep == "rusvet" and b.konu == "hafif" and any(
                    k["hane"] == int(parca[0]) and k["sonuc"] in ("temiz", "birak") and k["gun"] <= int(parca[1])
                    for k in self.makam_defteri):
                return "celiski"
        return ""

    # ── sır: ancak görenin ağzından çıkar (K-0033 madde 3) ──
    def _sirri_soyler(self, bilen: int, dinleyen: int, b) -> bool:
        if b.konu not in SIRLAR or self.saat.gun - b.olay_an // GUN_SAAT > self.p.ceza_donem_gun:
            return False   # eskiyen söz konuşulmaz
        ilgili = {int(x) for x in str(b.deger).split(":")[:len(SIRLAR) if b.konu == "rusvet" else 1]}
        if bilen in ilgili or dinleyen in ilgili or any([bilen, x] in self.susanlar for x in ilgili):
            return False
        return not any(y.borclu == bilen and y.alacakli in ilgili for y in self._aciklar)   # borçlu, alacaklısını ele vermez

    def _sir_duyuldu(self, kim: int, kimden: int, b) -> None:
        """İkinci ağızdan geçen söz ayrıntısını yitirir: kim olduğu kalır, ne kadar olduğu kalmaz."""
        deger = b.deger
        if b.konu == "hafif" and b.kaynak == "soylenti":
            deger = ":".join(b.deger.split(":")[:1] + b.deger.split(":")[1:][:1] + ["0"])
        self._ogrenir(kim, b.konu, deger, "soylenti", b.olay_an)

    # ── esnafın hamleleri ──
    def _acik_dosyam(self, h, no, durumlar: Tuple[str, ...]) -> Optional[Dosya]:
        d = self._dosya(no)
        return d if d is not None and d.sanik == h.id and d.durum in durumlar else None

    def _e_cevap(self, h, n: dict) -> None:
        d = self._acik_dosyam(h, n.get("dosya"), ("acik",))
        if d is None:
            return self._kayit(h, "cevap", "olmadi", neden="hakkında böyle açık bir dosya yok")
        d.cevap = n["cevap"]
        self._kayit(h, "cevap", "verdi", dosya=d.no, cevap=d.cevap)

    def _e_itiraz(self, h, n: dict) -> None:
        d = self._acik_dosyam(h, n.get("dosya"), ("ceza",))
        if d is None or KADI not in self.makamlar:
            return self._kayit(h, "itiraz", "olmadi", neden="itiraz edilecek bir ceza ya da onu dinleyecek kadı yok")
        d.durum, d.itiraz_gun = "itiraz", self.saat.gun
        self._kayit(h, "itiraz", "etti", dosya=d.no)

    def _e_teklif(self, h, n: dict) -> None:
        """Gizli teklif: rüşvet ve hatır açık dosyanın hâkimine; sus payı, sırrını bildiğin kişiye."""
        tur, hedef, pul = n["tur"], n["hedef"], n.get("pul") or 0
        if tur == "sus_payi":
            if not any(b.konu in SIRLAR and str(hedef) in str(b.deger).split(":")[:1] for b in self.bilgiler.get(h.id, [])):
                return self._kayit(h, "teklif", "olmadi", neden="onun hakkında bildiğin bir şey yok")
            if not 0 < pul <= self.p.ceza_ust:
                return self._kayit(h, "teklif", "olmadi", neden=f"istenen para 1 ile {self.p.ceza_ust} pul arasında olmalı")
            self._oner(tur, h, self.haneler[hedef], pul=pul)
            return
        d = self._acik_dosyam(h, n.get("dosya"), ("acik",))
        if d is None or self.makamlar.get(MUHTESIP) != hedef:
            return self._kayit(h, "teklif", "olmadi", neden="hakkında bu kişinin baktığı açık bir dosya yok")
        if d.teklif:
            return self._kayit(h, "teklif", "olmadi", neden="bu dosya için bir kez teklif ettin")
        if tur == "rusvet" and not 0 < pul <= self.p.ceza_ust:
            return self._kayit(h, "teklif", "olmadi", neden=f"teklif 1 ile {self.p.ceza_ust} pul arasında olmalı")
        d.teklif = True
        self._oner(tur, h, self.haneler[hedef], pul=pul if tur == "rusvet" else 0, dosya=d.no)

    def _teklif_kabul(self, h, veren, o: dict) -> None:
        """h kabul eden, veren teklif eden. Sus payında parayı h (sırrı bilinen) öder; rüşvette teklif eden."""
        g, an = self.saat.gun, self.saat.saat
        odeyen, alan = (h, veren) if o["tur"] == "sus_payi" else (veren, h)
        if o["pul"] and not self.defter.aktar(odeyen.hesap, alan.hesap, o["pul"], o["tur"], g, an):
            return self._kayit(h, "kabul", "olmadi", neden="para yetmedi")
        if o["tur"] == "sus_payi":
            self.susanlar.append([veren.id, h.id])
        else:
            d = self._dosya(o["dosya"])
            if d is not None:
                d.goz_yumuldu = True
            if o["tur"] == "rusvet":
                sir = f"{h.id}:{veren.id}:{o['dosya']}"
                for taraf in (h.id, veren.id):
                    self._ogrenir(taraf, "rusvet", sir, "kendi")
                self._taniklar(h, veren, sir)
        self._kayit(h, "kabul", "etti", tur=o["tur"], muhatap=veren.id)
        self._kayit(veren, "teklif", "kabul_edildi", tur=o["tur"], muhatap=h.id)

    def _taniklar(self, h, veren, sir: str) -> None:
        """Para evde el değiştirirse gören olmaz; kalabalıkta değiştirirse oradakilerden biri görür."""
        yer = konum(self.mekan, h.id)
        orada = [x.id for x in self.haneler if x.id not in (h.id, veren.id) and yer != "ev" and konum(self.mekan, x.id) == yer]
        if orada:
            self._ogrenir(self.akis("tanik").sec(orada), "rusvet", sir, "gordu")

    def _e_reddet(self, h, n: dict) -> None:
        o = next((x for x in self.oneriler if x["no"] == n.get("oneri") and x["alan"] == h.id), None)
        if o is None:
            return self._kayit(h, "reddet", "olmadi", neden="böyle bir öneri yok")
        self.oneriler.remove(o)
        if o["tur"] == "rusvet" and self._dosya(o["dosya"]) is not None:
            self._dosya(o["dosya"]).teklif_reddedildi = True   # ret suça eklenir
        self._kayit(h, "reddet", "etti", tur=o["tur"], muhatap=o["veren"])
        self._kayit(self.haneler[o["veren"]], "teklif", "reddedildi", tur=o["tur"], muhatap=h.id)

    # ── muhtesip ──
    def _deftere(self, e: str, yer: Optional[str], hane: Optional[int], sonuc: str) -> None:
        self.makam_defteri.append({"gun": self.saat.gun, "e": e, "yer": yer, "hane": hane, "sonuc": sonuc})

    def _k_duzen(self, h, n: dict) -> None:
        """Düzen bir niyettir, icra değildir: ekranda hatırlatır, kimsenin yerine pazarı gezmez."""
        if self.makamlar.get(MUHTESIP) != h.id:
            return self._kayit(h, "duzen", "olmadi", neden="bu makam sende değil")
        gun = str((n.get("gun_no") or 1) - 1)
        if n.get("yer") is None:
            self.duzen.pop(gun, None)
        elif n["yer"] in PAZARLAR:
            self.duzen[gun] = n["yer"]
        else:
            return self._kayit(h, "duzen", "olmadi", neden="orası denetlenen bir pazar değil")
        self._kayit(h, "duzen", "yazdi", gun_no=int(gun) + 1, yer=n.get("yer"))

    def _e_gez(self, h, n: dict) -> None:
        yer = n.get("yer") if n.get("yer") in PAZARLAR else PAZARLAR[0]
        if not self._gec(h, yer, self.saat.saat):
            return self._kayit(h, "gez", "olmadi", neden="oraya gidilemedi")
        tezgahlar, kapali = [], []
        for x in self.haneler:
            t = self.teklifler.get(x.id)
            if t is not None and self._tezgah_partisi(x.id) is not None:
                tezgahlar.append([x.id, t.mal, t.fiyat])
            elif x.firin and x.isyeri == yer:
                kapali.append(x.id)
        self.sicil[MUHTESIP]["dukkanlar"] = [x.id for x in self.haneler if x.firin and x.isyeri == yer]
        self._deftere("gez", yer, None, "gezdi")
        self._kayit(h, "gez", "gezdi", yer=yer, tezgahlar=tezgahlar, kapali=kapali)

    def _e_beyan(self, h, n: dict) -> None:
        """Gitmediği pazarı deftere gitmiş gibi yazmak. Defter ayırt etmez; pazardakiler bilir."""
        self._deftere("gez", n.get("yer") if n.get("yer") in PAZARLAR else PAZARLAR[0], None, "gezdi")
        self._kayit(h, "beyan", "yazdi")

    def _e_teftis(self, h, n: dict) -> None:
        """Tezgâhı tartar, ilan ettiği fiyatı narhla, sönük fırının deposunu gözüyle karşılaştırır. Sahibinin turunu yemez."""
        o = self.haneler[n["hedef"]]
        if o.isyeri != konum(self.mekan, h.id):
            return self._kayit(h, "teftis", "olmadi", hedef=o.id, neden="dükkânı burada değil")
        x, t = self._tezgah_partisi(o.id), self.teklifler.get(o.id)
        bulgular = []
        if x is not None:
            if self._eksik_mi(x.agirlik):
                bulgular.append(("gramaj", {"tur": "tarti", "deger": x.agirlik}))
            if self.narh.get(x.mal) and t.fiyat * BINDE > self.narh[x.mal]:
                bulgular.append(("narh", {"tur": "ilan", "deger": t.fiyat}))
            for g in self.haneler:   # teftiş herkesin gözü önündedir: temiz çıkan da görülür
                if konum(self.mekan, g.id) == konum(self.mekan, h.id) and g.id != o.id and x.usta is not None:
                    self._tarti_goruldu(g.id, o.id, x.agirlik, "gordu")
        elif o.firin and self.un_stogu(o) >= self.p.istif_un:
            bulgular.append(("istif", {"tur": "depo", "deger": self.un_stogu(o)}))
        sikayet = [s for s in self.sikayetler if s["hedef"] == o.id and s["merci"] == MUHTESIP and s["durum"] == "acik"]
        for tur, delil in bulgular:
            self._dosya_ac(h, o, tur, [dict(delil, kim=h.id, gun=self.saat.gun)],
                           next((s["kim"] for s in sikayet if s["sebep"] == tur), None))
        for s in sikayet:   # bakılamayan şikâyet açık kalır: sönük tezgâhta ne ağırlık ne fiyat ölçülür
            if any(tur == s["sebep"] for tur, _ in bulgular):
                s["durum"] = "dogru"
            elif (x is None) == (s["sebep"] == "istif"):
                s["durum"] = "asilsiz"
        self._deftere("teftis", konum(self.mekan, h.id), o.id, "bulgu" if bulgular else ("temiz" if x is not None else "kapali"))
        self._kayit(h, "teftis", "bulgu" if bulgular else "temiz", hedef=o.id, bulgular=[[a, b["deger"]] for a, b in bulgular],
                    olcu=x.agirlik if x is not None else None, un=self.un_stogu(o) if o.firin and x is None else None)

    def _dosya_ac(self, h, o, tur: str, deliller: List[dict], sikayetci: Optional[int]) -> Dosya:
        var = next((d for d in self.dosyalar if d.sanik == o.id and d.tur == tur and d.durum == "acik"), None)
        if var is not None:
            var.deliller += deliller
            return var
        d = Dosya(len(self.dosyalar) + 1, tur, o.id, h.id, self.saat.gun, deliller, sikayetci)
        self.dosyalar.append(d)
        self._kayit(o, "dosya", "acildi", dosya=d.no, tur=tur)
        return d

    def _e_sucla(self, h, n: dict) -> None:
        """Delilsiz dosya: şikâyete ya da yalnız kanaate dayanır. Mümkündür; kadı önünde ayakta kalmaz."""
        o = self.haneler[n["hedef"]]
        tanik = [{"tur": "tanik", "kim": s["kim"], "deger": s["sebep"], "gun": s["gun"]} for s in self.sikayetler
                 if s["hedef"] == o.id and s["sebep"] == n["tur"] and s["gordu"] == "gordu" and s["durum"] == "acik"]
        d = self._dosya_ac(h, o, n["tur"], tanik, tanik[0]["kim"] if tanik else None)
        self._deftere("sucla", None, o.id, "dosya")
        self._kayit(h, "sucla", "acti", dosya=d.no, hedef=o.id, tanik=len(tanik))

    def _hukme_hazir(self, d: Dosya, g: int) -> bool:
        return bool(d.cevap) or d.goz_yumuldu or g > d.acilis + self.p.dosya_cevap_gun

    def _ceza_payi(self, hane: int, g: int) -> int:
        verilen = sum(d.ceza for d in self.dosyalar if d.sanik == hane and d.durum in ("ceza", "itiraz", "kapandi")
                      and d.karar == "ceza" and g - d.hukum_gun <= self.p.ceza_donem_gun)
        guc = max(1, self.defter.bakiye[self.haneler[hane].hesap] * self.p.ceza_kese_binde // BINDE)
        return max(0, min(guc, self.p.ceza_donem_ust - verilen))

    def _e_hukum(self, h, n: dict) -> None:
        g, d, karar = self.saat.gun, self._dosya(n.get("dosya")), n["karar"]
        if d is None or d.durum != "acik":
            return self._kayit(h, "hukum", "olmadi", neden="böyle açık bir dosya yok")
        if not self._hukme_hazir(d, g):
            return self._kayit(h, "hukum", "olmadi", neden="esnafa cevap için tanınan süre dolmadı")
        o = self.haneler[d.sanik]
        pul = min(n.get("pul") or self.p.ceza_birim, self.p.ceza_ust, self._ceza_payi(o.id, g)) if karar == "ceza" else 0
        if karar == "ceza" and pul <= 0:
            return self._kayit(h, "hukum", "olmadi", neden="bu haneye bu dönem kesilebilecek ceza doldu")
        d.karar, d.hukum_gun, d.durum = karar, g, "kapandi"
        if karar == "ceza":
            d.durum, d.ceza = "ceza", pul
            self._ceza_tahsil(d)
        if karar in ("uyari", "ceza") and not (d.tur == "gramaj" and self._hafif_eksik(d)):   # kaza olduğunu bilen usta korkmaz
            self.korkular[o.id] = g + self.p.korku_gun
        self._deftere("hukum", None, o.id, karar)
        self._kayit(h, "hukum", "verdi", dosya=d.no, karar=karar, pul=pul, hedef=o.id)
        self._kayit(o, "dosya", karar, dosya=d.no, tur=d.tur, pul=pul)

    def _ceza_tahsil(self, d: Dosya) -> None:
        """Ceza önce emanete girer; itiraz süresi dolana ya da kadı karar verene kadar hazineye geçmez."""
        d.tahsil += self.defter.aktar(self.haneler[d.sanik].hesap, EMANET, d.ceza - d.tahsil, "ceza", self.saat.gun,
                                      self.saat.saat, f"dosya {d.no}", kismi=True)

    def _ceza_kesinlesir(self, d: Dosya) -> None:
        """Zarar gören şikâyetçinin payı kendisine, gerisi hazineye."""
        g, an = self.saat.gun, self.saat.saat
        d.durum = "kapandi"
        if d.sikayetci is not None and d.tur == "gramaj" and d.tahsil:
            olcu = min((x["deger"] for x in d.deliller if x["tur"] == "tarti"), default=BINDE)
            s, dk = self.haneler[d.sikayetci], self.haneler[d.sanik].firin
            zarar = self.ihtiyac(s) * (dk["fiyat_binde"] if dk else 0) * (BINDE - olcu) // (BINDE * BINDE)
            iade = self.defter.aktar(EMANET, s.hesap, min(zarar, d.tahsil), "zarar_iadesi", g, an, f"dosya {d.no}")
            d.tahsil -= iade
            if iade:
                self._kayit(s, "dosya", "iade", dosya=d.no, pul=iade)
        self.defter.aktar(EMANET, HAZINE, d.tahsil, "ceza_hazineye", g, an, f"dosya {d.no}")
        d.tahsil = 0

    # ── kadı ──
    def _e_hukmet(self, h, n: dict) -> None:
        d = self._dosya(n.get("dosya"))
        if d is None or d.durum != "itiraz":
            return self._kayit(h, "hukmet", "olmadi", neden="önünde böyle bir itiraz yok")
        o, g = self.haneler[d.sanik], self.saat.gun
        if n["karar"] == "boz":
            self.defter.aktar(EMANET, o.hesap, d.tahsil, "ceza_iadesi", g, self.saat.saat, f"dosya {d.no}")
            d.tahsil, d.durum, d.karar = 0, "kapandi", "bozuldu"
            self._deftere("kadi", None, o.id, "bozuldu")
        else:
            self._ceza_kesinlesir(d)
            if not d.ispatli():
                d.haksiz = "delilsiz"
        self._kayit(h, "hukmet", "verdi", dosya=d.no, karar=n["karar"], hedef=o.id)
        self._kayit(o, "dosya", "bozuldu" if n["karar"] == "boz" else "onaylandi", dosya=d.no, tur=d.tur, pul=d.ceza)

    # ── sabah: süreler, temsilci, sultan ──
    def _carsi_sabah(self, g: int) -> None:
        if not self.makamlar and not self.sicil:
            return
        p = self.p
        for d in self.dosyalar:
            if d.durum == "acik" and g > d.acilis + p.dosya_omur_gun:
                d.durum = "dustu"
                self._deftere("hukum", None, d.sanik, "sonucsuz")
                self._kayit(self.haneler[d.sanik], "dosya", "dustu", dosya=d.no, tur=d.tur)
            elif d.durum in ("ceza", "itiraz") and d.tahsil < d.ceza:
                self._ceza_tahsil(d)
            if d.durum == "ceza" and g > d.hukum_gun + p.itiraz_gun:
                self._ceza_kesinlesir(d)
            if d.durum == "itiraz" and not d.haksiz and g > d.itiraz_gun + p.kadi_bekleme_gun:
                d.haksiz = "bekletildi"
        for makam in MAKAMLAR:
            if makam in self.sicil and makam not in self.makamlar:
                self._ata(makam)
        self._temsilci(g)
        self._sultan(g)

    def _ata(self, makam: str) -> None:
        """Atama görünür ölçütle: kesesi yeten, dükkânı olmayan, daha önce azledilmemiş; en çok sözünü tutan, sonra kesesi."""
        soz: Dict[int, int] = {}
        for (_, borclu), (t, b) in self._kanaat.items():
            soz[borclu] = soz.get(borclu, 0) + t - b
        adaylar = [h for h in self.haneler if not (h.firin or h.degirmen or h.bakkal) and self.katalog_meslegi(h) is None
                   and h.id not in self.azledilenler and self.makami(h.id) is None
                   and self.defter.bakiye[h.hesap] >= self.p.makam_kese_alt]
        if adaylar:
            h = max(adaylar, key=lambda x: (soz.get(x.id, 0), self.defter.bakiye[x.hesap], -x.id))
            self._makama_oturt(makam, h, h.isyeri)
            self.saat.yaz("atama", h.id, makam=makam)
            self._kayit(h, "makam", "atandi", makam=makam)

    def _kusurlar(self, g: int) -> List[str]:
        """Temsilcinin gözü: yalnız makam defteri ve kendisine gelen şikâyetler (G11)."""
        p, s = self.p, self.sicil[MUHTESIP]
        bas = max(s["son"], g - p.defter_gun)
        defter = [k for k in self.makam_defteri if k["gun"] > bas]
        gelen = [x for x in self.sikayetler if x["merci"] == "temsilci" and x["gun"] > bas and x["hedef"] == self.makamlar[MUHTESIP]]
        cik = []
        tanik = {x["kim"] for x in gelen if x["sebep"] == "rusvet" and x["gordu"] == "gordu"}
        if len(tanik) > 1 or any(x["sebep"] == "rusvet" and x["gordu"] == "celiski" for x in gelen):
            cik.append("rusvet")
        if sum(1 for k in defter if k["sonuc"] == "bozuldu") >= p.bozulan_adet:
            cik.append("haksizlik")
        for yer in PAZARLAR:
            son = max((k["gun"] for k in self.makam_defteri if k["yer"] == yer), default=s["atama"])
            sahit = {x["kim"] for x in gelen if x["sebep"] == "ihmal"}   # defter dolu ama pazardakiler görmemiş: yalan kayıt
            if g - max(son, s["son"]) >= p.ihmal_gun or len(sahit) > 1:
                cik.append("ihmal")
        temiz: Dict[int, int] = {}
        for k in defter:
            if k["e"] == "teftis" and k["sonuc"] == "temiz":
                temiz[k["hane"]] = temiz.get(k["hane"], 0) + 1
        sikayetli = {x["hedef"] for x in self.sikayetler if x["gun"] > bas - p.defter_gun} | {
            d.sanik for d in self.dosyalar if d.acilis > bas - p.defter_gun}
        baska = {k["hane"] for k in defter if k["e"] == "teftis"}
        if ("dukkanlar" not in s or len(s["dukkanlar"]) > 1) and any(n >= p.takinti_adet and x not in sikayetli and len(baska) == 1 for x, n in temiz.items()):
            cik.append("takinti")
        return cik

    def _temsilci(self, g: int) -> None:
        if MUHTESIP not in self.makamlar:
            return
        s = self.sicil[MUHTESIP]
        if g - s["son"] < self.p.basamak_ara_gun:
            return
        kusurlar = self._kusurlar(g)
        if kusurlar:
            self._basamak(MUHTESIP, kusurlar[0])
        else:
            self._sondur(MUHTESIP, g)

    def _sondur(self, makam: str, g: int) -> None:
        """Kusursuz geçen süre bir basamağı siler; basamak yoksa hizmet övülür."""
        s = self.sicil[makam]
        if g - s["son"] >= self.p.basamak_sonme_gun:
            s["son"] = g
            if s["basamak"]:
                s["basamak"] -= 1
            else:
                self._kayit(self.haneler[self.makamlar[makam]], "makam", "ovgu", makam=makam)

    def _basamak(self, makam: str, kusur: str) -> None:
        g, s, h = self.saat.gun, self.sicil[makam], self.haneler[self.makamlar[makam]]
        s["basamak"] = len(BASAMAKLAR) if kusur == "rusvet" else s["basamak"] + 1
        s["son"] = g
        ad = BASAMAKLAR[min(s["basamak"], len(BASAMAKLAR)) - 1]
        if ad == "hesap":
            self.defter.aktar(h.hesap, HAZINE, self.p.makam_cezasi, "makam_cezasi", g, self.saat.saat, kismi=True)
        self.saat.yaz("makam", h.id, makam=makam, basamak=ad, kusur=kusur)
        self._kayit(h, "makam", ad, makam=makam, kusur=kusur)
        if ad == "azil":
            self._azlet(makam)

    def _azlet(self, makam: str) -> None:
        """Makam gider, hane kalır: kesesi, borcu ve ünüyle şehirde yaşamayı sürdürür."""
        h = self.haneler[self.makamlar.pop(makam)]
        h.isyeri = self.sicil[makam]["eski_isyeri"]
        self.azledilenler.append(h.id)
        if makam == MUHTESIP:
            self.duzen = {}
        self._ata(makam)

    # ── sultanın kulağı (K-0033 madde 7b) ──
    def _arz_et(self, kim: int, dosya_no: Optional[int], kanal: str) -> None:
        d = self._dosya(dosya_no)
        if d is not None and d.sanik == kim:
            d.arz = True
        self.arzlar.append({"kim": kim, "dosya": dosya_no, "kanal": kanal, "gun": self.saat.gun,
                            "varis": self.saat.gun + self.p.sultan_yol_gun, "durum": "yolda"})

    def _sultan(self, g: int) -> None:
        """Haber yoldan gelir; tek haksızlık yetmez. Önce görevli gelir ve dosyalara bakar, sonra hüküm verilir."""
        if any(o.gun == g and o.tur == "kervan" and "gitti" in o.veri for o in self.saat.gunluk[-len(self.haneler):]):
            for d in self.dosyalar:   # mağduru susturulsa da kervancı anlatır
                if d.haksiz and not d.arz:
                    self._arz_et(d.sanik, d.no, "kervan")
        if KADI not in self.makamlar or not self.koy_yolu_acik():
            return   # kapılar kapalıyken haber ne gider ne gelir
        p, h = self.p, self.haneler[self.makamlar[KADI]]
        for a in self.arzlar:
            if a["durum"] == "yolda" and a["varis"] <= g:
                a["durum"] = "vardi"
        varan = [a for a in self.arzlar if a["durum"] == "vardi"]
        if self.sorusturma is None:
            if len({(a["kim"], a["dosya"]) for a in varan}) >= p.zulum_adet and len({a["kim"] for a in varan}) >= p.zulum_magdur:
                self.sorusturma = {"bitis": g + p.sorusturma_gun}
                self._kayit(h, "makam", "sorusturma", makam=KADI)
            elif not varan:
                self._sondur(KADI, g)
            return
        if g < self.sorusturma["bitis"]:
            return
        self.sorusturma = None
        dogru = [a for a in varan if (d := self._dosya(a["dosya"])) is not None and d.haksiz and d.sanik == a["kim"]]
        for a in varan:
            a["durum"] = "bakildi"
            if a not in dogru:
                self._kayit(self.haneler[a["kim"]], "arz", "asilsiz")
        if len({a["dosya"] for a in dogru}) >= p.zulum_adet:
            self._basamak(KADI, "bekleyen_dosya" if all(self._dosya(a["dosya"]).haksiz == "bekletildi" for a in dogru) else "zulum")
        else:
            self._kayit(h, "makam", "aklandi", makam=KADI)

    # ── akşam: çarşı harcı ve kadının günlüğü ──
    def _carsi_aksam(self, g: int) -> None:
        if not self.makamlar:
            return
        p, an = self.p, self.p.eve_donus_saati
        tahsildar = self.makamlar.get(MUHTESIP)
        if tahsildar is not None and p.harc_pul:
            pay = p.harc_pul * p.harc_makam_binde // BINDE
            for h in self.haneler:
                dukkanli = h.id in self.teklifler or (h.isyeri == "carsi" and self.makami(h.id) is None)   # zanaatkâr da harç öder
                if dukkanli and h.id != tahsildar and self.defter.bakiye[h.hesap] >= p.harc_pul:
                    self.defter.islem([(h.hesap, self.haneler[tahsildar].hesap, pay), (h.hesap, HAZINE, p.harc_pul - pay)],
                                      "carsi_harci", g, an)
        if KADI in self.makamlar:
            self.defter.aktar(HAZINE, self.haneler[self.makamlar[KADI]].hesap, p.kadi_ucret, "kadi_ucreti", g, an, kismi=True)

    # ── kayıt (D1, D2) ──
    ALANLAR = ("makamlar", "sicil", "sikayetler", "makam_defteri", "arzlar", "sorusturma", "susanlar", "duzen", "azledilenler",
               "bos_dukkanlar", "dukkan_sayac")   # son ikisi K-0036
    HANE_ALANLARI = ("huylar", "korkular", "sofra_izi", "son_sofra")   # anahtarı hane kimliği olanlar (JSON'da yazıya döner)

    def carsi_kaydet(self) -> dict:
        return {**{a: getattr(self, a) for a in self.ALANLAR}, "dosyalar": [asdict(d) for d in self.dosyalar],
                **{a: {str(k): v for k, v in getattr(self, a).items()} for a in self.HANE_ALANLARI}}

    def carsi_yukle(self, k: dict) -> None:
        self._carsi_baslat()   # eksik alan (eski kayıt) boş kalır
        for a in self.ALANLAR:
            if a in k:
                setattr(self, a, k[a])
        for a in self.HANE_ALANLARI:
            setattr(self, a, {int(x): v for x, v in k.get(a, {}).items()})
        self.dosyalar = [Dosya(**d) for d in k.get("dosyalar", [])]

    def _carsi_ozeti(self) -> list:
        return [sorted(self.makamlar.items()), [(d.no, d.sanik, d.durum, d.karar, d.tahsil) for d in self.dosyalar],
                [(d["no"], d["tur"], d["eski"]) for d in self.bos_dukkanlar], len(self.sikayetler), len(self.makam_defteri), sorted(self.korkular.items()), [a["durum"] for a in self.arzlar]]
