"""K-0036: usta batar, bina kalır, kiracı değişir. Bot da oyuncu da aynı `devral` eyleminden geçer (M5)."""
import json

from arayuz.oturum import Oturum
from cekirdek import Dunya
from cekirdek.parametreler import Parametreler

BOTSUZ = {"devir_heves_binde": 0}   # botlar beklesin; sahne oyuncuya kalsın


def _dunya(tohum=1211, **p):
    d = Dunya(tohum, p=Parametreler(**p))
    return d, d.hayat("Yusuf"), d.hayat("Hasan")


def _zenginles(d, h, pul):
    d.defter.aktar("koy", h.hesap, pul, "test_sermaye", d.saat.gun, d.saat.saat)


def _bosalt(d, h, tur="firin"):
    d._iflas(h, tur)
    return d.bos_dukkanlar[-1]["no"]


def _oyna(d, h, metin):
    Oturum(d, h.id).gonder(metin)
    d.gun_isle()
    return [k for k in d.gunluk_kayit if k["hane"] == h.id and k["gun"] == d.saat.gun - 1]


def test_batan_ustanin_dukkani_bos_kalir_ve_duyurulur():
    d, y, hasan = _dunya(**BOTSUZ)
    d.calistir(2)
    alisik, mahalle = [h.id for h in d.haneler if h.tercih.get("ekmek") == y.id], list(y.firin["mahalle"])
    no = _bosalt(d, y)
    assert y.firin is None and y.isyeri is None and d.bos_dukkanlar[0]["mahalle"] == mahalle and alisik
    ekran = Oturum(d, hasan.id).ekran()
    assert f"Boş dükkân #{no}" in ekran and "devir bedeli" in ekran


def test_devralan_oder_ve_dukkani_acar():
    d, y, hasan = _dunya(**BOTSUZ)
    d.calistir(2)
    alisik = {h.id for h in d.haneler if h.tercih.get("ekmek") == y.id} - {hasan.id}
    no = _bosalt(d, y)
    _zenginles(d, hasan, 3000)
    _oyna(d, hasan, f"devral {no}")
    assert hasan.firin and hasan.isyeri == "carsi" and not d.bos_dukkanlar
    assert [(x.kaynak, x.hedef, x.pul) for x in d.defter.hareketler if x.tur == "devir_bedeli"] == [(hasan.hesap, y.hesap, d.p.devir_bedeli)]
    assert {h.id for h in d.haneler if h.tercih.get("ekmek") == hasan.id} & alisik, "mahalle eski fırınına dönmedi"
    kayit = _oyna(d, hasan, "fiyat 11; un al 40; pişir 35; tezgah aç")
    assert any(k["sonuc"] == "pisirdi" and k["adet"] == 35 for k in kayit) and d.teklifler[hasan.id].fiyat == 11
    assert d.meslek(hasan) == "firinci" and hasan.firin["acemi"] > d.saat.gun


def test_dukkani_olan_ikinciyi_devralamaz():
    d, y, hasan = _dunya(**BOTSUZ)
    no = _bosalt(d, y)
    for h in (next(x for x in d.haneler if x.firin), d.hayat("Vartan"), d.haneler[d.makamlar["muhtesip"]]):
        k = [x for x in _oyna(d, h, f"devral {no}") if x["e"] == "devral"]
        assert k and k[0]["sonuc"] == "olmadi" and k[0]["neden"]
    assert len(d.bos_dukkanlar) == 1


def test_parasi_yetmeyen_devralamaz():
    d, y, hasan = _dunya(**BOTSUZ)
    no = _bosalt(d, y)
    d.defter.aktar(hasan.hesap, "koy", d.defter.bakiye[hasan.hesap], "test_yoksul", 0, d.saat.saat)
    k = [x for x in _oyna(d, hasan, f"devral {no}") if x["e"] == "devral"]
    assert k[0]["sonuc"] == "olmadi" and "yetmiyor" in k[0]["neden"] and hasan.firin is None


def test_eski_usta_bedelsiz_geri_acar():
    d, y, hasan = _dunya(**BOTSUZ)
    no = _bosalt(d, y)
    assert "bedelsiz" in Oturum(d, y.id).ekran()
    _oyna(d, y, f"devral {no}")
    assert y.firin and "acemi" not in y.firin and not any(x.tur == "devir_bedeli" for x in d.defter.hareketler)


def test_ayni_dukkani_iki_kisi_alamaz():
    d, y, hasan = _dunya(**BOTSUZ)
    no = _bosalt(d, y)
    oteki = next(h for h in d.haneler if h.tur == "hamal" and h.id != hasan.id)
    for h in (hasan, oteki):
        _zenginles(d, h, 3000)
        d.niyet_ver(d.saat.gun, h.id, [{"e": "bekle"}] * 3 + [{"e": "devral", "dukkan": no}])
    d.gun_isle()
    assert sum(1 for h in (hasan, oteki) if h.firin) == 1
    assert sorted(k["sonuc"] for k in d.gunluk_kayit if k["e"] == "devral" and k["hane"] in (hasan.id, oteki.id) and k.get("neden") != "zaten bir dükkânın var") == ["aldi", "olmadi"]


