"""K-0015: Fable'ın 81 ölçümünden ve tasarımcının gözlemlerinden doğan kurallar ve işler. Önce kırmızı (S3), hepsi
strict xfail (S7). Tartışma: raporlar/2026-12-21-k0015-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

D3 = pytest.mark.xfail(strict=True, reason="dilim 3: D6, G11, kişi nesnesi ve ekmek yaşı (K-0015, iş sırası 1-2)")
D4 = pytest.mark.xfail(strict=True, reason="dilim 4: görünen hesap, rehin, işletme, rutin, sepet (K-0015)")


# ── Anayasa: D6 nedensel zaman sırası (Codex) ──
def test_defter_zaman_sirasi():
    """Defterdeki hareketler gerçekleşme anı sırasıyla işlenir: bir hareket, kendisinden önce işlenmiş bir hareketten
    daha erken bir anda olamaz. Bugün ham alım (17:00) sabahki ekmek satışından (06:00) önce işleniyor (Claude ölçtü)."""
    d = Dunya(0)
    d.calistir(5)
    h = d.defter.hareketler
    assert all((a.gun, a.saat) <= (b.gun, b.saat) for a, b in zip(h, h[1:]))


def test_gelecek_gelir_sabahtan_harcanamaz():
    """Codex: 15.00'teki satış geliriyle 08.00 alışverişi yapılamaz. Hareketler anlarına göre yeniden oynatıldığında
    hiçbir hesap hiçbir anda eksiye düşmez (açılış bakiyesi kapanıştan geri hesaplanır)."""
    from cekirdek.defter import DIS
    d = Dunya(0)
    d.calistir(30)
    net = {}
    for x in d.defter.hareketler:
        net[x.kaynak] = net.get(x.kaynak, 0) - x.pul
        net[x.hedef] = net.get(x.hedef, 0) + x.pul
    bakiye = {k: v - net.get(k, 0) for k, v in d.defter.bakiye.items()}
    for x in sorted(d.defter.hareketler, key=lambda x: (x.gun, x.saat, x.no)):
        bakiye[x.kaynak] = bakiye.get(x.kaynak, 0) - x.pul
        bakiye[x.hedef] = bakiye.get(x.hedef, 0) + x.pul
        assert x.kaynak == DIS or bakiye[x.kaynak] >= 0, (x.gun, x.saat, x.tur)
    assert d.zaman_sirasi_denetle() == 0
    # Fable (K-0023): yeniden oynatma tek başına totolojidir; asıl iddia gündeliğin iş görülmeden ödenmemesi
    gundelikler = [x for x in d.defter.hareketler if x.tur in ("gundelik", "kervan_gundelik")]
    assert gundelikler and min(x.saat for x in gundelikler) >= d.p.isleme_saati


def test_ayni_anda_is_ve_uretim_yok():
    """Codex: çalışan ya da vekil bırakmayan usta, başka yerdeyken üretim yapmaz. Her işleme o anki yeriyle kaydedilir;
    işleme gerçekten oluyor (sayı > 0) ve hiçbiri işyeri dışında değil; yerinde olmayan usta işleyemiyor."""
    d = Dunya(0)
    d.calistir(10)
    islemeler = [k for k in d.gunluk_kayit if k["e"] == "isleme" and k["sonuc"] == "yapti"]
    assert islemeler and d.yerinde_olmayan_uretim() == 0
    # Fable (K-0023): işçi yolu da dahil, hiçbir işleme sabah handa olmaz; her işleme kayıtlıdır
    cikti = [x for x in d.mal.hareketler if x.tur == "isleme" and x.cins == "donusum_cikti"]
    assert all(x.saat >= d.p.isleme_saati for x in cikti)
    assert len(cikti) == sum(k["adet"] for k in islemeler)
    usta = next(h for h in d.haneler if h.tur == "zanaat")
    d.mal.uret({usta.hesap: 1000}, "ham", 1, "deneme", d.saat.gun, d.p.ham_alim_saati)
    d.mekan.tasi(usta.id, "han")
    d._zamanli_is("isleme", d.saat.gun, d.p.isleme_saati)
    assert any(k["e"] == "isleme" and k["sonuc"] == "yerinde_degil" and k["hane"] == usta.id for k in d.gunluk_kayit)


# ── Anayasa: G11 bilgi sınırı ──
def test_bilgi_kaynagi_ve_zamani():
    """Dördü de: görünümdeki her bilgi bir kaynak ve öğrenme anı taşır; öğrenme anı olayın anından önce değildir."""
    d = Dunya(0)
    d.calistir(10)
    kayitlar = [b for h in d.haneler for b in d.bildikleri(h)]
    assert kayitlar, "Codex (K-0024): sıfır bilgiyle geçen test sahte yeşildir"
    assert {"gordu"} <= {b.kaynak for b in kayitlar}
    for b in kayitlar:
        assert b.kaynak and b.ogrenme_an >= b.olay_an


def test_gorunumde_kanalsiz_bilgi_yok():
    """Fable: kapıların kapandığını herkes anında biliyordu; denetimde (K-0023) tellal gecikmesi de fiilen sıfırdı.
    Kapıya gelen hemen görür; şehrin geri kalanı ertesi sabah tellaldan duyar: öğrenme anı olaydan sonradır."""
    d = Dunya(0)
    d.calistir(2)
    d.kapilari_ayarla(True)
    d.niyet_ver(d.saat.gun, 0, [{"e": "odun"}])   # Codex: kapıya en az biri gerçekten gelir
    for h in d.haneler:
        assert "kapilar_kapali" not in d.gorunum(h)
    d.calistir(1)   # kapının kapandığı gün: yalnız kapıya gelen görür
    gorenler = {h.id for h in d.haneler if "kapilar_kapali" in d.gorunum(h)}
    assert all(b.kaynak == "gordu" for h in d.haneler for b in d.bildikleri(h) if b.konu == "kapilar")
    assert 0 < len(gorenler) < len(d.haneler), "Codex (K-0024): kapıya gelen biri olmalı, herkes olmamalı"
    d.calistir(1)   # ertesi sabah tellal
    for h in d.haneler:
        assert d.gorunum(h)["kapilar_kapali"] is True
        k = [b for b in d.bildikleri(h) if b.konu == "kapilar"]
        assert k and all(b.ogrenme_an > b.olay_an for b in k if b.kaynak == "duydu")
    assert any(b.kaynak == "duydu" for h in d.haneler for b in d.bildikleri(h) if b.konu == "kapilar")


# ── Anayasa: D7 kişi sürekliliği ──
def test_olu_kisi_eylem_yapamaz():
    """Dördü de: ölü kişi eylem yapamaz, yeni yükümlülük altına giremez; terekesi tasfiye edilene kadar dava sürer
    (Codex); kimlik tekildir, başkasına devredilmez. Prototipte asılan adam 3 gün sonra dağdaydı."""
    from cekirdek.kisi import Kisi, KisiDefteri
    kd = KisiDefteri()
    kd.ekle(Kisi(kimlik=1, dogum_an=0))
    kd.oldu(1, an=10)
    k = kd.kisiler[1]
    assert k.eylem_yapabilir(an=9) and not k.eylem_yapabilir(an=11)
    assert not k.yukumluluk_alabilir(an=11)
    assert k.davada_taraf_olabilir(an=11)          # tereke açık
    kd.tereke_kapandi(1)
    assert not k.davada_taraf_olabilir(an=11)
    with pytest.raises(ValueError):
        kd.ekle(Kisi(kimlik=1, dogum_an=20))        # kimlik devredilmez
    with pytest.raises(ValueError):
        kd.oldu(1, an=30)                           # ölü ikinci kez ölmez


def test_dogmamis_kisi_eylem_ve_borc_alamaz():
    """Codex (K-0024, deneyle): doğum anından önce kişi eylem yapıyor ve borçlanabiliyordu."""
    from cekirdek.kisi import Kisi
    k = Kisi(kimlik=2, dogum_an=5)
    assert not k.eylem_yapabilir(an=4) and not k.yukumluluk_alabilir(an=4)
    assert k.eylem_yapabilir(an=5)


def test_olum_ani_geriye_ve_ileriye_yazilamaz():
    """Codex (K-0024, deneyle): 10'da ölen kişiye 8'de ikinci ölüm yazılabiliyordu; ölüm tarihi geriye kaydı."""
    from cekirdek.kisi import Kisi, KisiDefteri
    kd = KisiDefteri()
    kd.ekle(Kisi(kimlik=3, dogum_an=0))
    kd.oldu(3, an=10)
    for an in (8, 10, 12):
        with pytest.raises(ValueError):
            kd.oldu(3, an=an)
    assert kd.kisiler[3].olum_an == 10


# ── Codex denetimi (K-0024): emeğin tekliği, yeri ve zamanı ──
def _cakisan_niyetler(d, gun, son_tur):
    """Codex'in deneyi: h0 hamal ilk üç tur iş arar, h16 usta ilk üç tur işçi tutar, diğerleri boş; 4. turda hamal
    odun toplamaya gider (işyerini terk eder)."""
    for h in d.haneler:
        d.niyet_ver(gun, h.id, [])
    d.niyet_ver(gun, 0, [{"e": "is_ara"}] * 3 + [son_tur])
    d.niyet_ver(gun, 16, [{"e": "isci_al"}] * 3)


def test_ayni_isci_cakisan_gundelik_alamaz():
    """Codex (deneyle): aynı hamal aynı gün aynı ustadan üç gündelik aldı; emek yoktan çoğaldı."""
    from collections import Counter
    d = Dunya(0)
    _cakisan_niyetler(d, 0, {"e": "bekle"})
    d.calistir(1)
    g = Counter(x.hedef for x in d.defter.hareketler if x.tur in ("gundelik", "kervan_gundelik"))
    assert g.get(d.haneler[0].hesap, 0) == 1, g
    assert all(v == 1 for v in g.values())


def test_isveren_ve_isci_konumlari_ayri_dogrulanir():
    """Codex (deneyle): işyerini terk edip odun toplayan işçinin üretimi ustanın yerine yazılıyordu. Tutulan işçi iş
    bitene dek ikinci iş yapmaz (odun 'calisiyor' olur); işi bırakıp giden ('git') o gün çalışmamış sayılır."""
    d0 = Dunya(0)
    _cakisan_niyetler(d0, 0, {"e": "odun"})
    d0.calistir(1)
    assert any(k["e"] == "odun" and k["sonuc"] == "calisiyor" and k["hane"] == 0 for k in d0.gunluk_kayit)
    d = Dunya(0)
    _cakisan_niyetler(d, 0, {"e": "git", "yer": "ev"})
    d.calistir(1)
    w = d.haneler[0]
    assert not any(x.hedef == w.hesap and x.tur == "gundelik" for x in d.defter.hareketler)
    assert any(k["e"] == "gundelik" and k["sonuc"] == "calismadi" and k["hane"] == w.id for k in d.gunluk_kayit)
    assert not any(k["e"] == "isleme" and k.get("isci") == w.id for k in d.gunluk_kayit)
    assert d.yerinde_olmayan_uretim() == 0


def test_erken_kapanista_is_bitmeden_gundelik_yok():
    """Codex (deneyle): carsi_kapanis=9 geçerli bir ayardı ve gündelik 08.00'de, işleme (10.00) bitmeden ödeniyordu."""
    from cekirdek.parametreler import Parametreler
    d = Dunya(0, p=Parametreler(carsi_kapanis=9))
    d.calistir(20)
    g = [x for x in d.defter.hareketler if x.tur in ("gundelik", "kervan_gundelik")]
    assert g and min(x.saat for x in g) >= d.p.isleme_saati


