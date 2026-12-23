"""K-0033: muhtesip, kadı, temsilci ve sultanın kulağı. Her test karar dosyasındaki bir maddeyi sınar."""
import json
import re

import pytest

from arayuz import carsi_metin
from arayuz.oturum import Oturum
from cekirdek import Dunya
from cekirdek.eylemler import KARARLAR, TABLO
from cekirdek.parametreler import BINDE, Parametreler

BEKLE = [{"e": "bekle"}]
GEC = BEKLE * 3   # çarşı açılsın, tezgâhlar kurulsun


def _dunya(tohum=1211, **p):
    d = Dunya(tohum, p=Parametreler(**{"hamur_sapma_binde": 0, **p}))
    return d, d.haneler[d.makamlar["muhtesip"]], d.haneler[d.makamlar["kadi"]], d.hayat("Yusuf")


def _gun(d, planlar, dur=()):
    """planlar: {hane: adımlar}. dur: o gün hiçbir şey yapmayan haneler."""
    for h in dur:
        d.niyet_ver(d.saat.gun, h.id, list(BEKLE))
    for h, adim in planlar.items():
        d.niyet_ver(d.saat.gun, h, adim)
    d.gun_isle()


def _hile(gramaj=750):
    return [{"e": "gramaj", "binde": gramaj}, {"e": "un_al", "adet": 60}, {"e": "pisir", "adet": 60}, {"e": "bekle"}, {"e": "firin_isle"}]


def _dosyali(**p):
    """Yusuf hafif kesti, muhtesip tarttı, dosya açık."""
    d, m, k, y = _dunya(**p)
    _gun(d, {y.id: _hile(), m.id: GEC + [{"e": "teftis", "hedef": y.id}]}, [k])
    assert [x.durum for x in d.dosyalar] == ["acik"]
    return d, m, k, y


def _teklif(d):
    """Gizli teklifin numarası (öneri listesinde botların siparişleri de durur)."""
    return next(o["no"] for o in reversed(d.oneriler) if o["tur"] in ("rusvet", "hatir", "sus_payi"))


def _cezali(pul=100, delil=True, **p):
    d, m, k, y = _dosyali(**p)
    if not delil:
        d.dosyalar[0].deliller = []
    _gun(d, {y.id: [{"e": "cevap", "dosya": 1, "cevap": "inkar"}]}, [m, k])
    _gun(d, {m.id: [{"e": "hukum", "dosya": 1, "karar": "ceza", "pul": pul}]}, [y, k])
    assert d.dosyalar[0].durum == "ceza"
    return d, m, k, y


# ── bakım: eklenen her eylem eksiksiz mi, kapalı kurum eski dünyayı verir mi ──
def test_her_eylemin_isleyeni_ve_cumlesi_var():
    for ad in TABLO:
        assert hasattr(Dunya, ("_k_" if ad in KARARLAR else "_e_") + ad), f"{ad}: işleyen yok"
        assert ad in carsi_metin.EYLEM, f"{ad}: ekranda adı yok"


def test_makamsiz_dunyada_carsi_duzeni_yoktur():
    d = Dunya(5, p=Parametreler(makam_muhtesip=0, makam_kadi=0, hamur_sapma_binde=0))
    d.calistir(30)
    assert not d.dosyalar and not d.sikayetler and not d.sofra_izi and "hazine" not in d.defter.bakiye
    assert not any(x.tur == "carsi_harci" for x in d.defter.hareketler)


# ── madde 2: sinyal yok ──
def test_oyun_supheyi_yazmaz():
    yasak = re.compile(r"şüphe|hile|sahtekâr|sahtekar|dolandır|suçlu", re.I)
    d, m, k, y = _dunya(hamur_sapma_binde=40)
    for _ in range(12):
        _gun(d, {y.id: _hile()})
        for h in [d.haneler[i] for i in d.hayat_haneleri.values()] + [m, k]:
            assert not yasak.search(Oturum(d, h.id).ekran()), h.ad


def test_doymadan_kalkmanin_masum_nedeni_de_var():
    """Fable: cümle dürüst günde nadirse işarettir. Bot ustanın kazası ve bayat ekmek de aynı cümleyi üretir."""
    d, *_ = _dunya(tohum=3, hamur_sapma_binde=40, bot_hile_binde=1000)   # hiçbir bot hile yapmıyor
    d.calistir(60)
    musteri = [k for k in d.gunluk_kayit if k["e"] == "sofra" and not d.haneler[k["hane"]].firin]
    assert len(musteri) > 20


