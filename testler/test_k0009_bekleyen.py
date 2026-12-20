"""K-0009 (öneri): fiyat piyasadan doğar, narh, sınırlı dış dünya, dayanaklı sayılar. Önce kırmızı (S3, S7).
Her test, tartışma bitip dilim 3a/3b yazılınca yeşile dönecek; o zamana kadar strict xfail."""
import pathlib

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import KAYNAKLAR, TANIM

KOK = pathlib.Path(__file__).resolve().parent.parent
BEKLE = pytest.mark.xfail(strict=True, reason="dilim 3: K-0009 piyasa")


def _sok(**k):
    from cekirdek.piyasa import kitlik_soku  # henüz yok
    return kitlik_soku(**k)


@BEKLE
def test_maliyet_alti_satis_yok():
    from cekirdek.piyasa import maliyet_alti_satislar
    d = Dunya(1)
    d.calistir(30)
    assert maliyet_alti_satislar(d) == []          # bayatlayacak mal ve iflas dışında


@BEKLE
def test_kitlikta_ekmek_pahalanir():
    from cekirdek.piyasa import ekmek_fiyat_ortalamasi, reel_gundelik
    a, b = Dunya(1), Dunya(1, olaylar=[_sok(gun=5, carpan=4)])
    a.calistir(35)
    b.calistir(35)
    assert ekmek_fiyat_ortalamasi(b, 20, 35) > ekmek_fiyat_ortalamasi(a, 20, 35)
    assert reel_gundelik(b, 20, 35) < reel_gundelik(a, 20, 35)


@BEKLE
def test_fiyat_yapiskan():
    from cekirdek.piyasa import gunluk_fiyat_degisimleri
    d = Dunya(2)
    d.calistir(30)
    assert all(abs(x) <= d.p.fiyat_adim_binde for x in gunluk_fiyat_degisimleri(d))


@BEKLE
def test_narh_tavan():
    from cekirdek.piyasa import narh_ustu_acik_satislar
    d = Dunya(3)
    d.calistir(30)
    assert narh_ustu_acik_satislar(d) == []


@BEKLE
def test_dis_dunya_sinirli():
    from cekirdek.piyasa import kervansiz_dis_satislar
    d = Dunya(4)
    d.calistir(30)
    assert kervansiz_dis_satislar(d) == []


@BEKLE
def test_etkisiz_parametre_yok():
    from cekirdek.parametreler import ETKISIZ_GEREKCE   # gerekçeli istisnalar; gerisi ölçümle etkili olmalı
    rapor = (KOK / "raporlar").glob("*-duyarlilik.md")
    son = sorted(rapor)[-1].read_text(encoding="utf-8")
    etkisiz = [a.strip("` ") for a in son.split("**Etkisiz")[1].split(":**")[1].split("\n")[0].split(",") if a.strip()]
    assert set(etkisiz) <= set(ETKISIZ_GEREKCE)


@BEKLE
def test_kaynak_kiyas_atifli():
    assert "kiyas" in KAYNAKLAR
    tablo = (KOK / "kaynaklar" / "parametre-dayanaklari.md").read_text(encoding="utf-8")
    for p in TANIM:
        if p.kaynak in ("kiyas", "tarih"):
            assert f"`{p.ad}`" in tablo and p.atif, p.ad
