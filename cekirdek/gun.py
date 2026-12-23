"""Günün akışı (K-0038): `gun_isle` yalnız sırayı söyler, her alanın işi kendi işlevindedir.

Bir alanı denetlemek için o alanın dosyasına ve buradaki işlevine bakmak yeter:
fiyat ve dükkân → piyasa.py, usta.py, kiraci.py · makam → carsi_duzeni.py · hayatlar → hayat.py · para → defter.py · mal → mal.py.
"""
from __future__ import annotations

from typing import Dict, List, Tuple

from . import piyasa, planlayici
from .hayat import KOY
from .mekan import YERLER, acik_saatler, konum, yapabilir_mi
from .parametreler import BINDE, GUN_SAAT


class GunMixin:
    def gun_isle(self) -> None:
        """Günün sırası. Her satır bir alanın işidir; alanın içi kendi işlevindedir."""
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
        self._emirler: Dict[int, dict] = {}

        listeler: Dict[int, List[dict]] = {h.id: self._kararlari_al(h, self.niyetler[(g, h.id)])   # K-0032: kararlar fırından önce
                                           for h in self.haneler if (g, h.id) in self.niyetler}
        self._piyasa_sabahi(g, firinlar, degirmenler)
        firinlar = [h for h in self.haneler if h.firin]
        ort = piyasa.ortalama([f.firin["fiyat_binde"] for f in firinlar])
        self.fiyat_gecmisi.append((g, ort))
        self._bakkal_sabahi(g)

        # D6 (K-0017): gün içindeki işler kendi anında, turların arasında yürür; sonucu anından önce kullanılmaz
        self._kervan_gidis_gelis(g)
        self._hayat_sabah(g)   # K-0028: vadeler, biten işler, köyden girdi, köylünün getirdiği
        self._carsi_sabah(g)   # K-0033: dosya süreleri, emanetteki cezalar, temsilci ve sultanın haberleri
        zamanli = sorted([(p.ham_alim_saati, "ham_alim"), (p.isleme_saati, "isleme"), (p.isleme_saati, "dis_alim")],
                         key=lambda x: x[0])

        for h in self.haneler:  # niyet kimden gelirse gelsin aynı yol: dışarıdan verilmişse o, yoksa planlayıcı (M5)
            if h.id not in listeler:
                listeler[h.id] = self._kararlari_al(h, self.bot_niyeti(h))

        self._turlari_isle(g, listeler, zamanli, firinlar)
        for an, is_adi in zamanli:   # turlardan sonraya kalan işler, sofradan önce
            self.saat.saat = an
            self._zamanli_is(is_adi, g, an)

        self._sofra_aksami(g, firinlar)
        self._ev_emegi_aksami(g)
        self._hayat_aksam(g)   # K-0028: emanet iadesi, ev emeği bakımdan artan saatle
        self._carsi_aksam(g)   # K-0033: çarşı harcı, kadının günlüğü
        for h in self.haneler:   # K-0025: hane kendi kesesinin gidişini bilir
            h.kese_izi = (h.kese_izi + [self.defter.bakiye[h.hesap]])[-self.p.gecim_bakis_gun:]
        self._gun_sonu_piyasa()
        self.saat.gun += 1
        self.saat.saat = p.gun_basi

    # ── alanlar ──
    def _piyasa_sabahi(self, g: int, firinlar: list, degirmenler: list) -> None:
        """Narh, değirmen ve fırın sabahı; girdi alamayan dükkânın kapanışı."""
        p = self.p
        # ── sabah piyasası (K-0011): muhtesip, değirmen, fırın, bakkal kendi fiyatına karar verir ──
        fs = p.firin_saati
        koy = self.koy_bugday()
        self._narh_sabahi(g, koy, firinlar, degirmenler)
        for d in degirmenler:
            self._fiyat_guncelle(d, d.degirmen, koy * BINDE, "un")
        for f in firinlar:
            self._firin_sabahi(f, degirmenler, koy, g, fs)
        for f in firinlar:   # girdi alamayan fırın iflas eder: dükkân kapanır, hane gündelikçiliğe düşer (düşüş yolu)
            if not f.firin["bugun"]["pisirildi"] and self._girdi_alamiyor(f):
                f.firin["pisiremedi"] = f.firin.get("pisiremedi", 0) + 1
                if f.firin["pisiremedi"] >= p.iflas_gun and self._kapanabilir("firin"):
                    self._iflas(f, "firin")
        for dg in degirmenler:   # K-0012: un satamayan ve buğday alamayan değirmen de kapanır (aynı düşüş yolu)
            if dg.degirmen["bugun"]["satildi"] or self.defter.bakiye[dg.hesap] >= koy * p.acilis_somun:   # K-0038
                dg.degirmen["satamadi"] = 0
                continue
            dg.degirmen["satamadi"] = dg.degirmen.get("satamadi", 0) + 1
            if dg.degirmen["satamadi"] >= p.iflas_gun and self._kapanabilir("degirmen"):
                self._iflas(dg, "degirmen")

    def _bakkal_sabahi(self, g: int) -> None:
        """Bakkalın fiyatı ve köyden katık alışı."""
        p = self.p
        bakkallar = [h for h in self.haneler if h.bakkal]
        for b in bakkallar:   # bakkal katığı köyden toptan alır, çarşıda perakende satar
            self._fiyat_guncelle(b, b.bakkal, p.katik_toptan * BINDE, "katik")
            b.bakkal["tezgah"] = [n for n in b.bakkal["tezgah"] if n in self.mal.partiler]
            pay = (max(x["satildi"] + x["mal_kalmadi"] for x in b.bakkal["gecmis"]) if b.bakkal["gecmis"] else   # G11 (K-0024)
                   sum(self.katik_ihtiyac(h) for h in self.haneler if h.tercih.get("katik") == b.id or h.id == b.id))
            istek = max(0, piyasa.pisirilecek(b.bakkal["gecmis"], pay, p) - self.katik_stogu(b))
            adet = min(istek, self.defter.bakiye[b.hesap] // p.katik_toptan)
            if adet > 0 and self.koy_yolu_acik() and self.defter.aktar(b.hesap, KOY, adet * p.katik_toptan, "katik_alim", g, p.firin_saati):
                b.bakkal["tezgah"].append(self.mal.uret({b.hesap: BINDE}, "katik", adet, "katik_alim", g, p.firin_saati))
            b.bakkal["bugun"]["pisirildi"] = self.katik_stogu(b)

    def _turlari_isle(self, g: int, listeler: dict, zamanli: list, firinlar: list) -> None:
        """Günün turları: niyetler sırayla uygulanır, saati gelen iş aralarında yürür."""
        p = self.p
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
            sira = self.akis("sira").karistir(list(range(len(self.haneler))))
            # K-0010: önce tezgâhlar kurulur; K-0012: sonra müşteriler, en son dükkâncılar (müşterisine baktıktan sonra
            # kendi alışverişini yapar; yoksa aynı turda eline geçen para sofrada boşa kalır)
            kese_sonra: Dict[int, int] = {}
            for evre in ("kurulum", "musteri", "dukkanci"):
                for i in sira:
                    h = self.haneler[i]
                    if tur >= len(listeler[h.id]):
                        continue
                    adim = listeler[h.id][tur]
                    bu = "kurulum" if adim["e"] == "firin_isle" or (h.firin and adim["e"] == "tezgah_ac") else ("dukkanci" if (h.firin or h.bakkal) else "musteri")
                    if bu == evre and h.id not in kese_sonra:   # bu turda dükkân tutan sınıf değiştirir, ikinci kez oynamaz (K-0036)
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
                        if x.tur not in ("zanaat", "zengin") and not self.bilir(dok.id, "ip_egirir", x.id) and self.emek_arzi(x) > 1:
                            self._ogren(dok.id, "ip_egirir", x.id, "gordu", self.an())
            for h, _ in self._isci_pazari():
                bos = [j for j in range(tur + 1, len(listeler[h.id])) if listeler[h.id][j]["e"] in planlayici.SERBEST]
                for j, adim in zip(bos, planlayici.yedek(h.id, self.gorunum(h))):   # yedek boş turlara yazılır, eklenmez
                    listeler[h.id][j] = adim

        if self._tutulan:   # çarşı turu yoksa ya da iş bitmeden kapandıysa gündelik sofradan önce, iş bitince ödenir
            self.saat.saat = max(self.saat.saat, p.isleme_saati)
            self._gundelik_ode()

    def _sofra_aksami(self, g: int, firinlar: list) -> None:
        """Küf ayıklanır, sofra kurulur, açlık yazılır, hane eve döner."""
        p = self.p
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
            yenen, tok = self._sofra(h, g)   # K-0033: hafif somun az doyurur; hane nedenini bilmez
            if tok < self.ihtiyac(h):
                h.aclik += 1
                ucuz = min((self.teklifler[f.id].fiyat if f.id in self.teklifler else piyasa.pul(f.firin["fiyat_binde"])
                            for f in firinlar if self.tezgah(f) > 0), default=None)
                erisir = YERLER[konum(self.mekan, h.id)] or not self.mekan.kapilar_kapali
                haksiz = ucuz is not None and self.defter.bakiye[h.hesap] - self._gec_gelen(h, g) >= ucuz and erisir
                self.saat.yaz("aclik", h.id, eksik=self.ihtiyac(h) - tok, haksiz=haksiz and yenen < self.ihtiyac(h))
            else:
                h.aclik = 0
            self._katik_sofrasi(h, g)
            if yapabilir_mi(self.mekan, h.id, "git", p.eve_donus_saati, yer="ev")[0]:
                self.mekan.tasi(h.id, "ev")

            else:
                self._kayit(h, "git", "disarida_kaldi", neden="kapılar kapalı")

    def _ev_emegi_aksami(self, g: int) -> None:
        """Akşam evde ip eğirme (köyden yünle)."""
        p = self.p
        for h in self.haneler:   # K-0022: akşam evde ip eğrilir (sofradan sonra, D6)
            if (self.ev_emegi_ister(h) and h.tur not in ("zanaat", "zengin") and konum(self.mekan, h.id) == "ev"
                    and sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "ham")) < p.ev_emegi_stok
                    and self.defter.bakiye[h.hesap] >= p.yun_fiyat
                    and self.koy_yolu_acik()
                    and self.defter.aktar(h.hesap, KOY, p.yun_fiyat, "yun_alim", g, p.eve_donus_saati)):
                yun = self.mal.uret({h.hesap: BINDE}, "yun", 1, "yun_alim", g, p.eve_donus_saati)   # Fable: ip yoktan olmaz
                self.mal.donustur([(yun, 1)], "ham", 1, "ip_egirme", g, p.eve_donus_saati)