def test_bot_malin_gercegini_okumaz():
    """Bot kararları saf dosyadadır: dünyayı, partiyi, ağırlığı adıyla bile bilmez."""
    import pathlib
    metin = (pathlib.Path(__file__).resolve().parent.parent / "cekirdek" / "carsi_planlayici.py").read_text(encoding="utf-8")
    kod = metin.split('"""', 2)[2]
    assert not re.search(r"\bself\b|agirlik|partiler|dunya\.", kod)


# ── madde 3: sır görenin ağzından ──
def test_sir_yalniz_gorenden_yayilir():
    d, m, k, y = _dunya()
    hasan, hatice = d.hayat("Hasan"), d.hayat("Hatice")
    _gun(d, {y.id: _hile(), hasan.id: GEC + [{"e": "sor", "hedef": hatice.id}], hatice.id: [{"e": "bekle"}] * 2 + [{"e": "kulak_ver"}]}, [m, k])
    assert not any(b.konu == "hafif" for v in d.bilgiler.values() for b in v), "kimse tartmadı ama sır yayıldı"
    # Hatice tartar; ertesi adımda Hasan ona sorar ve kimden duyduğunu bilir
    _gun(d, {y.id: _hile(), hatice.id: GEC + [{"e": "tart", "hedef": y.id}] + [{"e": "bekle"}] * 3,
             hasan.id: [{"e": "git", "yer": "carsi"}] + [{"e": "bekle"}] * 4 + [{"e": "sor", "hedef": hatice.id}]}, [m, k])
    k1 = [x for x in d.gunluk_kayit if x["e"] == "sor" and x["sonuc"] == "anlatti"]
    assert k1 and k1[0]["muhatap"] == hatice.id
    b = [b for b in d.bilgiler[hasan.id] if b.konu == "hafif"]
    assert b and b[0].kaynak == "soylenti"
    assert not any(b.konu == "hafif" for b in d.bilgiler.get(y.id, [])), "hileci kendi sırrını söyledi"


def test_borclu_ve_sus_payi_alan_konusmaz():
    d, m, k, y = _dunya()
    hatice, hasan = d.hayat("Hatice"), d.hayat("Hasan")
    d._ogren(hatice.id, "hafif", f"{y.id}:0:700", "gordu", d.an())
    b = d.bilgiler[hatice.id][-1]
    assert d._sirri_soyler(hatice.id, hasan.id, b)
    assert not d._sirri_soyler(y.id, hasan.id, b), "hileci kendi sırrını söylemez"
    borc = d.yukumluluk_ac(hatice.id, y.id, "pul", 10, 3, "veresiye")
    assert not d._sirri_soyler(hatice.id, hasan.id, b)
    d._kapat(borc)
    _gun(d, {hatice.id: [{"e": "teklif", "tur": "sus_payi", "hedef": y.id, "pul": 30}]}, [y, m, k])
    kese = d.defter.bakiye[y.hesap]
    _gun(d, {y.id: [{"e": "kabul", "oneri": _teklif(d)}]}, [hatice, m, k])
    assert d.defter.bakiye[y.hesap] == kese - 30 or any(x.tur == "sus_payi" for x in d.defter.hareketler)
    assert not d._sirri_soyler(hatice.id, hasan.id, b)


# ── madde 4: tur asla otomatik değil ──
def test_plansiz_gun_tur_atilmaz():
    d, m, k, y = _dunya()
    _gun(d, {m.id: [{"e": "duzen", "gun_no": g, "yer": "carsi"} for g in range(1, 8)] + BEKLE})
    for _ in range(3):
        _gun(d, {m.id: d.olagan_plan(m)})      # rutin de, gelmeyen oyuncunun evi de budur
    assert d.duzen and not d.makam_defteri, "düzen ya da rutin muhtesibin yerine pazar gezdi"


def test_rutin_kimsenin_yerine_karar_vermez():
    d, m, k, y = _dosyali()
    for h in (m, k, y):
        assert not any(n["e"] in TABLO for n in Oturum(d, h.id).cevir("rutin")[0])


# ── madde 5: yüzleşme ──
def test_dosya_basina_tek_teklif_ve_ret_suca_eklenir():
    d, m, k, y = _dosyali()
    t = {"e": "teklif", "tur": "rusvet", "hedef": m.id, "dosya": 1, "pul": 50}
    _gun(d, {y.id: [t, dict(t, pul=60)]}, [m, k])
    assert len([o for o in d.oneriler if o["tur"] == "rusvet"]) == 1
    _gun(d, {m.id: [{"e": "reddet", "oneri": _teklif(d)}]}, [y, k])
    assert d.dosyalar[0].teklif_reddedildi


