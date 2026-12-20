"""Mal defteri sözleşmesi (K-0005). İki aday (Google AI Studio ve Claude) aynı testlerden geçecek (Y2).

Arayüz (cekirdek/mal.py ve cekirdek/ticaret.py):
  MalDefteri()
    .uret(sahipler: dict[hesap, binde_pay], mal, miktar, tur, gun, saat) -> parti_no          # doğal üretim (odun, hasat)
    .donustur(girdiler: list[(parti_no, miktar)], cikti_mal, cikti_miktar, tur, gun, saat) -> parti_no | None
        # atomik; bütün girdilerin sahipleri aynı olmalı; çıktı aynı sahiplere geçer; yetmezse hiçbir şey değişmez
    .tuket(parti_no, miktar, tur, gun, saat) -> int ;  .kayip(parti_no, miktar, tur, gun, saat) -> int
    .bol(parti_no, miktar, yeni_sahipler) -> parti_no | None     # partiden miktar ayırıp başka sahiplere geçirir
    .miktar(hesap, mal) -> int        # hesabın tek başına sahibi olduğu partilerdeki miktar
    .partiler: dict[int, Parti]  (Parti: no, mal, miktar, sahipler)
    .hareketler: list  (her birinin no, tur, gun, saat alanları var)
    .denetle() -> dict[mal, sapma]    # üretim + dönüşüm çıktısı - dönüşüm girdisi - tüketim - kayıp - eldeki ; hep 0
  satis(defter, mal_defteri, satici_hesap, alici_hesap, parti_no, miktar, birim_fiyat, gun, saat) -> int
        # para ve mal aynı işlemde (D4); biri olmazsa hiçbiri olmaz; alıcı DIS olabilir (dış dünyaya satış)
  haciz(defter, mal_defteri, borclu, alacakli, tutar, birim_fiyat, gun, saat) -> int (tahsil edilen pul)
        # yalnız borçlunun payı ve tek başına sahip olduğu mal; ortağın payına dokunulmaz
"""
import pytest

BEKLE = pytest.mark.xfail(strict=True, reason="dilim 2: K-0005 mal defteri yarışması")


def _kur():
    from cekirdek import Defter
    from cekirdek.mal import MalDefteri
    df = Defter()
    for h, p in (("a", 0), ("b", 0), ("c", 500), ("dis", 0)):
        if h != "dis":
            df.hesap_ac(h, p)
    return df, MalDefteri()


@BEKLE
def test_mal_parti_sahipligi():
    """M3: ortaklıkta ortağın malı borçlunun kişisel borcuna sayılmaz (Fable'ın para basma bulgusu)."""
    from cekirdek.ticaret import haciz
    df, md = _kur()
    p = md.uret({"a": 600, "b": 400}, "kumas", 10, "ortak_alim", 0, 8)
    tahsil = haciz(df, md, "a", "c", 1000, 100, 1, 9)   # a, c'ye 10 G borçlu; kumaşın tanesi 1 G
    assert tahsil == 600                                 # a'nın payı 6 top: tamamı, fazlası değil (AI Studio itirazı: 0 da geçiyordu)
    assert df.bakiye["c"] == 1100 or md.miktar("c", "kumas") == 6   # alacaklı ya parayı ya malı aldı
    assert md.partiler[p].miktar >= 4 or any(x.sahipler == {"b": 1000} and x.miktar >= 4 for x in md.partiler.values())
    assert sum(x.miktar for x in md.partiler.values() if x.mal == "kumas" and "b" in x.sahipler) >= 4
    assert all(v == 0 for v in md.denetle().values())


@BEKLE
def test_mal_korunumu():
    from cekirdek import Zar
    from cekirdek.mal import MalDefteri
    for tohum in range(30):
        z = Zar(tohum)
        md = MalDefteri()
        nos = [md.uret({z.sec(["a", "b", "c"]): 1000}, z.sec(["bugday", "odun"]), z.aralik(1, 50), "dogal_uretim", 0, 6) for _ in range(5)]
        for _ in range(100):
            n = z.sec(nos)
            islem = z.sec(["tuket", "kayip", "bol", "donustur"])
            m = z.aralik(0, 20)
            if islem == "tuket":
                md.tuket(n, m, "yeme", 0, 7)
            elif islem == "kayip":
                md.kayip(n, m, "kuf", 0, 7)
            elif islem == "bol":
                y = md.bol(n, m, {z.sec(["a", "b", "c"]): 1000})
                if y is not None:
                    nos.append(y)
            else:
                y = md.donustur([(n, m)], "un", m, "ogutme", 0, 7)
                if y is not None:
                    nos.append(y)
        assert all(v == 0 for v in md.denetle().values())
        assert all(p.miktar >= 0 and sum(p.sahipler.values()) == 1000 for p in md.partiler.values())


@BEKLE
def test_satis_atomik():
    from cekirdek.ticaret import satis
    df, md = _kur()
    p = md.uret({"a": 1000}, "odun", 5, "dogal_uretim", 0, 6)
    assert satis(df, md, "a", "b", p, 3, 100, 0, 9) == 0           # b'nin parası yok: hiçbir şey geçmez
    assert md.miktar("a", "odun") == 5 and df.bakiye["b"] == 0
    assert satis(df, md, "a", "c", p, 9, 10, 0, 9) == 0            # 9 odun yok: hiçbir şey geçmez
    assert df.bakiye["c"] == 500
    assert satis(df, md, "a", "c", p, 3, 10, 0, 9) == 3
    assert md.miktar("c", "odun") == 3 and df.bakiye["a"] == 30 and df.bakiye["c"] == 470


@BEKLE
def test_donusum_atomik():
    from cekirdek.mal import MalDefteri
    md = MalDefteri()
    b = md.uret({"a": 1000}, "bugday", 4, "alim", 0, 6)
    k = md.uret({"b": 1000}, "odun", 4, "alim", 0, 6)
    assert md.donustur([(b, 3), (k, 1)], "ekmek", 6, "pisirme", 0, 7) is None   # sahipler farklı
    assert md.donustur([(b, 9)], "un", 9, "ogutme", 0, 7) is None               # yetmiyor
    assert md.partiler[b].miktar == 4
    u = md.donustur([(b, 3)], "un", 3, "ogutme", 0, 7)
    assert u is not None and md.miktar("a", "un") == 3 and md.miktar("a", "bugday") == 1


@BEKLE
def test_dis_akisi_mal_karsiligi():
    """G8/E1 (AI Studio): dış dünyadan gelen her pul bir malın karşılığıdır; mal aynı işlemde dışarı çıkar.
    Kervan gündeliği bir hizmettir; hizmet kaydı ('emek' malı tüketimi) aynı gün ve saatte bulunur."""
    from cekirdek import Dunya
    for tohum in range(10):
        d = Dunya(tohum)
        d.calistir(20)
        from collections import Counter
        para = Counter((x.gun, x.saat, x.tur) for x in d.defter.hareketler if x.kaynak == "dis")
        mal = Counter((m.gun, m.saat, m.tur) for m in d.mal.hareketler)
        for k, n in para.items():   # 1:1 (AI Studio itirazı): her dış ödeme için ayrı bir mal hareketi
            assert mal[k] >= n, f"{k} için {n} ödeme, {mal[k]} mal hareketi"
        assert all(v == 0 for v in d.mal.denetle().values())
