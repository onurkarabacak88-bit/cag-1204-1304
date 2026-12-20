"""Ticaret: para ve mal aynı işlemde el değiştirir (D4, K-0005).

satis: satıcının tek başına sahip olduğu partiden alıcıya; alıcı DIS ise mal dış dünyaya çıkar (tüketim değil, 'dis_satis' kaybı değil:
dışarı çıkan mal şehir için tüketim sayılır ve neden kodu satış türüdür).
haciz: yalnız borçlunun tek başına sahip olduğu mal ve ortak partilerdeki payı; ortağın payına dokunulmaz.
"""
from __future__ import annotations

from .defter import DIS, Defter
from .mal import MalDefteri


def satis(defter: Defter, md: MalDefteri, satici: str, alici: str, parti_no: int, miktar: int, birim_fiyat: int,
          gun: int, saat: int, tur: str = "satis") -> int:
    p = md.partiler.get(parti_no)
    if p is None or miktar <= 0 or birim_fiyat < 0 or p.sahipler != {satici: 1000} or p.miktar < miktar:
        return 0
    tutar = miktar * birim_fiyat
    if alici != DIS and defter.bakiye[alici] < tutar:
        return 0
    if not defter.islem([(alici, satici, tutar)], tur, gun, saat, f"{miktar} {p.mal}"):
        return 0
    if alici == DIS:
        md.tuket(parti_no, miktar, tur, gun, saat)          # şehirden dış dünyaya çıktı
    else:
        md.bol(parti_no, miktar, {alici: 1000}, tur, gun, saat)
    return miktar


def haciz(defter: Defter, md: MalDefteri, borclu: str, alacakli: str, tutar: int, birim_fiyat: int, gun: int, saat: int) -> int:
    """Kadı borçlunun malını sattırır: önce tek başına sahip olduğu partiler, sonra ortak partilerdeki payı (payı ayrı partiye bölünür).
    Satış dış alıcıya (çarşıda açık artırma) birim fiyattan; tahsil edilen pul alacaklıya geçer. Ortağın payına dokunulmaz."""
    if tutar <= 0 or birim_fiyat <= 0:
        return 0
    tahsil = 0
    for p in sorted(list(md.partiler.values()), key=lambda p: p.no):
        if tahsil >= tutar or p.miktar <= 0 or borclu not in p.sahipler:
            continue
        if p.sahipler == {borclu: 1000}:
            parti = p.no
            pay = p.miktar
        else:
            pay = p.miktar * p.sahipler[borclu] // 1000
            if pay <= 0:
                continue
            parti = md.bol(p.no, pay, {borclu: 1000}, "haciz_payi", gun, saat)
            if parti is None:
                continue
        gerek = -(-(tutar - tahsil) // birim_fiyat)
        adet = min(pay, gerek)
        if satis(defter, md, borclu, DIS, parti, adet, birim_fiyat, gun, saat, "haciz_satisi"):
            odenen = defter.aktar(borclu, alacakli, min(adet * birim_fiyat, tutar - tahsil), "haciz", gun, saat)
            tahsil += odenen
    return tahsil