@pytest.mark.parametrize("yer,gorulur", [("ev", False), ("carsi", True)])
def test_rusvet_defterde_var_gorunumde_yok(yer, gorulur):
    d, m, k, y = _dosyali()
    _gun(d, {y.id: [{"e": "teklif", "tur": "rusvet", "hedef": m.id, "dosya": 1, "pul": 50}]}, [m, k])
    _gun(d, {m.id: [{"e": "bekle"}] * 2 + [{"e": "git", "yer": yer}, {"e": "kabul", "oneri": _teklif(d)}]}, [y, k])
    assert [x.pul for x in d.defter.hareketler if x.tur == "rusvet"] == [50]
    bilen = {h for h, v in d.bilgiler.items() if any(b.konu == "rusvet" for b in v)}
    assert {m.id, y.id} <= bilen and len(bilen) == (3 if gorulur else 2), "evde alınanı kimse, çarşıda alınanı biri görür"
    for h in d.haneler:
        if h.id not in bilen:
            assert "para alıp verdi" not in Oturum(d, h.id).ekran()


def test_muhtesip_goz_yumabilir_ve_haksiz_ceza_kesebilir():
    d, m, k, y = _dosyali()
    _gun(d, {y.id: [{"e": "cevap", "dosya": 1, "cevap": "kabul"}]}, [m, k])
    _gun(d, {m.id: [{"e": "hukum", "dosya": 1, "karar": "birak"}, {"e": "bekle"}, {"e": "sucla", "hedef": 26, "tur": "narh"}]}, [y, k])
    assert d.dosyalar[0].karar == "birak" and not d.dosyalar[1].ispatli()


# ── madde 6: haksızlığın sınırı ──
def test_haksiz_ceza_itirazla_durur_ve_iade_edilir():
    d, m, k, y = _cezali(100, delil=False)
    assert d.defter.bakiye["emanet"] == 100 and d.defter.bakiye["hazine"] >= 0
    _gun(d, {y.id: [{"e": "itiraz", "dosya": 1}]}, [m, k])
    d.calistir(0)
    for _ in range(4):
        _gun(d, {}, [m, k, y])
    assert d.defter.bakiye["emanet"] == 100, "itiraz edilen para hazineye geçti"
    _gun(d, {k.id: [{"e": "bekle"}] * 2 + [{"e": "hukmet", "dosya": 1, "karar": "boz"}]}, [m, y])
    assert d.defter.bakiye["emanet"] == 0 and [x.pul for x in d.defter.hareketler if x.tur == "ceza_iadesi"] == [100]
    assert d.makam_defteri[-1]["sonuc"] == "bozuldu"


def test_ceza_ust_siniri_asilamaz():
    d, m, k, y = _cezali(999999)
    assert d.dosyalar[0].ceza == d.p.ceza_ust
    for i in range(2, 7):   # her gün yeni dosyayla da dönem toplamı aşılamaz
        _gun(d, {m.id: [{"e": "sucla", "hedef": y.id, "tur": "narh"}]}, [y, k])
        _gun(d, {}, [m, y, k])
        _gun(d, {m.id: [{"e": "hukum", "dosya": i, "karar": "ceza", "pul": 999999}]}, [y, k])
    assert sum(x.ceza for x in d.dosyalar) == d.p.ceza_donem_ust


def test_itirazsiz_ceza_hazineye_gider_magdurun_zarari_odenir():
    d, m, k, y = _dunya()
    hatice = d.hayat("Hatice")
    _gun(d, {y.id: _hile(), hatice.id: GEC + [{"e": "tart", "hedef": y.id}, {"e": "sikayet", "hedef": y.id, "sebep": "gramaj"}]}, [m, k])
    _gun(d, {y.id: _hile(), m.id: GEC + [{"e": "teftis", "hedef": y.id}]}, [k])
    _gun(d, {}, [y, m, k])
    _gun(d, {}, [y, m, k])
    _gun(d, {m.id: [{"e": "hukum", "dosya": 1, "karar": "ceza", "pul": 120}]}, [y, k])
    for _ in range(4):
        _gun(d, {}, [y, m, k])
    iade = sum(x.pul for x in d.defter.hareketler if x.tur == "zarar_iadesi" and x.hedef == hatice.hesap)
    hazine = sum(x.pul for x in d.defter.hareketler if x.tur == "ceza_hazineye")
    assert iade > 0 and iade + hazine == 120 and d.defter.bakiye["emanet"] == 0
    assert d.sikayetler[0]["durum"] == "dogru"


