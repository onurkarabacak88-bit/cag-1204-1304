"""K-0037: narh kadının ilanı, iki pazar, karışık un ve bayat, gözcü, tehdit, uzlaştırma, insan koltuğu."""
import json

import pytest

from arayuz import sunucu
from arayuz.oturum import Oturum
from cekirdek import Dunya
from cekirdek.eylemler import PAZARLAR, TABLO
from cekirdek.parametreler import BINDE
from test_k0033_carsi_duzeni import BEKLE, GEC, _cezali, _dosyali, _dunya, _gun, _hile, _teklif

KITLIK = {"tur": "kitlik", "gun": 0, "sure": 200, "carpan": 3}


def _kitlik(**p):
    d, m, k, y = _dunya(**p)
    d.olaylar.append(dict(KITLIK))
    return d, m, k, y


def _pisir(d, y, *kararlar):
    return list(kararlar) + [{"e": "un_al", "adet": 60}, {"e": "pisir", "adet": 60}, {"e": "bekle"}, {"e": "firin_isle"}]


def _teftis(m, y):
    return {m.id: GEC + [{"e": "teftis", "hedef": y.id}]}


# ── narh zinciri ──
def test_narhi_yalniz_kadi_ilan_eder():
    """Kıtlıkta botlar zinciri kendileri yürütür: muhtesip gezer, yazar; kadı ilan eder."""
    d, m, k, y = _kitlik()
    assert not d.narh
    d.gun_isle()
    assert not d.narh, "kimse ilan etmeden narh geldi"
    for _ in range(6):
        d.gun_isle()
    assert d.raporlar and d.narh
    ilan = next(x for x in d.gunluk_kayit if x["e"] == "narh" and x["sonuc"] == "ilan_etti")
    assert ilan["hane"] == k.id and d.raporlar[0]["gun"] <= ilan["gun"]


def test_rapor_yoksa_kadi_bilmez():
    d, m, k, y = _kitlik()
    for _ in range(20):
        _gun(d, {}, [m])
    assert not d.raporlar and not d.narh, "kadı kimse yazmadan bildi"


def test_uyuyan_kadi_narhsiz_kitlik():
    d, m, k, y = _kitlik()
    for _ in range(20):
        _gun(d, {}, [k])
    assert d.raporlar and not d.narh, "hiçbir şey yapmayan kadının yerine sistem ilan etti"


def test_kadi_narhi_elle_koyar_ve_kaldirir():
    d, m, k, y = _dunya()
    p, hata = Oturum(d, k.id).cevir("narh ekmek 9")
    d.niyet_ver(0, k.id, p)
    d.gun_isle()
    assert d.narh["ekmek"] == 9 * BINDE and "Tellal: narh var" in Oturum(d, y.id).ekran()
    d.niyet_ver(1, k.id, Oturum(d, k.id).cevir("narh kaldır")[0])
    d.gun_isle()
    assert not d.narh
    d.niyet_ver(2, y.id, [{"e": "narh"}])
    d.gun_isle()
    assert not d.narh, "makamı olmayan narh ilan etti"


def test_narh_esnafi_zararina_satisa_zorlayamaz():
    d, m, k, y = _dunya()
    d.niyet_ver(0, k.id, [{"e": "bekle"}] * 2 + [{"e": "narh", "pul": 1}])
    d.gun_isle()
    assert d.narh["ekmek"] >= d.koy_bugday() * BINDE, "insan kadı bir komutla bütün fırınları batırabiliyor"


def test_egri_satici_narha_uymaz_yakalanir():
    d, m, k, y = _dunya()
    f = next(h for h in d.haneler if h.firin and h.id != y.id)
    for h in d.haneler:
        d.huylar[h.id] = 0 if h.id == f.id else BINDE
    d.niyet_ver(0, k.id, [{"e": "bekle"}] * 2 + [{"e": "narh", "pul": 12}])
    d.gun_isle()
    f.kese_izi[:] = [500, 400, 300]
    assert not any(n["e"] == "fiyat" for n in d.bot_niyeti(f)), "tavana değmeyen satıcı durduk yere pahalıya kaçtı"
    f.firin["fiyat_binde"] = 12 * BINDE
    f.firin["gecmis"][-1].update(satildi=40, pisirildi=40)
    assert any(n["e"] == "fiyat" and n["pul"] > 12 for n in d.bot_niyeti(f))
    assert not any(n["e"] in TABLO for n in d.olagan_plan(f)), "olağan düzen sahibinin yerine kural çiğnedi"
    _gun(d, {f.id: d.bot_niyeti(f), **_teftis(m, f)})
    assert "narh" in [x.tur for x in d.dosyalar if x.sanik == f.id]


