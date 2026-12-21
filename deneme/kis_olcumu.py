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
            if self.meslek(h) == "hamal" and self.uye_sayisi(h) >= KALABALIK and self.defter.bakiye[KOY] >= IP_FIYAT:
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


# Fable (K-0023, 4.1): taban kol ev emeği KAPALI kurulur (eşik 7 > en kalabalık hane), yoksa "A mevcut" çekirdekteki
# ev emeğini de içerir ve rapor yeniden üretilemez. E: çekirdeğin K-0022/K-0023 hali (yün alır, ip eğirir).
KAPALI = {"ev_emegi_esik": 7}
KOLLAR = {"A taban (ev emeği yok)": (Dunya, KAPALI), "B ikinci kazanç (köy alır)": (B_Ikinci, KAPALI),
          "C veresiye": (C_Veresiye, KAPALI), "D ihtiyat": (D_Ihtiyat, KAPALI),
          "E çekirdek (ip, yün)": (Dunya, {}), "F ip her evde (3+)": (Dunya, {"ev_emegi_esik": 3})}


from cekirdek.parametreler import AY_GUN, YIL_AY
YIL = AY_GUN * YIL_AY   # Codex (K-0024): ölçüm çekirdeğin takvimini kullanır (365 değil)


def olc(kol, tohum, yil):
    from cekirdek.parametreler import Parametreler
    sinif, ayar = kol
    d = sinif(tohum, p=Parametreler(**ayar))
    d.calistir(YIL * yil)
    hamal = {h.id: h for h in d.haneler if h.tur == "hamal"}
    kis = {"kucuk": [0, 0], "buyuk": [0, 0]}   # [aç hane-gün, hane-gün]
    for o in d.saat.gunluk:
        if o.tur == "aclik" and o.aktor in hamal and o.gun >= YIL and d.ay_of(o.gun) in KIS_AYLARI:
            kis["buyuk" if d.uye_sayisi(hamal[o.aktor]) >= KALABALIK else "kucuk"][0] += 1
    kis_gun = sum(1 for g in range(YIL, YIL * yil) if d.ay_of(g) in KIS_AYLARI)
    for h in hamal.values():
        kis["buyuk" if d.uye_sayisi(h) >= KALABALIK else "kucuk"][1] += kis_gun
    toplam_aclik = sum(1 for o in d.saat.gunluk if o.tur == "aclik" and o.gun >= YIL) / (len(d.haneler) * YIL * (yil - 1))
    boy = {}
    for h in d.haneler:   # Fable 4.2: ortalama gizler; hamal ve hamal dışı, her büyüklük ayrı
        anahtar = f"{'hamal' if h.tur == 'hamal' else 'diger'}_{d.uye_sayisi(h)}"
        boy.setdefault(anahtar, [0, 0])
        boy[anahtar][1] += kis_gun
    for o in d.saat.gunluk:
        if o.tur == "aclik" and o.gun >= YIL and d.ay_of(o.gun) in KIS_AYLARI:
            h = d.haneler[o.aktor]
            boy[f"{'hamal' if h.tur == 'hamal' else 'diger'}_{d.uye_sayisi(h)}"][0] += 1
    return {
        "boy": boy, "kis": kis,   # Codex: oran havuzlanarak hesaplanır; gözlemi olmayan grup 0 değil "yok"
        "aclik": toplam_aclik,
        "haksiz": d.haksiz_aclik(),
        "sehir": piyasa.sehir_kesesi(d) // 100,
        "koy": d.defter.bakiye[KOY] // 100,
        "sapma": d.defter.denetle(d.baslangic),
        "acik_veresiye": sum(getattr(d, "veresiye", {}).values()) // 100,
    }


def _ay_of(self, gun):
    return (self.p.baslangic_ayi - 1 + gun // AY_GUN) % YIL_AY + 1


Dunya.ay_of = _ay_of


if __name__ == "__main__":
    tohumlar = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    yil = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    kol = sys.argv[3] if len(sys.argv) > 3 else None
    for ad, sinif in KOLLAR.items():
        if kol and not ad.startswith(kol):
            continue
        sonuc = [olc(sinif, t, yil) for t in range(tohumlar)]
        ort = {k: sum(s[k] for s in sonuc) / len(sonuc) for k in sonuc[0] if k not in ("boy", "kis")}

        def havuzla(grup):
            a = sum(s_["kis"][grup][0] for s_ in sonuc)
            n = sum(s_["kis"][grup][1] for s_ in sonuc)
            oranlar = [s_["kis"][grup][0] / s_["kis"][grup][1] for s_ in sonuc if s_["kis"][grup][1]]
            if not n:
                return "gözlem yok"
            # tohum düzeyinde kümelenmiş güven aralığı (Codex): aynı tohumdaki haneler bağımsız değildir
            if len(oranlar) > 1:
                ort_ = sum(oranlar) / len(oranlar)
                sd = (sum((x - ort_) ** 2 for x in oranlar) / (len(oranlar) - 1)) ** 0.5
                return f"{a / n:.3f} (±{1.96 * sd / len(oranlar) ** 0.5:.3f}, {len(oranlar)} tohum)"
            return f"{a / n:.3f} (1 tohum)"
        havuz = {}
        for s_ in sonuc:
            for k, (a, n) in s_["boy"].items():
                havuz.setdefault(k, [0, 0])
                havuz[k][0] += a
                havuz[k][1] += n
        kirilim = " ".join(f"{k}:{a / n:.2f}" for k, (a, n) in sorted(havuz.items()) if n)
        kirilim += "".join(f" {k}:gözlem_yok" for k, (a, n) in sorted(havuz.items()) if not n)
        print(f"{ad:16s} kış açlığı küçük {havuzla('kucuk')} büyük {havuzla('buyuk')} | toplam açlık {ort['aclik']:.3f}"
              f" | haksız {ort['haksiz']:.0f} | şehir {ort['sehir']:.0f} G köy {ort['koy']:.0f} G | sapma {ort['sapma']:.0f}"
              f" | açık veresiye {ort['acik_veresiye']:.0f} G\n    kış açlığı, havuzlu ({tohumlar} tohum): {kirilim}", flush=True)
