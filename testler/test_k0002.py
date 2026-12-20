"""K-0002 kuralları: belirlenimcilik, şema, yetki, işlem bütünlüğü, açıklanmış hareket, para pompası, isimler."""
import json
import tomllib
import pathlib
import re

import pytest

from cekirdek import DIS, Defter, Dunya, Zar

KOK = pathlib.Path(__file__).resolve().parent.parent


# D1
def test_kaydet_yukle_ayni_iz():
    for tohum in (1, 1211, 77):
        a = Dunya(tohum)
        a.calistir(30)
        b = Dunya(tohum)
        b.calistir(15)
        kayit = json.loads(json.dumps(b.kaydet()))  # gerçekten serileşebilir olmalı
        c = Dunya.yukle(kayit)
        c.calistir(15)
        assert c.ozet_izi() == a.ozet_izi()


# D2
def test_bilinmeyen_surum_reddedilir():
    k = Dunya(3).kaydet()
    k["surum"] = 999
    with pytest.raises(ValueError):
        Dunya.yukle(k)


# D3
def test_yetki_yalniz_kendi_hanesi():
    d = Dunya(4)
    d.niyet_ver(0, 2, [{"e": "ekmek_al"}], aktor=2)
    with pytest.raises(PermissionError):
        d.niyet_ver(0, 2, [{"e": "ekmek_al"}], aktor=5)
    with pytest.raises(ValueError):
        d.niyet_ver(0, 2, [{"e": "hazine_bul"}], aktor=2)


# D4
def test_islem_butunlugu():
    df = Defter()
    for h, p in (("a", 100), ("b", 0), ("c", 10)):
        df.hesap_ac(h, p)
    once = dict(df.bakiye)
    ok = df.islem([("a", "b", 60), ("c", "b", 50)], "ortaklik", 0, 0)  # c'nin 50'si yok
    assert ok is False and df.bakiye == once and not df.hareketler
    assert df.islem([("a", "b", 60), ("c", "b", 10)], "ortaklik", 0, 0) is True
    assert df.bakiye == {"a": 40, "b": 70, "c": 0}


# G8
def test_her_hareketin_nedeni_var():
    d = Dunya(8)
    d.calistir(20)
    assert all(h.tur and h.no for h in d.defter.hareketler)
    assert len({h.no for h in d.defter.hareketler}) == len(d.defter.hareketler)
    df = Defter()
    df.hesap_ac("a", 5)
    df.hesap_ac("b", 0)
    with pytest.raises(ValueError):
        df.aktar("a", "b", 1, "", 0, 0)


def test_gun_sonu_hesabi_defterden():
    d = Dunya(12)
    gunluk = {}
    for g in range(10):
        once = {h.hesap: d.defter.bakiye[h.hesap] for h in d.haneler}
        d.gun_isle()
        gunluk[g] = (once, {h.hesap: d.defter.bakiye[h.hesap] for h in d.haneler})
    for g, (once, sonra) in gunluk.items():
        for hesap in once:
            gs = d.defter.gun_sonu(hesap, g)
            assert gs["acilis"] == once[hesap] and gs["kapanis"] == sonra[hesap], (g, hesap)
            assert gs["acilis"] + gs["gelen"] - gs["giden"] == gs["kapanis"]


# E1
def test_para_pompasi_yok():
    """Dış dünyaya dokunmayan kapalı al-sat / borç döngüleri toplam serveti artıramaz."""
    for tohum in range(50):
        z = Zar(tohum)
        df = Defter()
        hs = [f"h{i}" for i in range(6)]
        for h in hs:
            df.hesap_ac(h, z.aralik(0, 500))
        t0 = df.toplam()
        for _ in range(300):
            a, b = z.sec(hs), z.sec(hs)
            df.aktar(a, b, z.aralik(1, 200), z.sec(["satis", "borc", "geri_odeme"]), 0, 0, kismi=z() < 0.5)
        assert df.toplam() == t0 and min(df.bakiye.values()) >= 0


# G1 (isim tekilliği)
def test_isimler_tekil():
    for tohum in range(20):
        d = Dunya(tohum)
        adlar = [h.ad for h in d.haneler]
        assert len(adlar) == len(set(adlar))


# S7
def test_bekleyen_testler_dilimli():
    esik = tomllib.loads((KOK / "esikler.toml").read_text(encoding="utf-8"))
    kapanan = set(esik["kapanan_dilimler"])
    for p in (KOK / "testler").glob("test_*.py"):
        metin = p.read_text(encoding="utf-8")
        for m in re.finditer(r"xfail\(([^)]*)\)", metin):
            arg = m.group(1)
            if "strict=True" not in arg and "reason" in arg:
                pytest.fail(f"{p.name}: xfail strict=True olmalı (S7)")
            d = re.search(r"dilim (\d+)", arg)
            if "reason" in arg:
                assert d, f"{p.name}: xfail bir dilime bağlı olmalı (S7)"
                assert int(d.group(1)) not in kapanan, f"{p.name}: kapanmış dilim {d.group(1)} için xfail kaldı (S7)"


def test_esikler_tek_dosyada():
    esik = tomllib.loads((KOK / "esikler.toml").read_text(encoding="utf-8"))
    assert esik["olcum"]["en_az_kosu"] >= 200


def test_kayit_yalniz_gun_basinda_ve_gunlukle():
    d = Dunya(6)
    d.calistir(5)
    k = json.loads(json.dumps(d.kaydet()))
    e = Dunya.yukle(k)
    assert e.haksiz_aclik() == d.haksiz_aclik() and len(e.gunluk_kayit) == len(d.gunluk_kayit)
    d.saat.saat = 11
    with pytest.raises(ValueError):
        d.kaydet()


def test_niyet_hedefi_dogrulanir():
    d = Dunya(2)
    for kotu in ([{"e": "cebe_el", "hedef": 999}], [{"e": "cebe_el", "hedef": 2}], [{"e": "git", "yer": "istanbul"}]):
        with pytest.raises(ValueError):
            d.niyet_ver(0, 2, kotu, aktor=2)


def test_firinda_yoktan_mal_ve_artik_pul_yok():
    """AI Studio: değirmenci buğdayı ödeyemese de ekmek çıkıyordu; kısmi un ödemesinde artık pul kalıyordu."""
    for tohum in range(20):
        d = Dunya(tohum)
        d.calistir(10)
        ayaklar = [x for x in d.defter.hareketler if x.tur == "un_bugday"]
        assert len(ayaklar) % 2 == 0
        for un, bugday in zip(ayaklar[::2], ayaklar[1::2]):
            adet = int(un.aciklama.split()[0])
            # K-0011: un fiyatı değirmencinin kararı, buğday köyün fiyatı; ikisi de somun başına tam pul, artık pul yok
            assert un.pul % adet == 0 and bugday.pul == adet * d.p.bugday_fiyat and bugday.hedef == "koy"  # K-0012: buğday köyden
        for r in d.gunluk_kayit:
            if r["sonuc"] == "pisirdi":
                assert r["adet"] > 0
