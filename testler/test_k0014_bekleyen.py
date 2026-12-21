"""K-0014: iş sırası. Uzlaşılan davranışların testleri koddan önce yazıldı (S3); hepsi strict xfail (S7).
Kaynak: raporlar/2026-12-20-k0014-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

YUK = pytest.mark.xfail(strict=True, reason="dilim 4: yükümlülük nesnesi (K-0014 adım 4-7)")


def test_hane_emek_arzi_kisi_sayisindan():
    """Hanenin çalışan sayısı tek kişi değil (K-0022). Fable (K-0023): sayı emeğe bağlı olmalı; ikinci çalışanı olan
    hamal hanesi gerçekten çalışır (yün alır, ip eğirir). Kişiden türetme K-0021 bağlanınca."""
    d = Dunya(0)
    h = max((x for x in d.haneler if x.tur == "hamal"), key=lambda x: d.ihtiyac(x))
    assert d.emek_arzi(h) > 1
    d.calistir(10)
    # Codex (K-0024): şehirde herhangi biri değil, SEÇİLEN hane çalışmalı: yününü o alır, ipi onun partisidir
    assert any(x.tur == "yun_alim" and x.kaynak == h.hesap for x in d.defter.hareketler)
    ipler = {x.parti for x in d.mal.hareketler if x.tur == "ip_egirme" and x.cins == "donusum_cikti"}
    assert any(h.hesap in d.mal.partiler[n].sahipler for n in ipler if n in d.mal.partiler)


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
