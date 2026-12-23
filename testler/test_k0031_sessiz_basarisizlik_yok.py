"""K-0031: kayıt sözleşmesi ve sessiz başarısızlık yasağı (sekiz yapay zekâ haftası, 22 Aralık 2026)."""
import random

import pytest

from cekirdek import Dunya
from arayuz.oturum import Oturum

KOMUTLAR = [
    "git çarşı", "git han", "git bağ", "git ev", "iş ara", "işçi al", "ekmek al", "ekmek al 7", "odun topla",
    "al ekmek 2", "al deri 1", "al yün 2", "al ham deri 1", "al un 1", "al peynir 1", "tezgah aç", "tezgah aç ekmek",
    "tezgah aç ip", "tezgah aç deri", "üret", "öde 1", "iste 1", "topla", "onarıma bırak", "kulak ver", "kabul 1",
    "kabul 2", "bekle", "rutin",
    # K-0032, K-0033
    "fiyat 12", "fiyat olağan", "gramaj 80", "gramaj olağan", "un al 30", "odun al 2", "pişir 25", "pişir olağan", "eve ayır 4",
    "devral 1", "devral 2", "dükkânı bırak",
    "tart yusuf", "tart firinci-26", "sor hasan", "sor muhtesip", "şikayet yusuf gramaj", "şikayet muhtesip ihmal",
    "şikayet kadı haksızlık", "cevap 1 kabul", "cevap 2 inkar", "itiraz 1", "rüşvet 1 50", "hatır 2", "sus payı yusuf 20",
    "reddet 1", "gez", "teftiş yusuf", "teftiş firinci-27", "suçla yusuf narh", "hüküm 1 ceza 100", "hüküm 2 bırak",
    "düzen 2 carsi", "gez han", "bildir", "gözcü hasan han", "karıştır 20", "karıştır 20 açık", "karıştır olağan", "tehdit 1",
    "hüküm 1 uzlaştır 40", "narh ilan", "narh ekmek 9", "narh kaldır", "suçla yusuf karışık", "şikayet yusuf bayat", "beyan", "hükmet 1 onayla", "hükmet 2 boz",
]
SESSIZ_OLABILIR = {"git", "bekle"}            # yer değiştirmek ya da beklemek kendisi görünür sonuçtur
SONRA_KAYDEDILIR = {"is_ara", "isci_al"}      # sonucu gün içinde iş pazarında yazılır


def izlenen(d):
    """Sekiz hayat ve makam sahipleri: insan oturabilen her koltuk."""
    return sorted(set(d.hayat_haneleri.values()) | set(d.makamlar.values()))


def _plan(z: random.Random) -> str:
    return "; ".join(z.choice(KOMUTLAR) for _ in range(z.randint(3, 10)))


def _kayit_sayaci(d, monkeypatch):
    """Her eylem adımının (_uygula) arkasında kayıt bırakıp bırakmadığını sayar."""
    sessiz = []
    asil = Dunya._uygula

    def sarili(self, h, n, *a, **k):
        once = len(self.gunluk_kayit)
        sonuc = asil(self, h, n, *a, **k)
        if (h.id in izlenen(self) and n["e"] not in SESSIZ_OLABILIR | SONRA_KAYDEDILIR
                and len(self.gunluk_kayit) == once and not k.get("_ev_halki")):
            sessiz.append((self.saat.gun, h.id, dict(n)))
        return sonuc

    monkeypatch.setattr(Dunya, "_uygula", sarili)
    return sessiz


@pytest.mark.parametrize("tohum", [1211, 7])
def test_rastgele_hafta_sessiz_eylem_yok_ve_ekran_dusmez(tohum, monkeypatch):
    d = Dunya(tohum)
    sessiz = _kayit_sayaci(d, monkeypatch)
    z = random.Random(tohum)
    bilinmeyen = set()
    for _ in range(21):
        for hane in izlenen(d):
            Oturum(d, hane).gonder(_plan(z))
        d.gun_isle()
        for hane in izlenen(d):
            ot = Oturum(d, hane)
            assert ot.ekran()                                      # ekran düşmez (H3)
            for k in d.gunluk_kayit:
                if k["gun"] == d.saat.gun - 1 and k["hane"] == ot.hane:
                    metin = ot._kayit_metni(k)
                    if metin == f"{k['e']}: {k['sonuc']}":
                        bilinmeyen.add((k["e"], k["sonuc"]))
    assert not sessiz, f"sessiz kalan eylemler: {sessiz[:8]}"
    assert not bilinmeyen, f"ekranda cümlesi olmayan kayıtlar: {sorted(bilinmeyen)}"
    for mal in {p.mal for p in d.mal.partiler.values()}:
        assert d.mal_mutabakati(mal) == 0, mal


def test_ekmek_al_sonucu_kaydedilir_ve_nedeni_yazilir():
    d = Dunya(1211)
    ilyas = d.hayat_haneleri["İlyas"]
    Oturum(d, ilyas).gonder("ekmek al; ekmek al; ekmek al")
    d.gun_isle()
    kayitlar = [k for k in d.gunluk_kayit if k["hane"] == ilyas and k["e"] == "ekmek_al"]
    assert kayitlar, "ekmek al hiç kayıt bırakmadı"
    for k in kayitlar:
        assert k["sonuc"] in ("aldi", "eksik", "gerek_yok")
        if k["sonuc"] == "eksik":
            assert k.get("neden"), k


def test_tezgah_ac_firin_teklifini_ezmez():
    d = Dunya(1211)
    yusuf = d.hayat_haneleri["Yusuf"]
    Oturum(d, yusuf).gonder("git çarşı; tezgah aç ekmek")
    d.gun_isle()
    fiyatlar = [k.get("fiyat") for k in d.gunluk_kayit if k["hane"] == yusuf and k["e"] == "tezgah_ac"]
    assert fiyatlar and all(f is not None and f < d.p.gundelik for f in fiyatlar), fiyatlar
    assert not any(k["sonuc"] == "acti" and k.get("fiyat") == d.p.gundelik
                   for k in d.gunluk_kayit if k["hane"] == yusuf)


def test_fiyati_bilinmeyen_mal_tezgaha_konmaz():
    d = Dunya(1211)
    h = d.haneler[d.hayat_haneleri["Hasan"]]
    d._tezgah_ac(h, "peynir")
    k = d.gunluk_kayit[-1]
    assert k["e"] == "tezgah_ac" and k["sonuc"] in ("mal_yok", "olmadi")
    assert h.id not in d.teklifler or d.teklifler[h.id].mal != "peynir"
