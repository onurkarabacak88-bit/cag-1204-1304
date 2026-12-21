"""Kış ölçümü (IS_SIRASI madde 2, K-0014 ve K-0015). Dört kol, aynı tohumlar, 10 yıl.

  A mevcut      çekirdek olduğu gibi
  B ikinci      kalabalık hamal hanesinde ikinci kazanç: evde ip eğirilir, köye satılır (Claude: tek kazanç sahibi)
  C veresiye    fırıncı tanıdığı müdavime ekmek parasını veresiye verir, kese düzelince geri alır (Fable; DENEYSEL:
                yükümlülük motoru yok, borç yalnız bu dosyada tutulur; Codex'in uyarısı)
  D ihtiyat     hamal sıcak aylarda kesesi hedefin altındaysa katık almaz, kışa para ayırır (Codex)

Sayılar deneme içindir, sicile girmez (S5). Çalıştır:  python3 deneme/kis_olcumu.py [tohum_sayisi] [yil]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cekirdek import Dunya                      # noqa: E402
from cekirdek.dunya import KOY                  # noqa: E402
from cekirdek.parametreler import BINDE, GUN_SAAT   # noqa: E402
from cekirdek import piyasa                     # noqa: E402

KALABALIK = 5          # bu kadar ve üstü boğazlı hane "kalabalık"; ikinci kazanç burada
IP_FIYAT = 40          # pul, bir günlük eğrilmiş ip (yarım gündelikten az; tahmin, doğrulanmadı)
VERESIYE_GUN = 3       # fırıncı en çok bu kadar günlük ekmek parasını veresiye verir
IHTIYAT_GUN = 60       # hamalın kışa ayırmak istediği ekmek parası (gün)
KIS_AYLARI = (12, 1, 2, 3)


class B_Ikinci(Dunya):
    def gun_isle(self):
        super().gun_isle()
        g = self.saat.gun - 1
        for h in self.haneler:   # akşam evde eğrilen ip ertesi sabah köye satılır (para gün sonunda gelir, D6)
            if self.meslek(h) == "hamal" and h.kisi >= KALABALIK and self.defter.bakiye[KOY] >= IP_FIYAT:
                self.defter.aktar(KOY, h.hesap, IP_FIYAT, "ip_satisi", g, self.p.eve_donus_saati)


class C_Veresiye(Dunya):
    def __post_init__(self):
        super().__post_init__()
        self.veresiye = {}   # (hane, fırın) -> pul

    def _alisveris(self, h, an):
        g = self.saat.gun
        f = next((x for x in self.haneler if x.id == h.tercih.get("ekmek") and x.firin and x.id != h.id), None)
        eksik = self.ihtiyac(h) - self.ev_ekmegi(h)
        if f is not None and eksik > 0 and f.id in self.teklifler:
            fiyat = self.teklifler[f.id].fiyat
            lazim = eksik * fiyat - self.defter.bakiye[h.hesap]
            borc = self.veresiye.get((h.id, f.id), 0)
            sinir = VERESIYE_GUN * self.ihtiyac(h) * fiyat
            if lazim > 0 and borc + lazim <= sinir and self.defter.bakiye[f.hesap] >= lazim:
                self.defter.aktar(f.hesap, h.hesap, lazim, "veresiye", g, an)
                self.veresiye[(h.id, f.id)] = borc + lazim
        super()._alisveris(h, an)

    def gun_isle(self):
        super().gun_isle()
        g = self.saat.gun - 1
        for (hid, fid), borc in list(self.veresiye.items()):
            h, f = self.haneler[hid], self.haneler[fid]
            fazla = self.defter.bakiye[h.hesap] - 2 * self.ihtiyac(h) * piyasa.pul(self.p.ekmek_fiyat * BINDE)
            q = min(borc, max(0, fazla))
            if q > 0:
                self.defter.aktar(h.hesap, f.hesap, q, "veresiye_odeme", g, self.p.eve_donus_saati)
                self.veresiye[(hid, fid)] = borc - q
            if self.veresiye[(hid, fid)] == 0:
                del self.veresiye[(hid, fid)]


class D_Ihtiyat(Dunya):
    def katik_ihtiyac(self, h):
        p = self.p
        sicak = p.sicak_ay_bas <= self.ay() <= p.sicak_ay_son
        hedef = IHTIYAT_GUN * self.ihtiyac(h) * piyasa.pul(p.ekmek_fiyat * BINDE)
        if self.meslek(h) == "hamal" and sicak and self.defter.bakiye[h.hesap] < hedef:
            return 0
        return super().katik_ihtiyac(h)


class E_IpZanaata(Dunya):
    """B'nin gerçekçi hali: kalabalık hanede akşam ip eğrilir (ham mal); dokumacı ham malını önce şehirdeki
    evlerden ham_fiyat'a alır, bulamazsa köyden. Alıcı sınırlıdır: talep zanaatın üretimi kadar."""
    ESIK = KALABALIK

    def gun_isle(self):
        super().gun_isle()
        g = self.saat.gun - 1
        for h in self.haneler:
            stok = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "ham"))
            if h.tur not in ("zanaat", "zengin") and h.kisi >= self.ESIK and stok < 5:
                self.mal.uret({h.hesap: BINDE}, "ham", 1, "ip_egirme", g, self.p.eve_donus_saati)

    def _zamanli_is(self, is_adi, g, an):
        if is_adi == "ham_alim":
            from cekirdek.ticaret import satis
            p = self.p
            for h in self.haneler:
                if h.tur not in ("zanaat", "zengin") or self.zar() >= p.zanaat_uretim:
                    continue
                mal_adi = self._urun(h)
                stok = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, mal_adi))
                ham = sum(x.miktar for x in self.mal.tek_sahipli(h.hesap, "ham"))
                if stok + ham >= p.zanaat_stok_siniri or self.defter.bakiye[h.hesap] < p.ham_fiyat:
                    continue
                satici = next((x for x in self.zar.karistir(list(self.haneler)) if x.tur not in ("zanaat", "zengin")
                               and self.mal.tek_sahipli(x.hesap, "ham")), None)
                if satici is not None:
                    parti = self.mal.tek_sahipli(satici.hesap, "ham")[0].no
                    satis(self.defter, self.mal, satici.hesap, h.hesap, parti, 1, p.ham_fiyat, g, an, "ip_satisi")
                elif self.defter.aktar(h.hesap, KOY, p.ham_fiyat, "ham_alim", g, an):
                    self.mal.uret({h.hesap: BINDE}, "ham", 1, "ham_alim", g, an)
            return
        super()._zamanli_is(is_adi, g, an)


