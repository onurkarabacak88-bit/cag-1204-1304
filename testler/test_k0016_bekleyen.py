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
@D4
def test_son_firinci_iflas_edebilir_firin_devredilebilir():
    """Codex: işletmecinin iflası ile şehrin üretim kapasitesinin kaybı ayrıdır. Fable: iflas ödenemeyen
    yükümlülükten doğar, 'pişirememekten' değil. Son fırın koruması devralma kurulunca kalkar."""
    d = Dunya(0)
    assert hasattr(d, "devral")


# ── Kişi nesnesi: yankesici (Codex) ──
@D4
def test_yankesici_yalniz_tasinan_paraya_erisir():
    """Evdeki ya da dükkândaki para sokakta çalınamaz; taşınan kese ayrı bir hesaptır."""
    from cekirdek.kisi import Kisi
    k = Kisi(kimlik=1, dogum_an=0)
    assert hasattr(k, "tasinan_kese")
