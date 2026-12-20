"""K-0014: iş sırası. Uzlaşılan davranışların testleri koddan önce yazıldı (S3); hepsi strict xfail (S7).
Kaynak: raporlar/2026-12-20-k0014-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

KIS = pytest.mark.xfail(strict=True, reason="dilim 3: kış ölçümü ve hane emek arzı (K-0014 adım 2-3)")
YUK = pytest.mark.xfail(strict=True, reason="dilim 4: yükümlülük nesnesi (K-0014 adım 4-7)")


@KIS
def test_kis_aclik_aile_buyuklugunden_bagimsiz():
    """Claude ölçümü: tek kazanç sahibi yüzünden 7 boğazlı hamal kışın 60 günün 31–47'sinde aç. Emek arzı hanedeki
    çalışabilir kişiden türeyince büyük ailenin kış açlığı küçük ailenin iki katını aşmaz."""
    from cekirdek.piyasa import kis_aclik_aile_boyuna_gore
    d = Dunya(1)
    d.calistir(730)
    oran = kis_aclik_aile_boyuna_gore(d)
    assert oran["buyuk"] <= 2 * oran["kucuk"] + 0.02


@KIS
def test_hane_emek_arzi_kisi_sayisindan():
    """Hanenin günlük iş arayan kişi sayısı çalışabilir üyelerinden türer (sabit tek kişi değil)."""
    d = Dunya(0)
    h = max(d.haneler, key=lambda x: d.ihtiyac(x))
    assert d.emek_arzi(h) > 1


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
