"""Piyasa (K-0011): fiyat bir satıcının kararıdır; narh yalnız kıtlıkta ve suistimalde (K-0009).

Saf işlevler: girdi yalnız satıcının görünümü (kendi maliyeti, dünkü satışı, eli boş dönen müşteri, gördüğü rakip
fiyatları) ve parametreler. Dünya bu işlevleri çağırır; sonucu teklife yazar. Fiyatlar binde-pul tutulur
(Fable: tam sayı kilidi), ödeme pul ile yapılır (yukarı yuvarlanmaz, en yakın pula).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

from .parametreler import BINDE, VARSAYILAN, Parametreler

GEREKCELER = ("bayatlama", "nakit_sikisikligi", "stok_eritme", "narh")


def pul(binde: int) -> int:
    """Binde-pul fiyatı ödenebilir pula çevirir (en yakın; en az 1)."""
    q, r = divmod(binde, BINDE)
    return max(1, q + (r + r >= BINDE))


def ortalama(xs: Sequence[int]) -> int:
    return sum(xs) // len(xs) if xs else 0


def yeni_fiyat(g: Dict, p: Parametreler = VARSAYILAN) -> int:
    """Satıcının yarınki fiyatı (binde-pul). g: fiyat_binde, maliyet_binde, satildi, pisirildi, mal_kalmadi,
    pahali_buldu, rakip_binde (liste). Sayılar son günlerin ortalamasıdır (dünya hesaplar).

    Kural (K-0009 tartışması):
      · mal kalmadığı için eli boş dönen varsa fiyat yükselir (Codex: iki ayrı sinyal);
      · pahalı bulup başka satıcıya giden müşteri varsa düşer (satılamayan mal fiyatı değil miktarı azaltır);
      · fiyat maliyet × (1 + kâr payı) hedefine doğru çekilir, rakip ortalamasından çok uzaklaşmaz;
      · küçük sinyale tepki yok (ölü bant), adım satıcının uyum hızıyla sınırlı, asla üst adımı aşmaz.
    """
    f, maliyet = g["fiyat_binde"], g["maliyet_binde"]
    uyum = g.get("uyum_binde", p.uyum_ust_binde)
    if not g["pisirildi"]:                                     # satacak malı olmayanın fiyatı anlamsız: değişmez
        return max(f, maliyet)
    pisen = max(1, g["pisirildi"])
    talep_fazlasi = g["mal_kalmadi"] * BINDE // pisen          # binde: pişenin yüzde kaçı kadar eli boş döndü
    arz_fazlasi = g["pahali_buldu"] * BINDE // pisen   # satılamayan mal miktarı azaltır, fiyatı değil (Fable, Codex)
    sinyal = talep_fazlasi - arz_fazlasi
    hedef = maliyet * (BINDE + g.get("kar_binde", p.kar_payi_binde)) // BINDE
    if f < maliyet:                                            # maliyet bir gecede arttıysa (kıtlık) fiyat hemen maliyete çıkar
        f = maliyet
    if abs(sinyal) <= p.olu_bant_binde:                        # ölü bant: yalnız hedefe ve rakibe doğru hafif çekim
        sinyal = (hedef - f) * BINDE // max(1, f)
        rakipler = g.get("rakip_binde") or []
        if rakipler:
            sinyal = ortalama([sinyal, (ortalama(rakipler) - f) * BINDE // max(1, f)])
        if abs(sinyal) <= p.olu_bant_binde:
            return f
    adim = f * min(uyum, p.fiyat_adim_binde) // BINDE
    adim = max(1, adim)
    yeni = f + adim if sinyal > 0 else f - adim
    return max(1, yeni, maliyet)   # girdi maliyeti hemen yansır; yavaş uyum yalnız kâr payında (akşam indirimi ve narh ayrı)


def aksam_fiyati(fiyat_binde: int, p: Parametreler = VARSAYILAN) -> int:
    """Kapanış turunda bayatlayacak mal ucuzlar (yalnız kapanış turunda; Fable: yoksa herkes akşamı bekler)."""
    return max(1, fiyat_binde * p.aksam_indirim_binde // BINDE)


def pisirilecek(gecmis: List[Dict], pay: int, p: Parametreler = VARSAYILAN) -> int:
    """Miktar kararı satışa ve eli boş dönen müşteriye bağlı; fiyatla aynı sinyale bağlanmaz (Fable)."""
    if not gecmis:
        return pay
    talep = ortalama([x["satildi"] + x["mal_kalmadi"] for x in gecmis])
    hedef = talep + talep * p.firin_tampon_binde // BINDE
    onceki = gecmis[-1]["pisirildi"] or pay
    if hedef <= onceki:
        return max(1, hedef)                   # zararı gören hemen keser
    return max(1, ortalama([onceki, hedef]))   # büyümeye yarı yolda: miktarda örümcek ağı salınımı olmasın (Fable)


def narh_gerekli_mi(koy_bugday: int, olagan_bugday: int, fiyatlar: Sequence[int], maliyet_binde: int,
                    p: Parametreler = VARSAYILAN) -> str:
    """Muhtesip yalnız kıtlıkta ve suistimalde müdahale eder (tasarımcı kararı, K-0009).
    Suistimal: açık bir satıcının fiyatı maliyetin eşik katını aşıyor (AI Studio, Gemini: 'maliyetin çok üstü')."""
    if koy_bugday * BINDE >= olagan_bugday * p.kitlik_esik_binde:
        return "kitlik"
    if fiyatlar and max(fiyatlar) * BINDE > maliyet_binde * p.suistimal_esik_binde:
        return "suistimal"
    return ""


def narh_tavani(maliyet_binde: int, p: Parametreler = VARSAYILAN) -> int:
    return maliyet_binde * (BINDE + p.narh_kar_binde) // BINDE


def kitlik_soku(gun: int, carpan: int, sure: int = 0) -> Dict:
    """Dışarıdan verilen hasat şoku: köy buğday fiyatı `carpan` katına çıkar (dilim 3b'de hasat motoru gelecek)."""
    return {"tur": "kitlik", "gun": gun, "carpan": carpan, "sure": sure}


# ── ölçüm işlevleri (testler ve rapor için) ──
@dataclass(frozen=True)
class MaliyetAlti:
    gun: int
    satici: int
    fiyat_binde: int
    maliyet_binde: int
    gerekce: str


def maliyet_alti_satislar(d) -> List[MaliyetAlti]:
    return [MaliyetAlti(o.gun, o.aktor, o.veri["fiyat"], o.veri["maliyet"], o.veri["gerekce"])
            for o in d.saat.gunluk if o.tur == "maliyet_alti"]


def ekmek_fiyat_serisi(d, g1: int, g2: int) -> List[int]:
    return [f for g, f in d.fiyat_gecmisi if g1 <= g < g2]


def ekmek_fiyat_ortalamasi(d, g1: int, g2: int) -> int:
    return ortalama(ekmek_fiyat_serisi(d, g1, g2))


def reel_gundelik(d, g1: int, g2: int) -> int:
    """Bir gündelik kaç binde somun eder."""
    return d.p.gundelik * BINDE * BINDE // max(1, ekmek_fiyat_ortalamasi(d, g1, g2))


def gunluk_fiyat_degisimleri(d) -> List[int]:
    """Sabah fiyatlarının günden güne binde değişimi; narh ilan edilen gün istisnadır (Codex)."""
    narh_gunleri = {o.gun for o in d.saat.gunluk if o.tur == "narh" and o.veri.get("basladi")}
    out = []
    for f in d.haneler:
        if not f.firin:
            continue
        seri = f.firin.get("sabah_gecmisi", [])
        for (g0, a), (g1, b) in zip(seri, seri[1:]):
            if g1 not in narh_gunleri and a:
                out.append((b - a) * BINDE // a)
    return out


def narh_ustu_acik_satislar(d) -> List:
    return [o for o in d.saat.gunluk if o.tur == "narh_ihlali"]


def tepe_cukur_genlikleri(seri: Sequence[int]) -> List[int]:
    """Ardışık tepe ve çukurlar arasındaki genlikler (salınımın sönümlenip sönümlenmediği)."""
    uc = [seri[i] for i in range(1, len(seri) - 1)
          if (seri[i] - seri[i - 1]) * (seri[i + 1] - seri[i]) < 0]
    return [abs(b - a) for a, b in zip(uc, uc[1:])]


# ── K-0012: sınırlı dış dünya ölçümleri ──
def _kervan_mi(hesap: str) -> bool:
    return hesap.startswith("kervan")


def kervansiz_dis_satislar(d) -> List:
    """Dışarıyla (DIS) kervan aracılığı olmadan yapılan her para hareketi. K-0012'de boş olmalı."""
    from .defter import DIS
    return [x for x in d.defter.hareketler
            if (x.kaynak == DIS and not _kervan_mi(x.hedef)) or (x.hedef == DIS and not _kervan_mi(x.kaynak))]


def gecim_oranlari(d) -> Dict[int, int]:
    """K-0038: hanenin kazancı, yediğinin kaç bindesi (1000: yalnız boğazına yetiyor). Kazanç = kesedeki artış + sofra ve
    lüks gideri + fırıncının kendi tezgâhından yediği. Açılış fiyatlarıyla ölçülür; dünya durumunu değiştirmez."""
    p, gun, harcanan, kese = d.p, max(1, d.saat.gun), {}, {}
    for x in d.defter.hareketler:
        kese[x.hedef] = kese.get(x.hedef, 0) + x.pul
        kese[x.kaynak] = kese.get(x.kaynak, 0) - x.pul
        if x.tur in ("ekmek", "katik", "luks_alimi"):
            harcanan[x.kaynak] = harcanan.get(x.kaynak, 0) + x.pul
    cik = {}
    for h in d.haneler:
        ekmek = d.ihtiyac(h) * p.ekmek_fiyat * gun
        kazanc = kese.get(h.hesap, 0) + harcanan.get(h.hesap, 0) + (ekmek if h.firin else 0)
        cik[h.id] = kazanc * BINDE // max(1, ekmek + d.katik_ihtiyac(h) * p.katik_fiyat * gun)
    return cik


def sehir_kesesi(d) -> int:
    """Şehirdeki hanelerin toplam kesesi (pul); köy ve kervanlar sayılmaz."""
    return sum(d.defter.bakiye[h.hesap] for h in d.haneler)


def dis_hesap(d) -> Dict[str, int]:
    """Dış hesap: dışarıdan para yalnız kervan gelişiyle girer, yalnız kervan gidişiyle çıkar (Codex)."""
    from .defter import DIS
    aciklamasiz = sum(1 for x in d.defter.hareketler
                      if (x.kaynak == DIS and x.tur != "kervan_gelisi") or (x.hedef == DIS and x.tur != "kervan_gidisi"))
    # AI Studio: her kervan hesabı bir kez gelir, en çok bir kez gider; gittiyse kesesi sıfırdır (kese yenilenmez)
    gelis: Dict[str, int] = {}
    gidis: Dict[str, int] = {}
    for x in d.defter.hareketler:
        if x.tur == "kervan_gelisi":
            gelis[x.hedef] = gelis.get(x.hedef, 0) + 1
        elif x.tur == "kervan_gidisi":
            gidis[x.kaynak] = gidis.get(x.kaynak, 0) + 1
    aciklamasiz += sum(1 for n in gelis.values() if n > 1) + sum(1 for n in gidis.values() if n > 1)
    aciklamasiz += sum(1 for k in gidis if d.defter.bakiye[k] != 0 or k not in gelis)
    return {
        "aciklamasiz_yenilenme": aciklamasiz,
        "kervan_gelisi": sum(x.pul for x in d.defter.hareketler if x.tur == "kervan_gelisi"),
        "kervan_gidisi": sum(x.pul for x in d.defter.hareketler if x.tur == "kervan_gidisi"),
        "koy_alimi": sum(x.pul for x in d.defter.hareketler if x.tur == "koy_alimi"),
        "koy_satisi": sum(x.pul for x in d.defter.hareketler if x.hedef == "koy"),
    }


# ── K-0022: kış açlığı, çalışan/bakılan oranına göre (Codex) ──
def kis_aclik_bagimli_oranina_gore(d, kis_aylari: Sequence[int], isinma_gun=None) -> Dict[str, float]:
    """Hamal hanelerinin kış açlık oranı; haneler çalışan/kişi oranına göre gruplanır. 'sapma': aynı orandaki farklı
    büyüklükteki haneler arasındaki en büyük açlık farkı. Aile büyüklüğü değil, oran belirleyici olmalı."""
    from .parametreler import AY_GUN, YIL_AY
    kis = set(kis_aylari)
    isinma = isinma_gun if isinma_gun is not None else YIL_AY * AY_GUN

    def ay(g):
        return (d.p.baslangic_ayi - 1 + g // AY_GUN) % YIL_AY + 1

    hamal = {h.id: h for h in d.haneler if h.tur == "hamal"}
    kis_gunleri = sum(1 for g in range(isinma, d.saat.gun) if ay(g) in kis)
    aclar: Dict[int, int] = {}
    for o in d.saat.gunluk:
        if o.tur == "aclik" and o.aktor in hamal and o.gun >= isinma and ay(o.gun) in kis:
            aclar[o.aktor] = aclar.get(o.aktor, 0) + 1
    gruplar: Dict[Tuple[int, int], Dict[int, list]] = {}
    for h in hamal.values():
        e = d.emek_arzi(h)
        n = d.uye_sayisi(h)
        oran = (e // _ebob(e, n), n // _ebob(e, n))
        gruplar.setdefault(oran, {}).setdefault(n, []).append(aclar.get(h.id, 0) / max(1, kis_gunleri))
    sapma = 0.0
    sonuc: Dict[str, float] = {}
    for oran, boy in gruplar.items():
        oranlar = {k: sum(v) / len(v) for k, v in boy.items()}
        sonuc[f"{oran[0]}/{oran[1]}"] = max(oranlar.values())
        if len(oranlar) > 1:
            sapma = max(sapma, max(oranlar.values()) - min(oranlar.values()))
    sonuc["sapma"] = sapma
    return sonuc


def _ebob(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


# K-0025 (iş 3b; Fable önerdi, Codex geliştirdi): kış açlığı ham aile büyüklüğüyle değil, hanenin kıştan ÖNCEKİ
# beklenen net geçim oranıyla açıklanmalı. Oran = (gelen para − işin gideri) ÷ zorunlu gıda gideri. Gıda gideri
# hanenin ihtiyacı × dönemin ortalama fiyatıyla hesaplanır, harcadığıyla değil: aç kalan az harcar, oranı şişmez.
GIDA_TURLERI = ("ekmek", "katik")


def gecim_orani(d, h, bas: int, bit: int) -> Optional[float]:
    """[bas, bit) günlerinde hanenin geçim oranı (binde değil, oran). Veri yoksa None ('gözlem yok')."""
    if bit <= bas:
        return None
    gelen = giden = gida = 0
    for x in d.defter.hareketler:
        if not bas <= x.gun < bit:
            continue
        if x.hedef == h.hesap:
            gelen += x.pul
        elif x.kaynak == h.hesap:
            giden += x.pul
            if x.tur in GIDA_TURLERI:
                gida += x.pul
    fiyatlar = [f for g, f in d.fiyat_gecmisi if bas <= g < bit]
    if not fiyatlar:
        return None
    ekmek = sum(fiyatlar) / len(fiyatlar) / BINDE
    zorunlu = (bit - bas) * (d.ihtiyac(h) * ekmek + d.katik_ihtiyac(h) * d.p.katik_fiyat)
    return (gelen - (giden - gida)) / zorunlu if zorunlu else None


def kis_dayanma_orani(d, h, kis_basi: int, kis_sonu: int, bakis: int) -> Optional[float]:
    """Codex (K-0024): ortalama yetmez; kış başı nakit de sayılır. (kış başı kese + kış öncesi net gelir hızıyla
    kışta beklenen gelir) ÷ kışın zorunlu gıda gideri. Kesenin kış başındaki değeri defterden geri hesaplanır."""
    r = gecim_orani(d, h, kis_basi - bakis, kis_basi)
    if r is None:
        return None
    fiyatlar = [f for g, f in d.fiyat_gecmisi if kis_basi - bakis <= g < kis_basi]
    ekmek = sum(fiyatlar) / len(fiyatlar) / BINDE
    gunluk_gider = d.ihtiyac(h) * ekmek + d.katik_ihtiyac(h) * d.p.katik_fiyat
    sonra = sum((x.pul if x.hedef == h.hesap else -x.pul) for x in d.defter.hareketler
                if x.gun >= kis_basi and h.hesap in (x.kaynak, x.hedef))
    kese = d.defter.bakiye[h.hesap] - sonra
    gun = kis_sonu - kis_basi
    return (kese + r * gunluk_gider * gun) / (gunluk_gider * gun)
