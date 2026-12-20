"""Duyarlılık ölçümü (K-0008, P5): her parametre yarıya ve iki katına (aralık içinde) çekilir, dünya ölçülür.

Kullanım: python araclar/duyarlilik.py [tohum_sayisi] [gun] > raporlar/YYYY-AA-GG-duyarlilik.md
Bir parametre hiçbir ölçütü %1'den fazla oynatmıyorsa "etkisiz" işaretlenir: ya silinmeli, ya sabitlenmeli,
ya da etkisini gösterecek motor henüz yok demektir (karar dosyasında yazılır).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from cekirdek import Dunya  # noqa: E402
from cekirdek.parametreler import TANIM, Parametreler  # noqa: E402


def olc(p: Parametreler, tohumlar: int, gun: int) -> dict:
    aclik = haksiz = hane_gun = 0
    hamal_kese = []
    ust_pay = []
    for t in range(tohumlar):
        d = Dunya(t, p=p)
        d.calistir(gun)
        aclik += sum(1 for o in d.saat.gunluk if o.tur == "aclik")
        haksiz += d.haksiz_aclik()
        hane_gun += len(d.haneler) * gun
        hamal_kese += [d.defter.bakiye[h.hesap] for h in d.haneler if h.tur == "hamal"]
        keseler = sorted((d.defter.bakiye[h.hesap] for h in d.haneler), reverse=True)
        onda = max(1, len(keseler) // 10)
        ust_pay.append(sum(keseler[:onda]) / max(1, sum(keseler)))
    return {
        "aclik_orani": aclik / max(1, hane_gun),
        "haksiz": haksiz,
        "hamal_kese_G": sum(hamal_kese) / max(1, len(hamal_kese)) / 100,
        "ust_onda_pay": sum(ust_pay) / len(ust_pay),
    }


def degisken(p, carpan):
    v = p.deger * carpan
    v = int(round(v)) if isinstance(p.deger, int) else round(v, 4)
    v = min(max(v, p.alt), p.ust)
    return None if v == p.deger else v


def main(tohumlar: int = 20, gun: int = 30) -> None:
    taban = olc(Parametreler(), tohumlar, gun)
    print(f"# Duyarlılık ölçümü\n\n{tohumlar} tohum × {gun} gün. Taban: "
          + ", ".join(f"{k} {v:.4g}" for k, v in taban.items()) + "\n")
    print("| parametre | kaynak | değer | yarım → | iki kat → | en büyük oynama | durum |\n|---|---|---|---|---|---|---|")
    etkisiz = []
    for p in TANIM:
        hucreler, en_buyuk = [], 0.0
        for carpan in (0.5, 2):
            v = degisken(p, carpan)
            if v is None:
                hucreler.append("—")
                continue
            try:
                m = olc(Parametreler(**{p.ad: v}), tohumlar, gun)
            except Exception as e:  # parametre dünyayı kuramaz hâle getiriyorsa bu da bir bulgudur
                hucreler.append(f"{v}: HATA {type(e).__name__}")
                en_buyuk = float("inf")
                continue
            oyn = {k: (m[k] - taban[k]) / (abs(taban[k]) or 1) for k in taban}
            en_buyuk = max(en_buyuk, max(abs(x) for x in oyn.values()))
            hucreler.append(f"{v}: açlık {m['aclik_orani']:.3f}, hamal {m['hamal_kese_G']:.2f} G, haksız {m['haksiz']}")
        durum = "etkisiz" if en_buyuk < 0.01 else ("güçlü" if en_buyuk > 0.25 else "")
        if durum == "etkisiz":
            etkisiz.append(p.ad)
        print(f"| `{p.ad}` | {p.kaynak} | {p.deger} | {hucreler[0]} | {hucreler[1]} | {en_buyuk:.1%} | {durum} |")
    print(f"\n**Etkisiz ({len(etkisiz)}):** " + (", ".join(f"`{a}`" for a in etkisiz) or "yok"))


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:3]))
