"""K-0038: kazanç yapılan işe göre dengelenir; nedeni dünyadadır, maaş ya da destek yoktur."""
from collections import Counter

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import BINDE
from cekirdek.piyasa import gecim_oranlari

YIL = 365


@pytest.fixture(scope="module")
def dunyalar():
    cik = []
    for tohum in (1, 2, 1211):
        d = Dunya(tohum)
        d.calistir(YIL)
        cik.append(d)
    return cik


def _ortalama(dunyalar, *turler):
    x = [o for d in dunyalar for hane, o in gecim_oranlari(d).items() if d.haneler[hane].tur in turler]
    return sum(x) / len(x)


def test_usta_vasifsizdan_az_kazanmaz(dunyalar):
    hamal = _ortalama(dunyalar, "hamal")
    assert hamal >= BINDE, "hamal emeğiyle geçinemiyor"
    for tur in ("zanaat", "sarac", "debbag", "degirmenci"):
        assert _ortalama(dunyalar, tur) > hamal, tur
    assert _ortalama(dunyalar, "firinci") * 10 >= hamal * 9, "fırıncı sermayesiyle hamaldan belirgin az kazanıyor"


def test_hicbir_meslek_surekli_ac_kalmaz(dunyalar):
    for d in dunyalar:
        ac = Counter(o.aktor for o in d.saat.gunluk if o.tur == "aclik")
        for h in d.haneler:
            assert ac[h.id] * 10 <= YIL, f"tohum {d.tohum}: {h.ad} yılın onda birinden çok aç"


def test_esit_fiyatta_musteri_bolunur():
    d = Dunya(1)
    h = d.haneler[0]
    h.tercih.pop("un", None)
    a, b = [(x, x.degirmen) for x in d.haneler if x.degirmen]
    a[1]["bugun"]["satildi"] = 40
    assert d._satici_sec(h, "un", [a, b]).id == b[0].id, "eşit fiyatta kalabalık değirmene gitti"


def test_degirmenin_gunluk_gucu_sinirli(dunyalar):
    for d in dunyalar:
        en_cok = max((dg.degirmen["gecmis"][-1]["satildi"] for dg in d.haneler if dg.degirmen), default=0)
        assert 0 < en_cok <= d.p.degirmen_gunluk


def test_dul_ipini_dokumaciya_satar(dunyalar):
    for d in dunyalar:
        dul = d.hayat("Hatice")
        assert any(x.tur == "ip_satisi" and x.hedef == dul.hesap for x in d.defter.hareketler)
        assert d.satilabilir(dul.id, "ham") <= 10, "ip evde yığılıyor"


def test_darda_kalan_esnaf_gundelige_cikar():
    d = Dunya(1)
    z = next(h for h in d.haneler if h.tur == "zengin")
    dul = d.hayat("Hatice")
    assert not any(n["e"] == "is_ara" for n in d.bot_niyeti(z))
    for h in (z, dul):
        d.defter.aktar(h.hesap, "koy", d.defter.bakiye[h.hesap], "deneme", 0, 5)
    assert any(n["e"] == "is_ara" for n in d.bot_niyeti(z))
    assert not any(n["e"] == "is_ara" for n in d.bot_niyeti(dul)), "tek başına çocuk bakan kadın çocukları bırakıp hana gitti"
