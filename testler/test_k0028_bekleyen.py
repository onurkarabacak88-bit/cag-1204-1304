"""K-0028: "Kayseri'de Bir Hafta" tasarımı — sekiz hayat, iki halka, ayrı zar. Önce kırmızı (S3); hedef testler
strict xfail (S7). "Kendiliğinden plan" burada değil: insan deneyi, tutanakla (O2). Bu testler durumdan okur."""
import pathlib

import pytest

from cekirdek import Dunya
from cekirdek.parametreler import Parametreler

KOK = pathlib.Path(__file__).resolve().parent.parent
D4_ = lambda f: f
D4 = pytest.mark.xfail(strict=True, reason="dilim 4: K-0028 Kayseri'de Bir Hafta, ilk halka ve genel mekanizmalar")
ILK_HALKA = ("hamal", "sarac", "koylu", "dul")
SEKIZ_HAYAT = ILK_HALKA + ("firinci", "degirmenci", "tuccar", "debbag")


def _kervan_gelisleri(p):
    d = Dunya(1, p=p)
    d.calistir(30)
    return [o.gun for o in d.saat.gunluk if o.tur == "kervan" and "geldi" in o.veri]


def test_kervan_gelisi_ilgisiz_ayardan_bagimsiz():
    """Ayrı zar (Fable, K-0028 §3): zanaatkâr kesesini değiştirmek kervanın geliş günlerini değiştirmez.
    K-0028 öncesi [2, 6, 15] → [4, 27, 29] idi: tek ana zar kayıyordu."""
    assert _kervan_gelisleri(Parametreler()) == _kervan_gelisleri(Parametreler(kese_zanaat=50))


@D4_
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


@D4_
def test_emanet_satilamaz():
    """AI Studio + Codex: emanet malda sahip ile elinde bulunduran ayrıdır; bulunduran onu satamaz ya da tüketemez."""
    d = Dunya(0)
    sahip, emanetci = d.hayat("Vartan"), d.hayat("Hatice")   # açılış ekmeği yok (K-0028); saracın açılış derisi var
    parti = d.emanet_birak(sahip=sahip.id, elinde=emanetci.id, mal="deri", miktar=1)
    assert parti.sahip == sahip.id and parti.elinde == emanetci.id
    assert parti.no not in {x.no for x in d.satilabilir_partiler(sahip.id, "deri")}
    assert parti.no not in {x.no for x in d.satilabilir_partiler(emanetci.id, "deri")}
    d.calistir(1)
    assert d.mal.partiler[parti.no].miktar == 1, "emanet deri ne sahibinin işine girer ne bulunduran satar"


@D4_
def test_bekleyen_uretim_erken_satilamaz():
    """Codex + AI Studio: üretim partisi (başlangıç, tamamlanma, ayrılmış girdi, kalan emek, sahip). Tamamlanmadan
    çıktı satılamaz; girdi üretim boyunca kilitlidir ve başka işe harcanamaz. Mal korunumu bozulmaz."""
    d = Dunya(0)
    h = d.hayat("Mihran")
    u = d.uretim_baslat(h.id)
    assert u is not None and u.bitis > d.saat.gun
    assert not d.satilabilir(h.id, u.cikti)
    assert u.girdiler and all(d.kilitli(g) for g in u.girdiler)
    assert all(g not in {x.no for x in d.satilabilir_partiler(h.id, "ham_deri")} for g in u.girdiler)


@D4_
def test_bakim_emegi_cifte_sayilmaz():
    """Hatice (K-0028): bakım saati üretim saati olamaz. Tek yetişkinli hanede bakım, eğirme saatini azaltır."""
    d = Dunya(0)
    dul = next(h for h in d.haneler if d.meslek(h) == "dul")
    d.calistir(1)
    k = d.yasayan_uyeler(dul)[0]
    assert d.bakim_saati(k) > 0
    assert d.bakim_saati(k) + d.uretim_saati(k) <= d.p.sofra_saati - d.p.gun_basi


@D4_
def test_kredi_kanaatten_turur():
    """G5 + AI Studio: tek itibar sayısı yok. Kredi sınırı açık borçtan ve kaynaklı söz olaylarından türer: bozulan
    söz aynı alacaklının sonraki veresiye kararını azaltır."""
    d = Dunya(0)
    a, b = d.haneler[0], d.haneler[1]
    once = d.kredi_siniri(alacakli=b.id, borclu=a.id)
    y = d.yukumluluk_ac(borclu=a.id, alacakli=b.id, edim="pul", miktar=d.defter.bakiye[a.hesap] + 1000, vade=1,
                        dayanak="veresiye")
    d.calistir(3)
    assert y.durum == "gecikti"
    # Fable (denetim): açık borç zaten sınırı düşürür; ölçülen, borç KAPANDIKTAN sonra bozulan sözün izinin kalması
    d.defter.aktar("koy", a.hesap, y.kalan, "test_bagisi", d.saat.gun, d.saat.saat)   # borçluya para gelir (defterle)
    d.ode(y, y.kalan)
    assert y.durum == "kapandi"
    assert d.kredi_siniri(alacakli=b.id, borclu=a.id) < once
    from cekirdek.parametreler import Parametreler
    e = Dunya(0, p=Parametreler(kredi_dusus=0))   # bozulan söz cezasız olsaydı sınır geri gelirdi (test boş değil)
    a2, b2 = e.haneler[0], e.haneler[1]
    y2 = e.yukumluluk_ac(borclu=a2.id, alacakli=b2.id, edim="pul", miktar=e.defter.bakiye[a2.hesap] + 1000, vade=1,
                         dayanak="veresiye")
    e.calistir(3)
    e.defter.aktar("koy", a2.hesap, y2.kalan, "test_bagisi", e.saat.gun, e.saat.saat)
    e.ode(y2, y2.kalan)
    assert e.kredi_siniri(alacakli=b2.id, borclu=a2.id) == once


