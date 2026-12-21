"""K-0025 (iş sırası 3a): kişi haneye bağlanır. Codex'in en küçük adımı (K-0024 denetimi, 4.3): hane büyüklüğü üye
listesinden türer; yaş, çalışabilirlik ve beslenme kişiden gelir; ev emeğinin kararı boğaz sayısından değil hanenin
geçim açığından doğar. Evlilik, gebelik, hastalık, doğum ve ölüm motoru yok (dilim 8)."""
import pytest

from cekirdek import Dunya
from cekirdek.kisi import Kisi
from cekirdek.parametreler import AY_GUN, GUN_SAAT, YIL_AY

YIL_SAAT = AY_GUN * YIL_AY * GUN_SAAT


def _bilesim(d, h, yetiskin, cocuk_yaslari):
    """Haneyi verilen bileşimle yeniden kurar (test kurgusu): eski üyeler hane dışına alınır."""
    an = d.an()
    for kid in h.uyeler:
        d.kisiler.kisiler[kid].hane = None
    h.uyeler = []
    for _ in range(yetiskin):
        d.uye_ekle(h, an - (d.p.yetiskin_yasi + 10) * YIL_SAAT)
    for y in cocuk_yaslari:
        d.uye_ekle(h, an - y * YIL_SAAT)


def test_hane_buyuklugu_uyelerden_turer():
    """Codex: ayrı bir sayaç aynı bilgiyi tekrar tutmaz. Hanede kişi sayısı alanı yoktur; büyüklük yaşayan üyelerdir."""
    d = Dunya(0)
    assert not hasattr(d.haneler[0], "kisi")
    for h in d.haneler:
        assert h.uyeler and d.uye_sayisi(h) == len(h.uyeler)
        assert all(d.kisiler.kisiler[k].hane == h.id for k in h.uyeler)
    assert d.p.kisi_alt <= min(d.uye_sayisi(h) for h in d.haneler)
    assert max(d.uye_sayisi(h) for h in d.haneler) <= d.p.kisi_ust


def test_cocuk_yetiskin_kadar_tuketmez():
    d = Dunya(0)
    a, b = d.haneler[0], d.haneler[1]
    _bilesim(d, a, 2, [9, 7, 5, 3])
    _bilesim(d, b, 6, [])
    assert d.uye_sayisi(a) == d.uye_sayisi(b)
    assert d.ihtiyac(a) < d.ihtiyac(b)
    assert d.katik_ihtiyac(a) < d.katik_ihtiyac(b)


def test_ayni_buyuklukte_farkli_bilesim():
    """Codex'in kritik senaryosu: 2 yetişkin + 3 çocuk ile 4 yetişkin + 1 çocuk; emek ve tüketim farklılaşır."""
    d = Dunya(0)
    a, b = d.haneler[0], d.haneler[1]
    _bilesim(d, a, 2, [8, 6, 4])
    _bilesim(d, b, 4, [5])
    assert d.uye_sayisi(a) == d.uye_sayisi(b) == 5
    assert d.emek_arzi(a) < d.emek_arzi(b)
    assert d.ihtiyac(a) < d.ihtiyac(b)


def test_olu_uyenin_emegi_ve_tuketimi_duser():
    d = Dunya(0)
    h = d.haneler[0]
    _bilesim(d, h, 3, [])
    once = (d.uye_sayisi(h), d.emek_arzi(h), d.ihtiyac(h))
    d.kisiler.oldu(h.uyeler[-1], d.an())
    sonra = (d.uye_sayisi(h), d.emek_arzi(h), d.ihtiyac(h))
    assert sonra[0] == once[0] - 1 and sonra[1] == once[1] - 1 and sonra[2] < once[2]


def test_kisi_yas_alinca_emek_kapasitesi_degisebilir():
    """Çocuk çalışma yaşına gelince hanenin emek arzı artar (yaş, doğum anından ve dünyanın saatinden türer)."""
    d = Dunya(0)
    h = d.haneler[0]
    _bilesim(d, h, 2, [d.p.calisma_yasi - 1])
    once = d.emek_arzi(h)
    d.saat.gun += AY_GUN * YIL_AY
    assert d.emek_arzi(h) == once + 1


def test_ikinci_yetiskin_yoksa_ip_egirilmez():
    """Tek çalışabilir kişili hane (dul ve küçük çocuklar) geçimi açık da olsa ip eğiremez: eğirecek el yok."""
    d = Dunya(0)
    h = next(x for x in d.haneler if x.tur == "hamal")
    _bilesim(d, h, 1, [6, 4])
    h.kese_izi = list(range(d.p.gecim_bakis_gun, 0, -1))   # geçim açığı: kese eriyor
    assert d.ev_emegi_ister(h) is False
    _bilesim(d, h, 2, [6, 4])
    assert d.ev_emegi_ister(h) is True


def test_ev_emegi_gecim_acigindan():
    """K-0022'nin 'beş boğaz' eşiği yerine: ikinci el ancak hanenin kendi kesesi son günlerde eriyorsa çalışır.
    Kesesi artan kalabalık hane eğirmez; kesesi eriyen küçük hane eğirir (yalnız kendi kesesini bilir, G11)."""
    d = Dunya(0)
    h = next(x for x in d.haneler if x.tur == "hamal")
    _bilesim(d, h, 2, [])
    n = d.p.gecim_bakis_gun
    h.kese_izi = list(range(n))            # artıyor
    assert d.ev_emegi_ister(h) is False
    h.kese_izi = list(range(n, 0, -1))     # eriyor
    assert d.ev_emegi_ister(h) is True
    h.kese_izi = h.kese_izi[:n - 1]        # yeterli geçmiş yok: karar verilmez
    assert d.ev_emegi_ister(h) is False


def test_kisi_ve_uyelik_kayitla_doner():
    import json
    d = Dunya(0)
    d.calistir(3)
    y = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    assert [h.uyeler for h in y.haneler] == [h.uyeler for h in d.haneler]
    assert {k: (v.dogum_an, v.hane) for k, v in y.kisiler.kisiler.items()} == \
           {k: (v.dogum_an, v.hane) for k, v in d.kisiler.kisiler.items()}
    assert y.ozet_izi() == d.ozet_izi()