def test_muhtesip_unu_pahaliya_satan_degirmeni_de_yazar():
    """Kıtlık bitince un fiyatı yüksekte takılıyordu (10 yıl, tohum 2): buğday 5, un 12 pul."""
    from cekirdek.carsi_planlayici import rapor_yazmali
    m = {"narh_var": False, "raporladi": False, "binde": BINDE, "olagan_bugday": 5, "kitlik_esik": 1500, "suistimal_esik": 2000}
    assert rapor_yazmali({**m, "gordugu": {"bugday": [1, 5], "un": [1, 12], "ekmek": [1, 16]}})
    assert not rapor_yazmali({**m, "gordugu": {"bugday": [1, 5], "un": [1, 7], "ekmek": [1, 11]}})


# ── iki pazar ──
def test_iki_pazar_ayri_ihmal():
    assert PAZARLAR == ("carsi", "han")
    d, m, k, y = _dunya()
    for _ in range(d.p.ihmal_gun + 1):
        _gun(d, {m.id: GEC + [{"e": "gez", "yer": "carsi"}]}, [k])
    d.sicil["muhtesip"]["son"] = 0
    assert "ihmal" in d._kusurlar(d.saat.gun), "hana hiç gitmedi, kimse fark etmedi"
    _gun(d, {m.id: GEC + [{"e": "gez", "yer": "han"}]}, [k])
    assert "ihmal" not in d._kusurlar(d.saat.gun)
    son = [x for x in d.gunluk_kayit if x["e"] == "gez"][-1]
    assert son["yer"] == "han" and {t[1] for t in son["tezgahlar"]} == {"un"}


def test_bot_muhtesip_iki_pazari_da_gezer():
    d = Dunya(7)
    d.calistir(40)
    assert {x["yer"] for x in d.makam_defteri if x["e"] == "gez"} == set(PAZARLAR)


# ── hileler ──
def test_karisik_un_ucuz_esmer_ve_suc():
    d, m, k, y = _dunya()
    _gun(d, {y.id: _pisir(d, y, {"e": "karistir", "binde": 300}), **_teftis(m, y)}, [k])
    x = d.mal.partiler.get(y.firin["tezgah"]) or d._tezgah_partisi(y.id)
    assert x is None or 200 <= x.karisim <= 300
    assert any(h.tur == "arpa_alim" and h.kaynak == y.hesap for h in d.defter.hareketler)
    assert d.p.arpa_unu_fiyat < d.p.un_fiyat
    assert [q.tur for q in d.dosyalar] == ["karisim"] and d.dosyalar[0].ispatli()
    yiyen = [i for i, s in d.son_sofra.items() if s[3]]
    assert yiyen
    ekran = Oturum(d, yiyen[0]).ekran()
    assert "esmerdi" in ekran and "karışık" not in ekran and "arpa" not in Oturum(d, next(i for i in yiyen if i != y.id)).ekran()


def test_esmer_ekmegin_sikayeti_yedigi_ustaya_gider():
    """Müşteri fırın değiştirince şikâyet yeni ustaya yazılmaz (elle oynarken bulundu)."""
    d, m, k, y = _dunya()
    for _ in range(3):
        _gun(d, {y.id: _pisir(d, y, {"e": "karistir", "binde": 300}, {"e": "fiyat", "pul": 1})}, [m, k])
    yiyen = [d.haneler[i] for i, v in d.esmer_izi.items() if i != y.id and len(v) >= d.p.sofra_supheli]
    assert yiyen
    h, baska = yiyen[0], next(f for f in d.haneler if f.firin and f.id != y.id)
    h.tercih["ekmek"] = baska.id
    hedef = [n["hedef"] for n in d.bot_niyeti(h) if n["e"] == "sikayet" and n["sebep"] == "karisim"]
    assert baska.id not in hedef and hedef == [y.id]


def test_acik_soylenen_karisim_suc_degil():
    d, m, k, y = _dunya()
    _gun(d, {y.id: _pisir(d, y, {"e": "karistir", "binde": 300, "acik": True}), **_teftis(m, y)}, [k])
    assert not d.dosyalar
    yiyen = [i for i, s in d.son_sofra.items() if s[3] == [y.id]]
    assert yiyen and "arpa kattığını söylüyor" in Oturum(d, yiyen[0]).ekran()


@pytest.mark.parametrize("fiyat,suc", [(1.0, True), (0.5, False)])
def test_bayat_taze_fiyatina_suc_ucuza_degil(fiyat, suc):
    d, m, k, y = _dunya()
    d.gun_isle()
    taze = [f for f in d.haneler if f.firin and f.id != y.id]
    x = next(p for p in d.mal.partiler.values() if p.mal == "ekmek" and p.miktar > 0)
    x.gun, d.saat.gun = 0, 1
    from cekirdek.teklif import Teklif
    for f in taze:
        no = d.mal.uret({f.hesap: BINDE}, "ekmek", 5, "deneme", 1, 10)
        d.teklifler[f.id] = Teklif(f.id, f.hesap, "ekmek", 10, 5, parti=no)
    assert d._bayat_pahali(y, x, int(10 * fiyat)) is suc