class E2_IpHerEv(E_IpZanaata):
    ESIK = 3


KOLLAR = {"A mevcut": Dunya, "B ikinci kazanç": B_Ikinci, "C veresiye": C_Veresiye, "D ihtiyat": D_Ihtiyat,
          "E ip zanaata": E_IpZanaata, "F ip her evde (3+)": E2_IpHerEv}


def olc(sinif, tohum, yil):
    d = sinif(tohum)
    d.calistir(365 * yil)
    hamal = {h.id: h for h in d.haneler if h.tur == "hamal"}
    kis = {"kucuk": [0, 0], "buyuk": [0, 0]}   # [aç hane-gün, hane-gün]
    for o in d.saat.gunluk:
        if o.tur == "aclik" and o.aktor in hamal and o.gun >= 365 and d.ay_of(o.gun) in KIS_AYLARI:
            kis["buyuk" if hamal[o.aktor].kisi >= KALABALIK else "kucuk"][0] += 1
    kis_gun = sum(1 for g in range(365, 365 * yil) if d.ay_of(g) in KIS_AYLARI)
    for h in hamal.values():
        kis["buyuk" if h.kisi >= KALABALIK else "kucuk"][1] += kis_gun
    toplam_aclik = sum(1 for o in d.saat.gunluk if o.tur == "aclik" and o.gun >= 365) / (len(d.haneler) * 365 * (yil - 1))
    return {
        "kis_kucuk": kis["kucuk"][0] / max(1, kis["kucuk"][1]),
        "kis_buyuk": kis["buyuk"][0] / max(1, kis["buyuk"][1]),
        "aclik": toplam_aclik,
        "haksiz": d.haksiz_aclik(),
        "sehir": piyasa.sehir_kesesi(d) // 100,
        "koy": d.defter.bakiye[KOY] // 100,
        "sapma": d.defter.denetle(d.baslangic),
        "acik_veresiye": sum(getattr(d, "veresiye", {}).values()) // 100,
    }


def _ay_of(self, gun):
    return (self.p.baslangic_ayi - 1 + gun // 30) % 12 + 1


Dunya.ay_of = _ay_of


if __name__ == "__main__":
    tohumlar = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    yil = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    kol = sys.argv[3] if len(sys.argv) > 3 else None
    for ad, sinif in KOLLAR.items():
        if kol and not ad.startswith(kol):
            continue
        sonuc = [olc(sinif, t, yil) for t in range(tohumlar)]
        ort = {k: sum(s[k] for s in sonuc) / len(sonuc) for k in sonuc[0]}
        print(f"{ad:16s} kış açlığı küçük {ort['kis_kucuk']:.3f} büyük {ort['kis_buyuk']:.3f} | toplam açlık {ort['aclik']:.3f}"
              f" | haksız {ort['haksiz']:.0f} | şehir {ort['sehir']:.0f} G köy {ort['koy']:.0f} G | sapma {ort['sapma']:.0f}"
              f" | açık veresiye {ort['acik_veresiye']:.0f} G", flush=True)
