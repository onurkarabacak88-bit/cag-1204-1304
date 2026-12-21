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
from .bilgi import Bilgi
from .kisi import Kisi, KisiDefteri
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
    uyeler: List[int] = field(default_factory=list)          # K-0025: kişi kimlikleri; büyüklük buradan türer
    kese_izi: List[int] = field(default_factory=list)        # K-0025: kendi kesesinin son akşamları (kendi bilgisi)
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
    bilgiler: Dict[int, List[Bilgi]] = field(default_factory=dict)              # G11 (K-0020): hane -> bildikleri
    teklifler: Dict[int, Teklif] = field(default_factory=dict)                  # bugünkü tezgâh teklifleri
    gunluk_kayit: List[dict] = field(default_factory=list)                       # kim, ne, sonuç (ölçüm ve anlatım için)
    p: Parametreler = VARSAYILAN                                                 # K-0008: bütün ayarlanabilir sayılar
    olaylar: List[dict] = field(default_factory=list)                           # dışarıdan verilen şoklar (kıtlık), K-0011
    fiyat_gecmisi: List[Tuple[int, int]] = field(default_factory=list)          # (gün, ortalama sabah ekmek fiyatı binde)
    narh: Dict[str, int] = field(default_factory=dict)                          # {"ekmek": tavan, "un": tavan, "bitis": gün}
    kervanlar: List[dict] = field(default_factory=list)                         # handaki kervanlar (K-0012)
    kervan_sayac: int = 0
    teklifli_satis: int = 0
    kisiler: KisiDefteri = field(default_factory=KisiDefteri)                 # K-0025: kişiler haneye bağlı
    _kapi_haberi: Optional[Tuple[int, bool]] = None   # henüz tellalın duyurmadığı kapı olayı (an, kapalı)   # ölçüm (G9): defter hareketleri gibi kayda girmez, oturum içinde sayılır

    def _satici(self, fiyat: int) -> dict:
        p = self.p
        return {"fiyat_binde": fiyat * BINDE, "ilan_binde": fiyat * BINDE,   # K-0025: ilk gün de rakip dünkü ilanı görür
                "uyum_binde": self.zar.aralik(p.uyum_alt_binde, p.uyum_ust_binde),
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
                h = Hane(i, f"{tur}-{i}", tur)
                self._uyeleri_kur(h, self.zar.aralik(p.kisi_alt, p.kisi_ust), 0)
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
                    self.mal.uret({h.hesap: BINDE}, "ekmek", p.acilis_ekmek, "acilis_stogu", 0, 0)   # D6: açılış, günün ilk işinden önce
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
    # G11 (K-0024, Fable 2.3): görünümün her alanı ya aktörün KENDİ durumudur, ya herkesin bildiği KAMUSAL düzendir,
    # ya da kaynaklı bir bilgiden gelir. Yeni alan eklenirken bu sınıflardan birine yazılır.
    GORUNUM_KENDI = ("tur", "isyeri", "firin", "isci_alir", "odun_dolu", "kese", "ekmek", "katik", "konum")
    GORUNUM_KAMUSAL = ("saatler", "acik")
    GORUNUM_BILGI = ("bildikleri", "kapilar_kapali")

    def gorunum(self, h: Hane) -> dict:
        return {
            "tur": self.meslek(h),
            "isyeri": h.isyeri,
            "firin": bool(h.firin),
            "isci_alir": self.isci_gerekli(h),
            "odun_dolu": self._odun_stogu(h) >= self.p.odun_stok_siniri,
            "kese": self.defter.bakiye[h.hesap],
            "ekmek": self.ev_ekmegi(h),
            "katik": self.ev_katigi(h),   # K-0018: hane kendi katığını görür
            "konum": konum(self.mekan, h.id),
            **self._bilinen_kapilar(h),                                              # G11: yalnız bildiyse
            "bildikleri": self._bildikleri_sozluk(h),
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

    # ── kişi ve hane (K-0025) ──
    def _yil_saat(self) -> int:
        return AY_GUN * YIL_AY * GUN_SAAT

    def uye_ekle(self, h: Hane, dogum_an: int) -> Kisi:
        k = self.kisiler.ekle(Kisi(self.kisiler.yeni_kimlik(), dogum_an, hane=h.id))
        h.uyeler.append(k.kimlik)
        return k

    def _uyeleri_kur(self, h: Hane, n: int, an: int) -> None:
        """Açılış bileşimi (tahmin): bir ya da iki yetişkin; gerisi çocuk, en büyüğü ilk_cocuk_yas, aralar
        cocuk_arasi_yil. Yetişkinin yaşı ilk çocuğundan yetiskin_yasi kadar büyüktür (yalnız tutarlılık için)."""
        p, ys = self.p, self._yil_saat()
        yetiskin = min(n, p.acilis_yetiskin)
        for _ in range(yetiskin):
            self.uye_ekle(h, an - (p.yetiskin_yasi + p.ilk_cocuk_yas) * ys)
        for j in range(n - yetiskin):
            self.uye_ekle(h, an - max(0, p.ilk_cocuk_yas - j * p.cocuk_arasi_yil) * ys)

    def yasayan_uyeler(self, h: Hane) -> List[Kisi]:
        an = self.an()
        return [k for k in (self.kisiler.kisiler[i] for i in h.uyeler) if k.hane == h.id and k.yasiyor(an)]

    def uye_sayisi(self, h: Hane) -> int:
        return len(self.yasayan_uyeler(h))

    def _tuketim_birimi(self, h: Hane) -> int:
        """Yetişkin eşdeğeri (binde): çocuk cocuk_tuketim_binde kadar yer."""
        an, ys, p = self.an(), self._yil_saat(), self.p
        return sum(BINDE if k.yas(an, ys) >= p.yetiskin_yasi else p.cocuk_tuketim_binde for k in self.yasayan_uyeler(h))

    def ihtiyac(self, h: Hane) -> int:
        # yukarı yuvarlanır: yarım somun alınmaz (Codex: artan ertesi güne kalır)
        return -(-self._tuketim_birimi(h) * self.p.kisi_basi_ekmek_binde // (BINDE * BINDE))

    def emek_arzi(self, h: Hane) -> int:
        """K-0025: hanenin çalışabilir kişi sayısı; çalışma yaşından büyük yaşayan üyeler."""
        an, ys = self.an(), self._yil_saat()
        return sum(1 for k in self.yasayan_uyeler(h) if k.yas(an, ys) >= self.p.calisma_yasi)

    def ev_emegi_ister(self, h: Hane) -> bool:
        """K-0025 (K-0022'nin boğaz eşiği yerine): ikinci bir çalışabilir el varsa ve hanenin kendi kesesi son
        gecim_bakis_gun gündür eriyorsa ev emeğine döner. Yalnız kendi kesesine bakar (G11)."""
        n = self.p.gecim_bakis_gun
        return self.emek_arzi(h) > 1 and len(h.kese_izi) >= n and h.kese_izi[-1] < h.kese_izi[-n]

    def katik_ihtiyac(self, h: Hane) -> int:
        return -(-self._tuketim_birimi(h) * self.p.katik_kisi_binde // (BINDE * BINDE))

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

    def ekmek_yasi(self, parti_no: int) -> int:
        """K-0019: partinin yaşı (gün). Bölünen parti yaşını taşır; dünkü ekmek 1 günlüktür."""
        return self.saat.gun - self.mal.partiler[parti_no].gun

    def ekmek_kuf_gun(self) -> int:
        p = self.p
        return p.ekmek_kuf_yaz_gun if p.sicak_ay_bas <= self.ay() <= p.sicak_ay_son else p.ekmek_kuf_kis_gun

    def ev_ekmegi(self, h: Hane) -> int:
        """Bu akşam yenebilecek ev ekmeği: küf yaşına gelmiş parti sayılmaz (Codex 5.6: küflü ekmek sofraya girmez)."""
        kuf = self.ekmek_kuf_gun()
        return sum(self.mal.partiler[n].miktar for n in self._ev_partileri(h) if self.ekmek_yasi(n) < kuf)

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

    def an(self) -> int:
        return self.saat.gun * GUN_SAAT + self.saat.saat

    def bildikleri(self, h: Hane) -> List[Bilgi]:
        return list(self.bilgiler.get(h.id, []))

    def bilir(self, kim: int, konu: str, deger) -> bool:
        return any(b.konu == konu and b.deger == deger for b in self.bilgiler.get(kim, []))

    def _ogren(self, kim: int, konu: str, deger, kaynak: str, olay_an: int) -> None:
        """G11: bilgi kaynağıyla ve öğrenme anıyla yazılır; öğrenme anı şimdidir, olaydan önce olamaz."""
        if not self.bilir(kim, konu, deger) or konu == "kapilar":
            self.bilgiler.setdefault(kim, []).append(Bilgi(konu, deger, kaynak, olay_an, self.an()))

    def _bildikleri_sozluk(self, h: Hane) -> Dict[str, list]:
        s: Dict[str, list] = {}
        for b in self.bilgiler.get(h.id, []):
            if b.konu != "kapilar" and b.deger not in s.setdefault(b.konu, []):
                s[b.konu].append(b.deger)
        return s

    def _bilinen_kapilar(self, h: Hane) -> dict:
        """Kapıların durumunu yalnız gören ya da duyan bilir; en son öğrendiği geçerlidir (G11, K-0020)."""
        son = [b for b in self.bilgiler.get(h.id, []) if b.konu == "kapilar"]
        return {"kapilar_kapali": son[-1].deger} if son else {}

    def _kapi_kapanis_an(self) -> int:
        return self._kapi_haberi[0] if self._kapi_haberi is not None else max(
            (o.gun * GUN_SAAT + o.saat for o in self.saat.gunluk if o.tur == "kapilar"), default=0)

    def kapilari_ayarla(self, kapali: bool) -> None:
        """Kapılar kapanır ya da açılır. Kapıda olan hemen görür; şehrin geri kalanı ertesi sabah tellaldan duyar."""
        self.mekan.kapilar_kapali = kapali
        self.saat.yaz("kapilar", -1, kapali=kapali)
        self._kapi_haberi = (self.an(), kapali)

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
                       rakip_binde=[d.get("ilan_binde", d["fiyat_binde"]) for x, d in self._saticilar(mal) if x.id != h.id])
            # G11 (K-0024, Fable 2.2): rakibin çarşıda görülen dünkü fiyatı; bugünkü fiyatı henüz kimse bilmez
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
                durum["ilan_binde"] = durum["fiyat_binde"]   # bugün çarşıda herkesin gördüğü fiyat
                durum["bugun"] = self._bos_gun()

    def _bos_dondu(self, satici: Hane, durum: dict, h: Hane, eksik: int) -> None:
        """Mal kalmadığı için eli boş dönen müşteri satıcıya günde bir kez sayılır (aynı kişi iki kez denese de)."""
        anahtar = [satici.id, h.id]
        if anahtar not in self._bos_donenler:
            self._bos_donenler.append(anahtar)
            durum["bugun"]["mal_kalmadi"] += eksik

    def _kabul(self, h: Hane, t: Teklif, istenen: int, an: int) -> Tuple[int, str]:
        """Bütün çarşı satışları buradan, bir teklif nesnesiyle geçer (G9, K-0018)."""
        g = self.saat.gun
        q, neden = kabul(self.defter, h.hesap, t, istenen, g * GUN_SAAT + an, g, an, md=self.mal)
        if q:
            self.teklifli_satis += 1
        return q, neden

    def teklifsiz_satislar(self) -> int:
        """G9: çarşıda (ekmek, katık) teklif nesnesinden geçmeden yapılmış satış sayısı (0 olmalı)."""
        return sum(1 for x in self.defter.hareketler if x.tur in ("ekmek", "katik")) - self.teklifli_satis

    def mal_mutabakati(self, mal: str) -> int:
        """G8: üretilen − tüketilen − kaybolan − dönüşüme giren + dönüşümden çıkan = eldeki (0 dönmeli)."""
        girer = {"uretim": 1, "donusum_cikti": 1, "tuketim": -1, "kayip": -1, "donusum_girdi": -1}
        akis = sum(girer.get(x.cins, 0) * x.miktar for x in self.mal.hareketler if x.mal == mal)
        return akis - sum(p.miktar for p in self.mal.partiler.values() if p.mal == mal)

    def katik_mutabakati(self) -> int:
        return self.mal_mutabakati("katik")

    def _alisveris(self, h: Hane, an: int, katik_gun: int = 1) -> None:
        """Ekmek önce, sonra katık (kesesi kalırsa). Müşteri satıcı seçer; tükenmiş satıcı 'mal kalmadı' sinyali alır.
        K-0025 (Codex, K-0016 bulgu 43): niyet 'katik_gun' verirse katık o kadar günlük alınır (haftalık stok); yarının
        ekmek parası yine önce ayrılır. Katık bozulmaz (kuru katık; bozulma dilim 8)."""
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
            q, _ = self._kabul(h, t, eksik, an)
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
        k_eksik = self.katik_ihtiyac(h) * max(1, katik_gun) - self.ev_katigi(h)
        # G11 (Codex): yalnız bulunduğu yerde gördüğü fırın tekliflerinden; görmüyorsa olağan fiyattan ihtiyatla
        gordugu = [self.teklifler[f.id].fiyat for f in self.haneler if f.id in self.teklifler and konum(self.mekan, f.id) == burasi]
        ekmek_fiyati = max(gordugu or [piyasa.pul(self.p.ekmek_fiyat * BINDE)])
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
                # K-0018 (G9): katık da bir teklif nesnesinden satılır; yarının ekmek parası ayrılmış haliyle
                t = Teklif(b.id, b.hesap, "katik", fiyat, self.mal.partiler[n].miktar, 1,
                           g * GUN_SAAT + self.p.sofra_saati, parti=n)
                q, _ = self._kabul(h, t, min(k_eksik, max(0, self.defter.bakiye[h.hesap] - ayrilan) // fiyat), an)
                if q:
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
        self.saat.saat = an
        if not self.koy_yolu_acik():   # K-0024 (Fable 1.5, G10): kapılar kapalıyken kervan ne gelir ne gider
            for k in self.kervanlar:
                k["ayrilis"] = max(k["ayrilis"], g + 1)
                k["is_kalan"] = self.zar.aralik(p.kervan_isi_alt, p.kervan_isi_ust)
            return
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

    def _zamanli_is(self, is_adi: str, g: int, an: int) -> None:
        """D6: gün içinde saati gelen iş. Üretim bir yerde yapılır: usta o anda işyerinde değilse üretmez."""
        p = self.p
        if is_adi == "dis_alim":
            self._dis_alimlar(g)
            return
        if is_adi == "isleme":   # iş bitti: iş başında olmayan işçi o gün çalışmamıştır (Codex, K-0024)
            for tur, veren, wid in self._tutulan:
                yer = "han" if tur == "kervan" else (self.haneler[veren].isyeri or "carsi")
                if konum(self.mekan, wid) != yer:
                    self._isbasinda_degil.add(wid)
        for h in self.haneler:   # zanaatkâr ve tüccar: ham malı köyden alır (sabah), işler (işyerindeyse), STOKLAR
            if h.tur not in ("zanaat", "zengin"):
                continue
            mal_adi = self._urun(h)
            if is_adi == "ham_alim":
                stok = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, mal_adi))
                ham = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "ham"))
                if not (self.zar() < p.zanaat_uretim and stok + ham < p.zanaat_stok_siniri
                        and self.defter.bakiye[h.hesap] >= p.ham_fiyat):
                    continue
                # K-0022: önce şehirde evde eğrilmiş ip (iç pazar), bulamazsa köyden
                # G11 (K-0024, Fable 2.2): dokumacı yalnız çarşıda gördüğü, ip eğirdiğini bildiği evlere gider (aynı sur içi, G10)
                satici = next((x for x in self.zar.karistir(list(self.haneler))
                               if x.tur not in ("zanaat", "zengin") and self.bilir(h.id, "ip_egirir", x.id)
                               and self.mal.tek_sahipli(x.hesap, "ham")
                               and YERLER[konum(self.mekan, x.id)] == YERLER[konum(self.mekan, h.id)]), None)
                if satici is not None:
                    satis(self.defter, self.mal, satici.hesap, h.hesap, self.mal.tek_sahipli(satici.hesap, "ham")[0].no,
                          1, p.ham_fiyat, g, an, "ip_satisi")
                elif self.koy_yolu_acik() and self.defter.aktar(h.hesap, KOY, p.ham_fiyat, "ham_alim", g, an):
                    self.mal.uret({h.hesap: BINDE}, "ham", 1, "ham_alim", g, an)
            elif is_adi == "isleme":
                hamlar = self.mal.tek_sahipli(h.hesap, "ham")
                if not hamlar:
                    continue
                if konum(self.mekan, h.id) != (h.isyeri or "carsi"):
                    self._kayit(h, "isleme", "yerinde_degil")   # ham mal ertesi güne kalır
                    continue
                kalan_kapasite = p.usta_gunluk_isleme
                for x in hamlar:
                    adet = min(x.miktar, kalan_kapasite)
                    if adet <= 0:
                        break
                    kalan_kapasite -= adet
                    if self.mal.donustur([(x.no, adet)], mal_adi, adet, "isleme", g, an):
                        self._kayit(h, "isleme", "yapti", adet=adet, yer=konum(self.mekan, h.id), isyeri=h.isyeri or "carsi")

    def zaman_sirasi_denetle(self) -> int:
        """D6: defterde anı, kendisinden önce işlenmiş bir hareketten erken olan hareket sayısı (0 olmalı)."""
        return sum(1 for hs in (self.defter.hareketler, self.mal.hareketler)
                   for a, b in zip(hs, hs[1:]) if (b.gun, b.saat) < (a.gun, a.saat))

    def yerinde_olmayan_uretim(self) -> int:
        """D6: sahibi işyerinde değilken yapılmış işleme sayısı. Her işleme o anki yeriyle kaydedilir; ölçü o kayıttan."""
        return sum(1 for k in self.gunluk_kayit
                   if k["e"] == "isleme" and k["sonuc"] == "yapti" and k["yer"] != k["isyeri"])

    def koy_yolu_acik(self) -> bool:
        """G10 (K-0024): köy ve kervan sur dışındadır; kapılar kapalıyken onlarla alışveriş olmaz."""
        return not self.mekan.kapilar_kapali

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
        p, an = self.p, self.saat.saat
        zanaat = [h for h in self.haneler if h.tur == "zanaat"]
        tuccar = [h for h in self.haneler if h.tur == "zengin"]
        koy_butce = self.defter.bakiye[KOY] * p.koy_harcama_binde // BINDE if self.koy_yolu_acik() else 0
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
        if q > 0 and self.koy_yolu_acik() and self.defter.aktar(f.hesap, KOY, q * p.odun_koy_fiyat, "odun_alim", g, an):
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
        self.teklifler = {}
        self._tutulan: List[Tuple[str, object, int]] = []
        self._isbasinda_degil: set = set()
        if self._kapi_haberi is not None and self._kapi_haberi[0] < g * GUN_SAAT + p.gun_basi:
            # G11: kapı haberi ertesi sabah tellaldan herkese (olay bugün başladıysa yarın; Fable: gecikme > 0)
            olay_an, kapali = self._kapi_haberi
            for h in self.haneler:
                self._ogren(h.id, "kapilar", kapali, "duydu", olay_an)
            self._kapi_haberi = None
        self._bos_donenler: List[List[int]] = []

        # ── sabah piyasası (K-0011): muhtesip, değirmen, fırın, bakkal kendi fiyatına karar verir ──
        fs = p.firin_saati
        koy = self.koy_bugday()
        self._muhtesip(g, koy, firinlar, degirmenler)
        for d in degirmenler:
            self._fiyat_guncelle(d, d.degirmen, koy * BINDE, "un")
        for f in firinlar:
            kalan = self.tezgah(f)
            if kalan > 0:  # K-0019: dünkü tezgâh ekmeği atılmaz; bayatlar, fırıncının evine kalır (önce o yenir)
                self._kayit(f, "firin", "bayat_eve", adet=kalan)
            f.firin["tezgah"] = None
            d = self._satici_sec(f, "un", [(x, x.degirmen) for x in degirmenler], kayit=True)
            maliyet = d.degirmen["fiyat_binde"] + p.odun_geliri * p.odun_somun_binde   # yenileme maliyeti: un + odun (Codex)
            self._fiyat_guncelle(f, f.firin, maliyet, "ekmek")
            f.firin["sabah_gecmisi"] = (f.firin["sabah_gecmisi"] + [[g, f.firin["fiyat_binde"]]])[-p.narh_suresi:]
            # G11 (K-0024, Fable 2.2): fırıncı talebi kendi satış geçmişinden bilir; geçmiş yoksa (açılış) önceki yıllardan
            # tanıdığı müdavimlerinin ihtiyacından. Başkalarının bugünkü tercihini okumaz.
            pay = (max(x["satildi"] + x["mal_kalmadi"] for x in f.firin["gecmis"]) if f.firin["gecmis"] else
                   sum(self.ihtiyac(h) for h in self.haneler if (h.tercih.get("ekmek") == f.id and not h.firin) or h.id == f.id))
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
                if self.koy_yolu_acik() and self.defter.islem([(f.hesap, dg.hesap, adet * un_pul), (dg.hesap, KOY, adet * koy)],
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
            pay = (max(x["satildi"] + x["mal_kalmadi"] for x in b.bakkal["gecmis"]) if b.bakkal["gecmis"] else   # G11 (K-0024)
                   sum(self.katik_ihtiyac(h) for h in self.haneler if h.tercih.get("katik") == b.id or h.id == b.id))
            istek = max(0, piyasa.pisirilecek(b.bakkal["gecmis"], pay, p) - self.katik_stogu(b))
            adet = min(istek, self.defter.bakiye[b.hesap] // p.katik_toptan)
            if adet > 0 and self.koy_yolu_acik() and self.defter.aktar(b.hesap, KOY, adet * p.katik_toptan, "katik_alim", g, fs):
                b.bakkal["tezgah"].append(self.mal.uret({b.hesap: BINDE}, "katik", adet, "katik_alim", g, fs))
            b.bakkal["bugun"]["pisirildi"] = self.katik_stogu(b)

        # D6 (K-0017): gün içindeki işler kendi anında, turların arasında yürür; sonucu anından önce kullanılmaz
        self._kervan_gidis_gelis(g)
        zamanli = sorted([(p.ham_alim_saati, "ham_alim"), (p.isleme_saati, "isleme"), (p.isleme_saati, "dis_alim")],
                         key=lambda x: x[0])

        listeler: Dict[int, List[dict]] = {}
        for h in self.haneler:  # niyet kimden gelirse gelsin aynı yol: dışarıdan verilmişse o, yoksa planlayıcı (M5)
            verilen = self.niyetler.get((g, h.id))
            listeler[h.id] = list(verilen) if verilen is not None else self.bot_niyeti(h)

        acilis, kapanis = acik_saatler(p, "carsi")
        carsi_turlari = [t for t, s in enumerate(self.tur_saatleri()) if acilis <= s < kapanis]
        for tur, saat in enumerate(self.tur_saatleri()):
            while zamanli and zamanli[0][0] <= saat:
                an, is_adi = zamanli.pop(0)
                self.saat.saat = an
                self._zamanli_is(is_adi, g, an)
            self.saat.saat = saat
            self._pazar = {"isci": [], "isveren": []}
            if carsi_turlari and tur == carsi_turlari[-1] and saat >= p.isleme_saati:
                self._gundelik_ode()   # K-0023: iş görüldü, çarşı kapanmadan ödenir; iş bitmeden (işleme saati) asla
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
            if tur in carsi_turlari:   # G11: çarşıda karşılaşan dokumacı, ip eğiren evin insanını görür, tanır
                carsidakiler = [x for x in self.haneler if konum(self.mekan, x.id) == "carsi"]
                for dok in (x for x in carsidakiler if x.tur in ("zanaat", "zengin")):
                    for x in carsidakiler:
                        if self.emek_arzi(x) > 1 and x.tur not in ("zanaat", "zengin") and not self.bilir(dok.id, "ip_egirir", x.id):
                            self._ogren(dok.id, "ip_egirir", x.id, "gordu", self.an())
            for h, _ in self._isci_pazari():
                bos = [j for j in range(tur + 1, len(listeler[h.id])) if listeler[h.id][j]["e"] in planlayici.SERBEST]
                for j, adim in zip(bos, planlayici.yedek(h.id, self.gorunum(h))):   # yedek boş turlara yazılır, eklenmez
                    listeler[h.id][j] = adim

        if self._tutulan:   # çarşı turu yoksa ya da iş bitmeden kapandıysa gündelik sofradan önce, iş bitince ödenir
            self.saat.saat = max(self.saat.saat, p.isleme_saati)
            self._gundelik_ode()
        for an, is_adi in zamanli:   # turlardan sonraya kalan işler, sofradan önce
            self.saat.saat = an
            self._zamanli_is(is_adi, g, an)

        # akşam: sofra (Codex: dünya saati de sofraya ilerler). Küflenmiş ekmek sofraya girmez (Codex 5.6): önce ayıklanır.
        self.saat.saat = p.sofra_saati
        kuf = self.ekmek_kuf_gun()   # K-0019: ekmek yaşıyla küflenir; küf mevsime bağlı (yarısı her gece silinmez)
        for h in self.haneler:
            kuflenen = 0
            for n in self._ev_partileri(h):
                if self.ekmek_yasi(n) >= kuf:
                    kuflenen += self.mal.kayip(n, self.mal.partiler[n].miktar, "kuflendi", g, p.sofra_saati)
            if kuflenen:
                self._kayit(h, "ekmek", "kuflendi", adet=kuflenen)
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
            if yapabilir_mi(self.mekan, h.id, "git", p.eve_donus_saati, yer="ev")[0]:
                self.mekan.tasi(h.id, "ev")

            else:
                self._kayit(h, "git", "disarida_kaldi", neden="kapılar kapalı")
        for h in self.haneler:   # K-0022: akşam evde ip eğrilir (sofradan sonra, D6)
            if (self.ev_emegi_ister(h) and h.tur not in ("zanaat", "zengin") and konum(self.mekan, h.id) == "ev"
                    and sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "ham")) < p.ev_emegi_stok
                    and self.defter.bakiye[h.hesap] >= p.yun_fiyat
                    and self.koy_yolu_acik()
                    and self.defter.aktar(h.hesap, KOY, p.yun_fiyat, "yun_alim", g, p.eve_donus_saati)):
                yun = self.mal.uret({h.hesap: BINDE}, "yun", 1, "yun_alim", g, p.eve_donus_saati)   # Fable: ip yoktan olmaz
                self.mal.donustur([(yun, 1)], "ham", 1, "ip_egirme", g, p.eve_donus_saati)
        for h in self.haneler:   # K-0025: hane kendi kesesinin gidişini bilir
            h.kese_izi = (h.kese_izi + [self.defter.bakiye[h.hesap]])[-self.p.gecim_bakis_gun:]
        self._gun_sonu_piyasa()
        self.saat.gun += 1
        self.saat.saat = p.gun_basi

    def _isci_pazari(self) -> List[Tuple[Hane, str]]:
        """Tur sonunda: aynı yerdeki işverenler işçi seçer; mağdur bildiği faili almaz (G7). Alınamayanlar döner.
        K-0023 (Fable 1.1, 1.2): burada yalnız söz verilir; gündelik ve işçinin ürettiği, iş görüldükten sonra
        akşam çarşı kapanmadan ödenir ve yapılır (_gundelik_ode). İşçi işverenin yanına gider."""
        g, p = self.saat.gun, self.p
        isciler = list(self._pazar["isci"])
        for v in self._pazar["isveren"]:
            for w in isciler:
                if self.bilir(v.id, "hirsiz", w.id):
                    self._kayit(v, "isci_al", "reddetti", isci=w.id, neden="hirsiz")
            tutulmus = self._tutulmus_isciler()   # Codex (K-0024): bir işçi günde bir işe tutulur
            uygun = [w for w in isciler if yapabilir_mi(self.mekan, v.id, "isci_al", self.saat.saat, karsi=w.id)[0]
                     and not self.bilir(v.id, "hirsiz", w.id) and w.id not in tutulmus]
            if not uygun or self.defter.bakiye[v.hesap] < p.gundelik:
                continue
            w = self.zar.sec(uygun)
            isciler.remove(w)
            self._tutulan.append(("usta", v.id, w.id))
            self._kayit(w, "is_ara", "isverene", veren=v.id)
            self._gec(w, v.isyeri or "carsi", self.saat.saat)   # işçi işverenin işyerine gider (Codex)
        kalan = []
        for w in isciler:
            kv = next((k for k in self.kervanlar if k["is_kalan"] > 0 and k["is_butce"] >= p.gundelik), None)
            if (konum(self.mekan, w.id) == "han" and kv is not None and self.zar() < p.kervan_ise_alma
                    and w.id not in self._tutulmus_isciler()):
                kv["is_kalan"] -= 1
                kv["is_butce"] -= p.gundelik   # kervan bütçesinden ayrılır, akşam ödenir
                self._tutulan.append(("kervan", kv["hesap"], w.id))
                self._kayit(w, "is_ara", "kervan")
            else:
                self._kayit(w, "is_ara", "bos")
                kalan.append((w, "bos"))
        return kalan

    def _gundelik_ode(self) -> None:
        """K-0023: günün işi görüldü; gündelik ödenir, ustanın işçisi ürettiğini teslim eder. Ödeyemeyen işveren
        ödemez ('odenmedi' kaydı; borç yükümlülük motoruyla, iş sırası 4)."""
        g, p, an = self.saat.gun, self.p, self.saat.saat
        for tur, veren, wid in self._tutulan:
            w = self.haneler[wid]
            if tur == "kervan" and w.id in self._isbasinda_degil:   # handan ayrılan kervan işçisi çalışmamıştır
                self._kayit(w, "gundelik", "calismadi", veren=veren)
                kv = next((k for k in self.kervanlar if k["hesap"] == veren), None)
                if kv is not None:
                    kv["is_butce"] += p.gundelik
                continue
            if tur == "kervan":
                emek = self.mal.uret({w.hesap: BINDE}, "emek", 1, "emek", g, an)
                if satis(self.defter, self.mal, w.hesap, veren, emek, 1, p.gundelik, g, an, "kervan_gundelik"):
                    self.mal.tuket(self.mal.tek_sahipli(veren, "emek")[-1].no, 1, "kervan_isi", g, an)
                continue
            v = self.haneler[veren]
            if w.id in self._isbasinda_degil:   # Codex (K-0024): işyerinden ayrılan işçi çalışmamıştır
                self._kayit(w, "gundelik", "calismadi", veren=v.id, yer=konum(self.mekan, w.id))
                continue
            if not self.defter.aktar(v.hesap, w.hesap, p.gundelik, "gundelik", g, an, f"{v.ad} → {w.ad}"):
                self._kayit(w, "gundelik", "odenmedi", veren=v.id)
                continue
            if (v.tur in ("zanaat", "zengin") and self.defter.bakiye[v.hesap] >= p.ham_fiyat
                    and self.koy_yolu_acik() and self.defter.aktar(v.hesap, KOY, p.ham_fiyat, "ham_alim", g, an)):
                ham = self.mal.uret({v.hesap: BINDE}, "ham", 1, "ham_alim", g, an)
                if self.mal.donustur([(ham, 1)], self._urun(v), 1, "isleme", g, an):
                    self._kayit(v, "isleme", "yapti", adet=1, yer=v.isyeri or "carsi", isyeri=v.isyeri or "carsi",
                                isci=w.id)   # Codex: işçinin iş bitiminde (işleme saati) bulunduğu yer; değilse üretmez
        self._tutulan = []
        self._isbasinda_degil = set()

    def _tutulmus_isciler(self) -> set:
        return {wid for _tur, _veren, wid in self._tutulan}

    def _gec(self, h: Hane, yer: str, an: int) -> bool:
        """Her yer değiştirme buradan geçer (Codex 2.2): kapalı kapıya gelen, hangi eylemle gelirse gelsin, kapıyı görür."""
        if yapabilir_mi(self.mekan, h.id, "git", an, yer=yer)[0]:
            self.mekan.tasi(h.id, yer)
            return True
        if self.mekan.kapilar_kapali and YERLER[konum(self.mekan, h.id)] != YERLER[yer]:
            self._ogren(h.id, "kapilar", True, "gordu", self._kapi_kapanis_an())
        return False

    def _uygula(self, h: Hane, n: dict, firinlar, _ev_halki: bool = False) -> None:
        g, e, an, p = self.saat.gun, n["e"], self.saat.saat, self.p
        if e == "git":
            if not self._gec(h, n["yer"], an):
                self._kayit(h, "git", "olmadi", neden="kapılar kapalı" if self.mekan.kapilar_kapali else "gidilemedi")
            return
        if e == "bekle":
            return
        if not _ev_halki and h.id in self._tutulmus_isciler() and an < p.isleme_saati:
            # K-0024 (Codex): tutulan işçi iş bitene dek işinin başındadır; ikinci bir iş yapmaz. Ayrılmak ('git') işi
            # bırakmaktır: iş başında olmayan işçiye gündelik yok, üretimi yok. Evin ekmeğini evde kalan biri alır
            # (Codex: 'başka bir aile üyesi alışveriş yapar'); tek kişilik hanede alışveriş iş bitimine kalır.
            if e == "ekmek_al" and self.uye_sayisi(h) > 1:
                yer = konum(self.mekan, h.id)
                try:
                    self._uygula(h, n, firinlar, _ev_halki=True)
                finally:
                    self.mekan.tasi(h.id, yer)
                return
            self._kayit(h, e, "calisiyor")
            return
        if e == "ekmek_al" and self.ihtiyac(h) <= self.ev_ekmegi(h) and self.katik_ihtiyac(h) <= self.ev_katigi(h):
            return                                                    # eksik yoksa çarşıya yürümez
        izinli = EYLEM_YERI.get(e)
        if izinli and konum(self.mekan, h.id) not in izinli:          # K-0010: eylem kendi yerine kendisi gider
            hedef_yer = sorted(izinli)[0] if e != "is_ara" and e != "isci_al" else "han"
            self._gec(h, hedef_yer, an)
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
                self._ogren(hedef.id, "hirsiz", h.id, "gordu", g * GUN_SAAT + an)
                self._kayit(h, e, "yakalandi", hedef=hedef.id)
            else:
                self._kayit(h, e, "fark_edilmedi", hedef=hedef.id)
        elif e == "ekmek_al":
            self._alisveris(h, an, katik_gun=n.get("katik_gun", 1))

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
            "hareketler": [asdict(x) for x in self.defter.hareketler], "hareket_sayac": self.defter.sayac,
            "konum": {str(k): v for k, v in self.mekan.konum.items()}, "kapilar_kapali": self.mekan.kapilar_kapali,
            "bilgiler": {str(k): [asdict(b) for b in v] for k, v in self.bilgiler.items()},
            "kapi_haberi": list(self._kapi_haberi) if self._kapi_haberi else None,
            "mal": self.mal.kaydet(),
            "olaylar": [asdict(o) for o in self.saat.gunluk], "gunluk_kayit": list(self.gunluk_kayit),
            "niyetler": [[g, h, l] for (g, h), l in sorted(self.niyetler.items())],
            "parametreler": self.p.kaydet(),
            "soklar": list(self.olaylar), "fiyat_gecmisi": [list(x) for x in self.fiyat_gecmisi], "narh": dict(self.narh),
            "kervanlar": [dict(k) for k in self.kervanlar], "kervan_sayac": self.kervan_sayac,
            "kisiler": self.kisiler.kaydet(),
        }

    @classmethod
    def yukle(cls, k: dict) -> "Dunya":
        k = goc(k)
        d = cls(k["tohum"], p=Parametreler.yukle(k["parametreler"]))
        d.zar.d = k["zar"]
        d.saat.gun, d.saat.saat = k["gun"], k["saat"]
        d.haneler = [Hane(**h) for h in k["haneler"]]
        d.defter.geri_yukle(k["bakiye"], k["dis_net"], k["hareketler"], k["hareket_sayac"])
        d.baslangic = k["baslangic"]
        d.mekan.konum = {int(a): b for a, b in k["konum"].items()}
        d.mekan.kapilar_kapali = k["kapilar_kapali"]
        d.bilgiler = {int(a): [Bilgi(**b) for b in v] for a, v in k["bilgiler"].items()}
        d._kapi_haberi = tuple(k["kapi_haberi"]) if k.get("kapi_haberi") else None
        d.saat.gunluk = [Olay(**o) for o in k["olaylar"]]
        d.mal = MalDefteri.yukle(k["mal"])
        d.gunluk_kayit = list(k["gunluk_kayit"])
        d.niyetler = {(g, h): l for g, h, l in k["niyetler"]}
        d.olaylar = list(k["soklar"])
        d.fiyat_gecmisi = [tuple(x) for x in k["fiyat_gecmisi"]]
        d.narh = dict(k["narh"])
        d.kervanlar = [dict(x) for x in k["kervanlar"]]
        d.kervan_sayac = k["kervan_sayac"]
        d.kisiler = KisiDefteri.yukle(k["kisiler"])
        return d

    # ── ölçüm ──
    def ozet(self) -> dict:
        return {
            "gun": self.saat.gun,
            "bakiye": [self.defter.bakiye[h.hesap] for h in self.haneler],
            "aclik": [h.aclik for h in self.haneler],
            "sapma": self.defter.denetle(self.baslangic),
            "zar": self.zar.d,
            "bilgiler": sorted((k, b.konu, str(b.deger), b.kaynak, b.olay_an, b.ogrenme_an)
                               for k, v in self.bilgiler.items() for b in v),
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


def _goc_8_9(k: dict) -> dict:
    """v8 → v9 (K-0019): partiler doğdukları günü taşır; göçte bilinmediği için kaydın günü yazılır (taze sayılır)."""
    for x in k["mal"]["partiler"]:
        x.setdefault("gun", k["gun"])
    return k


def _goc_9_10(k: dict) -> dict:
    """v9 → v10 (K-0020, G11): inanç listeleri kaynaklı bilgi kayıtlarına döner. Eski kayıtta kaynak ve an
    bilinmediği için kaynak 'eski_kayit', anlar kaydın günü."""
    an = k["gun"] * GUN_SAAT
    k["bilgiler"] = {kim: [dict(konu=tur, deger=fail, kaynak="eski_kayit", olay_an=an, ogrenme_an=an)
                           for tur, failler in d.items() for fail in failler]
                     for kim, d in k.pop("inanc", {}).items()}
    k["kapi_haberi"] = None
    return k


def _goc_10_11(k: dict) -> dict:
    """v10 → v11 (K-0024): para hareketleri kayda girer. Eski kayıtta yoktu; geçmiş boş başlar."""
    k.setdefault("hareketler", [])
    k.setdefault("hareket_sayac", 0)
    return k


def _goc_11_12(k: dict) -> dict:
    """v11 → v12 (K-0025): hanenin kişi sayısı üyelere dönüşür; açılış bileşimi kuralıyla, kayıt anına göre."""
    d = Dunya(k["tohum"], p=Parametreler.yukle(k["parametreler"]))
    d.kisiler = KisiDefteri()
    an = k["gun"] * GUN_SAAT + k["saat"]
    for h in k["haneler"]:
        hane = Hane(h["id"], h["ad"], h["tur"])
        d._uyeleri_kur(hane, h.pop("kisi"), an)
        h["uyeler"] = hane.uyeler
        h.setdefault("kese_izi", [])
    k["kisiler"] = d.kisiler.kaydet()
    return k


ADIMLAR = (_goc_3_4, _goc_4_5, _goc_5_6, _goc_6_7, _goc_7_8, _goc_8_9, _goc_9_10, _goc_10_11, _goc_11_12)   # sırayla: EN_ESKI_KAYIT → KAYIT_SURUMU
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
