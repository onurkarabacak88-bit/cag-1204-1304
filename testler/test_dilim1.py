"""Dilim 1 kapıları. Biri kırmızıysa hiçbir şey birleştirilmez."""
from cekirdek import DIS, Defter, Dunya


def test_ayni_tohum_ayni_dunya():
    a, b = Dunya(1211), Dunya(1211)
    a.calistir(60)
    b.calistir(60)
    assert a.ozet_izi() == b.ozet_izi()


def test_farkli_tohum_farkli_dunya():
    a, b = Dunya(1211), Dunya(1212)
    a.calistir(30)
    b.calistir(30)
    assert a.ozet_izi() != b.ozet_izi()


def test_para_sapmasi_sifir():
    for tohum in range(30):
        d = Dunya(tohum)
        d.calistir(60)
        assert d.defter.denetle(d.baslangic) == 0


def test_eksi_bakiye_yok():
    d = Dunya(7)
    d.calistir(60)
    assert min(d.defter.bakiye.values()) >= 0


def test_defter_aktarimi_yetmezse_reddeder():
    df = Defter()
    df.hesap_ac("a", 100)
    df.hesap_ac("b", 0)
    assert df.aktar("a", "b", 150, "x", 0, 0) == 0
    assert df.aktar("a", "b", 150, "x", 0, 0, kismi=True) == 100
    assert df.bakiye == {"a": 0, "b": 100}


def test_oyuncu_niyeti_bot_ile_ayni_eylemleri_kullanir():
    d = Dunya(5)
    d.oyuncu = 0
    h = d.haneler[0]
    assert set(e["e"] for e in d.bot_niyeti(h)) <= set(d.yapilabilir(h))
    d.niyet_ver(0, 0, [{"e": "bekle"}])
    para0 = d.defter.bakiye[h.hesap]
    d.calistir(1)
    assert d.defter.bakiye[h.hesap] <= para0  # çalışmadı, kazanmadı


def test_oyuncunun_niyeti_yeniden_oynatilir():
    def kur():
        d = Dunya(9)
        d.oyuncu = 3
        for g in range(20):
            d.niyet_ver(g, 3, [{"e": "is_ara"}] if g % 2 else [{"e": "ekmek_al"}])
        d.calistir(20)
        return d.ozet_izi()
    assert kur() == kur()


def test_haksiz_aclik_yok():
    for tohum in range(10):
        d = Dunya(tohum)
        d.calistir(60)
        assert d.haksiz_aclik() == 0
