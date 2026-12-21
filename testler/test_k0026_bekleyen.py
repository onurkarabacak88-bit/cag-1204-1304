"""K-0026: "Kayseri'de Bir Hafta" ve genişleyebilir çekirdek. Tasarımcı: "sürekli ekleme olacak; ileride seyyar satıcı,
asker, bina inşası, şehir büyümesi, zenginleştikçe ev büyüt, lüks artar... bu eklemelerin gelebileceği şekilde
ayarlamalar yapılmalı ki oyun gelişebilsin." Önce kırmızı (S3); hedef testler strict xfail (S7)."""
import ast
import pathlib

import pytest

from cekirdek import Dunya

KOK = pathlib.Path(__file__).resolve().parent.parent
D4 = pytest.mark.xfail(strict=True, reason="dilim 4: K-0026 katalog mimarisi ve Kayseri'de Bir Hafta")
MESLEK_ADLARI = {"hamal", "zanaat", "firinci", "degirmenci", "zengin"}
# M9 cırcırı: K-0026 anında çekirdekte meslek adıyla yazılmış 40 dal/sabit vardı. Bu sayı yalnız azalabilir;
# iş 0 bitince 0 olur (test_cekirdekte_meslek_dali_yok). Sayıyı artıran değişiklik kataloğa yazılmalıdır.
CIRCIR = 40


def _meslek_sabitleri():
    n = 0
    for f in sorted((KOK / "cekirdek").glob("*.py")):
        if f.name in ("katalog.py", "parametreler.py"):
            continue
        n += sum(1 for x in ast.walk(ast.parse(f.read_text(encoding="utf-8")))
                 if isinstance(x, ast.Constant) and x.value in MESLEK_ADLARI)
    return n


def test_meslek_dali_artmaz():
    """M9 (K-0026): yeni meslek, mal, bina ya da ihtiyaç çekirdeğe kod dalı olarak eklenmez; sayı yalnız azalır."""
    assert _meslek_sabitleri() <= CIRCIR


def test_dunya_buyumez():
    """Bakım (K-0026, tasarımcı): dunya.py 1.201 satırda dondu, K-0028 göçü ve bilgi ayrılınca 1.103; yalnız küçülür. Yeni iş motorlar/ altında ayrı dosyaya."""
    assert len((KOK / "cekirdek" / "dunya.py").read_text(encoding="utf-8").splitlines()) <= 1103


@D4
def test_cekirdekte_meslek_dali_yok():
    """M9 hedefi: çekirdekte meslek adı geçmez; meslekler katalogdan okunur (iş 0)."""
    assert _meslek_sabitleri() == 0


def test_yeni_meslek_kodsuz_eklenir():   # K-0028: katalogla geçti (seyyar satıcı kodsuz yaşıyor)
    """Tasarımcının örneği: seyyar satıcı. Yalnız katalog kaydıyla (ne alır, ne satar, nerede durur, kaç saat yürür)
    eklenen meslek dünyada yaşar: alır, satar, yer, defter sapması 0. Çekirdek dosyalarına dokunulmaz."""
    from cekirdek.katalog import Katalog, Meslek
    k = Katalog.varsayilan()
    k.ekle(Meslek(ad="seyyar", girdi="katik", cikti="katik", yer="sokak", hane_sayisi=2, kese=500))
    d = Dunya(0, katalog=k)
    d.calistir(30)
    seyyarlar = [h for h in d.haneler if d.meslek(h) == "seyyar"]
    assert len(seyyarlar) == 2
    assert any(x.kaynak != h.hesap and x.hedef == h.hesap for h in seyyarlar for x in d.defter.hareketler)
    assert d.defter.denetle(d.baslangic) == 0


@D4
def test_ihtiyac_katmanlari_servetle_genisler():
    """İhtiyaç katmanları katalogdadır (ekmek, katık, yakacak, barınma, giysi, itibar/lüks). Yoksul önce alttakini
    karşılar; zenginleşen hane üst katmanlara harcar (lüks artar). Bir katman eklemek kod değil kayıttır."""
    d = Dunya(0)
    d.calistir(60)
    zengin = max(d.haneler, key=lambda h: d.defter.bakiye[h.hesap])
    yoksul = min(d.haneler, key=lambda h: d.defter.bakiye[h.hesap])
    assert d.katman_harcamasi(zengin, "itibar") > d.katman_harcamasi(yoksul, "itibar") == 0


@D4
def test_konut_buyutulur_ve_kira_dogar():
    """Konut bir varlıktır: sahip, oturan, kapasite, kira, durum, mahalle. Zenginleşen hane evini büyütür (yapı
    ustasına iş, malzemeye talep); sur içi arsa sınırlıdır, sınır dolunca kira yükselir ya da varoş doğar."""
    d = Dunya(0)
    d.calistir(365)
    assert d.konutlar and all(k.kapasite >= 1 for k in d.konutlar)
    assert any(x.tur == "insaat" for x in d.defter.hareketler)


@D4
def test_hafta_testi():
    """Kayseri'de Bir Hafta (Fable'ın ölçütü + Codex'in ölçütü): tek mahallede 7 günde oyuncu en az 5 farklı türde,
    nedeni durumdan izlenebilen ve elle yazılmamış karar yaşar; 1. gün verilen karar 7. gün aynı kişinin davranışını
    değiştirir. Metin arayüzünden oynanır."""
    from cekirdek.arayuz import Oturum
    o = Oturum(tohum=0, hane=0)
    turler = o.yedi_gun_karar_turleri()
    assert len(turler) >= 5
    assert o.ilk_gun_karari_yedinci_gun_hatirlanir()
