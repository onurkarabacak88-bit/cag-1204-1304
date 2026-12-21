"""K-0025: Codex'in K-0024 denetiminde kalan küçük bulgular."""
from cekirdek import Dunya


def test_rakip_siralamasindan_bagimsiz_fiyat_karari():
    """Codex (2.1): aynı gözlemlere sahip satıcıların fiyatı, programın satıcıları hangi sırayla güncellediğine bağlı
    olmamalı. Rakip fiyatı dünkü ilandan okunur; ilk gün de (K-0025: ilan açılışta yazılır)."""
    def kur(ters):
        d = Dunya(3)
        if ters:
            asil = d._saticilar
            d._saticilar = lambda mal: list(reversed(asil(mal)))
        d.calistir(6)
        return {h.id: (h.firin or h.bakkal or h.degirmen)["fiyat_binde"]
                for h in d.haneler if h.firin or h.bakkal or h.degirmen}
    duz, ters = kur(False), kur(True)
    assert duz and duz == ters


def test_haftalik_katik_stoklama():
    """Codex (K-0016 bulgu 43): hane yalnız günlük eksikle sınırlı kalmaz; niyet verirse haftalık katık alır.
    Yarının ekmek parası yine önce ayrılır; mutabakat bozulmaz."""
    d = Dunya(0)
    h = next(x for x in d.haneler if x.tur == "zanaat")   # kesesi yeten bir hane
    d.niyet_ver(0, h.id, [{"e": "ekmek_al", "katik_gun": 7} if d.p.carsi_acilis <= sa < d.p.carsi_kapanis else {"e": "bekle"}
                          for sa in d.tur_saatleri()])
    d.calistir(1)
    alinan = sum(x.pul for x in d.defter.hareketler if x.kaynak == h.hesap and x.tur == "katik")
    assert alinan > d.katik_ihtiyac(h) * d.p.katik_fiyat
    assert d.ev_katigi(h) >= d.katik_ihtiyac(h) * 5      # akşam bir günlüğü yendi, haftalığın çoğu kaldı
    assert d.katik_mutabakati() == 0