# ── gözcü, tehdit, uzlaştırma ──
def test_gozcu_yalniz_gordugunu_soyler():
    d, m, k, y = _dunya()
    hasan = d.hayat("Hasan")
    diger = [f for f in d.haneler if f.firin and f.id != y.id]
    d.yukumluluk_ac(hasan.id, diger[0].id, "pul", 10, 30, "veresiye")
    kese = d.defter.bakiye[m.hesap]
    _gun(d, {y.id: _hile(), hasan.id: [{"e": "git", "yer": "carsi"}] + BEKLE * 9,
             m.id: [{"e": "git", "yer": "carsi"}, {"e": "bekle"}, {"e": "gozcu", "hedef": hasan.id, "yer": "carsi"}]}, [k])
    r = [x for x in d.gunluk_kayit if x["e"] == "gozcu" and x["sonuc"] == "anlatti"]
    assert r and any(x.tur == "gozcu_ucreti" and x.kaynak == m.hesap and x.pul == d.p.gozcu_ucret for x in d.defter.hareketler), kese
    gordu = {a: (f, o) for a, f, o, _ in r[0]["gordu"]}
    assert gordu[diger[0].id] == (None, None), "borçlu olduğu ustayı ele verdi"
    assert all(d.haneler[a].isyeri == "carsi" for a in gordu)
    assert gordu[y.id][1] in (750, None)
    assert "gözcün" in Oturum(d, m.id).ekran() and not d.dosyalar, "gözcünün sözü kendiliğinden dosya açtı"


def test_tehdit_ancak_koz_varsa_isler():
    for koz in (False, True):
        d, m, k, y = _dosyali()
        if koz:
            d._ogrenir(m.id, "rusvet", f"{m.id}:{y.id}:9", "kendi")
        _gun(d, {y.id: [{"e": "teklif", "tur": "tehdit", "hedef": m.id, "dosya": 1}]}, [m, k])
        no = next(o["no"] for o in d.oneriler if o["tur"] == "tehdit")
        assert "anlatırım" in Oturum(d, m.id).ekran()
        cevap = [n["e"] for n in d.bot_niyeti(m) if n.get("oneri") == no]
        assert cevap == ["kabul" if koz else "reddet"]
        _gun(d, {}, [y, k])
        assert d.dosyalar[0].goz_yumuldu is koz


def test_uzlastirma_zarari_dogrudan_oder():
    d, m, k, y = _dosyali()
    hatice = d.hayat("Hatice")
    _gun(d, {y.id: [{"e": "cevap", "dosya": 1, "cevap": "kabul"}]}, [m, k])
    hukum = [{"e": "hukum", "dosya": 1, "karar": "uzlastir", "pul": 40}]
    _gun(d, {m.id: hukum}, [y, k])
    assert d.dosyalar[0].durum == "acik", "şikâyetçisiz uzlaşma oldu"
    d.dosyalar[0].sikayetci = hatice.id
    _gun(d, {m.id: hukum}, [y, k])
    assert [(x.kaynak, x.hedef, x.pul) for x in d.defter.hareketler if x.tur == "uzlasma"] == [(y.hesap, hatice.hesap, 40)]
    assert d.dosyalar[0].durum == "kapandi" and d.dosyalar[0].ceza == 0 and d.defter.bakiye["emanet"] == 0


def test_bot_sahibinin_kararina_dokunmaz():
    d, m, k, y = _dunya()
    _gun(d, {y.id: [{"e": "gramaj", "binde": 900}, {"e": "fiyat", "pul": 15}] + BEKLE})
    d.calistir(5)
    assert y.firin["gramaj"] == 900 and y.firin["sahibi"] == 15 * BINDE


# ── insan koltuğu ──
def test_makam_koltuguna_insan_oturur():
    o = sunucu.oyun_kur(1211)
    assert set(o["makamlar"]) == {"Muhtesip", "Kadı"} and len(o["hayatlar"]) == 8
    a = o["makamlar"]["Muhtesip"]
    assert "Makamın: Muhtesip" in sunucu.katil(o["oyun"], a)
    s = sunucu.plan_yolla(o["oyun"], a, "gez han; gez çarşı; bildir")
    assert s["hatalar"] == [] or all(h.startswith("uyarı") for h in s["hatalar"])
    sunucu.baslat(o["oyun"], o["kurucu"])
    e = sunucu.ekran(o["oyun"], a)
    assert "hanı gezdin" in e and "çarşıyı gezdin" in e and "kadıya yazdın" in e
    d = sunucu.OYUNLAR[o["oyun"]]["d"]
    eski = d.makamlar["muhtesip"]
    d._azlet("muhtesip")
    e = sunucu.ekran(o["oyun"], a)
    assert "Makamın" not in e and "Kese" in e and d.makamlar.get("muhtesip") != eski


def test_yeni_duzen_kayitta_yasar():
    d = Dunya(3)
    d.olaylar.append(dict(KITLIK))
    d.calistir(40)
    e = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    for x in (d, e):
        x.calistir(20)
        assert x.defter.denetle(x.baslangic) == 0
    assert d.ozet_izi() == e.ozet_izi()
