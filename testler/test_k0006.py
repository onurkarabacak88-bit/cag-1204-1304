"""K-0006: hakemlerin (Fable, Codex, Gemini) B adayında bulduğu kusurlar. Önce kırmızı yazıldı."""
import dataclasses

import pytest

from cekirdek import Defter
from cekirdek.mal import MalDefteri
from cekirdek.ticaret import haciz, satis


def _kur(c_pul=500, a_pul=0):
    df = Defter()
    for h, p in (("a", a_pul), ("b", 0), ("c", c_pul)):
        df.hesap_ac(h, p)
    return df, MalDefteri()


def _hak(md, hesap, mal):
    """Hesabın bütün partilerdeki hakkı, birim × binde (küsurat dahil)."""
    return sum(p.miktar * p.sahipler.get(hesap, 0) for p in md.partiler.values() if p.mal == mal)


def _durum(df, md):
    return (dict(df.bakiye), len(df.hareketler), len(md.hareketler), md._sayac,
            sorted((p.no, p.mal, p.miktar, sorted(p.sahipler.items())) for p in md.partiler.values()))


def test_tekrarli_haciz_ortagi_eritmez():
    df, md = _kur()
    md.uret({"a": 600, "b": 400}, "kumas", 10, "ortak_alim", 0, 8)
    assert haciz(df, md, "a", "c", 1000, 100, 1, 9) == 600
    assert haciz(df, md, "a", "c", 400, 100, 2, 9) == 0      # a'nın kumaşta hakkı kalmadı
    assert haciz(df, md, "a", "c", 400, 100, 3, 9) == 0
    assert md.miktar("b", "kumas") == 4                       # b'nin 4 topu tek başına onun
    assert _hak(md, "a", "kumas") == 0
    assert all(v == 0 for v in md.denetle().values())


def test_kesirli_payda_hak_korunur():
    df, md = _kur()
    md.uret({"a": 600, "b": 400}, "kumas", 11, "ortak_alim", 0, 8)   # a: 6,6 top, b: 4,4 top
    assert haciz(df, md, "a", "c", 1000, 100, 1, 9) == 600            # yalnız tam 6 top satılır
    assert _hak(md, "b", "kumas") == 4400                             # b'nin 4,4 topu aynen
    assert _hak(md, "a", "kumas") == 600                              # a'nın 0,6 topu kaybolmadı
    assert haciz(df, md, "a", "c", 400, 100, 2, 9) == 0               # küsurat tek başına satılamaz
    assert all(v == 0 for v in md.denetle().values())


def test_haciz_once_nakit():
    df, md = _kur(a_pul=300)
    md.uret({"a": 1000}, "kumas", 10, "alim", 0, 8)
    assert haciz(df, md, "a", "c", 500, 100, 1, 9) == 500
    assert df.bakiye["a"] == 0 and df.bakiye["c"] == 1000
    assert md.miktar("a", "kumas") == 8                       # nakit 300, mal 2 top


def test_bos_neden_hicbir_seyi_degistirmez():
    df, md = _kur()
    p = md.uret({"a": 1000}, "odun", 5, "toplama", 0, 6)
    once = _durum(df, md)
    for cagri in (lambda: md.uret({"a": 1000}, "odun", 2, "", 0, 6),
                  lambda: md.donustur([(p, 2)], "komur", 1, "", 0, 6),
                  lambda: md.tuket(p, 1, "", 0, 6),
                  lambda: md.kayip(p, 1, "", 0, 6),
                  lambda: md.bol(p, 1, {"b": 1000}, "", 0, 6)):
        with pytest.raises(ValueError):
            cagri()
        assert _durum(df, md) == once


@pytest.mark.parametrize("miktar", [2.5, True, -1, 0, "3"])
def test_kesirli_ve_bool_miktar_reddedilir(miktar):
    md = MalDefteri()
    with pytest.raises(ValueError):
        md.uret({"a": 1000}, "odun", miktar, "toplama", 0, 6)
    with pytest.raises(ValueError):
        md.uret({"a": 1000}, "", 1, "toplama", 0, 6)
    with pytest.raises(ValueError):
        md.uret({"a": True, "b": 999}, "odun", 1, "toplama", 0, 6)
    assert md.hareketler == [] and md._sayac == 0


def test_bilinmeyen_hesap_pul_kaybettirmez():
    df, md = _kur()
    p = md.uret({"a": 1000}, "kumas", 3, "alim", 0, 8)
    once = _durum(df, md)
    assert satis(df, md, "a", "yok", p, 1, 100, 1, 9) == 0
    assert satis(df, md, "yok", "c", p, 1, 100, 1, 9) == 0
    assert haciz(df, md, "a", "yok", 300, 100, 1, 9) == 0
    assert haciz(df, md, "a", "a", 300, 100, 1, 9) == 0
    assert df.aktar("c", "yok", 10, "deneme", 1, 9) == 0
    assert df.islem([("c", "yok", 10)], "deneme", 1, 9) is False
    assert _durum(df, md) == once


def test_hareket_kaydi_degismez():
    md = MalDefteri()
    md.uret({"a": 1000}, "odun", 1, "toplama", 0, 6)
    with pytest.raises(dataclasses.FrozenInstanceError):
        md.hareketler[0].miktar = 99


def test_ekmek_yalniz_mal_defterinde():
    from cekirdek import Dunya
    d = Dunya(1)
    for _ in range(3):
        d.gun_isle()
    mallar = {h.mal for h in d.mal.hareketler}
    assert {"bugday", "un", "ekmek"} <= mallar
    assert all(v == 0 for v in d.mal.denetle().values())
    for h in d.haneler:
        assert not hasattr(h, "ekmek")                         # çift sayaç yok: tek kaynak mal defteri


def test_teklif_kabulu_mali_da_tasir():
    """K-0007: teklif partiye bağlı; kabulde para ve ekmek aynı işlemde, t.miktar partinin gerçek miktarı (G9, D4)."""
    from cekirdek.teklif import Teklif, kabul
    df, md = _kur()
    p = md.uret({"a": 1000}, "ekmek", 5, "pisirme", 0, 4)
    t = Teklif(1, "a", "ekmek", 9, 5, 1, son_an=100, parti=p)
    assert kabul(df, "c", t, 3, 10, 0, 10, md=md)[0] == 3
    assert md.miktar("c", "ekmek") == 3 and md.partiler[p].miktar == 2 == t.miktar
    assert df.bakiye["c"] == 500 - 27 and df.bakiye["a"] == 27
    md.tuket(p, 1, "kendi_sofrasi", 0, 11)            # satıcı bir somunu kendi yedi
    assert kabul(df, "c", t, 5, 12, 0, 12, md=md)[0] == 1   # teklif gerçeği gösterir: 1 kaldı
    assert t.miktar == 0 and p not in md.partiler
    assert kabul(df, "c", t, 1, 13, 0, 13, md=md)[0] == 0
    assert all(v == 0 for v in md.denetle().values())
