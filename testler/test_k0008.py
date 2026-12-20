"""K-0008: parametre sicili, çıplak sayı yasağı, parametrelerin kayda girmesi, kayıt göçü (P1–P6, D2)."""
import ast
import json
import pathlib
import re

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import BIRIMLER, KAYNAKLAR, TANIM, VARSAYILAN, Parametreler

KOK = pathlib.Path(__file__).resolve().parent.parent
TAM_SAYI_BIRIM = {"pul", "adet", "kisi", "saat", "tur", "binde", "kat"}


def _kural_modulleri():
    for klasor in ("cekirdek", "motorlar"):
        for f in sorted((KOK / klasor).rglob("*.py")):
            if f.name != "parametreler.py":
                yield f


def test_cekirdekte_ciplak_sayi_yok():
    """P1: kural modüllerinde 0, 1, -1 dışında sayı yok; Zar algoritmasının sabitleri yapısal istisnadır."""
    istisna = {"Zar", "alt_zar"}
    bulunan = []
    for f in _kural_modulleri():
        agac = ast.parse(f.read_text(encoding="utf-8"))
        atla = set()
        for n in ast.walk(agac):
            if isinstance(n, (ast.ClassDef, ast.FunctionDef)) and n.name in istisna:
                atla |= {id(x) for x in ast.walk(n)}
        for n in ast.walk(agac):
            if (isinstance(n, ast.Constant) and type(n.value) in (int, float) and n.value not in (0, 1)
                    and id(n) not in atla):
                bulunan.append(f"{f.relative_to(KOK)}:{n.lineno} {n.value}")
    assert not bulunan, "çıplak sayı (parametreler.py'ye taşı): " + ", ".join(bulunan)


def test_parametre_kimlikleri_tam():
    """P2: her parametrenin birimi, aralığı, kaynağı, açıklaması var; tarih ve ölçüm kaynağı atıf ister."""
    adlar = [p.ad for p in TANIM]
    assert len(adlar) == len(set(adlar)), "aynı adlı iki parametre"
    for p in TANIM:
        assert re.fullmatch(r"[a-z][a-z0-9_]*", p.ad), p.ad
        assert p.birim in BIRIMLER and p.kaynak in KAYNAKLAR, p.ad
        assert p.aciklama.strip() and p.grup.strip(), p.ad
        assert p.alt <= p.deger <= p.ust, f"{p.ad} varsayılanı aralık dışında"
        if p.birim in TAM_SAYI_BIRIM:
            assert type(p.deger) is int and type(p.alt) is int and type(p.ust) is int, p.ad
        if p.birim == "olasilik":
            assert 0 <= p.alt <= p.ust <= 1, p.ad
        if p.kaynak == "tarih":
            assert p.atif.strip(), f"{p.ad}: tarih kaynağı atıf ister (eser, sayfa)"
        if p.kaynak == "olcum":
            assert re.fullmatch(r"K-\d{4}", p.atif) and list((KOK / "kararlar").glob(f"{p.atif}-*.md")), p.ad


def test_parametre_kullaniliyor():
    """P3: tanımlı ama hiçbir yerde okunmayan parametre yok (ölü sayı birikmesin)."""
    kaynak = "\n".join(f.read_text(encoding="utf-8") for f in _kural_modulleri())
    dinamik = [(r"hane_(\w+)", 'getattr(p, f"hane_{tur}")'), (r"kese_(\w+)", 'getattr(p, f"kese_{tur}")'),
               (r"(\w+)_(acilis|kapanis)", 'getattr(p, f"{yer}_acilis")')]
    for p in TANIM:
        if re.search(rf"\.{p.ad}\b", kaynak) or re.search(rf"[\"']{p.ad}[\"']", kaynak):
            continue
        assert any(re.fullmatch(d, p.ad) and kalip in kaynak for d, kalip in dinamik), f"{p.ad} hiçbir yerde okunmuyor"


@pytest.mark.parametrize("degisen", [{"yok_boyle": 1}, {"gundelik": 5}, {"gundelik": 1.5}, {"gundelik": True},
                                      {"zanaat_uretim": 1.2}, {"hane_firinci": 0}, {"gundelik": "100"}])
def test_parametre_dogrulama(degisen):
    """P4: bilinmeyen ad, aralık dışı, yanlış tip reddedilir; parametre nesnesi değişmez."""
    with pytest.raises(ValueError):
        Parametreler(**degisen)
    with pytest.raises(AttributeError):
        VARSAYILAN.gundelik = 1