# ── hiçbir şey yapmamanın sonucu ──
def test_hicbir_sey_yapmayan_esnafa_hukum_verilir():
    d, m, k, y = _dosyali()
    for _ in range(2):
        _gun(d, {}, [y, m, k])
    kese = d.defter.bakiye[y.hesap]
    _gun(d, {m.id: [{"e": "hukum", "dosya": 1, "karar": "ceza", "pul": 80}]}, [y, k])
    assert d.defter.bakiye[y.hesap] <= kese - 80


def test_hicbir_sey_yapmayan_muhtesip_gorevden_alinir():
    d, m, k, y = _dunya()
    basamaklar = []
    for _ in range(70):
        _gun(d, {}, [m])
        basamaklar += [x["sonuc"] for x in d.gunluk_kayit if x["gun"] == d.saat.gun - 1 and x["hane"] == m.id and x["e"] == "makam"]
        if d.makamlar.get("muhtesip") != m.id:
            break
    assert basamaklar == ["haber", "uyari", "hesap", "azil"]
    assert d.makamlar.get("muhtesip") not in (None, m.id), "boşalan makama kimse atanmadı"
    assert m.id in d.azledilenler and d.defter.bakiye[m.hesap] >= 0 and d.yasayan_uyeler(m)


def test_hicbir_sey_yapmayan_kadi_sultanin_kulagina_gider():
    """Madde 7b: tanıklar sussa da haber kervanla gider. Üç ayrı itiraz bakılmadan bekler."""
    d, m, k, y = _dunya(kervan_gelis_yaz_binde=1000)
    firinlar = [h for h in d.haneler if h.firin][:3]
    _gun(d, {m.id: [{"e": "sucla", "hedef": f.id, "tur": "narh"} for f in firinlar]}, [k])
    _gun(d, {}, [m, k])
    _gun(d, {m.id: [{"e": "hukum", "dosya": i, "karar": "ceza", "pul": 60} for i in (1, 2, 3)]}, [k] + firinlar)
    _gun(d, {f.id: [{"e": "itiraz", "dosya": i + 1}] for i, f in enumerate(firinlar)}, [m, k])
    for _ in range(40):
        _gun(d, {}, [k] + firinlar)          # mağdurlar da kimseye bir şey demiyor
    assert {a["kanal"] for a in d.arzlar} == {"kervan"}
    assert any(x["e"] == "makam" and x["hane"] == k.id and x["sonuc"] == "haber" for x in d.gunluk_kayit)


# ── madde 7: denetleyenin de gözü sınırlı ──
def test_temsilci_yalniz_onune_geleni_bilir():
    """Evde alınan rüşvet, tanık ve şikâyet yoksa cezasız kalır."""
    d, m, k, y = _dosyali()
    _gun(d, {y.id: [{"e": "teklif", "tur": "rusvet", "hedef": m.id, "dosya": 1, "pul": 50}]}, [m, k])
    _gun(d, {m.id: [{"e": "kabul", "oneri": _teklif(d)}]}, [y, k])
    _gun(d, {m.id: [{"e": "hukum", "dosya": 1, "karar": "birak"}]}, [y, k])
    assert "rusvet" not in d._kusurlar(d.saat.gun)


def test_defterle_dunyanin_celismesi_rusveti_ispatlar():
    d, m, k, y = _dosyali()
    hatice = d.hayat("Hatice")
    _gun(d, {y.id: [{"e": "teklif", "tur": "rusvet", "hedef": m.id, "dosya": 1, "pul": 50}]}, [m, k])
    _gun(d, {m.id: [{"e": "kabul", "oneri": _teklif(d)}, {"e": "hukum", "dosya": 1, "karar": "birak"}]}, [y, k])
    _gun(d, {y.id: _hile(), hatice.id: GEC + [{"e": "tart", "hedef": y.id}, {"e": "sikayet", "hedef": m.id, "sebep": "rusvet"}]}, [m, k])
    for _ in range(d.p.basamak_ara_gun):
        _gun(d, {}, [m])
    assert m.id in d.azledilenler, "ispatlı rüşvet basamak atlatmadı"


