"""Ticaret: para ve mal aynı işlemde el değiştirir (D4, K-0005, K-0006).

satis: satıcının tek başına sahip olduğu partiden alıcıya; alıcı DIS ise mal şehirden çıkar (neden kodu satış türüdür).
haciz: kadı önce borçlunun nakdini, sonra tek başına sahip olduğu malı, sonra ortak partilerdeki tam sayı payını
sattırır; ortağın hakkına (küsurat dahil) dokunulmaz.
"""
from __future__ import annotations

from .defter import DIS, Defter
from .mal import MalDefteri, _tamsayi
from .parametreler import BINDE


def _hesap_var(defter: Defter, *hesaplar: str) -> bool:
    return all(h == DIS or h in defter.bakiye for h in hesaplar)


def satis(defter: Defter, md: MalDefteri, satici: str, alici: str, parti_no: int, miktar: int, birim_fiyat: int,
          gun: int, saat: int, tur: str = "satis") -> int:
    p = md.partiler.get(parti_no)
    if (p is None or not tur or not _tamsayi(miktar) or miktar <= 0 or not _tamsayi(birim_fiyat) or birim_fiyat < 0
            or satici == DIS or satici == alici or not _hesap_var(defter, satici, alici)
            or p.sahipler != {satici: BINDE} or p.miktar < miktar):
        return 0
    tutar = miktar * birim_fiyat
    if alici != DIS and defter.bakiye[alici] < tutar:
        return 0
    # Bütün koşullar denetlendi; aşağıdaki iki adım artık başarısız olamaz (D4).
    if not defter.islem([(alici, satici, tutar)], tur, gun, saat, f"{miktar} {p.mal}"):
        return 0
    if alici == DIS:
        md.tuket(parti_no, miktar, tur, gun, saat)          # şehirden dış dünyaya çıktı
    else:
        md.bol(parti_no, miktar, {alici: BINDE}, tur, gun, saat)
    return miktar


def haciz(defter: Defter, md: MalDefteri, borclu: str, alacakli: str, tutar: int, birim_fiyat: int, gun: int, saat: int) -> int:
    """Tahsil edilen pulu döner. Sıra: nakit → tek sahipli mal → ortak partideki tam sayı pay (K-0006).
    Mal çarşıda açık artırmayla dış alıcıya birim fiyattan satılır, bedel alacaklıya geçer."""
    if (not _tamsayi(tutar) or tutar <= 0 or not _tamsayi(birim_fiyat) or birim_fiyat <= 0
            or borclu == alacakli or DIS in (borclu, alacakli) or not _hesap_var(defter, borclu, alacakli)):
        return 0
    tahsil = defter.aktar(borclu, alacakli, tutar, "haciz_nakit", gun, saat, kismi=True)
    tek = [p.no for p in sorted(md.partiler.values(), key=lambda p: p.no) if p.sahipler == {borclu: BINDE}]
    ortak = [p.no for p in sorted(md.partiler.values(), key=lambda p: p.no)
             if borclu in p.sahipler and p.sahipler != {borclu: BINDE}]
    for no in tek + ortak:
        if tahsil >= tutar:
            break
        parti = md.pay_ayir(no, borclu, "haciz_payi", gun, saat) if no in ortak else no
        if parti is None:
            continue
        adet = min(md.partiler[parti].miktar, -(-(tutar - tahsil) // birim_fiyat))
        if satis(defter, md, borclu, DIS, parti, adet, birim_fiyat, gun, saat, "haciz_satisi"):
            tahsil += defter.aktar(borclu, alacakli, min(adet * birim_fiyat, tutar - tahsil), "haciz", gun, saat)
    return tahsil
