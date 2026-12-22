"""Canlı sekiz yapay zekâ haftasında çıkan arayüz hataları (raporlar/2026-12-22-sekiz-yapay-zeka-bir-hafta.md)."""
from cekirdek import Dunya
from arayuz.oturum import Oturum


def test_malsiz_tezgah_ekrani_cokertmez():
    """Mesleği olmayan hane 'tezgah aç' deyince kayıt mal adı taşımaz; ertesi günün ekranı çökmemeli."""
    d = Dunya(1211)
    yakub = d.hayat_haneleri["Yakub"]
    ot = Oturum(d, yakub)
    assert not [h for h in ot.gonder("git çarşı; tezgah aç") if not h.startswith("uyarı")]
    d.gun_isle()
    assert "Dün:" in Oturum(d, yakub).ekran()
