"""K-0028: "Kayseri'de Bir Hafta" tasarımı — sekiz hayat, iki halka, ayrı zar. Önce kırmızı (S3); hedef testler
strict xfail (S7). "Kendiliğinden plan" burada değil: insan deneyi, tutanakla (O2). Bu testler durumdan okur."""
import pathlib

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import Parametreler

KOK = pathlib.Path(__file__).resolve().parent.parent
D4 = pytest.mark.xfail(strict=True, reason="dilim 4: K-0028 Kayseri'de Bir Hafta, ilk halka ve genel mekanizmalar")
ILK_HALKA = ("hamal", "sarac", "koylu", "dul")
SEKIZ_HAYAT = ILK_HALKA + ("firinci", "degirmenci", "tuccar", "debbag")


def _kervan_gelisleri(p):
    d = Dunya(1, p=p)
    d.calistir(30)
    return [o.gun for o in d.saat.gunluk if o.tur == "kervan" and "geldi" in o.veri]


@D4
def test_kervan_gelisi_ilgisiz_ayardan_bagimsiz():
    """Ayrı zar (Fable, K-0028 §3): zanaatkâr kesesini değiştirmek kervanın geliş günlerini değiştirmez.
    Bugün [2, 6, 15] → [4, 27, 29]: tek ana zar kayıyor."""
    assert _kervan_gelisleri(Parametreler()) == _kervan_gelisleri(Parametreler(kese_zanaat=50))


@D4
def test_kismi_ifa_kalan_kadar_kapatir():
    """D4 + Codex şeması: yükümlülük (taraflar, edim, miktar, kalan, vade, dayanak). Kısmi ödeme yalnız ödenen kadar
    kapatır, kalandan fazlası tahsil edilmez, para sapması 0."""
    d = Dunya(0)
    a, b = d.haneler[0], d.haneler[1]
    y = d.yukumluluk_ac(borclu=a.id, alacakli=b.id, edim="pul", miktar=300, vade=3, dayanak="gundelik")
    d.ode(y, 100)
    assert y.kalan == 200
    with pytest.raises(ValueError):
        d.ode(y, 500)
    assert d.defter.denetle(d.baslangic) == 0


@D4
def test_emanet_satilamaz():
    """AI Studio + Codex: emanet malda sahip ile elinde bulunduran ayrıdır; bulunduran onu satamaz ya da tüketemez."""
    d = Dunya(0)
    sahip, emanetci = d.haneler[0], d.haneler[1]
    parti = d.emanet_birak(sahip=sahip.id, elinde=emanetci.id, mal="bugday", miktar=10)
    assert d.satilabilir(emanetci.id, "bugday") == d.satilabilir(emanetci.id, "bugday", emanet_haric=True)
    assert parti.sahip == sahip.id and parti.elinde == emanetci.id


@D4
def test_bekleyen_uretim_erken_satilamaz():
    """Codex + AI Studio: üretim partisi (başlangıç, tamamlanma, ayrılmış girdi, kalan emek, sahip). Tamamlanmadan
    çıktı satılamaz; girdi üretim boyunca kilitlidir ve başka işe harcanamaz. Mal korunumu bozulmaz."""
    d = Dunya(0)
    h = d.haneler[0]
    parti = d.uretim_baslat(h.id, recete="onarim", sure_gun=2)
    assert not d.satilabilir(h.id, parti.cikti)
    assert parti.girdiler and all(d.kilitli(g) for g in parti.girdiler)


@D4
def test_bakim_emegi_cifte_sayilmaz():
    """Hatice (K-0028): bakım saati üretim saati olamaz. Tek yetişkinli hanede bakım, eğirme saatini azaltır."""
    d = Dunya(0)
    dul = next(h for h in d.haneler if d.meslek(h) == "dul")
    d.calistir(1)
    k = d.kisiler.kisi(d.yasayan_uyeler(dul)[0])
    assert d.bakim_saati(k) + d.uretim_saati(k) <= d.p.gun_sonu - d.p.gun_basi


@D4
def test_kredi_kanaatten_turur():
    """G5 + AI Studio: tek itibar sayısı yok. Kredi sınırı açık borçtan ve kaynaklı söz olaylarından türer: bozulan
    söz aynı alacaklının sonraki veresiye kararını azaltır."""
    d = Dunya(0)
    a, b = d.haneler[0], d.haneler[1]
    once = d.kredi_siniri(alacakli=b.id, borclu=a.id)
    y = d.yukumluluk_ac(borclu=a.id, alacakli=b.id, edim="pul", miktar=100, vade=1, dayanak="veresiye")
    d.calistir(3)
    assert y.durum == "gecikti"
    assert d.kredi_siniri(alacakli=b.id, borclu=a.id) < once


@D4
def test_ilk_halka_kurulur():
    """İlk halka: hamal, saraç, köylü (kişi olarak, ortak köy hesabı değil) ve tek yetişkinli dul hane yaşar."""
    d = Dunya(0)
    meslekler = {d.meslek(h) for h in d.haneler}
    assert set(ILK_HALKA) <= meslekler
    dul = next(h for h in d.haneler if d.meslek(h) == "dul")
    assert sum(1 for k in d.yasayan_uyeler(dul) if d.kisiler.kisi(k).yas(0, d.p.yil_saat) >= d.p.yetiskin_yasi) == 1


@D4
def test_acik_yukumluluk_yarinki_niyeti_belirler():
    """Fable'ın makine ölçütü: 7. gün sonunda ilk halkanın en az üçünde açık bir yükümlülük vardır ve ertesi günün
    niyeti o yükümlülüğün muhatabını hedefler. Metne değil duruma bakar."""
    d = Dunya(0)
    d.calistir(7)
    tutan = 0
    for h in (x for x in d.haneler if d.meslek(x) in ILK_HALKA):
        aciklar = {y.karsi_taraf(h.id) for y in d.acik_yukumlulukler(h.id)}
        hedefler = {n.get("muhatap") for n in d.niyetler.get((d.saat.gun, h.id), [])}
        tutan += bool(aciklar & hedefler)
    assert tutan >= 3


@D4
def test_ikinci_halka_kodsuz_eklenir():
    """M9 kabul testi (K-0028 §2): debbağ yalnız katalog kaydıyla eklenir; ürettiği deri tezgâha çıkar (alıp almamak
    saracın kararı, AI Studio'nun uyarısı). Çekirdek dosyalarına dokunulmaz."""
    from cekirdek.katalog import Katalog, Meslek
    k = Katalog.varsayilan()
    k.ekle(Meslek(ad="debbag", girdi="ham_deri", cikti="deri", yer="debbaglar", hane_sayisi=1, kese=800))
    d = Dunya(0, katalog=k)
    d.calistir(14)
    assert any(t.mal == "deri" for t in d.teklifler.values())
    assert d.defter.denetle(d.baslangic) == 0


@D4
def test_sekiz_hayat_oynanabilir():
    """Tasarımcı: "ben sekizde istiyorum." Sekiz başlangıç hayatının her biri dünyada
    yaşar; 7 gün sonunda her birinin defterde kendi hesabından en az bir işlemi vardır. Hafta testi bundan önce başlamaz."""
    d = Dunya(0)
    d.calistir(7)
    for ad in SEKIZ_HAYAT:
        h = next(x for x in d.haneler if d.meslek(x) == ad)
        assert any(x.kaynak == h.hesap or x.hedef == h.hesap for x in d.defter.hareketler), ad
