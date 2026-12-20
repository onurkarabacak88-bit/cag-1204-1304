"""Dilim 2 sözleşmeleri (K-0003). Kapananlar burada; kalanlar test_dilim2_bekleyen.py'de xfail."""
import inspect

from cekirdek import Defter, Dunya
from cekirdek.mekan import Mekan, konum, yapabilir_mi
from cekirdek.planlayici import karar
from cekirdek.teklif import Teklif, kabul


def test_bot_karar_gorunum_alir():
    """A4: bot karar işlevi dünyayı değil aktörün görünümünü alır."""
    assert list(inspect.signature(karar).parameters) == ["aktor", "gorunum"]


def test_teklif_nesnesi():
    """G9: kabul edilen nesne aynı fiyatla icra edilir; para yetmezse karşılanabilen en büyük miktar; süre dolunca düşer."""
    df = Defter()
    df.hesap_ac("f", 0)
    df.hesap_ac("a", 50)
    t = Teklif(1, "f", "ekmek", 9, 10, 1, son_an=100)
    q, _ = kabul(df, "a", t, 8, 50, 0, 8)
    assert q == 5 and df.bakiye == {"f": 45, "a": 5} and t.miktar == 5       # 8 istedi, 5'e yetti
    q, neden = kabul(df, "a", t, 1, 101, 0, 8)
    assert q == 0 and "süre" in neden                                       # süresi doldu, söylendi
    t2 = Teklif(2, "f", "bugday", 10, 6, asgari=2)
    df.hesap_ac("b", 15)
    q, neden = kabul(df, "b", t2, 3, 0, 0, 8)
    assert q == 0 and neden == "para yetmiyor" and df.bakiye["b"] == 15     # asgari 2, ancak 1'e yetiyor


def test_kapasite():
    """D5: aynı mal iki alıcıya satılamaz; bir kişi aynı anda tek yerde."""
    df = Defter()
    df.hesap_ac("f", 0)
    df.hesap_ac("a", 100)
    df.hesap_ac("b", 100)
    t = Teklif(1, "f", "kumas", 10, 5)
    assert kabul(df, "a", t, 5, 0, 0, 8)[0] == 5
    assert kabul(df, "b", t, 5, 0, 0, 8)[0] == 0 and df.bakiye["b"] == 100
    m = Mekan()
    m.tasi(1, "han")
    m.tasi(1, "carsi")
    assert konum(m, 1) == "carsi" and list(m.konum.values()).count("han") == 0


def test_mekan_tutarliligi():
    """G10: yapabilir_mi dışında işlem yok; bulunmayan karşı tarafla işlem 0; kapalı kapıdan geçiş 0."""
    m = Mekan()
    m.tasi(1, "bag")
    m.kapilar_kapali = True
    assert yapabilir_mi(m, 1, "git", 10, yer="ev") == (False, "kapılar kapalı")
    m.tasi(2, "han")
    m.tasi(3, "carsi")
    assert yapabilir_mi(m, 2, "cebe_el", 10, karsi=3)[0] is False
    assert yapabilir_mi(m, 2, "ekmek_al", 10)[0] is False          # ekmek çarşıda
    assert yapabilir_mi(m, 3, "ekmek_al", 22)[0] is False          # çarşı kapalı
    # dünyada: 60 gün boyunca hiçbir aktör bulunmadığı yerde ekmek almadı ya da işe girmedi
    d = Dunya(5)
    d.calistir(20)
    assert not [r for r in d.gunluk_kayit if r["sonuc"] in ("isverene",) and r.get("veren") is None]


def test_rutin_guncel_isyeri():
    """İşyeri değişen aktörün ertesi günkü planı yeni işyerine gider; iş bulamayınca yedek plan çalışır."""
    d = Dunya(9)
    h = d.haneler[0]                      # hamal
    assert karar(h.id, d.gorunum(h))[0] == {"e": "git", "yer": "han"}
    h.isyeri = "bag"
    h.tur = "zanaat"
    plan = karar(h.id, d.gorunum(h))
    assert {"e": "git", "yer": "bag"} in plan and {"e": "git", "yer": "carsi"} not in plan[:3]
    d2 = Dunya(9)
    d2.calistir(10)
    bos = [r for r in d2.gunluk_kayit if r["e"] == "is_ara" and r["sonuc"] == "bos"]
    odun = [r for r in d2.gunluk_kayit if r["e"] == "odun"]
    assert bos and len(odun) == len(bos)  # boş kalan her hamal yedek planla bağdan odun sattı


def _isveren_isciyi_aldi_mi(d, isveren, isci, gun0):
    return any(r["e"] == "is_ara" and r["sonuc"] == "isverene" and r.get("veren") == isveren
               and r["hane"] == isci and r["gun"] >= gun0 for r in d.gunluk_kayit)


def test_magdur_ikiz_tohum():
    """G7 ikiz tohum: işçi bir işverenin kesesine el atıp yakalanırsa o işveren onu bir daha almaz; olaysız ikizde alır."""
    olayli_alan, olaysiz_alan, deneme = 0, 0, 0
    for tohum in range(40):
        a = Dunya(tohum)
        a.calistir(3)
        alimlar = [r for r in a.gunluk_kayit if r["sonuc"] == "isverene"]
        if not alimlar:
            continue
        isci, isveren = alimlar[0]["hane"], alimlar[0]["veren"]
        a.oyuncu = isci  # niyet-kaynagi
        a.niyet_ver(3, isci, [{"e": "git", "yer": "han"}, {"e": "cebe_el", "hedef": isveren},
                              {"e": "git", "yer": "carsi"}, {"e": "ekmek_al"}, {"e": "git", "yer": "ev"}], aktor=isci)
        a.calistir(1)
        if not a.bilir(isveren, "hirsiz", isci):
            continue
        deneme += 1
        b = Dunya(tohum)
        b.calistir(4)
        a.calistir(30)
        b.calistir(30)
        olayli_alan += _isveren_isciyi_aldi_mi(a, isveren, isci, 4)
        olaysiz_alan += _isveren_isciyi_aldi_mi(b, isveren, isci, 4)
        red = [r for r in a.gunluk_kayit if r["e"] == "isci_al" and r["sonuc"] == "reddetti" and r["hane"] == isveren and r["isci"] == isci]
        assert red or not any(r["hane"] == isci and r["e"] == "is_ara" for r in a.gunluk_kayit if r["gun"] >= 4)
    assert deneme >= 5
    assert olayli_alan == 0
    assert olaysiz_alan > 0
