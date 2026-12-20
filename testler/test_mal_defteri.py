"""K-0005: Mal defteri sözleşmesi ve kabul testleri.
Bu dosya testlerle başlar; çekirdek/mal.py ve çekirdek/ticaret.py bu testleri yeşile çevirecek.

Arayüz (cekirdek/mal.py ve cekirdek/ticaret.py):
  MalDefteri()
    .uret(sahipler: dict[hesap, binde_pay], mal, miktar, tur, gun, saat) -> parti_no # doğal üretim (odun, hasat)
    .donustur(girdiler: list[(parti_no, miktar)], cikti_mal, cikti_miktar, tur, gun, saat) -> parti_no | None
        # atomik; bütün girdilerin sahipleri aynı olmalı; çıktı aynı sahiplere geçer; yetmezse hiçbir şey değişmez
    .tuket(parti_no, miktar, tur, gun, saat) -> int ; .kayip(parti_no, miktar, tur, gun, saat) -> int
    .bol(parti_no, miktar, yeni_sahipler) -> parti_no | None # partiden miktar ayırıp başka sahiplere geçirir
    .miktar(hesap, mal) -> int # hesabın tek başına sahibi olduğu partilerdeki miktar
    .partiler: dict[int, Parti] (Parti: no, mal, miktar, sahipler)
    .hareketler: list (her birinin no, tur, gun, saat alanları var)
    .denetle() -> dict[mal, sapma] # üretim + dönüşüm çıktısı - dönüşüm girdisi - tüketim - kayıp - eldeki ; hep 0
  satis(defter, mal_defteri, satici_hesap, alici_hesap, parti_no, miktar, birim_fiyat, gun, saat) -> int
        # para ve mal aynı işlemde (D4); biri olmazsa hiçbiri olmaz; alıcı DIS olabilir (dış dünyaya satış)
  haciz(defter, mal_defteri, borclu, alacakli, tutar, birim_fiyat, gun, saat) -> int (tahsil edilen pul)
        # yalnız borçlunun payı ve tek başına sahip olduğu mal; ortağın payına dokunulmaz
"""
from cekirdek.defter import Defter


def _kur():
    from cekirdek.mal import MalDefteri
    df = Defter()
    for h, pul in [("a", 0), ("b", 0), ("c", 500)]:
        df.hesap_ac(h, pul)
    return df, MalDefteri()


def test_mal_parti_sahipligi():
    """M3: ortaklıkta ortağın malı borçlunun kişisel borcuna sayılmaz (Fable'ın para basma bulgusu)."""
    from cekirdek.ticaret import haciz
    df, md = _kur()
    p = md.uret({"a": 600, "b": 400}, "kumas", 10, "ortak_alim", 0, 8)
    tahsil = haciz(df, md, "a", "c", 1000, 100, 1, 9) # a, c'ye 10 G borçlu; kumaşın tanesi 1 G
    assert tahsil <= 600 # a'nın payı 6 top
    assert md.partiler[p].miktar >= 4 or any(x.sahipler == {"b": 1000} and x.miktar >= 4 for x in md.partiler.values())
    assert sum(x.miktar for x in md.partiler.values() if x.mal == "kumas" and "b" in x.sahipler) >= 4
    assert all(v == 0 for v in md.denetle().values())


def test_mal_korunumu():
    """D4/G8: üretim, bölme, dönüşüm, tüketim, kayıp sonrası denetle() hep 0, stok eksiye düşmez."""
    from cekirdek.mal import MalDefteri
    from cekirdek.saat import Zar
    for tohum in range(30):
        z = Zar(tohum)
        md = MalDefteri()
        nos = []
        for _ in range(100):
            if not nos or z() < 0.35:
                s = z.sec(["a", "b", "c"])
                nos.append(md.uret({s: 1000}, z.sec(["bugday", "odun", "kumas"]), z.aralik(1, 50), "uretim", 0, 6))
            else:
                n = z.sec(nos)
                m = z.aralik(0, 20)
                islem = z.sec(["tuket", "kayip", "bol", "donustur"])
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


def test_satis_atomik():
    """D4: para yetmezse mal gitmez, mal yetmezse para gitmez."""
    from cekirdek.ticaret import satis
    df, md = _kur()
    p = md.uret({"a": 1000}, "odun", 5, "dogal_uretim", 0, 6)
    assert satis(df, md, "a", "b", p, 3, 100, 0, 9) == 0 # b'de 0 pul var
    assert md.miktar("a", "odun") == 5 and df.bakiye["b"] == 0
    assert satis(df, md, "a", "c", p, 9, 10, 0, 9) == 0 # odun yetmez
    assert df.bakiye["c"] == 500
    assert satis(df, md, "a", "c", p, 3, 10, 0, 9) == 3
    assert md.miktar("c", "odun") == 3 and df.bakiye["a"] == 30 and df.bakiye["c"] == 470


def test_donusum_atomik():
    """D4: girdinin biri yetmezse ya da sahipleri farklıysa hiçbir girdi tüketilmez."""
    df, md = _kur()
    p1 = md.uret({"a": 1000}, "bugday", 4, "hasat", 0, 6)
    p2 = md.uret({"b": 1000}, "odun", 2, "kesim", 0, 6)
    assert md.donustur([(p1, 2), (p2, 1)], "un", 2, "ogutme", 0, 7) is None # farklı sahip
    assert md.miktar("a", "bugday") == 4 and md.miktar("b", "odun") == 2
    p3 = md.uret({"a": 1000}, "odun", 2, "kesim", 0, 6)
    assert md.donustur([(p1, 5), (p3, 1)], "ekmek", 2, "pisirme", 0, 7) is None # bugday yetmez
    assert md.miktar("a", "bugday") == 4 and md.miktar("a", "odun") == 2
    pe = md.donustur([(p1, 3), (p3, 1)], "ekmek", 2, "pisirme", 0, 7)
    assert pe is not None and md.miktar("a", "ekmek") == 2
    assert md.miktar("a", "bugday") == 1 and md.miktar("a", "odun") == 1
    assert all(v == 0 for v in md.denetle().values())


def test_dis_akisi_mal_karsiligi():
    """G8/E1 (AI Studio): dış dünyadan gelen her pul bir malın karşılığıdır; mal aynı işlemde dışarı çıkar.
    Kervan gündeliği bir hizmettir; hizmet kaydı ('emek' malı tüketimi) aynı gün ve saatte bulunur."""
    from cekirdek import Dunya
    for tohum in range(10):
        d = Dunya(tohum)
        d.calistir(20)
        mh = d.mal.hareketler
        for x in d.defter.hareketler:
            if x.kaynak == "dis":
                karsilik = [m for m in mh if m.gun == x.gun and m.saat == x.saat and m.tur in (x.tur, "emek")]
                assert karsilik, f"{x.tur} {x.pul} pul karşılıksız (gün {x.gun})"
        assert all(v == 0 for v in d.mal.denetle().values())
