"""Ekonomi değişikliği ölçümü (CLAUDE.md): 10 yıl, aynı tohumla sakin ve kıtlık (400. günde 60 günlük 2× buğday).
Çıktı tek satır JSON; önce/sonra karşılaştırması için. Çalıştır: python3 deneme/sakin_kitlik.py TOHUM [YIL]
Sayılar deneme içindir, sicile girmez (S5)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cekirdek import Dunya                      # noqa: E402
from cekirdek.parametreler import AY_GUN, YIL_AY   # noqa: E402
from cekirdek.piyasa import kitlik_soku         # noqa: E402

SOK_GUN, SOK_SURE = 400, 60


def olc(tohum: int, yil: int, kitlik: bool) -> dict:
    d = Dunya(tohum, olaylar=[kitlik_soku(gun=SOK_GUN, carpan=2, sure=SOK_SURE)] if kitlik else [])
    gun = yil * AY_GUN * YIL_AY
    d.calistir(gun)
    hane = len(d.haneler)
    aclik = [o.gun for o in d.saat.gunluk if o.tur == "aclik"]
    sok = sum(1 for g in aclik if SOK_GUN <= g < SOK_GUN + SOK_SURE) / (hane * SOK_SURE)
    son = sum(1 for g in aclik if g >= gun - AY_GUN * YIL_AY) / (hane * AY_GUN * YIL_AY)
    fiyat = [f for g, f in d.fiyat_gecmisi]
    sok_fiyat = [f for g, f in d.fiyat_gecmisi if SOK_GUN <= g < SOK_GUN + SOK_SURE]
    sehir = sum(d.defter.bakiye[h.hesap] for h in d.haneler)
    return {"aclik_toplam": round(len(aclik) / (hane * gun), 4), "aclik_sok": round(sok, 4), "aclik_son_yil": round(son, 4),
            "haksiz": d.haksiz_aclik(), "sapma": d.defter.denetle(d.baslangic),
            "ekmek_ort": round(sum(fiyat) / len(fiyat) / 1000, 2) if fiyat else None,
            "ekmek_sok": round(sum(sok_fiyat) / len(sok_fiyat) / 1000, 2) if sok_fiyat else None,
            "sehir_kese_G": sehir // 100}


if __name__ == "__main__":
    t = int(sys.argv[1])
    y = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    print(json.dumps({"tohum": t, "sakin": olc(t, y, False), "kitlik": olc(t, y, True)}, ensure_ascii=False))
