"""Ticaret ve haciz — para ile malın atomik takası (D4, M3)."""
from __future__ import annotations

from typing import Optional

from .defter import DIS, Defter
from .mal import MalDefteri


def satis(defter: Defter, mal_defteri: MalDefteri,
          satici_hesap: str, alici_hesap: str,
          parti_no: int, miktar: int, birim_fiyat: int,
          gun: int, saat: int, tur: Optional[str] = None) -> int:
    if miktar <= 0 or birim_fiyat < 0 or satici_hesap == alici_hesap:
        return 0
    if satici_hesap == DIS:
        return 0

    p = mal_defteri.partiler.get(parti_no)
    if p is None or p.miktar < miktar or p.sahipler != {satici_hesap: 1000}:
        return 0

    if satici_hesap not in defter.bakiye:
        return 0
    if alici_hesap != DIS and alici_hesap not in defter.bakiye:
        return 0

    neden = tur or p.mal
    toplam_pul = miktar * birim_fiyat

    if toplam_pul > 0:
        if not defter.islem([(alici_hesap, satici_hesap, toplam_pul)],
                            neden, gun, saat, f"parti {parti_no}"):
            return 0

    if alici_hesap == DIS:
        mal_defteri.tuket(parti_no, miktar, neden, gun, saat)
    else:
        mal_defteri.bol(parti_no, miktar, {alici_hesap: 1000}, tur=neden, gun=gun, saat=saat)
    return miktar


def haciz(defter: Defter, mal_defteri: MalDefteri,
          borclu: str, alacakli: str,
          tutar: int, birim_fiyat: int,
          gun: int, saat: int) -> int:
    if tutar <= 0 or borclu == alacakli or borclu == DIS:
        return 0

    nakit = 0
    if borclu in defter.bakiye and (alacakli == DIS or alacakli in defter.bakiye):
        nakit = defter.aktar(borclu, alacakli, tutar, "haciz", gun, saat, kismi=True)

    kalan = tutar - nakit
    tahsil = nakit
    if kalan <= 0 or birim_fiyat <= 0:
        return tahsil

    partiler = sorted(mal_defteri.partiler.values(), key=lambda x: x.no)

    # 1) Borçlunun tek başına sahip olduğu partiler
    for p in partiler:
        max_adet = kalan // birim_fiyat
        if max_adet <= 0:
            break
        if p.miktar <= 0 or p.sahipler != {borclu: 1000}:
            continue
        alinan = min(p.miktar, max_adet)
        if alinan > 0:
            if alacakli == DIS:
                mal_defteri.tuket(p.no, alinan, "haciz", gun, saat)
            else:
                mal_defteri.bol(p.no, alinan, {alacakli: 1000}, tur="haciz", gun=gun, saat=saat)
            deger = alinan * birim_fiyat
            tahsil += deger
            kalan -= deger

    # 2) Paylı partiler — ortağın payına dokunulmadan yalnız borçlunun payı ayrılır
    for p in partiler:
        max_adet = kalan // birim_fiyat
        if max_adet <= 0:
            break
        if p.miktar <= 0 or len(p.sahipler) <= 1 or borclu not in p.sahipler:
            continue

        borclu_pay = (p.miktar * p.sahipler[borclu]) // 1000
        if borclu_pay <= 0:
            continue

        kalan_miktar = p.miktar - borclu_pay
        diger = {k: v for k, v in p.sahipler.items() if k != borclu}
        diger_toplam = sum(diger.values())
        alinan = min(borclu_pay, max_adet)

        if len(diger) == 1:
            tek_ortak = next(iter(diger))
            if alacakli == DIS:
                mal_defteri.tuket(p.no, alinan, "haciz", gun, saat)
            else:
                mal_defteri.bol(p.no, alinan, {alacakli: 1000}, tur="haciz", gun=gun, saat=saat)
            if borclu_pay - alinan > 0:
                mal_defteri.bol(p.no, borclu_pay - alinan, {borclu: 1000}, tur="paylasim", gun=gun, saat=saat)
            if kalan_miktar > 0:
                mal_defteri.bol(p.no, kalan_miktar, {tek_ortak: 1000}, tur="paylasim", gun=gun, saat=saat)
            deger = alinan * birim_fiyat
            tahsil += deger
            kalan -= deger
        elif diger_toplam > 0 and all((v * 1000) % diger_toplam == 0 for v in diger.values()):
            yeni_diger = {k: (v * 1000) // diger_toplam for k, v in diger.items()}
            if alacakli == DIS:
                mal_defteri.tuket(p.no, alinan, "haciz", gun, saat)
            else:
                mal_defteri.bol(p.no, alinan, {alacakli: 1000}, tur="haciz", gun=gun, saat=saat)
            if borclu_pay - alinan > 0:
                mal_defteri.bol(p.no, borclu_pay - alinan, {borclu: 1000}, tur="paylasim", gun=gun, saat=saat)
            if kalan_miktar > 0:
                mal_defteri.bol(p.no, kalan_miktar, yeni_diger, tur="paylasim", gun=gun, saat=saat)
            deger = alinan * birim_fiyat
            tahsil += deger
            kalan -= deger
        elif all((p.miktar * v) % 1000 == 0 for v in p.sahipler.values()):
            if alacakli == DIS:
                mal_defteri.tuket(p.no, alinan, "haciz", gun, saat)
            else:
                mal_defteri.bol(p.no, alinan, {alacakli: 1000}, tur="haciz", gun=gun, saat=saat)
            if borclu_pay - alinan > 0:
                mal_defteri.bol(p.no, borclu_pay - alinan, {borclu: 1000}, tur="paylasim", gun=gun, saat=saat)
            for k, v in diger.items():
                ortak_pay = (p.miktar * v) // 1000
                if ortak_pay > 0:
                    mal_defteri.bol(p.no, ortak_pay, {k: 1000}, tur="paylasim", gun=gun, saat=saat)
            deger = alinan * birim_fiyat
            tahsil += deger
            kalan -= deger

    return tahsil