def test_birikmis_ham_mal_gunluk_kapasiteyi_asamaz():
    """Codex: işyerine gelmeyip ham biriktiren usta, bir günde on günlük işi yapamaz."""
    d = Dunya(0)
    d._tutulan, d._isbasinda_degil = [], set()
    usta = next(h for h in d.haneler if h.tur == "zanaat")
    d.mal.uret({usta.hesap: 1000}, "ham", 10, "deneme", 0, d.p.ham_alim_saati)
    d.mekan.tasi(usta.id, usta.isyeri or "carsi")
    d._zamanli_is("isleme", 0, d.p.isleme_saati)
    kendi = sum(k["adet"] for k in d.gunluk_kayit if k["e"] == "isleme" and k["hane"] == usta.id and "isci" not in k)
    assert 0 < kendi <= d.p.usta_gunluk_isleme


def test_kayit_sonrasi_hareket_kimligi_devam_eder():
    """Codex (deneyle): kaydet-yükle 112 para hareketini siliyor, durum izi değişmiyordu (D1, G8). Geçmiş ve kimlik
    sayacı korunur; yüklemeden sonra gün sonu hesabı aynıdır, yeni hareketin kimliği kaldığı yerden sürer."""
    import json
    d = Dunya(0)
    d.calistir(5)
    h0 = d.haneler[0].hesap
    once = (len(d.defter.hareketler), d.defter.gun_sonu(h0, 3))
    y = Dunya.yukle(json.loads(json.dumps(d.kaydet())))
    assert (len(y.defter.hareketler), y.defter.gun_sonu(h0, 3)) == once
    y.calistir(1)
    yeni = y.defter.hareketler[once[0]:]
    assert yeni and yeni[0].no == once[0] + 1
    assert len({x.no for x in y.defter.hareketler}) == len(y.defter.hareketler)


