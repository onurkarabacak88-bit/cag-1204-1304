"""Ekran dili: ekler ses uyumuna uyar, defter kodu ekrana ham çıkmaz."""
from arayuz import carsi_metin
from arayuz.oturum import Oturum
from arayuz.turkce import HESAP_ADI, iyelik, tamlayan, yonelme
from cekirdek import Dunya


def test_ekler_ses_uyumuna_uyar():
    assert [iyelik(carsi_metin.yuzde(b)) for b in (800, 770, 790, 1000, 300, 900, 600)] == [
        "yüzde 80'i", "yüzde 77'si", "yüzde 79'u", "yüzde 100'ü", "yüzde 30'u", "yüzde 90'ı", "yüzde 60'ı"]
    assert [tamlayan(a) for a in ("Fırıncı Yusuf", "Dul Hatice", "Debbağ Mihran", "zengin-31")] == [
        "Fırıncı Yusuf'un", "Dul Hatice'nin", "Debbağ Mihran'ın", "zengin-31'in"]
    assert yonelme("Yusuf") == "Yusuf'a" and yonelme("Hatice") == "Hatice'ye"


def test_defter_kodlarinin_adi_var_ve_ekran_tekrar_etmez():
    d = Dunya(7)
    d.calistir(40)
    hesaplar = {h.hesap for h in d.haneler}
    kodlar = {x.tur for x in d.defter.hareketler if {x.kaynak, x.hedef} & hesaplar}
    assert kodlar <= set(HESAP_ADI), kodlar - set(HESAP_ADI)
    for h in d.haneler:
        satirlar = Oturum(d, h.id)._bildikleri()
        assert len(satirlar) == len(set(satirlar))
        assert sum("somunu:" in x for x in satirlar) <= sum(1 for f in d.haneler if f.firin) + len(d.bos_dukkanlar) + 1
