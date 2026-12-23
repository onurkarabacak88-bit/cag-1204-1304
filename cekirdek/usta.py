"""Dükkân sahibinin işi (K-0032): fiyat, gramaj, un, odun, pişirme, eve ayırma. Dünyaya karışım (mixin) olarak girer.

Kalem kalem devralma: dükkânın her kalemi (KALEMLER) ya OLAĞAN düzende yürür ya da sahibinindir.
  · Sahibi bir kalem için komut verince o kalem onun olur ve "olağan" diyene kadar onda kalır.
  · Fiyat ve gramaj bir kez konunca sürer. Un, odun, pişirme ve eve ayırma her günün emridir: kalem sahibindeyse ve
    o gün emir yoksa o iş YAPILMAZ. Hiçbir şey yapmamak da bir karardır; sonucunu dükkân yaşar.
  · Botun da oyuncunun da yolu aynıdır (M5): olağan düzen bir varsayılandır, ayrı bir oyuncu dalı değildir.
Sabah sırası: kararlar → fiyat → un alımı (depoya) → pişirme (depodan) → odun. Un partisi yaşıyla durur ve bozulur.
"""
from __future__ import annotations

from typing import Dict, List

from . import piyasa
from .eylemler import KARARLAR
from .parametreler import BINDE

KOY = "koy"
GUNLUK_KALEM = {"un_al": "un", "odun_al": "odun", "pisir": "pisir", "eve_ayir": "ev"}   # karar → dükkân kalemi
KALICI_KALEM = {"fiyat": "fiyat_binde", "gramaj": "gramaj"}


