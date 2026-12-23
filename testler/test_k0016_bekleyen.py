"""K-0016: K-0015'te temaya girmeyen 16 bulgudan doğan kurallar ve işler. Önce kırmızı (S3), strict xfail (S7).
Tartışma: raporlar/2026-12-21-k0016-tartisma.md (Fable, Codex, Gemini, AI Studio)."""
import pytest

from cekirdek import Dunya

D4 = pytest.mark.xfail(strict=True, reason="dilim 4: G12, G1 eki, G11 eki, kişi arama, iflas (K-0016)")


# ── İş 1e: katık (Fable, Codex) ──
def test_katik_alim_tuketim_mutabakati():
    """Codex: başlangıç + alınan − tüketilen − kayıp = kapanış, her hane her gün. Fable: testlerde 'katık' geçen tek
    satır yoktu. Hane kendi katığını görünümünde görür."""
    d = Dunya(0)
    d.calistir(30)
    h = d.haneler[0]
    assert "katik" in d.gorunum(h)
    assert d.katik_mutabakati() == 0


def test_her_satis_teklif_nesnesinden():
    """Fable: ekmek teklif nesnesinden satılıyor, katık doğrudan satis ile. G9 her satışta geçerli olmalı.
    KAPSAM (Fable denetimi, K-0023): bu test yalnız çarşı perakendesini (ekmek, katık) ölçer. Ip satışı, odun,
    köy ve kervan alımları henüz teklifsiz; pazarlık maddesiyle (iş 6) teklif nesnesine girecek."""
    d = Dunya(0)
    d.calistir(10)
    assert d.teklifsiz_satislar() == 0


# ── Anayasa G12 (Codex) ──
@D4
def test_suresi_dolan_olay_tekrar_cozulmez():
    from cekirdek.olay import Olay
    o = Olay(kimlik=1, baslangic_an=18, son_an=20)
    o.coz(cozen="h2", an=19)
    assert not o.cozulebilir(an=19)


@D4
def test_baska_aktor_olayi_cozebilir():
    """Saat 18.00'de kadın bohçasıyla bekler; 18.10'da başka bir hamal yardım eder; 18.30'da gelen olayı kaçırmıştır."""
    from cekirdek.olay import Olay
    o = Olay(kimlik=1, baslangic_an=18, son_an=20)
    assert o.coz(cozen="h7", an=18)


@D4
def test_uyuyan_aktor_dunyayi_durdurmaz():
    """Prototipte olay uyuyan oyuncuyu sabaha kadar bekledi. Uyuyan cevap veremez; olay son anında düşer."""
    from cekirdek.olay import Olay
    o = Olay(kimlik=1, baslangic_an=22, son_an=23)
    assert o.durum(an=30) == "dustu"


# ── Anayasa G1 eki, G11 eki (Codex) ──
@D4
def test_zorunlu_islemin_uygulanabilir_yolu_var():
    """Oyunun koyduğu her zorunluluğun (ör. 'kadı önünde senet') katalogda uygulanabilir bir eylemi vardır."""
    from cekirdek.dunya import ZORUNLULUKLAR, EYLEM_YERI
    assert all(z in EYLEM_YERI for z in ZORUNLULUKLAR)


@D4
def test_anlatim_bilinmeyen_nedeni_aciklamaz():
    """Anlatım yalnız anlatılan kişinin görünümünden okur; gizli nedeni (başkasının inancının kaynağını) açıklamaz."""
    from anlatim import anlat
    assert anlat is not None


# ── İş 4b: kişiyi sormak (Codex: öne al; Fable: sorgu değil soru) ──
@D4
def test_kisi_sorulur_cevap_kaynakli_ve_yanilabilir():
    """Kişiyi bulmak sormakla olur: cevap kaynaklı, anlı, yanlış olabilen bir bilgidir; sormak zaman harcar;
    ölü ya da ulaşılamaz kişi için sonsuz arama üretilmez (AI Studio)."""
    d = Dunya(0)
    h = d.haneler[0]
    cevap = d.sor(h, hakkinda=d.haneler[5].id)
    assert cevap.kaynak and cevap.an is not None


