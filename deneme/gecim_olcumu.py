"""K-0025 keşif (S5): kış açlığı ile kış öncesi geçim oranı. python3 deneme/gecim_olcumu.py TOHUM YIL"""
import sys
sys.path.insert(0, ".")
from cekirdek import Dunya
from cekirdek.parametreler import AY_GUN, YIL_AY
from cekirdek.piyasa import gecim_orani, kis_dayanma_orani

YIL = AY_GUN * YIL_AY
KIS = (12, 1, 2, 3)


def olc(t, yil):
    d = Dunya(t)
    d.calistir(YIL * yil)
    satir = []
    for y in range(1, yil):
        # kış: o yılın Aralık–Mart dönemi; geçim: kıştan önceki 4 ay (Ağu–Kas)
        gunler = [g for g in range(y * YIL - 120, y * YIL + 120) if g >= 0 and d.ay_of(g) in KIS]
        if not gunler:
            continue
        kb = min(gunler)
        aclik = {}
        for o in d.saat.gunluk:
            if o.tur == "aclik" and o.gun in set(gunler):
                aclik[o.aktor] = aclik.get(o.aktor, 0) + 1
        for h in d.haneler:
            if h.tur != "hamal":
                continue
            r = kis_dayanma_orani(d, h, kb, max(gunler) + 1, 120)
            if r is not None:
                satir.append((t, r, d.uye_sayisi(h), aclik.get(h.id, 0) / len(gunler)))
    return satir


Dunya.ay_of = lambda self, g: (self.p.baslangic_ayi - 1 + g // AY_GUN) % YIL_AY + 1

if __name__ == "__main__":
    n, yil = int(sys.argv[1]), int(sys.argv[2])
    hepsi = [s for t in range(n) for s in olc(t, yil)]
    for alt, ust in ((0, .5), (.5, .8), (.8, 1), (1, 1.5), (1.5, 3), (3, 999)):
        for boy in ("kucuk", "buyuk"):
            g = [a for _, r, k, a in hepsi if alt <= r < ust and (k >= 5) == (boy == "buyuk")]
            print(f"oran {alt:.1f}-{ust:.1f} {boy:6s} n={len(g):4d} kış açlığı {sum(g) / len(g):.3f}" if g else
                  f"oran {alt:.1f}-{ust:.1f} {boy:6s} gözlem yok")