def test_parametre_etkili_ve_kayitta():
    """P5 + D1: değişen parametre dünyayı değiştirir, kayda girer, yüklenince aynı iz devam eder."""
    p = Parametreler(gundelik=150, ekmek_fiyat=12)
    assert p.degisen() == {"ekmek_fiyat": 12, "gundelik": 150}
    a, b = Dunya(7), Dunya(7, p=p)
    a.calistir(10)
    b.calistir(10)
    assert a.ozet_izi() != b.ozet_izi()
    c = Dunya(7, p=p)
    c.calistir(4)
    k = json.loads(json.dumps(c.kaydet()))
    assert k["parametreler"] == {"tanim": "P1", "degisen": {"ekmek_fiyat": 12, "gundelik": 150}}
    d = Dunya.yukle(k)
    assert d.p.gundelik == 150 and d.mekan.p.gundelik == 150
    d.calistir(6)
    assert d.ozet_izi() == b.ozet_izi()


def test_bilinmeyen_parametre_tanimi_reddedilir():
    d = Dunya(3)
    k = d.kaydet()
    k["parametreler"]["tanim"] = "P999"
    with pytest.raises(ValueError):
        Dunya.yukle(k)


@pytest.mark.parametrize("surum", [3, 4, 5])
def test_eski_kayit_goc_eder(surum):
    """D2: v3, v4, v5 örnek kayıtları (eski commit'lerde üretildi) yüklenir, korunum bozulmadan sürer."""
    yol = KOK / "testler" / "veri" / f"kayit_v{surum}.json"
    k = json.loads(yol.read_text(encoding="utf-8"))
    ham = json.dumps(k, sort_keys=True)
    d = Dunya.yukle(k)
    assert json.dumps(k, sort_keys=True) == ham, "göç girdiyi değiştirmemeli"
    if surum >= 4:
        for h, eski in zip(d.haneler, k["haneler"]):
            assert d.ev_ekmegi(h) == eski.get("ekmek", d.ev_ekmegi(h))
    d.calistir(5)
    assert d.defter.denetle(d.baslangic) == 0
    assert all(v == 0 for v in d.mal.denetle().values())
    assert d.haksiz_aclik() == 0
    if surum == 5:   # v5 ile bugünkü kod aynı davranır: aynı iz (K-0007 sonrası v5 kodunda ölçüldü)
        assert d.ozet_izi() == "1fc25ddc709ed8ff"


@pytest.mark.xfail(strict=True, reason="dilim 6: tarih verisi dönem değerleri sürer (K-0008)")
def test_donem_parametresi_tarihten_gelir():
    """P6: 100 yıl boyunca bir parametre ancak tarih kaydıyla değişir (ör. 1243 Kösedağ sonrası buğday)."""
    from cekirdek.parametreler import DONEMLER  # noqa: F401  (henüz yok)
    d = Dunya(1)
    assert d.p_zamaninda("bugday_fiyat", yil=1244) != d.p_zamaninda("bugday_fiyat", yil=1211)


@pytest.mark.xfail(strict=True, reason="dilim 8: 20 yıllık koşu, ikinci nesil (K-0008, H1)")
def test_gerceklik_bantlari():
    """H1: uzun koşuda yükselme ve düşme bantları esikler.toml'dan okunur; ikisi de sıfır olamaz."""
    import tomllib
    bant = tomllib.loads((KOK / "esikler.toml").read_text(encoding="utf-8"))["gerceklik"]
    d = Dunya(1)
    d.calistir(20 * 365)
    olc = d.gerceklik_olcumu()
    assert bant["yukselme_alt"] < olc["hamaldan_sahibe"] < bant["yukselme_ust"]
    assert bant["dusme_alt"] < olc["iflas_ya_da_esaret"] < bant["dusme_ust"]


@pytest.mark.xfail(strict=True, reason="dilim 2: planlayıcı saatleri bilmiyor, fiyat sabit (K-0008 duyarlılık bulgusu)")
def test_haksiz_aclik_her_gecerli_parametrede():
    """G3 yalnız varsayılan sayılarda değil, sicilin izin verdiği her kümede tutmalı.
    Duyarlılık ölçümü (raporlar/2026-12-20-duyarlilik.md) şu kümelerde haksız açlık buldu."""
    kumeler = [{"gun_basi": 2}, {"sofra_saati": 10}, {"tur_sayisi": 4}, {"firinci_bekleme": 2},
               {"firinci_bekleme": 10}, {"carsi_acilis": 12}, {"carsi_kapanis": 10}]
    for k in kumeler:
        for tohum in range(3):
            d = Dunya(tohum, p=Parametreler(**k))
            d.calistir(15)
            assert d.haksiz_aclik() == 0, f"{k} tohum {tohum}: {d.haksiz_aclik()}"
