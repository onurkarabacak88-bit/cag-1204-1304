"""K-0009 (öneri): fiyat piyasadan doğar, narh, sınırlı dış dünya, dayanaklı sayılar. Önce kırmızı (S3, S7).
Her test, tartışma bitip dilim 3a/3b yazılınca yeşile dönecek; o zamana kadar strict xfail."""
import pathlib

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import KAYNAKLAR, TANIM

KOK = pathlib.Path(__file__).resolve().parent.parent
BEKLE = pytest.mark.xfail(strict=True, reason="dilim 3: K-0009 piyasa; kalanlar 3b (ambar, hasat) ve 3c (kervan, köy, ücret)")


def _sok(**k):
    from cekirdek.piyasa import kitlik_soku  # henüz yok
    return kitlik_soku(**k)


def test_maliyet_alti_satis_gerekceli():
    """Codex: maliyet altı satış yasak değil (nakit sıkışması, vade, stok eritme); ama her birinin kayıtlı nedeni var."""
    from cekirdek.piyasa import GEREKCELER, maliyet_alti_satislar
    d = Dunya(1)
    d.calistir(30)
    assert all(s.gerekce in GEREKCELER for s in maliyet_alti_satislar(d))


def test_kitlikta_ekmek_pahalanir():
    from cekirdek.piyasa import ekmek_fiyat_ortalamasi, reel_gundelik
    a, b = Dunya(1), Dunya(1, olaylar=[_sok(gun=5, carpan=4)])
    a.calistir(35)
    b.calistir(35)
    assert ekmek_fiyat_ortalamasi(b, 20, 35) > ekmek_fiyat_ortalamasi(a, 20, 35)
    assert reel_gundelik(b, 20, 35) < reel_gundelik(a, 20, 35)


def test_fiyat_yapiskan():
    from cekirdek.piyasa import gunluk_fiyat_degisimleri
    d = Dunya(2)
    d.calistir(30)
    assert all(abs(x) <= d.p.fiyat_adim_binde for x in gunluk_fiyat_degisimleri(d))


def test_narh_tavan():
    from cekirdek.piyasa import narh_ustu_acik_satislar
    d = Dunya(3)
    d.calistir(30)
    assert narh_ustu_acik_satislar(d) == []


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


def test_kaynak_kiyas_atifli():
    assert "kiyas" in KAYNAKLAR
    tablo = (KOK / "kaynaklar" / "parametre-dayanaklari.md").read_text(encoding="utf-8")
    for p in TANIM:
        if p.kaynak in ("kiyas", "tarih"):
            assert f"`{p.ad}`" in tablo and p.atif, p.ad


def test_fiyat_kurali_saf_ve_kilitsiz():
    """Fable: kural yalnız görünümden; 9 pulda 1 pulluk hareket mümkün; adım aşılmaz."""
    from cekirdek.piyasa import yeni_fiyat
    g = {"fiyat_binde": 9000, "maliyet_binde": 8000, "satildi": 40, "pisirildi": 40, "mal_kalmadi": 12,
         "pahali_buldu": 0, "rakip_binde": [9000, 9500]}
    assert yeni_fiyat(g) > 9000 and yeni_fiyat(g) - 9000 <= 9000 * 15 // 100


@BEKLE
def test_sok_sonumlenir_ve_geri_doner():
    """Fable + Codex: aynı tohumla sakin ve kıtlık koşusu; salınım sönümlenir, şok kalkınca fiyat bandına döner."""
    from cekirdek.piyasa import ekmek_fiyat_serisi, tepe_cukur_genlikleri
    sakin, kitlik = Dunya(5), Dunya(5, olaylar=[_sok(gun=10, carpan=2, sure=30)])
    sakin.calistir(120)
    kitlik.calistir(120)
    g = tepe_cukur_genlikleri(ekmek_fiyat_serisi(kitlik, 10, 120))
    assert all(b <= a for a, b in zip(g, g[1:]))
    assert abs(ekmek_fiyat_serisi(kitlik, 110, 120)[-1] - ekmek_fiyat_serisi(sakin, 110, 120)[-1]) * 10 <= ekmek_fiyat_serisi(sakin, 110, 120)[-1]


def test_para_stogu_uzun_kosu():
    """Fable: 10 yıl, köye para sızıntısıyla deflasyon yok; şehrin toplam kesesi bantta.
    K-0012 itirazı: açılış keseleri (tahmin) dengenin altında; ilk yıl ısınmadır. Bant ilk yılın sonuna göre ölçülür,
    ve kese hiçbir yıl açılışın altına düşmez (deflasyon yok)."""
    from cekirdek.piyasa import sehir_kesesi
    for tohum in range(5):
        d = Dunya(tohum)
        bas = sehir_kesesi(d)
        d.calistir(365)
        isinmis = sehir_kesesi(d)
        for _ in range(9):
            d.calistir(365)
            assert bas <= sehir_kesesi(d) and isinmis // 2 <= sehir_kesesi(d) <= isinmis * 2, tohum
        assert d.defter.denetle(d.baslangic) == 0


def test_dis_ticaret_hesabi():
    """Codex: kervan ve köy kesesi açıklamasız yenilenmez; köy şehirden de alır."""
    from cekirdek.piyasa import dis_hesap
    d = Dunya(6)
    d.calistir(90)
    h = dis_hesap(d)
    assert h["aciklamasiz_yenilenme"] == 0 and h["koy_alimi"] > 0