def test_kuf_esigindeki_ekmek_sofraya_giremez():
    """Codex: önce ekmek yeniyor, sonra küf denetleniyordu; eşiğe gelmiş parti o akşam yenebiliyordu."""
    d = Dunya(0)
    h = d.haneler[0]
    kuf = d.ekmek_kuf_gun()
    # K-0028: açılış ekmeği 0; eşiğe varacak parti için evin her günkü ihtiyacından fazlası üretilir
    d.mal.uret({h.hesap: 1000}, "ekmek", d.ihtiyac(h) * (kuf + 1) + 3, "deneme", 0, d.p.firin_saati)
    for hh in d.haneler:
        d.niyet_ver(kuf, hh.id, [])
    d.calistir(kuf + 1)
    sofra = [x for x in d.mal.hareketler if x.tur == "sofra" and x.gun == kuf
             and d.mal.partiler.get(x.parti) is not None and d.mal.partiler[x.parti].gun <= 0]
    assert not sofra
    assert any(x.tur == "kuflendi" and x.gun <= kuf for x in d.mal.hareketler)


def test_ayni_engel_ayni_gozlemi_uretir():
    """Codex (deneyle): kapalı kapıya 'git' ile gelen görüyor, odun toplamak için giden görmüyordu."""
    d = Dunya(0)
    d.kapilari_ayarla(True)
    for h in d.haneler:
        d.niyet_ver(0, h.id, [])
    d.niyet_ver(0, 0, [{"e": "odun"}])
    d.niyet_ver(0, 1, [{"e": "git", "yer": "bag"}])
    d.calistir(1)
    for i in (0, 1):
        assert any(b.konu == "kapilar" and b.kaynak == "gordu" for b in d.bildikleri(d.haneler[i])), i


