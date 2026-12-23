"""Hayat mekanizmaları (K-0028): yükümlülük, emanet, üretim partisi, bakım emeği, kanaat ve katalogdan meslekler.

Bu modül meslek ADI bilmez (M9); katalog kaydının alanlarını okur (tip, girdi, çıktı, alet, hizmet, toplar).
Dünyaya karışım (mixin) olarak girer; dunya.py büyümesin diye ayrı dosyadadır (test_dunya_buyumez).

Kurallar:
  · Para yalnız Defter.aktar/islem/satis ile (G8); mal yoktan olmaz: doğal üretim kayıtlı ve aletle sınırlı.
  · Tek itibar sayısı yok (G5): kredi sınırı her seferinde açık borçtan ve kaynaklı söz bilgilerinden türetilir.
  · Kısmi ödeme yalnız ödenen kadar kapatır; kalandan fazlası alınmaz (D4).
  · Emanet mal, sahibinin hesabında durur ama sahibinin evinde değildir: ne sahibi ne bulunduran satar ya da yer.
  · Üretim partisinin girdisi iş bitene kadar kilitlidir; çıktı bitmeden yoktur, satılamaz.
  · Planlayıcı yalnız görünümü okur (S7, G11).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional

from .eylemler import SIRLAR, TABLO, TEKLIFLER
from .katalog import Katalog, Meslek
from .mekan import EYLEM_YERI, konum, yapabilir_mi
from .parametreler import BINDE, GUN_SAAT
from .ticaret import satis

KOY = "koy"


@dataclass
class Yukumluluk:
    no: int
    borclu: int          # hane kimliği
    alacakli: int
    edim: str            # "pul" ya da mal adı
    miktar: int
    kalan: int
    vade: int            # gün: bu günün sonuna kadar ifa edilmeli
    dayanak: str         # veresiye, gundelik, avans, onarim, ...
    acilis_gun: int = 0
    durum: str = "acik"  # acik | gecikti | kapandi

    def karsi_taraf(self, hane: int) -> int:
        return self.alacakli if hane == self.borclu else self.borclu


@dataclass
class Uretim:
    no: int
    hane: int
    cikti: str
    miktar: int
    girdiler: List[int]   # kilitli parti numaraları
    bitis: int            # gün
    tur: str = "uretim"   # uretim | onarim
    emanet: Optional[int] = None   # onarımda sahibinin partisi


class HayatMixin:
    # ── yardımcılar ──
    def _sayi(self, v) -> int:
        return getattr(self.p, v) if isinstance(v, str) else v

    def katalog_meslegi(self, h) -> Optional[Meslek]:
        return self.katalog.meslekler.get(h.tur)

    def hayat(self, ad: str):
        """Başlangıç hayatının hanesi (K-0028): Hasan, Vartan, ... Bot da oyuncu da aynı haneyi yaşatır."""
        return self.haneler[self.hayat_haneleri[ad]]

    # ── kuruluş ──
    def _hayat_baslat(self) -> None:
        if self.katalog is None:
            self.katalog = Katalog.varsayilan()
        self.yukumlulukler: List[Yukumluluk] = []
        self.emanetler: Dict[int, int] = {}        # parti → bulunduran hane
        self.uretimler: List[Uretim] = []
        self.uretim_sayac = 0
        self.tezgah_durum: Dict[int, dict] = {}    # katalog satıcısının fiyat durumu (piyasa.yeni_fiyat ile)
        self.alet_gun: Dict[int, int] = {}
        self.hayat_haneleri: Dict[str, int] = {}
        self._onarim_bekleyen: Dict[int, List[int]] = {}
        self._disarida: Dict[int, int] = {}
        self._aciklar: List[Yukumluluk] = []                 # açık sözler (hız: kapananlar taranmaz)
        self._kanaat: Dict[tuple, List[int]] = {}           # (bilen, borçlu) → [tuttu, bozdu]; bilgilerden türer
        self.oneriler: List[dict] = []                       # kabul bekleyen sipariş ve onarım önerileri (G6)
        self.oneri_sayac = 0

    def katalog_kaydi(self) -> dict:
        return self.katalog.kaydet()

    def _katalog_haneleri_kur(self, i: int) -> int:
        from .dunya import Hane   # döngüsel içe aktarma: Hane dünya modülündedir
        p = self.p
        for m in self.katalog.meslekler.values():
            for _ in range(self._sayi(m.hane_sayisi)):
                h = Hane(i, f"{m.ad}-{i}", m.ad)
                n = self._sayi(m.kisi) if m.kisi is not None else self.zar.aralik(p.kisi_alt, p.kisi_ust)
                self._uyeleri_kur(h, n, 0, self._sayi(m.yetiskin) if m.yetiskin is not None else None)
                h.isyeri = m.yer
                self.haneler.append(h)
                self.defter.hesap_ac(h.hesap, self._sayi(m.kese))
                if p.acilis_ekmek:
                    self.mal.uret({h.hesap: BINDE}, "ekmek", p.acilis_ekmek, "acilis_stogu", 0, 0)
                for mal, adet in m.acilis_stok:
                    if self._sayi(adet):
                        self.mal.uret({h.hesap: BINDE}, mal, self._sayi(adet), "acilis_stogu", 0, 0)
                if self._sayi(m.fiyat):
                    self.tezgah_durum[h.id] = self._satici(self._sayi(m.fiyat))
                i += 1
        return i

    def _hayatlari_adlandir(self) -> None:
        for hy in self.katalog.hayatlar:
            h = next((x for x in self.haneler if self.meslek(x) == hy.meslek and x.id not in self.hayat_haneleri.values()), None)
            if h is not None:
                h.ad = hy.ad
                self.hayat_haneleri[hy.ad] = h.id

    # ── yükümlülük (sözleşme, MIMARI modül 5) ──
    def yukumluluk_ac(self, borclu: int, alacakli: int, edim: str, miktar: int, vade: int, dayanak: str) -> Yukumluluk:
        if borclu == alacakli or miktar <= 0:
            raise ValueError("geçersiz yükümlülük")
        y = Yukumluluk(len(self.yukumlulukler) + 1, borclu, alacakli, edim, miktar, miktar,
                       self.saat.gun + vade, dayanak, self.saat.gun)
        self.yukumlulukler.append(y)
        self._aciklar.append(y)
        self._kayit(self.haneler[borclu], "soz", "verdi", y=y.no, alacakli=alacakli, edim=edim, miktar=miktar, dayanak=dayanak)
        return y

    def acik_yukumlulukler(self, hane: int) -> List[Yukumluluk]:
        return [y for y in self._aciklar if hane in (y.borclu, y.alacakli)]

    def _kapat(self, y: Yukumluluk) -> None:
        y.durum = "kapandi"
        if y in self._aciklar:
            self._aciklar.remove(y)

    def _soz_ogren(self, kim: int, konu: str, borclu: int, y_no: int, kaynak: str, olay_an: int) -> None:
        """Söz olayı (tuttu/bozdu) kaynaklı bilgi olarak yazılır; kanaat sayacı aynı anda güncellenir (G5: türetilmiş)."""
        if self.bilir(kim, konu, f"{borclu}:{y_no}"):
            return
        self._ogren(kim, konu, f"{borclu}:{y_no}", kaynak, olay_an)
        s = self._kanaat.setdefault((kim, borclu), [0, 0])
        s[0 if konu == "soz_tuttu" else 1] += 1

    def ode(self, y: Yukumluluk, miktar: int) -> int:
        """Kısmi ifa: yalnız ödenen kadar kapanır (D4). Para Defter.aktar ile, mal parti bölünerek el değiştirir."""
        if miktar <= 0 or miktar > y.kalan:
            raise ValueError(f"ödeme {miktar}, kalan {y.kalan} (D4: kalandan fazlası ödenmez)")
        b, a = self.haneler[y.borclu], self.haneler[y.alacakli]
        g, s = self.saat.gun, self.saat.saat
        if y.edim == "pul":
            if not self.defter.aktar(b.hesap, a.hesap, miktar, f"ifa_{y.dayanak}", g, s, f"yükümlülük {y.no}"):
                return 0
        else:
            verilen = 0
            for x in self.satilabilir_partiler(b.id, y.edim):
                q = min(miktar - verilen, x.miktar)
                if self.mal.bol(x.no, q, {a.hesap: BINDE}, f"ifa_{y.dayanak}", g, s) is not None:
                    verilen += q
                if verilen >= miktar:
                    break
            if verilen < miktar:
                if verilen == 0:
                    return 0
                miktar = verilen
        y.kalan -= miktar
        self._kayit(b, "ode", "odedi", y=y.no, miktar=miktar, kalan=y.kalan)
        if y.kalan == 0:
            zamaninda = y.durum == "acik" and g <= y.vade
            self._kapat(y)
            if zamaninda:
                self._soz_ogren(a.id, "soz_tuttu", b.id, y.no, "kendi", self.an())
        return miktar

    def kredi_siniri(self, alacakli: int, borclu: int) -> int:
        """G5: sayı saklanmaz. Alacaklının kendi bildiği söz olaylarından ve açık alacağından o an türetilir."""
        p = self.p
        tuttu, bozdu = self._kanaat.get((alacakli, borclu), (0, 0))
        acik = sum(y.kalan for y in self._aciklar if y.borclu == borclu and y.alacakli == alacakli and y.edim == "pul")
        return max(0, p.kredi_taban + tuttu * p.kredi_artis - bozdu * p.kredi_dusus - acik)

    def _vade_denetle(self, g: int) -> None:
        for y in self._aciklar:
            if y.durum == "acik" and y.vade < g:
                y.durum = "gecikti"
                self._soz_ogren(y.alacakli, "soz_bozdu", y.borclu, y.no, "kendi", self.an())
                self._kayit(self.haneler[y.borclu], "soz", "gecikti", y=y.no, alacakli=y.alacakli, kalan=y.kalan)

    # ── emanet ve kilit ──
    def emanet_birak(self, sahip: int, elinde: int, mal: str, miktar: int):
        """Sahip malını bırakır; mal sahibinin hesabında kalır, bulunduranın elindedir (Codex şeması)."""
        h = self.haneler[sahip]
        for x in self.satilabilir_partiler(sahip, mal):
            if x.miktar >= miktar:
                no = self.mal.bol(x.no, miktar, {h.hesap: BINDE}, "emanet", self.saat.gun, self.saat.saat)
                if no is not None:
                    self.emanetler[no] = elinde
                    self._kayit(h, "emanet", "birakti", parti=no, elinde=elinde, mal=mal)
                    return self._parti_gorunumu(no)
        return None

    def _parti_gorunumu(self, no: int):
        x = self.mal.partiler[no]

        @dataclass
        class _P:
            no: int
            mal: str
            miktar: int
            sahip: int
            elinde: int
        return _P(no, x.mal, x.miktar, int(next(iter(x.sahipler))[1:]), self.emanetler.get(no, int(next(iter(x.sahipler))[1:])))

    def kilitli(self, parti_no: int) -> bool:
        return any(parti_no in u.girdiler for u in self.uretimler)

    def satilabilir_partiler(self, hane: int, mal: str, emanet_haric: bool = True) -> list:
        """Hanenin elinde olan ve serbest partiler: emanet (kimin olursa olsun) ve üretimde kilitli olan değil."""
        h = self.haneler[hane]
        return [x for x in self.mal.tek_sahipli(h.hesap, mal) if x.no not in self.emanetler and not self.kilitli(x.no)]

    def serbest_partiler(self, hane: int, mal: str) -> list:
        """Satılabilir ve söz verilmemiş: mal borcu (sipariş) kadarı satışa çıkmaz, önce söz tutulur."""
        borc = sum(y.kalan for y in self.acik_yukumlulukler(hane) if y.borclu == hane and y.edim == mal)
        cik = []
        for x in self.satilabilir_partiler(hane, mal):
            if borc >= x.miktar:
                borc -= x.miktar
                continue
            cik.append(x)
            borc = 0
        return cik

    def satilabilir(self, hane: int, mal: str, emanet_haric: bool = True) -> int:
        return sum(x.miktar for x in self.satilabilir_partiler(hane, mal, emanet_haric))

    # ── üretim partisi ──
    def uretim_baslat(self, hane: int, recete: Optional[str] = None, sure_gun: Optional[int] = None):
        """Meslek kaydının reçetesiyle üretim başlar: girdi ayrılır ve kilitlenir; çıktı süre dolunca doğar."""
        h = self.haneler[hane]
        m = self.katalog_meslegi(h)
        if m is None or m.girdi is None:
            return None
        lazim = self._sayi(m.girdi_birim)
        girdiler, alinan = [], 0
        for x in self.satilabilir_partiler(hane, m.girdi):
            q = min(lazim - alinan, x.miktar)
            no = self.mal.bol(x.no, q, {h.hesap: BINDE}, "uretime_ayrildi", self.saat.gun, self.saat.saat)
            if no is not None:
                girdiler.append(no)
                alinan += q
            if alinan >= lazim:
                break
        if alinan < lazim:
            return None   # yetmedi: ayrılan partiler serbest kalır (kilit kaydı açılmadı), mal kaybolmaz
        sure = self._sayi(m.sure) if sure_gun is None else sure_gun
        self.uretim_sayac += 1
        u = Uretim(self.uretim_sayac, hane, m.cikti, 1, girdiler, self.saat.gun + sure)
        self.uretimler.append(u)
        self._kayit(h, "uret", "basladi", cikti=m.cikti, bitis=u.bitis)
        return u

    def _uretimleri_bitir(self, g: int, an: int) -> None:
        for u in [u for u in self.uretimler if u.bitis <= g]:
            h = self.haneler[u.hane]
            self.uretimler.remove(u)
            if u.tur == "onarim":
                sahip = self.mal.partiler.get(u.emanet)
                if sahip is not None and all(n in self.mal.partiler for n in u.girdiler):
                    for n in u.girdiler:
                        self.mal.tuket(n, self.mal.partiler[n].miktar, "onarim_girdisi", g, an)
                    yeni = self.mal.donustur([(u.emanet, sahip.miktar)], u.cikti, sahip.miktar, "onarim", g, an)
                    if yeni is not None:
                        self.emanetler[yeni] = self.emanetler.pop(u.emanet)
                        self._kayit(h, "uret", "onardi", parti=yeni)
                continue
            girdi = [(n, self.mal.partiler[n].miktar) for n in u.girdiler if n in self.mal.partiler]
            if girdi and self.mal.donustur(girdi, u.cikti, u.miktar, "uretim", g, an) is not None:
                self._kayit(h, "uret", "bitti", cikti=u.cikti, miktar=u.miktar)

    # ── bakım emeği (Hatice) ──
    def _kucuk_cocuk(self, h) -> int:
        an, ys = self.an(), self._yil_saat()
        return sum(1 for k in self.yasayan_uyeler(h) if k.yas(an, ys) < self.p.kucuk_cocuk_yas)

    def _calisan_yetiskin(self, h) -> int:
        return max(1, self.emek_arzi(h))

    def bakim_saati(self, k) -> int:
        """Hanenin küçük çocuk bakımı çalışabilir üyelere bölünür; bakım saati üretim saati olamaz."""
        h = self.haneler[k.hane]
        gun = self.p.sofra_saati - self.p.gun_basi
        return min(gun, self._kucuk_cocuk(h) * self.p.bakim_saat_cocuk // self._calisan_yetiskin(h))

    def uretim_saati(self, k) -> int:
        gun = self.p.sofra_saati - self.p.gun_basi
        return max(0, gun - self.bakim_saati(k) - self._disarida.get(k.hane, 0))

    # ── görünüm eki (G11: hepsi aktörün kendi durumu) ──
    def hayat_gorunumu(self, h) -> dict:
        m = self.katalog_meslegi(h)
        return {
            "yukumlulukler": [dict(no=y.no, karsi=y.karsi_taraf(h.id), ben_borclu=y.borclu == h.id, edim=y.edim,
                                   kalan=y.kalan, vade=y.vade, durum=y.durum, dayanak=y.dayanak)
                              for y in self.acik_yukumlulukler(h.id)],
            "meslek": None if m is None else {"tip": m.tip, "girdi": m.girdi, "cikti": m.cikti, "yer": m.yer,
                                              "girdi_birim": self._sayi(m.girdi_birim), "girdi_kaynak": m.girdi_kaynak,
                                              "alet": m.alet, "hizmet": m.hizmet, "toplar": list(m.toplar),
                                              "kapasite": self._gunluk_kapasite(h, m)},
            "stok": {mal: self.satilabilir(h.id, mal) for mal in self._ilgili_mallar(h)},
            "uretimde": len([u for u in self.uretimler if u.hane == h.id]),
            "emanet_bende": [n for n, e in self.emanetler.items() if e == h.id and n in self.mal.partiler],
            "emanet_onda": [(n, e) for n, e in self.emanetler.items() if n in self.mal.partiler
                            and self.mal.partiler[n].sahipler == {h.hesap: BINDE}],
            "gun": self.saat.gun,
            "oneriler": [dict(o) for o in self.oneriler if o["alan"] == h.id],   # bana gelen öneriler (kendi durumu)
        }

    def _gunluk_kapasite(self, h, m) -> int:
        """Kendi emeğinin bugünkü sınırı: ev emeğinde bakımdan artan saat, işlemede günlük parti sayısı."""
        if m.tip == "ev_emegi":
            an, ys = self.an(), self._yil_saat()
            gun = self.p.sofra_saati - self.p.gun_basi
            saat = sum(max(0, gun - self.bakim_saati(k)) for k in self.yasayan_uyeler(h) if k.yas(an, ys) >= self.p.calisma_yasi)
            return saat // self.p.egirme_saat
        return self._sayi(m.girdi_birim) * self._sayi(m.gunluk)

    def _ilgili_mallar(self, h) -> List[str]:
        m = self.katalog_meslegi(h)
        mallar = ["odun"]
        if m is not None:
            mallar += [x for x in (m.girdi, m.cikti, m.alet, m.hizmet) if x] + list(m.toplar)
            mallar += [x for x, _ in m.yan_cikti]
            if m.alet:
                mallar.append(m.alet + "_yipranmis")
        return list(dict.fromkeys(mallar))

    # ── sabah: süre dolan işler, vadeler, köyden girdi, doğal üretim, fiyat ──
    def _hayat_sabah(self, g: int) -> None:
        p, an = self.p, self.p.gun_basi
        self._disarida = {}
        self.oneriler = [o for o in self.oneriler if o["gun"] >= g - 1]   # öneri bir gün açık kalır
        self._vade_denetle(g)
        self._uretimleri_bitir(g, an)
        for h in self.haneler:
            m = self.katalog_meslegi(h)
            if m is None:
                continue
            durum = self.tezgah_durum.get(h.id)
            if durum is not None:
                maliyet = self._sayi(m.girdi_fiyat) * self._sayi(m.girdi_birim) * BINDE if m.girdi_kaynak == "koy" else 0
                self._fiyat_guncelle(h, durum, maliyet, m.cikti)
            if m.girdi_kaynak == "koy" and m.girdi and self.koy_yolu_acik():
                fiyat, lazim = self._sayi(m.girdi_fiyat), self._sayi(m.girdi_birim) * self._sayi(m.gunluk)
                ayrilan = self.ihtiyac(h) * self.p.ekmek_fiyat * self.p.veresiye_gun   # önce birkaç günlük ekmek parası
                adet = min(lazim - self.satilabilir(h.id, m.girdi), max(0, self.defter.bakiye[h.hesap] - ayrilan) // fiyat)
                if adet > 0 and self.defter.aktar(h.hesap, KOY, fiyat * adet, "girdi_alim", g, an):
                    self.mal.uret({h.hesap: BINDE}, m.girdi, adet, "girdi_alim", g, an)
            if m.kendi_ekmegi and self.koy_yolu_acik():   # tarlasının ekmeği: şehir pazarından geçmez
                eksik = self.ihtiyac(h) - self.ev_ekmegi(h)
                if eksik > 0:
                    self.mal.uret({h.hesap: BINDE}, "ekmek", eksik, "kendi_tarlasi", g, an)
            if m.tip == "dogal" and self.koy_yolu_acik():
                self._dogal_uretim(h, m, g, an)

    def _alet_durumu(self, h, m) -> str:
        if not m.alet:
            return "yok"
        if self.satilabilir(h.id, m.alet):
            return "saglam"
        if self.satilabilir(h.id, m.alet + "_yipranmis"):
            return "yipranmis"
        return "yok"

    def _dogal_uretim(self, h, m, g: int, an: int) -> None:
        """Köylü tarladan, ormandan, sürüden getirir: sağlam aletle tam yük, aletsiz ya da yıpranmışla tek yük."""
        alet = self._alet_durumu(h, m)
        tam = self._sayi(m.girdi_birim)
        yuk = tam if alet == "saglam" or not m.alet else min(tam, 1)
        if self.satilabilir(h.id, m.cikti) < self.p.odun_stok_siniri:
            self.mal.uret({h.hesap: BINDE}, m.cikti, yuk, "dogal_uretim", g, an)
        for mal, adet in m.yan_cikti:
            if self._sayi(adet) and self.satilabilir(h.id, mal) < self.p.odun_stok_siniri:
                self.mal.uret({h.hesap: BINDE}, mal, self._sayi(adet), "dogal_uretim", g, an)
        if alet == "saglam":
            self.alet_gun[h.id] = self.alet_gun.get(h.id, 0) + 1
            if self.alet_gun[h.id] >= self._sayi(m.alet_omur):
                x = self.satilabilir_partiler(h.id, m.alet)[0]
                self.mal.donustur([(x.no, 1)], m.alet + "_yipranmis", 1, "yipranma", g, an)
                self.alet_gun[h.id] = 0
                self._kayit(h, "alet", "yiprandi", alet=m.alet)

    def _hayat_isci_gerekli(self, h) -> bool:
        m = self.katalog_meslegi(h)
        return m is not None and m.tip == "dogal" and m.alet is not None and self._alet_durumu(h, m) != "saglam"

    def _hayat_isci_uretti(self, v, w) -> None:
        """Tutulan hamal, aleti yıpranmış köylünün yükünü taşır: köylü tam yükünü getirir (taşıma emeği)."""
        m = self.katalog_meslegi(v)
        if m is not None and m.tip == "dogal":
            ek = self._sayi(m.girdi_birim) - 1
            if ek > 0:
                self.mal.uret({v.hesap: BINDE}, m.cikti, ek, "tasima", self.saat.gun, self.saat.saat)
                self._kayit(v, "isleme", "tasindi", isci=w.id, adet=ek, yer=konum(self.mekan, v.id), isyeri=v.isyeri or "carsi")

    def _gundelik_borca(self, v, w) -> None:
        """K-0028: işveren gündeliği ödeyemezse ödediği kadar öder, kalanı vadeli yükümlülük olur (önceden: hiç ödenmezdi)."""
        p, g, an = self.p, self.saat.gun, self.saat.saat
        pesin = min(self.defter.bakiye[v.hesap], p.gundelik)
        if pesin > 0:
            self.defter.aktar(v.hesap, w.hesap, pesin, "gundelik", g, an, f"{v.ad} → {w.ad} (kısmi)")
        self.yukumluluk_ac(v.id, w.id, "pul", p.gundelik - pesin, p.veresiye_gun, "gundelik")

    # ── eylemler ──
    BOS_NEDEN = {"topla": "toplanacak mal ya da sipariş verilecek üretici yoktu", "uret": "evde eğirme akşam yapılır",
                 "kulak_ver": "kayda değer bir şey duymadın", "tezgah_ac": "satacak malın yoktu"}

    def _hayat_eylem(self, h, n: dict) -> None:
        """K-0031: her hayat eylemi en az bir kayıt bırakır; yapacak bir şey bulamayan eylem nedenini yazar."""
        once = len(self.gunluk_kayit)
        self._hayat_eylem_yap(h, n)
        if len(self.gunluk_kayit) == once:
            self._kayit(h, n["e"], "bos", neden=self.BOS_NEDEN.get(n["e"], "yapılacak bir şey yoktu"))

    def _hayat_eylem_yap(self, h, n: dict) -> None:
        g, e, an, p = self.saat.gun, n["e"], self.saat.saat, self.p
        tur_saat = max(1, (p.sofra_saati - p.gun_basi) // max(1, len(self.tur_saatleri())))
        if e not in ("uret",):
            self._disarida[h.id] = self._disarida.get(h.id, 0) + tur_saat
        if EYLEM_YERI.get(e):
            ok, neden = yapabilir_mi(self.mekan, h.id, e, an)   # yer ve açık saat (G10)
            if not ok:
                return self._kayit(h, e, "olmadi", neden=neden)
        if e == "ode":
            y = self._yuk(n.get("y"))
            if y is None or y.borclu != h.id:
                return self._kayit(h, e, "olmadi", neden="böyle bir borcun yok")
            if not self._yaninda(y.alacakli, h.id):
                return self._kayit(h, e, "bulamadi", muhatap=y.alacakli)
            q = y.kalan if y.edim != "pul" else min(y.kalan, self.defter.bakiye[h.hesap], n.get("miktar") or y.kalan)
            if y.edim != "pul":
                q = min(q, self.satilabilir(h.id, y.edim))
            if q <= 0:
                return self._kayit(h, e, "olmadi", neden="elinde yok")
            self.ode(y, q)
        elif e == "talep":
            y = self._yuk(n.get("y"))
            if y is None or y.alacakli != h.id:
                return self._kayit(h, e, "olmadi", neden="böyle bir alacağın yok")
            if not self._yaninda(y.borclu, h.id):
                return self._kayit(h, e, "bulamadi", muhatap=y.borclu)
            self._ogren(y.borclu, "talep", f"{y.no}", "duydu", self.an())
            self._kayit(h, e, "istedi", muhatap=y.borclu, y=y.no)
        elif e == "uret":
            if konum(self.mekan, h.id) != (h.isyeri or "carsi"):
                return self._kayit(h, e, "yerinde_degil")
            m = self.katalog_meslegi(h)
            if m is None or m.girdi is None:
                return self._kayit(h, e, "olmadi", neden="bu hanenin işlenecek girdisi yok")
            if m.tip == "ev_emegi":
                return
            if self._onarim_baslat(h):
                return
            basladi = 0
            while basladi < self._sayi(m.gunluk) and self.uretim_baslat(h.id) is not None:
                basladi += 1
            if basladi:
                return
            self._kayit(h, e, "olmadi", neden="girdi yok")
        elif e == "tezgah_ac":
            self._tezgah_ac(h, n.get("mal"))
        elif e == "al":
            self._al(h, n.get("mal"), max(1, n.get("adet") or 1))
        elif e == "topla":
            self._topla(h)
        elif e == "onarim_birak":
            self._onarim_birak(h, n.get("muhatap"))
        elif e == "kulak_ver":
            self._kulak_ver(h)
        elif e == "kabul":
            self._kabul_et(h, n.get("oneri"))
        elif e in TABLO:   # K-0033: tablodaki eylemin işleyeni adından bulunur
            self._carsi_eylem(h, n)

    def _yaninda(self, a: int, b: int) -> bool:
        """İki hane yüz yüze mi? Herkesin evi ayrıdır: "ev" ortak bir yer değildir (Fable, ikinci denetim)."""
        yer = konum(self.mekan, a)
        return yer == konum(self.mekan, b) and yer != "ev"

    def _yuk(self, no) -> Optional[Yukumluluk]:
        return next((y for y in self._aciklar if y.no == no), None)

    def _tezgah_ac(self, h, mal: Optional[str]) -> None:
        from .teklif import Teklif
        m = self.katalog_meslegi(h)
        satilacak = mal or (m.cikti if m else None)
        if m is not None and mal is None and m.tip == "dogal":
            satilacak = next((x for x, _ in m.yan_cikti), m.cikti)   # odunu fırın yakıt için kendisi alır
        var = self.teklifler.get(h.id)
        if var is not None and var.mal == satilacak and self.serbest_partiler(h.id, satilacak):   # K-0031 (H1): ezilmez
            return self._kayit(h, "tezgah_ac", "zaten_acik", mal=satilacak, adet=var.miktar, fiyat=var.fiyat)
        dukkan = next((dk for x, dk in self._saticilar(satilacak) if x.id == h.id), None) \
            if satilacak in ("ekmek", "un", "katik") else None
        if dukkan and isinstance(dukkan.get("tezgah"), int) and dukkan["tezgah"] in self.mal.partiler:
            from .teklif import Teklif   # K-0031 (H1): dükkânın kendi malı kendi fiyatından, ezilmeden
            fiyat = max(1, dukkan["fiyat_binde"] // BINDE)
            self.teklifler[h.id] = Teklif(h.id, h.hesap, satilacak, fiyat, self.mal.partiler[dukkan["tezgah"]].miktar, 1,
                                          self.saat.gun * GUN_SAAT + self.p.sofra_saati, parti=dukkan["tezgah"])
            return self._kayit(h, "tezgah_ac", "acti", mal=satilacak, adet=self.teklifler[h.id].miktar, fiyat=fiyat)
        partiler = self.serbest_partiler(h.id, satilacak) if satilacak else []
        if not partiler:
            return self._kayit(h, "tezgah_ac", "mal_yok", mal=satilacak or "mal")
        if not self._fiyat_bilinir(satilacak):   # K-0031: yedek fiyat (gündelik) yok; fiyatı bilinmeyen mal tezgâha konmaz
            return self._kayit(h, "tezgah_ac", "olmadi", mal=satilacak, neden="bu malın çarşıda bilinen bir fiyatı yok")
        durum = self.tezgah_durum.get(h.id) if m is not None and satilacak == m.cikti else None
        durum = durum or dukkan   # K-0032: dünkü ekmeğini tezgâha koyan fırıncı da kendi fiyatından satar
        fiyat = (durum["fiyat_binde"] // BINDE) if durum else self._mal_fiyati(satilacak)
        x = partiler[0]
        self.teklifler[h.id] = Teklif(h.id, h.hesap, satilacak, max(1, fiyat), x.miktar, 1,
                                      self.saat.gun * GUN_SAAT + self.p.sofra_saati, parti=x.no)
        if durum:
            durum["bugun"]["pisirildi"] += x.miktar
        burasi = konum(self.mekan, h.id)
        for o in self.haneler:   # G11: aynı yerdekiler tezgâhı görür
            if o.id != h.id and konum(self.mekan, o.id) == burasi:
                self._ogren(o.id, "satar", f"{satilacak}:{h.id}", "gordu", self.an())
        self._kayit(h, "tezgah_ac", "acti", mal=satilacak, adet=x.miktar, fiyat=fiyat)

    def _fiyat_bilinir(self, mal: str) -> bool:
        return (any(m.cikti == mal and self._sayi(m.fiyat) for m in self.katalog.meslekler.values())
                or mal in ("yun", "ham", "odun") or (mal in ("ekmek", "un", "katik") and bool(self._saticilar(mal))))

    def _alisveris_kayitli(self, h, an: int, katik_gun: int = 1) -> None:
        """K-0031: 'ekmek al' sonucunu ve eksik kaldıysa nedenini kaydeder (sessiz başarısızlık yok)."""
        burasi, ekmek0, katik0 = konum(self.mekan, h.id), self.ev_ekmegi(h), self.ev_katigi(h)
        acik = [f for f in self.haneler if f.id != h.id and f.id in self.teklifler and self.teklifler[f.id].mal == "ekmek"
                and konum(self.mekan, f.id) == burasi]
        self._alisveris(h, an, katik_gun=katik_gun)
        alinan, eksik = self.ev_ekmegi(h) - ekmek0, max(0, self.ihtiyac(h) - self.ev_ekmegi(h))
        v = dict(adet=alinan, katik=self.ev_katigi(h) - katik0)
        if not eksik:
            return self._kayit(h, "ekmek_al", "aldi", **v)
        stoklu = [f for f in acik if self._tezgah_partisi(f.id) is not None]   # evdeki ekmek satılık değildir
        if not acik:
            neden = "burada açık fırın yoktu"
        elif not stoklu:
            neden = "fırınlarda ekmek kalmamıştı"
        else:
            neden = f"paran yetmedi (en ucuz ekmek {min(self.teklifler[f.id].fiyat for f in stoklu)} pul)"
        self._kayit(h, "ekmek_al", "eksik", eksik=eksik, neden=neden, **v)

    def _mal_fiyati(self, mal: str) -> int:
        """Malın olağan fiyatı: onu üreten katalog kaydından; yan ürün ve eski mallar sicildeki fiyatıyla."""
        for m in self.katalog.meslekler.values():
            if m.cikti == mal and self._sayi(m.fiyat):
                return self._sayi(m.fiyat)
        if mal in ("ekmek", "un", "katik") and self._saticilar(mal):   # K-0031: dükkân malı çarşının fiyatından
            return max(1, min(dk["fiyat_binde"] for _, dk in self._saticilar(mal)) // BINDE)
        return {"yun": self.p.yun_fiyat, "ham": self.p.ip_satis, "odun": self.p.odun_geliri}.get(mal, self.p.gundelik)

    def _al(self, h, mal: Optional[str], adet: int) -> None:
        """Bulunduğu yerde açık tezgâhtan alır; parası yetmezse satıcının ona açtığı kredi kadar veresiye (G5)."""
        if not mal:
            return self._kayit(h, "al", "olmadi", neden="ne alınacağı yok")
        burasi = konum(self.mekan, h.id)
        adaylar = sorted((t for sid, t in self.teklifler.items() if t.mal == mal and sid != h.id
                          and konum(self.mekan, sid) == burasi and self.serbest_partiler(sid, mal)),
                         key=lambda t: (t.fiyat, t.no))
        if not adaylar:
            return self._kayit(h, "al", "bulamadi", mal=mal)
        g, an, alinan = self.saat.gun, self.saat.saat, 0
        for t in adaylar:   # tezgâh fiyatı ilan eder; satıcının serbest malının hepsi o fiyattan satılır
            satici = self.haneler[t.no]
            for x in self.serbest_partiler(satici.id, mal):
                q = min(adet - alinan, x.miktar)
                if q <= 0:
                    break
                pesin_q = min(q, self.defter.bakiye[h.hesap] // t.fiyat)
                if pesin_q and satis(self.defter, self.mal, satici.hesap, h.hesap, x.no, pesin_q, t.fiyat, g, an, f"{mal}_satisi"):
                    alinan += pesin_q
                    self._tezgah_sayac(satici.id, pesin_q)
                kalan_q = q - pesin_q
                kredi_q = min(kalan_q, self.kredi_siniri(satici.id, h.id) // t.fiyat) if kalan_q > 0 else 0
                if kredi_q and x.no in self.mal.partiler:
                    if self.mal.bol(x.no, kredi_q, {h.hesap: BINDE}, f"{mal}_veresiye", g, an) is not None:
                        self.yukumluluk_ac(h.id, satici.id, "pul", kredi_q * t.fiyat, self.p.veresiye_gun, "veresiye")
                        alinan += kredi_q
                        self._tezgah_sayac(satici.id, kredi_q)
                if alinan >= adet:
                    break
            if alinan >= adet:
                break
        if alinan < adet and self.tezgah_durum.get(adaylar[0].no) is not None:
            self.tezgah_durum[adaylar[0].no]["bugun"]["pahali_buldu"] += 1 if not alinan else 0
        self._kayit(h, "al", "aldi" if alinan else "alamadi", mal=mal, adet=alinan)

    def _tezgah_sayac(self, satici: int, q: int) -> None:
        d = self.tezgah_durum.get(satici)
        if d is not None:
            d["bugun"]["satildi"] += q

    def _topla(self, h) -> None:
        """Aracı: bulunduğu yerdeki tezgâhlardan topladığı malları alır (yarınki ekmek parasını ayırarak); kervan ya da
        köy sonra alır. Girdisi olmayan üreticiye sipariş için avans verir: sipariş, üreticinin mal borcudur."""
        m = self.katalog_meslegi(h)
        if m is None:
            return
        burasi = konum(self.mekan, h.id)
        ayrilan = self.ihtiyac(h) * self.p.ekmek_fiyat * len(m.toplar)
        for mal in m.toplar:
            yer_var = self.p.araci_stok - self.satilabilir(h.id, mal)   # K-0038: bütün parasını satılmayan mala yatırmaz
            for sid, t in sorted(self.teklifler.items()):
                if t.mal != mal or sid == h.id or konum(self.mekan, sid) != burasi or t.parti not in self.mal.partiler:
                    continue
                q = min(self.mal.partiler[t.parti].miktar, max(0, self.defter.bakiye[h.hesap] - ayrilan) // t.fiyat, yer_var)
                if q > 0 and satis(self.defter, self.mal, self.haneler[sid].hesap, h.hesap, t.parti, q, t.fiyat,
                                   self.saat.gun, self.saat.saat, f"{mal}_toplama"):
                    yer_var -= q
                    self._tezgah_sayac(sid, q)
                    self._kayit(h, "topla", "aldi", mal=mal, adet=q, satici=sid)
        for o in self.haneler:   # sipariş önerisi: malını sattığını bildiği, bugün tezgâhı boş üreticiye (G11)
            om = self.katalog_meslegi(o)
            if (om is None or o.id == h.id or om.cikti not in m.toplar or om.girdi is None
                    or konum(self.mekan, o.id) != burasi or not self.bilir(h.id, "satar", f"{om.cikti}:{o.id}")
                    or (o.id in self.teklifler and self.serbest_partiler(o.id, om.cikti))
                    or self.satilabilir(h.id, om.cikti) >= self.p.araci_stok
                    or any(y.alacakli == h.id and y.borclu == o.id for y in self.acik_yukumlulukler(h.id))):
                continue
            fiyat = self._mal_fiyati(om.cikti)
            avans = fiyat * self.p.avans_binde // BINDE
            if avans and self.defter.bakiye[h.hesap] - ayrilan >= avans:
                self._oner("siparis", h, o, mal=om.cikti, avans=avans, bakiye=fiyat - avans,
                           vade=self._sayi(om.sure) + self.p.veresiye_gun)

    def _onarim_birak(self, h, muhatap) -> None:
        m = self.katalog_meslegi(h)
        if m is None or not m.alet or not self.satilabilir(h.id, m.alet + "_yipranmis"):
            return self._kayit(h, "onarim_birak", "olmadi", neden="onarılacak alet yok")
        usta = next((o for o in self.haneler if self.katalog_meslegi(o) is not None
                     and self.katalog_meslegi(o).hizmet == m.alet and self._yaninda(o.id, h.id)
                     and (muhatap is None or o.id == muhatap)), None)
        if usta is None:
            return self._kayit(h, "onarim_birak", "bulamadi", muhatap=muhatap)
        self._oner("onarim", h, usta, mal=m.alet + "_yipranmis")

    def _onarim_baslat(self, h) -> bool:
        """Usta emanetteki aleti kendi girdisiyle onarır: girdi kilitlenir, alet süre sonunda sağlam döner."""
        m = self.katalog_meslegi(h)
        bekleyen = [n for n in self._onarim_bekleyen.get(h.id, []) if n in self.mal.partiler]
        if m is None or not bekleyen or not self.satilabilir(h.id, m.girdi):
            return False
        no = bekleyen[0]
        x = self.satilabilir_partiler(h.id, m.girdi)[0]
        kilit = self.mal.bol(x.no, 1, {h.hesap: BINDE}, "onarima_ayrildi", self.saat.gun, self.saat.saat)
        if kilit is None:
            return False
        self.uretim_sayac += 1
        self.uretimler.append(Uretim(self.uretim_sayac, h.id, m.hizmet, 1, [kilit],
                                     self.saat.gun + self._sayi(m.sure), "onarim", no))
        self._onarim_bekleyen[h.id] = [n for n in bekleyen if n != no]
        self._kayit(h, "uret", "onarima_basladi", parti=no)
        return True

    def _emanet_iade(self) -> None:
        """Onarılmış alet, ustanın alet borcu ödenirken sahibine döner: emanet kaydı düşer."""
        for no, elinde in list(self.emanetler.items()):
            x = self.mal.partiler.get(no)
            if x is None:
                self.emanetler.pop(no)
                continue
            sahip = int(next(iter(x.sahipler))[1:])
            y = next((y for y in self.acik_yukumlulukler(elinde) if y.borclu == elinde and y.alacakli == sahip
                      and y.edim == x.mal), None)
            if y is not None and self._yaninda(elinde, sahip):
                self.emanetler.pop(no)
                zamaninda = y.durum == "acik"
                y.kalan = 0
                self._kapat(y)
                if zamaninda:
                    self._soz_ogren(sahip, "soz_tuttu", elinde, y.no, "kendi", self.an())
                self._kayit(self.haneler[elinde], "ode", "teslim_etti", y=y.no, parti=no, muhatap=sahip)

    def _kulak_ver(self, h) -> None:
        """Aynı yerdekilerin bildiği bir söz olayını söylenti olarak duyar (yanlış ya da eski olabilir)."""
        burasi = konum(self.mekan, h.id)
        yaninda = [o for o in self.haneler if o.id != h.id and self._yaninda(o.id, h.id)]
        n = self.p.soylenti_derinlik
        havuz = [(o.id, b) for o in yaninda for b in self.bilgiler.get(o.id, [])[-n:]
                 if b.konu in ("soz_tuttu", "soz_bozdu", "satar") or (b.konu in SIRLAR and self._sirri_soyler(o.id, h.id, b))]
        if not havuz:
            return self._kayit(h, "kulak_ver", "bir_sey_duymadi")
        kimden, b = self.akis("soylenti").sec(havuz)
        if b.konu in SIRLAR:
            self._sir_duyuldu(h.id, kimden, b)
        elif b.konu == "satar":
            self._ogren(h.id, b.konu, b.deger, "soylenti", b.olay_an)
        else:
            borclu, y_no = (int(x) for x in str(b.deger).split(":"))
            if borclu != h.id:
                self._soz_ogren(h.id, b.konu, borclu, y_no, "soylenti", b.olay_an)
        self._kayit(h, "kulak_ver", "duydu", konu=b.konu, deger=b.deger, kimden=kimden)

    # ── dış satış: köy ve kervan katalog çıktısını alır ──
    def _hayat_dis_alim(self, g: int) -> None:
        p, an = self.p, self.saat.saat
        koy_butce = (getattr(self, "_koy_kalan", 0)   # zanaat malından artan, artı alet ve ip için ayrı pay
                     + (self.defter.bakiye[KOY] * p.koy_alet_binde // BINDE if self.koy_yolu_acik() else 0))
        for h in self.akis("dis_alim").karistir(list(self.haneler)):   # K-0038: köy ve kervan satıcı ayırmaz
            m = self.katalog_meslegi(h)
            if m is None:
                continue
            mallar = list(m.toplar) if m.tip == "araci" else [m.cikti]
            for mal in mallar:
                fiyat = self._mal_fiyati(mal)
                if m.tip == "araci":
                    fiyat = fiyat * p.tuccar_kar_binde // BINDE
                if ("koy" in m.alici and 0 < koy_butce < fiyat and self.serbest_partiler(h.id, mal)
                        and self.akis("dis_alim")() * fiyat < koy_butce):
                    koy_butce = fiyat   # K-0038: köy pahalı alet için biriktirir; ortalamada bütçesini aşmaz
                if "koy" in m.alici and koy_butce >= fiyat:
                    koy_butce -= self._dis_sat(h, mal, KOY, fiyat, koy_butce, "koy_alimi", g, an)
                if "kervan" in m.alici:
                    for k in self.kervanlar:
                        k["mal_butce"] -= self._dis_sat(h, mal, k["hesap"], fiyat, k["mal_butce"], "mal_satisi", g, an)
        for x in self.mal.tek_sahipli(KOY):
            self.mal.tuket(x.no, x.miktar, "koy_tuketimi", g, an)

    def _dis_sat(self, h, mal: str, alici: str, fiyat: int, butce: int, tur: str, g: int, an: int) -> int:
        """Söz verilmiş mal dışarı satılmaz: önce borç (mal edimi) karşılanır."""
        harcanan = 0
        for x in self.serbest_partiler(h.id, mal):
            q = min(x.miktar, (butce - harcanan) // fiyat) if fiyat else 0
            if q > 0 and satis(self.defter, self.mal, h.hesap, alici, x.no, q, fiyat, g, an, tur):
                harcanan += q * fiyat
        return harcanan

    # ── akşam: ev emeği (bakımdan artan saatle) ──
    def _hayat_aksam(self, g: int) -> None:
        an = self.p.eve_donus_saati
        self._emanet_iade()
        kuf = self.ekmek_kuf_gun()
        for h in self.haneler:   # bu gece küf yaşına girecek ekmek atılır: sabaha küflü ekmek kalmaz (K-0019 ölçütü)
            for n in self._ev_partileri(h):
                if self.ekmek_yasi(n) + 1 >= kuf:
                    self._kayit(h, "ekmek", "kuflendi", adet=self.mal.partiler[n].miktar)
                    self.mal.kayip(n, self.mal.partiler[n].miktar, "kuflendi", g, an)
        for h in self.haneler:
            m = self.katalog_meslegi(h)
            if m is None or m.tip != "ev_emegi" or konum(self.mekan, h.id) != "ev":
                continue
            calisan = [k for k in self.yasayan_uyeler(h) if k.yas(self.an(), self._yil_saat()) >= self.p.calisma_yasi]
            saat = sum(self.uretim_saati(k) for k in calisan)
            adet = min(saat // self.p.egirme_saat, self.satilabilir(h.id, m.girdi))
            if adet <= 0:
                self._kayit(h, "egirme", "yapamadi", saat=saat, girdi=self.satilabilir(h.id, m.girdi))
                continue
            girdi = []
            kalan = adet
            for x in self.satilabilir_partiler(h.id, m.girdi):
                q = min(kalan, x.miktar)
                girdi.append((x.no, q))
                kalan -= q
                if kalan == 0:
                    break
            if self.mal.donustur(girdi, m.cikti, adet, "egirme", g, an) is not None:
                self._kayit(h, "egirme", "yapti", adet=adet, saat=saat)

    # ── rıza: katalog hanesi malını kendi tezgâhıyla satar (Fable, K-0028 denetimi: G6) ──
    def _ip_satar_mi(self, x) -> bool:
        if self.katalog_meslegi(x) is None:
            return True   # eski ev emeği: bot ipini dokumacıya olağan fiyattan satar (K-0022)
        t = self.teklifler.get(x.id)
        return t is not None and t.mal == "ham"

    def _ip_fiyati(self, x) -> int:
        t = self.teklifler.get(x.id)
        return t.fiyat if self.katalog_meslegi(x) is not None and t is not None else self.p.ham_fiyat

    # ── öneri: sipariş ve onarım karşı tarafın kabulüyle doğar (G6) ──
    def _oner(self, tur: str, veren, alan, **v) -> None:
        if any(o["veren"] == veren.id and o["alan"] == alan.id and o["tur"] == tur for o in self.oneriler):
            return
        self.oneri_sayac += 1
        self.oneriler.append(dict(no=self.oneri_sayac, tur=tur, veren=veren.id, alan=alan.id, gun=self.saat.gun, **v))
        self._kayit(veren, "oneri", "yapti", tur=tur, muhatap=alan.id, no=self.oneri_sayac)

    def _kabul_et(self, h, no) -> None:
        o = next((x for x in self.oneriler if x["no"] == no and x["alan"] == h.id), None)
        if o is None:
            return self._kayit(h, "kabul", "olmadi", neden="böyle bir öneri yok")
        veren = self.haneler[o["veren"]]
        if o["tur"] in TEKLIFLER:   # K-0033: gizli teklif; yüz yüze olmak gerekmez, çarşıda alınırsa gören olur
            self.oneriler.remove(o)
            return self._teklif_kabul(h, veren, o)
        if not self._yaninda(veren.id, h.id):
            return self._kayit(h, "kabul", "bulamadi", muhatap=veren.id)
        self.oneriler.remove(o)
        g, s = self.saat.gun, self.saat.saat
        if o["tur"] == "siparis":
            if not self.defter.aktar(veren.hesap, h.hesap, o["avans"], "avans", g, s, f"{veren.ad} → {h.ad}"):
                return self._kayit(h, "kabul", "olmadi", neden="avans ödenemedi")
            self.yukumluluk_ac(h.id, veren.id, o["mal"], 1, o["vade"], "siparis")
            self.yukumluluk_ac(veren.id, h.id, "pul", o["bakiye"], o["vade"], "siparis_bakiyesi")
        else:   # onarım: alet ustaya emanet geçer, usta onarıp döndürmeyi, sahibi ücreti üstlenir
            parti = self.emanet_birak(veren.id, h.id, o["mal"], 1)
            if parti is None:
                return self._kayit(h, "kabul", "olmadi", neden="alet yok")
            m = self.katalog_meslegi(h)
            self.yukumluluk_ac(h.id, veren.id, m.hizmet, 1, self._sayi(m.sure) + 1, "onarim")
            self.yukumluluk_ac(veren.id, h.id, "pul", self._sayi(m.hizmet_ucret), self._sayi(m.sure) + self.p.veresiye_gun, "onarim_ucreti")
            self._onarim_bekleyen[h.id] = self._onarim_bekleyen.get(h.id, []) + [parti.no]
        self._kayit(h, "kabul", "etti", tur=o["tur"], muhatap=veren.id)

    # ── planlayıcı eki: isteyen bot (yalnız görünümden, S7) ──
    @staticmethod
    def hayat_plani(plan: List[dict], gorunum: dict) -> List[dict]:
        """Taban plan (ekmek, iş) üzerine boş çarşı turlarına: önce vadesi gelen borç, sonra gecikmiş alacak,
        sonra mesleğin işi. Her adım muhatabını taşır: yarın kimi bulmam lazım (Codex, K-0028)."""
        from .planlayici import acik_turlar
        carsi = acik_turlar(gorunum, "carsi")
        bos = [t for t in carsi if plan[t]["e"] == "bekle"]
        adimlar: List[dict] = []
        kese = gorunum["kese"]
        for y in sorted(gorunum.get("yukumlulukler", []), key=lambda y: (y["vade"], y["no"])):
            if y["ben_borclu"] and y["vade"] <= gorunum["gun"] + 1:
                if y["edim"] != "pul" or kese > 0:
                    adimlar.append({"e": "ode", "y": y["no"], "muhatap": y["karsi"]})
            elif not y["ben_borclu"] and y["vade"] <= gorunum["gun"] + 1:   # vadesinde hatırlatır, geçince ister
                adimlar.append({"e": "talep", "y": y["no"], "muhatap": y["karsi"]})
        m = gorunum.get("meslek")
        stok = gorunum.get("stok", {})
        for o in gorunum.get("oneriler", []):   # bot, girdisi yoksa siparişi; girdisi varsa onarımı kabul eder
            if m is not None and ((o["tur"] == "siparis" and stok.get(m["girdi"], 0) < m["girdi_birim"])
                                  or (o["tur"] == "onarim" and (stok.get(m["girdi"], 0) >= 1 or m["girdi_kaynak"] == "tezgah"))):
                adimlar.append({"e": "kabul", "oneri": o["no"], "muhatap": o["veren"]})
        siparis = next((y["karsi"] for y in gorunum.get("yukumlulukler", [])
                        if m is not None and y["ben_borclu"] and y["edim"] == m["cikti"]), None)
        if m is not None:
            if m["tip"] == "isleme":
                adimlar.append({"e": "tezgah_ac"})
                if m["girdi_kaynak"] == "tezgah" and stok.get(m["girdi"], 0) < m["kapasite"]:
                    al = {"e": "al", "mal": m["girdi"], "adet": m["kapasite"] - stok.get(m["girdi"], 0), "muhatap": siparis}
                    adimlar += [al, dict(al)]   # bulamazsa öğleden sonra bir daha bakar
                adimlar.append({"e": "uret", "muhatap": siparis})   # sipariş kimin içinse onun için
            elif m["tip"] == "ev_emegi":
                if stok.get(m["girdi"], 0) < m["kapasite"]:
                    adimlar.append({"e": "al", "mal": m["girdi"], "adet": m["kapasite"] - stok.get(m["girdi"], 0)})
                if stok.get(m["cikti"], 0):
                    adimlar.insert(0, {"e": "tezgah_ac"})
            elif m["tip"] == "dogal":
                if m["alet"] and stok.get(m["alet"] + "_yipranmis", 0):
                    adimlar.append({"e": "onarim_birak"})
                adimlar.insert(0, {"e": "tezgah_ac"})
            elif m["tip"] == "araci":
                adimlar += [{"e": "topla"}, {"e": "kulak_ver"}, {"e": "topla"}]   # sabah ve öğleden sonra
        adimlar.append({"e": "kulak_ver"})
        for t, a in zip(bos, adimlar):
            plan[t] = a
        if m is not None and m["tip"] == "ev_emegi" and carsi:
            son = max(carsi) + 1
            if son < len(plan):
                plan[son] = {"e": "git", "yer": "ev"}
        return plan

    def _hayat_ozeti(self) -> dict:
        return {"yukumluluk": [(y.no, y.borclu, y.alacakli, y.edim, y.kalan, y.durum) for y in self.yukumlulukler],
                "akislar": sorted((a, z.d) for a, z in self.akislar.items()),
                "emanet": sorted(self.emanetler.items()), "uretim": [(u.no, u.hane, u.bitis) for u in self.uretimler],
                "alet": sorted(self.alet_gun.items()), "oneri": [o["no"] for o in self.oneriler]}

    def hayat_kaydet(self) -> dict:
        return {"yukumlulukler": [asdict(y) for y in self.yukumlulukler],
                "emanetler": {str(k): v for k, v in self.emanetler.items()},
                "uretimler": [asdict(u) for u in self.uretimler], "uretim_sayac": self.uretim_sayac,
                "tezgah_durum": {str(k): v for k, v in self.tezgah_durum.items()},
                "alet_gun": {str(k): v for k, v in self.alet_gun.items()},
                "onarim_bekleyen": {str(k): v for k, v in self._onarim_bekleyen.items()},
                "hayat_haneleri": dict(self.hayat_haneleri), "oneriler": [dict(o) for o in self.oneriler],
                "oneri_sayac": self.oneri_sayac}

    def hayat_yukle(self, k: dict) -> None:
        self.yukumlulukler = [Yukumluluk(**y) for y in k["yukumlulukler"]]
        self.emanetler = {int(a): b for a, b in k["emanetler"].items()}
        self.uretimler = [Uretim(**u) for u in k["uretimler"]]
        self.uretim_sayac = k["uretim_sayac"]
        self.tezgah_durum = {int(a): b for a, b in k["tezgah_durum"].items()}
        self.alet_gun = {int(a): b for a, b in k["alet_gun"].items()}
        self._onarim_bekleyen = {int(a): b for a, b in k["onarim_bekleyen"].items()}
        self.hayat_haneleri = dict(k["hayat_haneleri"])
        self.oneriler = [dict(o) for o in k.get("oneriler", [])]
        self.oneri_sayac = k.get("oneri_sayac", 0)
        self._aciklar = [y for y in self.yukumlulukler if y.durum != "kapandi"]
        self._kanaat = {}
        for kim, liste in self.bilgiler.items():
            for b in liste:
                if b.konu in ("soz_tuttu", "soz_bozdu"):
                    s = self._kanaat.setdefault((kim, int(str(b.deger).split(":")[0])), [0, 0])
                    s[0 if b.konu == "soz_tuttu" else 1] += 1