# ── İş 10: iflas (Fable, Codex) ──
def test_son_firinci_iflas_edebilir_firin_devredilebilir():
    """Codex: işletmecinin iflası ile şehrin üretim kapasitesinin kaybı ayrıdır. Son fırın koruması devralmayla kalktı
    (K-0036). Fable'ın "iflas ödenemeyen yükümlülükten doğar" maddesi açıktır: IS_SIRASI madde 10."""
    d = Dunya(0)
    d.calistir(3)
    for f in [h for h in d.haneler if h.firin]:
        d.defter.aktar(f.hesap, "koy", d.defter.bakiye[f.hesap], "test_yoksullasma", d.saat.gun, d.saat.saat)
        d._iflas(f, "firin")
    assert not any(h.firin for h in d.haneler) and len(d.bos_dukkanlar) == 4
    d.calistir(60)
    assert any(h.firin for h in d.haneler), "bina duruyordu, para vardı, kimse tutmadı"
    assert d.defter.denetle(d.baslangic) == 0


# ── Kişi nesnesi: yankesici (Codex) ──
@D4
def test_yankesici_yalniz_tasinan_paraya_erisir():
    """Evdeki ya da dükkândaki para sokakta çalınamaz; taşınan kese ayrı bir hesaptır."""
    from cekirdek.kisi import Kisi
    k = Kisi(kimlik=1, dogum_an=0)
    assert hasattr(k, "tasinan_kese")


def test_kapali_kapidan_koy_ve_kervan_gecmez():
    """Fable (K-0023 denetimi 1.5, G10): kapılar kapalıyken köyle ve kervanla hiçbir alışveriş olmaz; kervan ne gelir
    ne gider. (Kapı kapalı 6 günde un_bugday 40, ham_alim 41, koy_alimi 26 … geçiyordu.)"""
    from cekirdek.dunya import KOY
    from cekirdek.defter import DIS
    d = Dunya(0)
    d.calistir(5)
    d.kapilari_ayarla(True)
    once_d, once_k = len(d.defter.hareketler), len(d.kervanlar)
    d.calistir(6)
    yeni = d.defter.hareketler[once_d:]
    assert not [x for x in yeni if KOY in (x.kaynak, x.hedef) or DIS in (x.kaynak, x.hedef)]
    assert len(d.kervanlar) == once_k


def test_gorunum_alanlari_sinifli():
    """G11 (K-0024, Fable 2.3): görünümün her alanı kendi, kamusal ya da kaynaklı bilgi sınıfındadır."""
    d = Dunya(0)
    d.calistir(3)
    d.kapilari_ayarla(True)
    d.calistir(2)
    izinli = set(Dunya.GORUNUM_KENDI) | set(Dunya.GORUNUM_KAMUSAL) | set(Dunya.GORUNUM_BILGI)
    for h in d.haneler:
        assert set(d.gorunum(h)) <= izinli


def test_dokumaci_yalniz_bildigi_evden_ip_alir():
    """G11 (K-0024, Fable 2.2): dokumacı hangi evde ip olduğunu bilmez; çarşıda gördüğü eğiricilere gider."""
    d = Dunya(0)
    d.calistir(90)   # K-0025: ev emeği geçim açığıyla başlar (gecim_bakis_gun sonra)
    satislar = [x for x in d.defter.hareketler if x.tur == "ip_satisi"]
    assert satislar
    for x in satislar:
        alici = next(h for h in d.haneler if h.hesap == x.kaynak)     # parayı ödeyen dokumacı
        satici = next(h for h in d.haneler if h.hesap == x.hedef)
        # K-0028: tezgâhında ip satarken görülen de bilinir ("satar"); ikisi de kaynaklı bilgidir (G11)
        assert d.bilir(alici.id, "ip_egirir", satici.id) or d.bilir(alici.id, "satar", f"ham:{satici.id}")
