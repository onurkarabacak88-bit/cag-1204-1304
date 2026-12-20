"""K-0010: saati bilen planlayıcı."""
from cekirdek import Dunya
from cekirdek.parametreler import Parametreler
from cekirdek.planlayici import acik_turlar, karar


def test_planlayici_saat_cizelgesi():
    """Plan, gün çizelgesi uzunluğunda; turlar gün başından sofraya yayılır; ekmek çarşı açıkken alınır."""
    for k in ({}, {"carsi_acilis": 12}, {"carsi_kapanis": 10}, {"tur_sayisi": 4}):
        d = Dunya(3, p=Parametreler(**k))
        saatler = d.tur_saatleri()
        assert saatler[0] == d.p.gun_basi and max(saatler) < d.p.sofra_saati
        assert saatler == sorted(set(saatler))                               # her tur ayrı saat
        for h in d.haneler:
            g = d.gorunum(h)
            plan = karar(h.id, g)
            assert len(plan) == len(saatler)
            carsi = acik_turlar(g, "carsi")
            for t, a in enumerate(plan):
                if a["e"] in ("ekmek_al", "firin_isle"):
                    assert t in carsi, (k, h.tur, t, a)
            if not h.firin and carsi:
                assert plan[carsi[-1]] == {"e": "ekmek_al", "son_cagri": True}   # son çağrı


def test_yedek_son_cagriyi_ezmez():
    """İş bulamayan hamalın yedek planı boş turlara yazılır; son çağrı yerinde kalır, günün ekmeği alınır."""
    d = Dunya(9)
    d.calistir(10)
    odun = [r for r in d.gunluk_kayit if r["e"] == "odun"]
    assert odun                                                            # yedek plan gerçekten çalıştı
    assert d.haksiz_aclik() == 0
    bos_kalan = {(r["hane"]) for r in d.gunluk_kayit if r["e"] == "is_ara" and r["sonuc"] == "bos"}
    son = [o for o in d.saat.gunluk if o.tur == "aclik" and o.aktor in bos_kalan and o.veri.get("haksiz")]
    assert not son


def test_rastgele_gecerli_takvimde_haksiz_aclik_yok():
    """G3 her geçerli parametrede: sicilin izin verdiği rastgele takvim ve mekân kümeleri (tohumlu, deterministik)."""
    from cekirdek.parametreler import TANIM
    from cekirdek.saat import Zar
    z, denenen = Zar(1211), 0
    takvim = [p for p in TANIM if p.grup in ("takvim", "mekan")]
    while denenen < 15:
        k = {p.ad: z.aralik(p.alt, p.ust) for p in z.karistir(list(takvim))[:3]}
        try:
            P = Parametreler(**k)
        except ValueError:
            continue
        denenen += 1
        d = Dunya(denenen, p=P)
        d.calistir(8)
        assert d.haksiz_aclik() == 0, k
