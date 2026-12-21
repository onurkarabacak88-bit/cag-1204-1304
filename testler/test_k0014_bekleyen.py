"""K-0014: iş sırası. Uzlaşılan davranışların testleri koddan önce yazıldı (S3); hepsi strict xfail (S7).
Kaynak: raporlar/2026-12-20-k0014-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

YUK = pytest.mark.xfail(strict=True, reason="dilim 4: yükümlülük nesnesi (K-0014 adım 4-7)")


def test_hane_emek_arzi_kisi_sayisindan():
    """Hanenin çalışan sayısı tek kişi değil (K-0022). Fable (K-0023): sayı emeğe bağlı olmalı; ikinci çalışanı olan
    hamal hanesi gerçekten çalışır (yün alır, ip eğirir). Kişiden türetme K-0021 bağlanınca."""
    d = Dunya(0)
    for h in d.haneler:   # K-0025: emek kişiden türer; K-0028: katalog hanesi kendi yetişkin sayısıyla (dul: bir)
        m = d.katalog_meslegi(h)
        assert d.emek_arzi(h) == (d._sayi(m.yetiskin) if m is not None and m.yetiskin is not None else d.p.acilis_yetiskin)
    d.calistir(90)
    # Codex (K-0024): şehirde herhangi biri değil, belli bir hane çalışmalı: yününü o alır, ipi onun partisidir.
    # K-0025: eğiren her hane iki el sahibidir ve eğirdiği akşam kesesi geçim süresince erimişti.
    egirenler = {x.kaynak for x in d.defter.hareketler if x.tur == "yun_alim"}
    assert egirenler
    satanlar = {x.hedef for x in d.defter.hareketler if x.tur == "ip_satisi"}
    for h in d.haneler:
        if h.hesap in egirenler:   # yün alan hane ya ipini sattı ya ipi elinde: yün boşa gitmedi
            assert d.emek_arzi(h) > 1
            assert h.hesap in satanlar or d.mal.tek_sahipli(h.hesap, "ham")


@YUK
def test_gundelik_karsilikli_yukumluluk():
    """Codex: sabah tutulan hamalın akşam ücreti iki yönlü bir yükümlülüktür. Kabul olmadan doğmaz; iş bitince
    alacak doğar; işveren ödemezse alacak kaybolmaz; kısmi ödeme kalanı doğru azaltır; kaydet-yükle aynı iz."""
    from cekirdek.yukumluluk import YukumlulukDefteri
    yd = YukumlulukDefteri()
    y = yd.ac(tur="hizmet", borclu="h1", alacakli="h2", tutar=100, vade_an=17)
    yd.ode(y, 40, an=18)
    assert yd.kalan(y) == 60 and yd.durum(y, an=18) == "temerrut"


@YUK
def test_emanet_vade_temerrut():
    """Fable, Gemini: emanette sahiplik değişmez, yalnız zilyet; emanetçi satamaz ve emanet onun haczine girmez
    (Codex); vade + 1 saatte temerrüt; kapı kapalıysa mazeret; üçüncü hane bilmez."""
    from cekirdek.yukumluluk import YukumlulukDefteri
    yd = YukumlulukDefteri()
    y = yd.ac(tur="emanet", borclu="h1", alacakli="h2", parti=1, vade_an=13)
    assert yd.durum(y, an=14, kapilar_kapali=True) == "mazeret"
    assert yd.durum(y, an=14) == "temerrut"
    assert not yd.gorur(y, "h3")


@YUK
def test_karsi_teklif_fiyat_ve_vade():
    """Dördü de: tek karşı teklif, fiyat ve vade üstünde. Reddedilince yükümlülük doğmaz; kabul edilince yalnız kabul
    edilen şartlar bağlar. Tezgâh ekmeğine uygulanmaz."""
    from cekirdek.teklif import karsi_teklif
    assert karsi_teklif is not None


@YUK
def test_kefil_onay_ve_rucu():
    """AI Studio: kefil onaysız yazılamaz; kefil ödeyince borçludan rücu alacağı doğar; aynı alacak iki kez
    (borçlu ve kefilden) tahsil edilemez (Codex)."""
    from cekirdek.yukumluluk import YukumlulukDefteri
    yd = YukumlulukDefteri()
    with pytest.raises(ValueError):
        yd.ac(tur="para", borclu="h1", alacakli="h2", tutar=100, vade_an=20, kefil="h3", kefil_onay=False)
