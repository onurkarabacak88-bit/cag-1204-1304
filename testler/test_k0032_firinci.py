"""K-0032: fırıncı kendi işinin sahibi. Fiyat, gramaj, un, odun, pişirme, eve ayırma; kalem kalem devralma."""
import json

import pytest

from arayuz.oturum import Oturum
from cekirdek import Dunya
from cekirdek.parametreler import BINDE, Parametreler

BEKLE12 = [{"e": "bekle"}] * 12


def _yusuf(tohum=1211, **p):
    d = Dunya(tohum, p=Parametreler(**p))
    return d, d.hayat("Yusuf"), Oturum(d, d.hayat_haneleri["Yusuf"])


def _kayit(d, h, e, gun):
    return [k for k in d.gunluk_kayit if k["hane"] == h.id and k["e"] == e and k["gun"] == gun]


def test_firinci_kendi_fiyatini_koyar_kural_ezmez():
    d, y, ot = _yusuf()
    ot.gonder("fiyat 15; tezgah aç; bekle; bekle; bekle; bekle; bekle; bekle; bekle; bekle; bekle")
    d.gun_isle()
    assert d.teklifler[y.id].fiyat == 15, "akşam indirimi sahibin fiyatını düşürdü"
    for _ in range(5):
        d.gun_isle()
        assert d.teklifler[y.id].fiyat == 15, "ertesi gün kural fiyatı değiştirdi"
    ot.gonder("fiyat olağan; rutin")
    d.calistir(3)
    assert d.teklifler[y.id].fiyat != 15


def test_fiyat_narhla_kesilmez_ihlal_kaydedilir():
    d, y, ot = _yusuf()
    d.niyet_ver(0, d.makamlar["kadi"], [{"e": "bekle"}] * 2 + [{"e": "narh"}])   # K-0037: narhı kadı ilan eder
    d.gun_isle()
    ot.gonder("fiyat 90; tezgah aç")
    d.gun_isle()
    assert d.narh and d.teklifler[y.id].fiyat == 90
    assert any(o.tur == "narh_ihlali" and o.aktor == y.id for o in d.saat.gunluk)


def test_satici_olmayan_fiyat_koyamaz_nedeni_yazilir():
    d = Dunya(1211)
    h = d.hayat("Hasan")
    Oturum(d, h.id).gonder("fiyat ekmek 5; iş ara")
    d.gun_isle()
    k = _kayit(d, h, "fiyat", 0)
    assert k[0]["sonuc"] == "olmadi" and k[0]["neden"]


def test_fiyat_komutu_tur_harcamaz():
    d, y, ot = _yusuf()
    plan, _ = ot.cevir("fiyat 12; pişir 30; git ev")
    assert [n["e"] for n in plan[:3]] == ["fiyat", "pisir", "git"] and len(plan) == 2 + len(d.tur_saatleri())


def test_eldeki_unla_pisirir_ve_stok_kalir():
    d, y, ot = _yusuf()
    ot.gonder("un al 50; pişir 30; eve ayır 6; tezgah aç")
    d.gun_isle()
    assert d.un_stogu(y) == 20 and d.gunluk_kayit
    assert _kayit(d, y, "firin", 0)[0]["adet"] == 30
    assert d.mal_mutabakati("un") == d.mal_mutabakati("ekmek") == 0
    ot.gonder("pişir 100; un al 0; tezgah aç")   # eldekinden fazlasını isteyemez
    d.gun_isle()
    assert _kayit(d, y, "firin", 1)[-1]["adet"] == 20 and d.un_stogu(y) == 0


def test_hafif_somun_ayni_undan_cok_cikar_ve_agirligi_kalir():
    d, y, ot = _yusuf(hamur_sapma_binde=0)
    ot.gonder("gramaj 80; un al 40; pişir 100; tezgah aç")
    d.gun_isle()
    assert _kayit(d, y, "firin", 0)[0]["adet"] == 50
    somun = [x for x in d.mal.partiler.values() if x.mal == "ekmek" and x.usta == y.id]
    assert somun and all(x.agirlik == 800 for x in somun), "ağırlık satılırken ya da bölünürken kayboldu"


def test_un_bozulur_ve_depo_sinirlidir():
    d, y, ot = _yusuf(un_omur_gun=5, un_depo=40)
    ot.gonder("un al 200; pişir 0")
    d.gun_isle()
    assert d.un_stogu(y) == 40
    d.calistir(6)
    assert d.un_stogu(y) == 0 and any(k["sonuc"] == "un_bozuldu" for k in d.gunluk_kayit if k["e"] == "firin")


def test_hicbir_sey_yapmayan_firinci_satamaz_ama_dukkani_kapanmaz():
    """Tasarımcı (23 Aralık): "gerçek oyuncu hiçbir şey yapmayabilir ama bunun sonuçlarını yaşayacağı bir mekanizma"."""
    d, y, ot = _yusuf()
    ot.gonder("pişir 40; un al 40; tezgah aç")
    d.gun_isle()
    kese, musteri = d.defter.bakiye[y.hesap], sum(1 for h in d.haneler if h.tercih.get("ekmek") == y.id)
    for _ in range(10):
        d.niyet_ver(d.saat.gun, y.id, list(BEKLE12))
        d.gun_isle()
    assert y.firin is not None, "kendi isteğiyle pişirmeyen iflas etti (K-0032 madde 8)"
    assert d.defter.bakiye[y.hesap] <= kese
    assert sum(1 for h in d.haneler if h.tercih.get("ekmek") == y.id) < musteri or musteri == 0


def test_dort_senaryoda_sehir_ayakta():
    """Codex'in dört senaryosu: hiç pişirmez, hep 100 pula satar, unun çoğunu alır, iki fırın aynı gün durur."""
    for ad, metin in (("pişirmez", "pişir 0"), ("100 pul", "fiyat 100; tezgah aç"), ("un toplar", "un al 400; pişir 40; tezgah aç")):
        d, y, ot = _yusuf(7)
        for _ in range(20):
            ot.gonder(metin)
            d.gun_isle()
        assert d.defter.denetle(d.baslangic) == 0, ad
        yiyen = sum(1 for h in d.haneler if d.son_sofra[h.id][1])
        assert yiyen * 2 > len(d.haneler), f"{ad}: şehrin çoğu aç kaldı"
    d, y, ot = _yusuf(7)
    ikinci = next(h for h in d.haneler if h.firin and h.id != y.id)
    for _ in range(5):
        for h in (y, ikinci):
            d.niyet_ver(d.saat.gun, h.id, [{"e": "pisir", "adet": 0}] + list(BEKLE12))
        d.gun_isle()
    assert sum(1 for h in d.haneler if d.son_sofra[h.id][1]) * 2 > len(d.haneler)


@pytest.mark.parametrize("bozuk", [{"e": "pisir", "adet": -3}, {"e": "pisir", "adet": 1.5}, {"e": "fiyat", "pul": -1}, {"e": "gramaj", "binde": True}])
def test_bozuk_karar_kapida_reddedilir(bozuk):
    d, y, _ = _yusuf()
    with pytest.raises(ValueError):
        d.niyet_ver(0, y.id, [bozuk])


def test_dukkan_kararlari_kayitta_yasar():
    d, y, ot = _yusuf()
    ot.gonder("fiyat 14; gramaj 90; un al 60; pişir 30; tezgah aç")
    d.gun_isle()
    e = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    d.calistir(4)
    e.calistir(4)
    assert d.ozet_izi() == e.ozet_izi() and e.hayat("Yusuf").firin["sahibi"] == 14 * BINDE
