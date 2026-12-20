"""Dilim 2'nin kilitlediği sözleşmeler. Bugün kırmızı (S3: önce test); K-0003 ile kapanır."""
import pytest

from cekirdek import Dunya

BEKLE = pytest.mark.xfail(strict=True, reason="dilim 2: K-0003 ile gelecek")


@BEKLE
def test_magdur_ikiz_tohum():
    """G7: aynı tohum, bir koşuda işçi işverenin kesesine el atıp yakalanır, ötekinde atmaz.
    Olaylı koşuda o işveren, olayı bildiği sürece o işçiye iş teklif etmez; olaysız koşuda eder."""
    from cekirdek.mekan import yapabilir_mi  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_teklif_nesnesi():
    """G9: teklif {no, fiyat, miktar, asgari, son_an}; kabul edilen nesne aynı fiyat ve miktarla icra edilir;
    para yetmezse karşılanabilen en büyük miktar satılır."""
    from cekirdek.teklif import Teklif  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_mekan_tutarliligi():
    """G10: yapabilir_mi dışında işlem yok; bulunmayan karşı tarafla işlem 0; kapalı kapıdan geçiş 0."""
    from cekirdek.mekan import yapabilir_mi  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_kapasite():
    """D5: bir kişi aynı anda iki yerde olamaz; aynı mal iki alıcıya satılamaz."""
    from cekirdek.mekan import konum  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_rutin_guncel_isyeri():
    """İşyerini değiştiren aktörün ertesi günkü planı yeni işyerine gider; iş bulamayınca yedek plan üretir."""
    from cekirdek.planlayici import plan  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_bot_karar_gorunum_alir():
    """A4: bot karar işlevi dünyayı değil aktörün görünümünü alır."""
    import inspect
    from cekirdek.planlayici import karar
    assert list(inspect.signature(karar).parameters) == ["aktor", "gorunum"]
