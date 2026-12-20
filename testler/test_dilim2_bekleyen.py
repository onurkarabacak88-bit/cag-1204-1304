"""Dilim 2'nin henüz yazılmamış sözleşmeleri. Bugün kırmızı (S3); K-0003 ile kapanır."""
import pytest

BEKLE = pytest.mark.xfail(strict=True, reason="dilim 2: K-0003 ile gelecek")


@BEKLE
def test_mal_parti_sahipligi():
    """M3: mal da defterde ve sahiplik parti düzeyinde; ortaklıkta ortağın malı kişisel borca sayılmaz."""
    from cekirdek.defter import MalDefteri  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_kira_sozlesmesi():
    """Kira kiracıdan düşer, hak sahibine geçer; ödenemeyen tutar gerçek borca dönüşür."""
    from cekirdek.sozlesme import Kira  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_o2_olcum():
    """O2: gün başına gerçek karar sayısı ve rutinin baskın olduğu gün oranı ölçülür, eşik esikler.toml'dan."""
    from araclar.olcum import rutin_baskinligi  # noqa: F401
    raise NotImplementedError


@BEKLE
def test_dis_akisi_mal_karsiligi():
    """G8/E1 (AI Studio): dış dünyadan gelen her pul bir malın ya da hizmetin karşılığıdır (mal_satisi, odun, kervan)."""
    from cekirdek.defter import MalDefteri  # noqa: F401
    raise NotImplementedError