@D4_
def test_ilk_halka_kurulur():
    """İlk halka: hamal, saraç, köylü (kişi olarak, ortak köy hesabı değil) ve tek yetişkinli dul hane yaşar."""
    d = Dunya(0)
    meslekler = {d.meslek(h) for h in d.haneler}
    assert set(ILK_HALKA) <= meslekler
    dul = next(h for h in d.haneler if d.meslek(h) == "dul")
    assert sum(1 for k in d.yasayan_uyeler(dul) if k.yas(d.an(), d._yil_saat()) >= d.p.yetiskin_yasi) == 1


@D4
def test_acik_yukumluluk_yarinki_niyeti_belirler():
    """Fable'ın makine ölçütü: 7. gün sonunda ilk halkanın en az üçünde açık bir yükümlülük vardır ve ertesi günün
    niyeti o yükümlülüğün muhatabını hedefler. Metne değil duruma bakar."""
    d = Dunya(0)
    d.calistir(7)
    tutan = 0
    for h in (x for x in d.haneler if d.meslek(x) in ILK_HALKA):
        aciklar = {y.karsi_taraf(h.id) for y in d.acik_yukumlulukler(h.id)}
        hedefler = {n.get("muhatap") for n in d.bot_niyeti(h)}
        tutan += bool(aciklar & hedefler)
    assert tutan >= 3


def test_ilk_halka_haftada_soz_yasar():
    """K-0028: bir haftada ilk halkanın çoğu bir söz (borç ya da alacak) yaşar. Sözler kapanabilir; ölçülen, hayatın
    başkasına bağlanmasıdır. K-0033: eskiden yalnız tohum 0'a bakıyordu; 200 tohumda haftaların ancak yüzde 47'si üçe
    ulaşıyor (çarşı düzeninden önce de). Şimdi 24 tohum: hiçbiri ikinin altına inmez, en az üçte biri üçe ulaşır."""
    sayilar = []
    for tohum in range(24):
        d = Dunya(tohum)
        d.calistir(7)
        sayilar.append(sum(1 for ad in ("Hasan", "Vartan", "İlyas", "Hatice")
                           if any(d.hayat(ad).id in (y.borclu, y.alacakli) for y in d.yukumlulukler)))
    assert min(sayilar) >= 2 and sum(1 for n in sayilar if n >= 3) * 3 >= len(sayilar), sayilar


def test_vadesi_gelen_soz_yarinki_plana_girer():
    """İsteyen bot: vadesi yarın dolan her söz, iki tarafın da yarınki planında muhatabıyla yer alır (borçlu
    öder, alacaklı ister). Plan yalnız görünümden kurulur (S7)."""
    for tohum in range(3):
        d = Dunya(tohum)
        for _ in range(7):
            d.calistir(1)
            for h in d.haneler:
                hedefler = {n.get("muhatap") for n in d.bot_niyeti(h)}
                for y in d.acik_yukumlulukler(h.id):
                    if y.vade <= d.saat.gun + 1 and (y.alacakli == h.id or y.edim != "pul" or d.defter.bakiye[h.hesap] > 0):
                        if y.borclu == h.id and y.edim != "pul" and not d.satilabilir(h.id, y.edim):
                            continue   # elinde olmayan malı teslim planı kurulmaz; üretim adımı muhatabı taşır
                        assert y.karsi_taraf(h.id) in hedefler, (tohum, h.ad, y)


@D4_
def test_ikinci_halka_kodsuz_eklenir():
    """M9 kabul testi (K-0028 §2): debbağ yalnız katalog kaydıyla eklenir; ürettiği deri tezgâha çıkar (alıp almamak
    saracın kararı, AI Studio'nun uyarısı). Çekirdek dosyalarına dokunulmaz."""
    from cekirdek.katalog import Katalog, Meslek
    k = Katalog.ilk_halka()
    assert "debbag" not in k.meslekler
    k.ekle(Meslek(ad="debbag", girdi="ham_deri", cikti="deri", yer="carsi", hane_sayisi=1, kese=800, sure=3, fiyat=70,
                  girdi_kaynak="koy", girdi_fiyat=25, acilis_stok=(("ham_deri", 2),)))
    d = Dunya(0, katalog=k)
    d.calistir(14)
    assert any(t.mal == "deri" for t in d.teklifler.values())
    assert d.defter.denetle(d.baslangic) == 0


@D4_
def test_sekiz_hayat_oynanabilir():
    """Tasarımcı: "ben sekizde istiyorum." Sekiz başlangıç hayatının her biri dünyada
    yaşar; 7 gün sonunda her birinin defterde kendi hesabından en az bir işlemi vardır. Hafta testi bundan önce başlamaz."""
    d = Dunya(0)
    d.calistir(7)
    for ad in SEKIZ_HAYAT:
        h = next(x for x in d.haneler if d.meslek(x) == ad)
        assert any(x.kaynak == h.hesap or x.hedef == h.hesap for x in d.defter.hareketler), ad
