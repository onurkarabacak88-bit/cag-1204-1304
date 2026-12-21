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
    for h in d.haneler:
        for b in d.bildikleri(h):
            assert b.kaynak and b.ogrenme_an >= b.olay_an


def test_gorunumde_kanalsiz_bilgi_yok():
    """Fable: kapıların kapandığını herkes anında biliyordu; denetimde (K-0023) tellal gecikmesi de fiilen sıfırdı.
    Kapıya gelen hemen görür; şehrin geri kalanı ertesi sabah tellaldan duyar: öğrenme anı olaydan sonradır."""
    d = Dunya(0)
    d.calistir(2)
    d.kapilari_ayarla(True)
    for h in d.haneler:
        assert "kapilar_kapali" not in d.gorunum(h)
    d.calistir(1)   # kapının kapandığı gün: yalnız kapıya gelen görür
    gorenler = {h.id for h in d.haneler if "kapilar_kapali" in d.gorunum(h)}
    assert all(b.kaynak == "gordu" for h in d.haneler for b in d.bildikleri(h) if b.konu == "kapilar")
    assert len(gorenler) < len(d.haneler)
    d.calistir(1)   # ertesi sabah tellal
    for h in d.haneler:
        assert d.gorunum(h)["kapilar_kapali"] is True
        k = [b for b in d.bildikleri(h) if b.konu == "kapilar"]
        assert k and all(b.ogrenme_an > b.olay_an for b in k if b.kaynak == "duydu")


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


# ── İş sırası: kişi, emek, ekmek ──
@D3
def test_kis_aclik_calisan_bagimli_orani():
    """Codex (K-0014 ölçütünün yerine): kış açlığı, çalışabilir yetişkin ile bakılan kişi oranına, birikime ve iş
    erişimine göre ölçülür; aynı orandaki haneler aile büyüklüğünden bağımsız benzer risk taşır."""
    from cekirdek.piyasa import kis_aclik_bagimli_oranina_gore
    d = Dunya(1)
    d.calistir(730)
    assert kis_aclik_bagimli_oranina_gore(d, (12, 1, 2, 3))["sapma"] < 0.1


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
    from cekirdek.teklif import Sepet
    assert Sepet is not None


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
    assert secenek_getirileri is not None


@D4
def test_rutin_karar_gerektiginde_durur():
    """Rutin üç durumda kesilir: bağlayıcı seçim, ciddi tehlike, süreli fırsat; bot da aynı koşulla yeniden planlar."""
    from cekirdek.planlayici import rutin_kesilir_mi
    assert rutin_kesilir_mi is not None


@D4
def test_yuk_hayvani_kapasite_ve_yem():
    """Tasarımcı ('eşek yorulmuyor mu, ölmüyor mu?'): yük hayvanının kimliği, yem gideri, birikimli yorgunluğu ve
    ölümü vardır; taşıma kapasitesi bunlardan türer."""
    from cekirdek.hayvan import YukHayvani
    assert YukHayvani is not None