class UstaMixin:
    # ── kararlar (sabah, tur harcamaz) ──
    def _kararlari_al(self, h, liste: List[dict]) -> List[dict]:
        """Günün niyetinden kararları ayırır ve uygular; geriye turluk adımlar kalır."""
        for n in liste:
            if n["e"] in KARARLAR:
                getattr(self, f"_k_{n['e']}")(h, n)
        return [n for n in liste if n["e"] not in KARARLAR]

    def _dukkan_durumu(self, h, mal: str = None):
        """Hanenin sattığı malın fiyat durumu ve malın adı; satıcı değilse (None, None)."""
        m = self.katalog_meslegi(h)
        for ad, durum in (("ekmek", h.firin), ("un", h.degirmen), ("katik", h.bakkal),
                          (m.cikti if m else None, self.tezgah_durum.get(h.id))):
            if durum is not None and ad and mal in (None, ad):
                return durum, ad
        return None, None

    def _gecici(self, durum: dict, kalem: str, n: dict) -> None:
        """Botun sıkışınca verdiği karar geçicidir: sıkışıklığı geçince yalnız onu geri alır, başka kararın üstüne yazmaz."""
        kalan = [x for x in durum.get("gecici", ()) if x != kalem] + ([kalem] if n.get("gecici") else [])
        if kalan:
            durum["gecici"] = kalan
        else:
            durum.pop("gecici", None)

    def _k_fiyat(self, h, n: dict) -> None:
        durum, mal = self._dukkan_durumu(h, n.get("mal"))
        if durum is None:
            return self._kayit(h, "fiyat", "olmadi", neden="bu malı satan bir dükkânın yok")
        self._gecici(durum, "fiyat", n)
        if n.get("pul") is None:
            durum.pop("sahibi", None)
            return self._kayit(h, "fiyat", "olagan", mal=mal)
        durum["sahibi"] = max(1, n["pul"]) * BINDE
        self._kayit(h, "fiyat", "kondu", mal=mal, pul=max(1, n["pul"]))

    def _k_gramaj(self, h, n: dict) -> None:
        if h.firin is None:
            return self._kayit(h, "gramaj", "olmadi", neden="fırının yok")
        self._gecici(h.firin, "gramaj", n)
        if n.get("binde") is None:
            h.firin.pop("gramaj", None)
            return self._kayit(h, "gramaj", "olagan")
        h.firin["gramaj"] = min(BINDE, max(self.p.gramaj_alt_binde, n["binde"]))
        self._kayit(h, "gramaj", "kondu", binde=h.firin["gramaj"])

    def _k_karistir(self, h, n: dict) -> None:
        if h.firin is None:
            return self._kayit(h, "karistir", "olmadi", neden="fırının yok")
        self._gecici(h.firin, "karistir", n)
        if not n.get("binde"):
            h.firin.pop("karisim", None)
            h.firin.pop("karisim_acik", None)
            return self._kayit(h, "karistir", "olagan")
        h.firin["karisim"] = min(self.p.karisim_ust_binde, n["binde"])
        h.firin["karisim_acik"] = bool(n.get("acik"))
        self._kayit(h, "karistir", "kondu", binde=h.firin["karisim"], acik=h.firin["karisim_acik"])

    def _gunluk_karar(self, h, n: dict) -> None:
        e, kalem = n["e"], GUNLUK_KALEM[n["e"]]
        if h.firin is None:
            return self._kayit(h, e, "olmadi", neden="fırının yok")
        devir = h.firin.setdefault("devir", [])
        if n.get("adet") is None:
            if kalem in devir:
                devir.remove(kalem)
            return self._kayit(h, e, "olagan")
        if kalem not in devir:
            devir.append(kalem)
        self._emirler.setdefault(h.id, {})[kalem] = max(0, n["adet"])

    _k_un_al = _k_odun_al = _k_pisir = _k_eve_ayir = _gunluk_karar

    def _emir(self, f, kalem: str, olagan: int) -> int:
        """Kalem olağan düzendeyse kuralın sayısı, sahibindeyse bugünkü emri (emir yoksa 0)."""
        if kalem not in f.firin.get("devir", ()):
            return olagan
        return self._emirler.get(f.id, {}).get(kalem, 0)

    # ── fırının sabahı ──
    def un_stogu(self, f) -> int:
        return sum(x.miktar for x in self.mal.tek_sahipli(f.hesap, "un"))

    def _un_bozulur(self, f, g: int, an: int) -> None:
        bozulan = 0
        for x in list(self.mal.tek_sahipli(f.hesap, "un")):
            if g - x.gun >= self.p.un_omur_gun:
                bozulan += self.mal.kayip(x.no, x.miktar, "un_bozuldu", g, an)
        if bozulan:
            self._kayit(f, "firin", "un_bozuldu", adet=bozulan)

    def _un_al(self, f, d, degirmenler: List, hedef: int, koy: int, g: int, an: int) -> int:
        """Un ve buğday tek işlemde (D4). Değirmenci buğdayı kendi sermayesiyle alır (defter mahsup yapmaz);
        alıştığı değirmenin sermayesi yetmezse fırın kalanını öbür değirmenlerden alır."""
        toplam = 0
        sira = [d] + sorted((x for x in degirmenler if x.id != d.id), key=lambda x: (x.degirmen["fiyat_binde"], x.id))
        for dg in sira:
            un_pul = piyasa.pul(dg.degirmen["fiyat_binde"])
            adet = min(hedef - toplam, self.defter.bakiye[f.hesap] // un_pul, self.defter.bakiye[dg.hesap] // koy,
                       self.p.degirmen_gunluk - dg.degirmen["bugun"]["satildi"])   # K-0038: taşın günlük gücü
            if adet <= 0:
                continue
            if self.koy_yolu_acik() and self.defter.islem([(f.hesap, dg.hesap, adet * un_pul), (dg.hesap, KOY, adet * koy)],
                                                          "un_bugday", g, an, f"{adet} somunluk"):
                bugday = self.mal.uret({dg.hesap: BINDE}, "bugday", adet, "un_bugday", g, an)   # köyden, bedeli dışarı
                un = self.mal.donustur([(bugday, adet)], "un", adet, "ogutme", g, an)
                self.mal.bol(un, adet, {f.hesap: BINDE}, "un_bugday", g, an)
                toplam += adet
                dg.degirmen["bugun"]["satildi"] += adet
                dg.degirmen["bugun"]["pisirildi"] += adet
                if un_pul < koy:
                    self.saat.yaz("maliyet_alti", dg.id, fiyat=dg.degirmen["fiyat_binde"], maliyet=koy * BINDE,
                                  gerekce="narh" if self.narh else "nakit_sikisikligi")
            if toplam >= hedef:
                break
        return toplam

    def _gramaj(self, f) -> int:
        """Ustanın kestiği somunun ağırlığı: sahibi (insan ya da bot) koyduysa onunki, yoksa ölçülü. Olağan düzen hile yapmaz (K-0037)."""
        return f.firin.get("gramaj") or BINDE

    def _karisim(self, f) -> int:
        return f.firin.get("karisim") or 0

    def _arpa_al(self, f, lazim: int, g: int, an: int) -> None:
        """Karışım payı kadar arpa unu köyden alınır; yol kapalıysa ya da para yoksa has undan pişer."""
        eldeki = sum(x.miktar for x in self.mal.tek_sahipli(f.hesap, "arpa_unu"))
        q = min(lazim - eldeki, self.defter.bakiye[f.hesap] // self.p.arpa_unu_fiyat)
        if q > 0 and self.koy_yolu_acik() and self.defter.aktar(f.hesap, KOY, q * self.p.arpa_unu_fiyat, "arpa_alim", g, an):
            self.mal.uret({f.hesap: BINDE}, "arpa_unu", q, "arpa_alim", g, an)

    def _girdi_topla(self, f, mal: str, lazim: int, girdi: list) -> int:
        """Eski partiden başlayarak lazim kadar girdi seçer; bulunan miktarı döner."""
        bulunan = 0
        for x in self.mal.tek_sahipli(f.hesap, mal):
            q = min(lazim - bulunan, x.miktar)
            if q > 0:
                girdi.append((x.no, q))
                bulunan += q
        return bulunan

    def _pisir(self, f, istek: int, g: int, an: int) -> int:
        """Depodaki un kadar somun. Hafif somun aynı undan daha çok çıkar; ağırlık malın üstünde kalır."""
        gramaj = self._gramaj(f)
        arpa = sum(x.miktar for x in self.mal.tek_sahipli(f.hesap, "arpa_unu"))
        arpa = min(arpa, -(-istek * gramaj // BINDE) * self._karisim(f) // BINDE)
        somun = min(istek, (self.un_stogu(f) + arpa) * BINDE // gramaj)
        lazim, girdi = -(-somun * gramaj // BINDE), []
        katilan = self._girdi_topla(f, "arpa_unu", min(arpa, lazim), girdi)
        self._girdi_topla(f, "un", lazim - katilan, girdi)
        if somun <= 0 or not girdi:
            return 0
        sapma = self._hamur_payi(g < f.firin.get("acemi", 0))
        f.firin["tezgah"] = self.mal.donustur(girdi, "ekmek", somun, "pisirme", g, an, gramaj - sapma, f.id,
                                               katilan * BINDE // lazim)
        return somun

    def _hamur_payi(self, acemi: bool = False) -> int:
        """Doğal eksik: her hamurda biraz, arada bir hamurun ya da terazinin şaştığı günde çok. Niyet değil, iş kazasıdır."""
        p, z = self.p, self.akis("hamur")
        if not p.hamur_sapma_binde:
            return 0
        sapma = z.aralik(0, p.hamur_sapma_binde)
        return p.kotu_hamur_sapma if z() * BINDE < (p.acemi_hamur_binde if acemi else p.kotu_hamur_binde) else sapma

    def _yakit(self, f, somun: int, g: int, an: int) -> None:
        """Fırın odunu önce kendi stoğundan, sonra hamallardan, kalanını köyden alır ve yakar (K-0012: odun şehrin içinde)."""
        lazim = -(-somun * self.p.odun_somun_binde // BINDE)
        ek = self._emir(f, "odun", 0)
        eksik = self._odun_al(f, max(0, lazim - self._odun_stogu(f)) + ek, g, an)
        for x in list(self.mal.tek_sahipli(f.hesap, "odun")):
            lazim -= self.mal.tuket(x.no, min(lazim, x.miktar), "yakit", g, an)
        if eksik > 0:
            self.saat.yaz("yakitsiz", f.id, eksik=eksik)

    def _odun_al(self, f, lazim: int, g: int, an: int) -> int:
        """Alınamayan yükü döner."""
        p = self.p
        for h in self.akis("yakit").karistir([x for x in self.haneler if x.id != f.id]):
            for x in list(self.mal.tek_sahipli(h.hesap, "odun")):
                q = min(lazim, x.miktar, self.defter.bakiye[f.hesap] // p.odun_geliri)
                if q > 0 and self._odun_satisi(h, f, x.no, q, g, an):
                    lazim -= q
            if lazim <= 0:
                break
        q = min(lazim, self.defter.bakiye[f.hesap] // p.odun_koy_fiyat)
        if q > 0 and self.koy_yolu_acik() and self.defter.aktar(f.hesap, KOY, q * p.odun_koy_fiyat, "odun_alim", g, an):
            self.mal.uret({f.hesap: BINDE}, "odun", q, "odun_alim", g, an)
        return lazim - q

    def _odun_satisi(self, h, f, parti: int, q: int, g: int, an: int) -> int:
        from .ticaret import satis
        return satis(self.defter, self.mal, h.hesap, f.hesap, parti, q, self.p.odun_geliri, g, an, "odun_satisi")

    def _firin_sabahi(self, f, degirmenler: List, koy: int, g: int, an: int) -> None:
        p = self.p
        kalan = self.tezgah(f)
        if kalan > 0:  # K-0019: dünkü tezgâh ekmeği atılmaz; bayatlar, fırıncının evine kalır (önce o yenir)
            self._kayit(f, "firin", "bayat_eve", adet=kalan)
        f.firin["tezgah"] = None
        self._un_bozulur(f, g, an)
        d = self._satici_sec(f, "un", [(x, x.degirmen) for x in degirmenler], kayit=True) if degirmenler else None
        un_binde = d.degirmen["fiyat_binde"] if d else koy * BINDE   # K-0036: şehirde değirmen kalmadıysa yalnız depodaki un pişer
        maliyet = un_binde + p.odun_geliri * p.odun_somun_binde   # yenileme maliyeti: un + odun (Codex)
        self._fiyat_guncelle(f, f.firin, maliyet, "ekmek")
        f.firin["sabah_gecmisi"] = (f.firin["sabah_gecmisi"] + [[g, f.firin["fiyat_binde"]]])[-p.narh_suresi:]
        # G11 (K-0024, Fable 2.2): fırıncı talebi kendi satış geçmişinden bilir; geçmiş yoksa (açılış) önceki yıllardan
        # tanıdığı müdavimlerinin ihtiyacından. Başkalarının bugünkü tercihini okumaz.
        pay = (max(x["satildi"] + x["mal_kalmadi"] for x in f.firin["gecmis"]) if f.firin["gecmis"] else
               sum(self.ihtiyac(h) for h in self.haneler if (h.tercih.get("ekmek") == f.id and not h.firin) or h.id == f.id))
        hedef = piyasa.pisirilecek(f.firin["gecmis"], pay, p) + (self.ihtiyac(f) if f.firin["gecmis"] else 0)   # Fable: kendi sofrası satışa sayılmaz
        if g - f.firin.get("devir_gun", -p.acilis_gun) < p.acilis_gun:   # K-0036: yeni usta müşterisini daha tanımıyor
            hedef = max(hedef, p.acilis_somun)
        istek = self._emir(f, "pisir", hedef)
        un_lazim = -(-istek * self._gramaj(f) // BINDE)
        arpa = un_lazim * self._karisim(f) // BINDE
        if arpa:
            self._arpa_al(f, arpa, g, an)
        alinacak = min(self._emir(f, "un", max(0, un_lazim - arpa - self.un_stogu(f))), max(0, p.un_depo - self.un_stogu(f)))
        alinan = self._un_al(f, d, degirmenler, alinacak, koy, g, an) if alinacak > 0 and d else 0
        if "un" in f.firin.get("devir", ()):
            self._kayit(f, "un_al", "aldi", adet=alinan, istenen=self._emir(f, "un", 0), depo=self.un_stogu(f))
            if "pisir" not in f.firin["devir"]:
                istek = min(istek, self.un_stogu(f) * BINDE // self._gramaj(f))
        somun = self._pisir(f, istek, g, an)
        if somun:
            f.firin["bugun"]["pisirildi"] = somun
            f.firin["pisiremedi"] = 0
            self._yakit(f, somun, g, an)
            self._kayit(f, "firin", "pisirdi", adet=somun)
        elif "pisir" in f.firin.get("devir", ()):
            self._kayit(f, "firin", "yakmadi", un=self.un_stogu(f))

    def _girdi_alamiyor(self, f) -> bool:
        """İflas sayacı yalnız girdi alamayanda işler (K-0032 madde 8): depoda unu olan ya da kesesi yeten kendi
        isteğiyle pişirmiyordur; dükkânı müşterisini kaybeder ama o yüzden kapanmaz."""
        if not any(x.degirmen for x in self.haneler):
            return False   # K-0036: değirmensiz günün suçu fırıncının değildir
        if "pisir" not in f.firin.get("devir", ()):
            return True
        return not self.un_stogu(f) and self.defter.bakiye[f.hesap] < self.p.un_fiyat

    def dukkan_gorunumu(self, h) -> Dict[str, object]:
        """Ustanın kendi hafızası (K-0032 madde 2): yalnız kendi alışı, satışı, deposu. Öneri fiyatı ve şehir ortalaması yok."""
        durum, mal = self._dukkan_durumu(h)
        if durum is None:
            return {}
        dun = durum["gecmis"][-1] if durum["gecmis"] else None
        g = {"mal": mal, "fiyat": piyasa.pul(durum["fiyat_binde"]), "fiyat_bende": "sahibi" in durum, "gecici": list(durum.get("gecici", ())), "dun": dun}
        if h.firin is not None:
            alis = [x for x in self.defter.hareketler[-BINDE:] if x.kaynak == h.hesap and x.tur == "un_bugday"]
            g.update(un=self.un_stogu(h), odun=self._odun_stogu(h), devir=list(h.firin.get("devir", ())),
                     gramaj=h.firin.get("gramaj"), karisim=h.firin.get("karisim"), un_somun=1, somun_odun=BINDE // max(1, self.p.odun_somun_binde),
                     son_un=[alis[-1].pul, int(alis[-1].aciklama.split()[0])] if alis else None)
        return g