# ── İş sırası: kişi, emek, ekmek ──
import functools


@functools.lru_cache(maxsize=None)
def _kis_olcumu():
    """K-0025 (iş 3b): her hamal hanesi için (kış dayanma oranı, kış açlığı). Kış: ikinci yılın Aralık–Mart'ı;
    oran kıştan önceki 120 günden (Codex: beklenen gelir dönem öncesi gözlemden). Üç tohum, havuzlu."""
    from cekirdek.parametreler import AY_GUN, YIL_AY
    from cekirdek.piyasa import kis_dayanma_orani
    yil = AY_GUN * YIL_AY
    satir = []
    for tohum in range(3):
        d = Dunya(tohum)
        d.calistir(2 * yil)
        gunler = [g for g in range(yil - 120, 2 * yil) if (d.p.baslangic_ayi - 1 + g // AY_GUN) % YIL_AY + 1 in (12, 1, 2, 3)]
        kis = set(gunler)
        aclik = {}
        for o in d.saat.gunluk:
            if o.tur == "aclik" and o.gun in kis:
                aclik[o.aktor] = aclik.get(o.aktor, 0) + 1
        for h in d.haneler:
            if h.tur == "hamal":
                r = kis_dayanma_orani(d, h, min(gunler), max(gunler) + 1, 120)
                assert r is not None
                satir.append((r, aclik.get(h.id, 0) / len(gunler), d.uye_sayisi(h)))
    return tuple(satir)


def test_kis_aclik_beklenen_net_gecim_orani():
    """Fable + Codex (K-0024), K-0025: kış açlığı hanenin kış öncesi dayanma oranıyla açıklanır: (kış başı kese +
    beklenen net gelir) ÷ kışın zorunlu gıda gideri. Yetecek kadarı olan hane kışın aç kalmaz (haksız açlığın
    mevsimlik karşılığı); açlığın çoğu yetmeyen hanelerdedir. Kalabalık ailenin yoksulluğu hata değil, bu orandan
    okunan ekonomik gerçektir."""
    s = _kis_olcumu()
    yeten = [a for r, a, _ in s if r >= 1]
    yetmeyen = [a for r, a, _ in s if r < 1]
    assert yeten and yetmeyen, "iki grup da gözlenmeli (Codex: gözlem yoksa test geçmez)"
    assert sum(yeten) / len(yeten) < 0.05
    assert sum(yetmeyen) >= 0.8 * (sum(yeten) + sum(yetmeyen))


@pytest.mark.xfail(strict=True, reason="dilim 4 (K-0025 bulgusu): aynı kış öncesi dayanma oranında (0,75–1,0) 5–6 kişilik hamal "
                   "hanesi ~0,37 aç, 4 kişilik 0; kış geliri yazınkinden düşük ve büyük hane payı kaldırmıyor. Kışlık "
                   "geliri öngören ölçü ya da kış ekonomisi (iş 3b devamı, 7 veresiye) bekleniyor")
def test_kis_aclik_calisan_bagimli_orani():
    """K-0015'teki Codex ölçütü (aynı orandaki haneler aile büyüklüğünden bağımsız benzer risk taşır), K-0025'te
    'dayanma oranı'yla sınanır: çalışan/bağımlı oranı kese ve gelir dalgalanmasını görmüyordu ve kişi haneye
    bağlanınca boşa düştü (her grupta tek büyüklük, sapma 0: sahte yeşil). İddia aynı: aynı dayanma oranı aralığında
    kalabalık hane küçük haneden belirgin daha aç değildir; iki büyüklük de gözlenmelidir."""
    s = _kis_olcumu()
    for alt, ust in ((0.5, 0.75), (0.75, 1.0), (1.0, 1.5)):
        buyuk = [a for r, a, n in s if alt <= r < ust and n >= 5]
        kucuk = [a for r, a, n in s if alt <= r < ust and n < 5]
        if buyuk and kucuk:
            assert abs(sum(buyuk) / len(buyuk) - sum(kucuk) / len(kucuk)) < 0.1, (alt, ust)
    assert any(any(alt <= r < ust and n >= 5 for r, _, n in s) and any(alt <= r < ust and n < 5 for r, _, n in s)
               for alt, ust in ((0.5, 0.75), (0.75, 1.0), (1.0, 1.5)))


def test_ekmek_parti_yasi_ve_fire():
    """Dördü de: artan ekmeğin yarısı her gece silinmez. Ekmek partisinin yaşı izlenir; fırının dünkü ekmeği atılmaz,
    bayat olarak eve kalır ve önce o yenir; küf yaşa ve mevsime bağlıdır; küf ayrı bir mal hareketidir (G8)."""
    d = Dunya(0)
    d.calistir(40)
    for x in d.mal.hareketler:
        if x.tur == "kuflendi":
            assert x.cins == "kayip"
    assert all(d.ekmek_yasi(p.no) < d.ekmek_kuf_gun() for p in d.mal.partiler.values() if p.mal == "ekmek")
    assert not any(x.tur == "bayatladi" for x in d.mal.hareketler)   # eski kural: dünkü tezgâh ekmeği yok edilirdi
    assert d.ekmek_kuf_gun() == (d.p.ekmek_kuf_yaz_gun if d.p.sicak_ay_bas <= d.ay() <= d.p.sicak_ay_son
                                 else d.p.ekmek_kuf_kis_gun)


# ── Anayasa: G8 eki ve D4 eki ──
@D4
def test_gorunum_defter_birebir():
    """Dördü de: her defter hareketi, ilgili hanenin gördüğü hesapta tam bir kez yer alır; gösterilmeyen hareket 0."""
    d = Dunya(0)
    d.calistir(30)
    for h in d.haneler:
        assert d.gorunen_hesap_farki(h) == 0


@D4
def test_rehin_mahsup_ve_fazla_iadesi():
    """Dördü de: hiçbir alacak kalanından fazla tahsil edilmez; rehin mahsup edilir, fazlası döner; borç kapanınca
    güvence serbest kalır. Prototipte kısmi ödeyen borçludan hem para hem bilezik alınıyordu."""
    from cekirdek.yukumluluk import YukumlulukDefteri
    yd = YukumlulukDefteri()
    y = yd.ac(tur="para", borclu="h1", alacakli="h2", tutar=100, vade_an=20, rehin=1)
    yd.ode(y, 100, an=19)
    assert yd.rehin_serbest(y)


# ── İş sırası (dilim 4) ──
@D4
def test_sepet_teklif_tahsilat_ayni():
    """Sepet de bir teklif nesnesidir: içerik, miktar, toplam ve geçerlilik anı; ödenen = gösterilen (G9)."""
    # Codex (K-0024, 5.7): yalnız sınıfın var olması kabul değildir; ödenen = gösterilen, süresi geçen kabul edilmez
    from cekirdek.teklif import Sepet
    d = Dunya(0)
    b = next(h for h in d.haneler if h.bakkal)
    m = d.haneler[0]
    s = Sepet(satici=b.hesap, kalemler=[("katik", 2, 3), ("ekmek", 1, 9)], gecerli_an=d.an() + 1)
    assert s.toplam == 2 * 3 + 9
    once = d.defter.bakiye[m.hesap]
    assert s.kabul(d.defter, m.hesap, an=d.an(), md=d.mal)
    assert once - d.defter.bakiye[m.hesap] == s.toplam
    assert not Sepet(satici=b.hesap, kalemler=[("katik", 1, 3)], gecerli_an=d.an()).kabul(
        d.defter, m.hesap, an=d.an() + 1, md=d.mal)


@D4
def test_isletme_kar_zarar_ve_nakit():
    """Codex: nakit artışı, kâr ve servet artışı ayrı ölçülür; satış olmayan günde de sabit gider ve aşınma işler.
    20 G'lik kumaşı 25 G'ye satanın kesesi 25 G artar, kazancı 5 G'dir."""
    from cekirdek.piyasa import isletme_hesabi
    d = Dunya(0)
    d.calistir(30)
    assert all(x["kar"] != x["nakit_artisi"] for x in isletme_hesabi(d).values() if x["satis"])


@D4
def test_servet_ve_firsat_maliyeti_eylem_dagilimi():
    """Codex, tasarımcı: planlayıcı etiketten (tur == hamal) değil getiri ve fırsat maliyetinden seçer. Varlıklı usta
    hamallığa gitmez ama dükkânı kapanan usta gidebilir."""
    from cekirdek.planlayici import secenek_getirileri
    d = Dunya(0)
    usta = next(h for h in d.haneler if h.tur == "zanaat")
    g = secenek_getirileri(usta.id, d.gorunum(usta))
    assert g["dukkan"] > g["hamallik"]                 # dükkânı işleyen usta hamallığa gitmez
    usta.isyeri = None                                 # dükkânı kapandı
    g = secenek_getirileri(usta.id, d.gorunum(usta))
    assert "dukkan" not in g and g["hamallik"] > 0


@D4
def test_rutin_karar_gerektiginde_durur():
    """Rutin üç durumda kesilir: bağlayıcı seçim, ciddi tehlike, süreli fırsat; bot da aynı koşulla yeniden planlar."""
    from cekirdek.planlayici import rutin_kesilir_mi
    assert rutin_kesilir_mi({"bagli_secim": True}) and rutin_kesilir_mi({"tehlike": True})
    assert rutin_kesilir_mi({"sureli_firsat": True}) and not rutin_kesilir_mi({})


@D4
def test_yuk_hayvani_kapasite_ve_yem():
    """Tasarımcı ('eşek yorulmuyor mu, ölmüyor mu?'): yük hayvanının kimliği, yem gideri, birikimli yorgunluğu ve
    ölümü vardır; taşıma kapasitesi bunlardan türer."""
    from cekirdek.hayvan import YukHayvani
    e = YukHayvani(kimlik=1, yem_gun=1)
    tam = e.kapasite()
    e.calis(saat=12)
    assert e.kapasite() < tam                          # yorgunluk kapasiteyi düşürür
    for _ in range(30):
        e.gun_gecir(yem_aldi=False)
    assert not e.yasiyor                               # yemsiz hayvan ölür