def test_oyuncu_dukkanini_birakir():
    d, y, hasan = _dunya(**BOTSUZ)
    d.calistir(1)
    k = _oyna(d, y, "tezgah aç; bekle; bekle; dükkânı bırak; rutin")
    assert y.firin is None and any(x["e"] == "dukkan_birak" and x["sonuc"] == "birakti" for x in k)
    d.calistir(3)
    assert d.defter.denetle(d.baslangic) == 0 and d.mal_mutabakati("ekmek") == 0


def test_rutin_dukkan_devralmaz():
    d, y, hasan = _dunya(devir_heves_binde=1000, devir_temkin_gun=0)
    _bosalt(d, y)
    _zenginles(d, hasan, 5000)
    assert any(n["e"] == "devral" for n in d.bot_niyeti(hasan)), "bot isteyecek durumda değil, sınama boş"
    assert not any(n["e"] == "devral" for n in Oturum(d, hasan.id).cevir("rutin")[0])


def test_firinsiz_sehir_cokmez():
    """Hiç fırın ve değirmen yokken de gün işler; insanlar aç kalır ama oyun yürür (K-0029)."""
    d, y, _ = _dunya(**BOTSUZ)
    d.calistir(2)
    for h in list(d.haneler):
        if d.dukkan_turu(h):
            _bosalt(d, h, d.dukkan_turu(h))
    d.calistir(15)
    assert d.saat.gun == 17 and len(d.bos_dukkanlar) == 6 and d.defter.denetle(d.baslangic) == 0
    e, y, _ = _dunya(**BOTSUZ)   # yalnız değirmenler giderse fırıncılar batmış sayılmaz
    for h in [x for x in e.haneler if x.degirmen]:
        _bosalt(e, h, "degirmen")
    e.calistir(10)
    assert sum(1 for h in e.haneler if h.firin) == 4


def test_devir_kapaliyken_eski_dunya():
    d, y, hasan = _dunya(devir_acik=0)
    d._iflas(y, "firin")
    assert not d.bos_dukkanlar
    d.calistir(5)
    assert not any(k["e"] == "devral" for k in d.gunluk_kayit)


def test_bos_dukkan_kayitta_yasar():
    d, y, _ = _dunya()
    d.calistir(3)
    _bosalt(d, y)
    e = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    for x in (d, e):
        x.calistir(30)
    assert d.ozet_izi() == e.ozet_izi()
    assert e.dukkan_sayac == d.dukkan_sayac >= 1


def test_yeni_ustanin_tutunma_sansi_var():
    """İlk sürümde yeni usta müşterisiz başlıyor, birikimini 25 günde yitiriyordu (bir şehirde üç yılda 43 devir).
    Olağan zamanda devralanların çoğu en az iki ay ayakta kalmalı."""
    kalan = toplam = 0
    for tohum in (1, 4, 7):
        d = Dunya(tohum)
        d.calistir(3)
        for f in [h for h in d.haneler if h.firin][:2]:
            d.defter.aktar(f.hesap, "koy", d.defter.bakiye[f.hesap], "test_yoksullasma", d.saat.gun, d.saat.saat)
            d._iflas(f, "firin")
        d.calistir(130)
        for o in [o for o in d.saat.gunluk if o.tur == "devir" and o.gun < 70 and o.veri["dukkan"] == "firin"]:
            toplam += 1
            kalan += not any(i.tur == "iflas" and i.aktor == o.aktor and 0 <= i.gun - o.gun < 60 for i in d.saat.gunluk)
    assert toplam >= 4 and kalan * 2 > toplam, (kalan, toplam)


def test_uzun_kosuda_dukkanlar_el_degistirir():
    """Kıtlıkta dükkânlar batar; bir yıl sonra şehir yeniden fırınlıdır ve kimse sistemin eliyle usta olmamıştır."""
    d = Dunya(7)
    d.olaylar.append({"tur": "kitlik", "gun": 20, "sure": 150, "carpan": 3})
    d.calistir(400)
    iflas = [o for o in d.saat.gunluk if o.tur == "iflas"]
    devir = [o for o in d.saat.gunluk if o.tur == "devir"]
    assert iflas and devir and sum(1 for h in d.haneler if h.firin) >= 3
    assert len(devir) == sum(1 for k in d.gunluk_kayit if k["e"] == "devral" and k["sonuc"] == "aldi")
    assert sum(1 for h in d.haneler if h.firin) + sum(1 for x in d.bos_dukkanlar if x["tur"] == "firin") == 4, "bina kayboldu ya da türedi"
    assert d.defter.denetle(d.baslangic) == 0 and d.haksiz_aclik() == 0
