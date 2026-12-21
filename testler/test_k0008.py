"""K-0008: parametre sicili, çıplak sayı yasağı, parametrelerin kayda girmesi, kayıt göçü (P1–P6, D2)."""
import ast
import json
import pathlib
import re

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import BIRIMLER, KAYNAKLAR, TANIM, TANIM_SURUMU, VARSAYILAN, Parametreler

KOK = pathlib.Path(__file__).resolve().parent.parent
TAM_SAYI_BIRIM = {"pul", "adet", "kisi", "saat", "tur", "binde", "kat"}


def _kural_modulleri():
    for klasor in ("cekirdek", "motorlar"):
        for f in sorted((KOK / klasor).rglob("*.py")):
            if f.name != "parametreler.py":
                yield f


def test_cekirdekte_ciplak_sayi_yok():
    """P1: kural modüllerinde 0 ve 1 dışında sayı yok. Tek istisna saat.py içindeki Zar algoritması
    (AI Studio: istisna ada göre değil dosya + ada göre olmalı; yoksa motorlarda 'class Zar' ile kaçırılır)."""
    istisna = {("saat.py", "Zar"), ("saat.py", "alt_zar")}
    bulunan = []
    for f in _kural_modulleri():
        agac = ast.parse(f.read_text(encoding="utf-8"))
        atla = set()
        for n in ast.walk(agac):
            if isinstance(n, (ast.ClassDef, ast.FunctionDef)) and (f.name, n.name) in istisna:
                atla |= {id(x) for x in ast.walk(n)}
        for n in ast.walk(agac):
            if (isinstance(n, ast.Constant) and type(n.value) in (int, float, complex) and n.value not in (0, 1)
                    and id(n) not in atla):
                bulunan.append(f"{f.relative_to(KOK)}:{n.lineno} {n.value}")
            if (isinstance(n, ast.BinOp) and isinstance(n.left, ast.Constant) and isinstance(n.right, ast.Constant)
                    and id(n) not in atla):
                bulunan.append(f"{f.relative_to(KOK)}:{n.lineno} sabitlerden sayı üretme")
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


def _okunan_adlar():
    """Kaynakta gerçekten okunan adlar: öznitelik erişimi, docstring olmayan dizgeler, f-string kalıpları.
    Yorumlar AST'de yoktur; docstring'ler ayıklanır (AI Studio: yorumdaki ad testi kandırıyordu)."""
    adlar, kaliplar = set(), []
    for f in _kural_modulleri():
        agac = ast.parse(f.read_text(encoding="utf-8"))
        docstring = set()
        for n in ast.walk(agac):
            if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
                    and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
                docstring.add(id(n.body[0].value))
        for n in ast.walk(agac):
            if isinstance(n, ast.Attribute):
                adlar.add(n.attr)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docstring:
                adlar.add(n.value)
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "getattr"
                  and len(n.args) >= 2 and isinstance(n.args[1], ast.JoinedStr)):
                # yalnız parametre nesnesinden dinamik okuma: getattr(p, f"hane_{tur}")
                kalip = "".join(re.escape(v.value) if isinstance(v, ast.Constant) else r"[a-z]+" for v in n.args[1].values)
                kaliplar.append(kalip)
    return adlar, kaliplar


def test_parametre_kullaniliyor():
    """P3: tanımlı ama hiçbir yerde okunmayan parametre yok (ölü sayı birikmesin)."""
    adlar, kaliplar = _okunan_adlar()
    for p in TANIM:
        assert p.ad in adlar or any(re.fullmatch(k, p.ad) for k in kaliplar), f"{p.ad} hiçbir yerde okunmuyor"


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
    assert k["parametreler"] == {"tanim": TANIM_SURUMU, "degisen": {"ekmek_fiyat": 12, "gundelik": 150}}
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
    # göç kararlıdır: göçle yüklenip kaydedilen kayıt yeniden yüklenince aynı izi sürdürür (K-0010'da davranış değişti)
    e = Dunya.yukle(k)
    f = Dunya.yukle(json.loads(json.dumps(e.kaydet())))
    e.calistir(5)
    f.calistir(5)
    assert e.ozet_izi() == f.ozet_izi() == d.ozet_izi()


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


def test_haksiz_aclik_her_gecerli_parametrede():
    """G3 yalnız varsayılan sayılarda değil, sicilin izin verdiği her kümede tutmalı.
    Duyarlılık ölçümü (raporlar/2026-12-20-duyarlilik.md) şu kümelerde haksız açlık buldu."""
    kumeler = [{"gun_basi": 2, "firin_saati": 1},   # K-0023: fırın gün başından önce (D6 tutarlılığı)
                {"tur_sayisi": 4}, {"tur_sayisi": 12}, {"ek_tur": 0}, {"carsi_acilis": 12},
               {"carsi_kapanis": 10}, {"han_acilis": 10}, {"carsi_acilis": 17}, {"sofra_saati": 23, "eve_donus_saati": 23}]
    for k in kumeler:
        for tohum in range(3):
            d = Dunya(tohum, p=Parametreler(**k))
            d.calistir(15)
            assert d.haksiz_aclik() == 0, f"{k} tohum {tohum}: {d.haksiz_aclik()}"


@pytest.mark.parametrize("celiski", [{"kisi_alt": 7}, {"carsi_acilis": 21}, {"kervan_isi_alt": 11},
                                      {"sofra_saati": 10}, {"eve_donus_saati": 19}, {"un_fiyat": 2}, {"ekmek_fiyat": 4},
                                      {"carsi_acilis": 6, "carsi_kapanis": 7, "gun_basi": 1}])
def test_parametreler_arasi_tutarlilik(celiski):
    """P4 (AI Studio): tek tek aralıkta ama birlikte çelişen kümeler reddedilir."""
    with pytest.raises(ValueError):
        Parametreler(**celiski)



def test_eski_parametre_tanimi_goc_eder():
    """D2: P1 tanımıyla kaydedilmiş, sonradan silinen parametreyi içeren kayıt yüklenir (K-0010)."""
    p = Parametreler.yukle({"tanim": "P1", "degisen": {"firinci_bekleme": 7, "gundelik": 120}})
    assert p.gundelik == 120 and p.degisen() == {"gundelik": 120}
