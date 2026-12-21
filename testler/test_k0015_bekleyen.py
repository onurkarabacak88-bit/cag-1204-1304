"""K-0015: Fable'ın 81 ölçümünden ve tasarımcının gözlemlerinden doğan kurallar ve işler. Önce kırmızı (S3), hepsi
strict xfail (S7). Tartışma: raporlar/2026-12-21-k0015-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

D3 = pytest.mark.xfail(strict=True, reason="dilim 3: D6, G11, kişi nesnesi ve ekmek yaşı (K-0015, iş sırası 1-2)")
D4 = pytest.mark.xfail(strict=True, reason="dilim 4: görünen hesap, rehin, işletme, rutin, sepet (K-0015)")


# ── Anayasa: D6 nedensel zaman sırası (Codex) ──
@D3
def test_defter_zaman_sirasi():
    """Defterdeki hareketler gerçekleşme anı sırasıyla işlenir: bir hareket, kendisinden önce işlenmiş bir hareketten
    daha erken bir anda olamaz. Bugün ham alım (17:00) sabahki ekmek satışından (06:00) önce işleniyor (Claude ölçtü)."""
    d = Dunya(0)
    d.calistir(5)
    h = d.defter.hareketler
    assert all((a.gun, a.saat) <= (b.gun, b.saat) for a, b in zip(h, h[1:]))


@D3
def test_gelecek_gelir_sabahtan_harcanamaz():
    """Codex: 15.00'teki satış geliriyle 08.00 alışverişi yapılamaz. Her hanenin kesesi gün içinde hiçbir anda
    eksiye düşmez, hareketler anlarına göre sıralandığında da."""
    d = Dunya(0)
    d.calistir(30)
    bakiye = {}
    for x in sorted(d.defter.hareketler, key=lambda x: (x.gun, x.saat, x.no)):
        bakiye[x.kaynak] = bakiye.get(x.kaynak, d.baslangic.get(x.kaynak, 0)) - x.pul
        bakiye[x.hedef] = bakiye.get(x.hedef, d.baslangic.get(x.hedef, 0)) + x.pul
        assert x.kaynak == "dis" or bakiye[x.kaynak] >= 0
    assert d.zaman_sirasi_denetle() == 0


@D3
def test_ayni_anda_is_ve_uretim_yok():
    """Codex: çalışan ya da vekil bırakmayan usta, başka yerdeyken üretim yapmaz (üretim bir eylemdir, gün başı değil)."""
    d = Dunya(0)
    d.calistir(10)
    assert d.yerinde_olmayan_uretim() == 0


# ── Anayasa: G11 bilgi sınırı ──
@D3
def test_bilgi_kaynagi_ve_zamani():
    """Dördü de: görünümdeki her bilgi bir kaynak ve öğrenme anı taşır; öğrenme anı olayın anından önce değildir."""
    d = Dunya(0)
    d.calistir(10)
    for h in d.haneler:
        for b in d.bildikleri(h):
            assert b.kaynak and b.ogrenme_an >= b.olay_an


@D3
def test_gorunumde_kanalsiz_bilgi_yok():
    """Fable: bugün kapıların kapandığını herkes anında biliyor. Kapı bilgisi ancak kapıda olana ya da habere düşer."""
    d = Dunya(0)
    h = d.haneler[0]
    assert "kapilar_kapali" not in d.gorunum(h) or "kapilar_kapali" in {b.konu for b in d.bildikleri(h)}


# ── Anayasa: D7 kişi sürekliliği ──
@D3
def test_olu_kisi_eylem_yapamaz():
    """Dördü de: ölü kişi eylem yapamaz, yeni yükümlülük altına giremez; terekesi tasfiye edilene kadar dava sürer
    (Codex). Prototipte asılan adam 3 gün sonra dağdaydı."""
    from cekirdek.kisi import Kisi
    k = Kisi(kimlik=1, dogum_an=0)
    k.olum_an = 10
    assert not k.eylem_yapabilir(an=11)


# ── İş sırası: kişi, emek, ekmek ──
@D3
def test_kis_aclik_calisan_bagimli_orani():
    """Codex (K-0014 ölçütünün yerine): kış açlığı, çalışabilir yetişkin ile bakılan kişi oranına, birikime ve iş
    erişimine göre ölçülür; aynı orandaki haneler aile büyüklüğünden bağımsız benzer risk taşır."""
    from cekirdek.piyasa import kis_aclik_bagimli_oranina_gore
    d = Dunya(1)
    d.calistir(730)
    assert kis_aclik_bagimli_oranina_gore(d)["sapma"] < 0.1


@D3
def test_ekmek_parti_yasi_ve_fire():
    """Dördü de: bugün artan ekmeğin yarısı her gece siliniyor (ev_ekmegi_kalan = 500 binde, tahmin). Ekmek partisinin
    yaşı izlenir; bayatlama önce değer düşürür; küf mevsime bağlı; her biri ayrı mal hareketidir."""
    d = Dunya(0)
    assert hasattr(d, "ekmek_yasi")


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
