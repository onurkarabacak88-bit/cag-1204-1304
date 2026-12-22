"""K-0029 ve K-0030 ölçütleri: henüz uygulanmadı (revizyon planı 6–7. maddeler ve ileriki dilimler). S7: strict xfail."""
import pytest

K29 = pytest.mark.xfail(strict=True, reason="dilim 5 (revizyon 6-7): K-0029 talep defteri ve işyeri/tarif genelleştirmesi")
K30 = pytest.mark.xfail(strict=True, reason="dilim 9 (ileride): K-0030 tarih motoru ve kâhya")


@K29
def test_kotu_fiyat_yalniz_firinciyi_batirir():
    raise NotImplementedError


@K29
def test_iki_firin_fiyatla_musteri_paylasir():
    raise NotImplementedError


@K29
def test_doymayan_sehir_yarin_fazla_pisirtir():
    raise NotImplementedError


@K30
def test_isyan_tarihinde_olur_baslatici_dunya_durumundan():
    raise NotImplementedError


@K30
def test_katilmayan_hane_isyan_bedeli_odemez():
    raise NotImplementedError


@K30
def test_kahya_oyuncudan_iyi_oynamaz_ve_yoktan_var_etmez():
    raise NotImplementedError


@K30
def test_birden_cok_oyuncu_ayni_hanede_tek_defter():
    raise NotImplementedError