def test_acik_dosya_varken_takinti_sayilmaz():
    d, m, k, y = _dunya()
    for _ in range(6):   # temsilcinin ilk bakışından (basamak_ara_gun) önce
        _gun(d, {y.id: [{"e": "bekle"}, {"e": "firin_isle"}], m.id: GEC + [{"e": "teftis", "hedef": y.id}]}, [k])
    assert "takinti" in d._kusurlar(d.saat.gun)
    d.sikayetler.append({"no": 1, "kim": 0, "hedef": y.id, "sebep": "gramaj", "gun": d.saat.gun, "merci": "muhtesip",
                         "dosya": None, "durum": "acik", "gordu": ""})
    assert "takinti" not in d._kusurlar(d.saat.gun)


# ── madde 7b: sultan ──
def _delilsiz_onay(d, sanik, no):
    from cekirdek.carsi_duzeni import Dosya
    d.dosyalar.append(Dosya(no, "narh", sanik, 0, 0, durum="kapandi", karar="ceza", haksiz="delilsiz"))


def _arz(d, haneler, gercek=True):
    for i, h in enumerate(haneler):
        if gercek:
            _delilsiz_onay(d, h, i + 1)
        d._arz_et(h, i + 1, "dilekçe")


def test_surekli_zulum_sultana_ulasir_iftira_ulasmaz():
    d, m, k, y = _dunya()
    _arz(d, [25, 26, 27])
    d.calistir(d.p.sultan_yol_gun + d.p.sorusturma_gun + 2)
    assert d.sicil["kadi"]["basamak"] == 1
    e, m, k, y = _dunya()
    _arz(e, [25, 26, 27], gercek=False)
    e.calistir(e.p.sultan_yol_gun + e.p.sorusturma_gun + 2)
    assert e.sicil["kadi"]["basamak"] == 0 and any(x["e"] == "arz" for x in e.gunluk_kayit)


def test_tek_hata_sultana_gitmez():
    d, m, k, y = _dunya()
    _arz(d, [25])
    d.calistir(30)
    assert d.sicil["kadi"]["basamak"] == 0 and d.sorusturma is None


def test_kapilar_kapaliyken_sultanin_kulagi_kapali():
    d, m, k, y = _dunya()
    _arz(d, [25, 26, 27])
    d.kapilari_ayarla(True)
    d.calistir(20)
    assert all(a["durum"] == "yolda" for a in d.arzlar)


def test_sultan_makami_niyetle_alinamaz():
    d, m, k, y = _dunya()
    for e in ("sultan", "azlet", "ferman"):
        with pytest.raises(ValueError):
            d.niyet_ver(0, y.id, [{"e": e}])
    _gun(d, {y.id: [{"e": "hukum", "dosya": 1, "karar": "birak"}, {"e": "hukmet", "dosya": 1, "karar": "boz"}]})
    assert all(x["neden"] == "bu makam sende değil" for x in d.gunluk_kayit if x["hane"] == y.id and x["e"] in ("hukum", "hukmet"))


# ── bütünlük ──
@pytest.mark.parametrize("tohum", [3, 1211])
def test_carsi_duzeni_para_basmaz_ve_kayitta_yasar(tohum):
    d = Dunya(tohum)
    d.calistir(45)
    e = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    for x in (d, e):
        x.calistir(25)
        assert x.defter.denetle(x.baslangic) == 0 and x.haksiz_aclik() == 0 and x.zaman_sirasi_denetle() == 0
        assert x.defter.bakiye["emanet"] == sum(q.tahsil for q in x.dosyalar)
    assert d.ozet_izi() == e.ozet_izi()


def test_canli_carsi_kendiliginden_dosya_uretir():
    """Yalnız botlarla da çarşıda tartı, dosya ve hüküm doğar; oyuncu boş bir sahneye gelmez."""
    dosya = 0
    for tohum in (1211, 7):
        d = Dunya(tohum)
        d.calistir(120)
        dosya += len(d.dosyalar)
        assert all(x.durum != "acik" or d.saat.gun - x.acilis <= d.p.dosya_omur_gun + 1 for x in d.dosyalar)
    assert dosya >= 4


def test_gelmeyen_oyuncunun_yerine_karar_verilmez():
    from arayuz import sunucu
    o = sunucu.oyun_kur(1211)
    a = o["hayatlar"]
    for ad in ("Yusuf", "Hatice"):
        sunucu.katil(o["oyun"], a[ad])
    assert sunucu.gunu_zorla(o["oyun"], o["kurucu"])
    d = sunucu.OYUNLAR[o["oyun"]]["d"]
    assert not any(n["e"] in TABLO for (g, h), l in d.niyetler.items() for n in l)
    assert d.niyetler
