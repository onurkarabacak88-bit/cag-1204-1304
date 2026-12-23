"""Kayıt göçü (D2, K-0008): her eski sürüm bir adım yükselir; adım atlanmaz, veri kaybolmaz.
K-0028'de dunya.py'den taşındı (dosya büyümesin, test_dunya_buyumez)."""
from __future__ import annotations

import copy

from .kisi import KisiDefteri
from .parametreler import BINDE, EN_ESKI_KAYIT, GUN_SAAT, KAYIT_SURUMU, Parametreler


def _goc_3_4(k: dict) -> dict:
    """v3 → v4: mal defteri yoktu; boş defterle başlar (v3'te mal hareketi kaydı tutulmuyordu)."""
    k["mal"] = {"partiler": [], "hareketler": [], "sayac": 0}
    return k


def _goc_4_5(k: dict) -> dict:
    """v4 → v5 (K-0007): hanenin ekmek sayacı ve fırının taze sayacı mal defterine parti olarak geçer."""
    mal = k["mal"]

    def parti(hesap: str, miktar: int) -> int:
        mal["sayac"] += 1
        no = mal["sayac"]
        mal["partiler"].append({"no": no, "mal": "ekmek", "miktar": miktar, "sahipler": {hesap: BINDE}})
        mal["hareketler"].append({"no": len(mal["hareketler"]) + 1, "tur": "goc_v5", "cins": "uretim", "parti": no,
                                  "mal": "ekmek", "miktar": miktar, "gun": k["gun"], "saat": k["saat"],
                                  "aciklama": "v4 kaydındaki ekmek sayacı"})
        return no

    for h in k["haneler"]:
        hesap = f"h{h['id']}"
        ekmek = h.pop("ekmek", 0)
        if ekmek > 0:
            parti(hesap, ekmek)
        if h.get("firin") is not None:
            taze = h["firin"].pop("taze", 0)
            h["firin"]["tezgah"] = parti(hesap, taze) if taze > 0 else None
    return k


def _goc_5_6(k: dict) -> dict:
    """v5 → v6 (K-0008): parametreler kayda girdi; v5 kayıtları varsayılan parametrelerle oynanmıştı."""
    k["parametreler"] = Parametreler().kaydet()
    return k


def _goc_6_7(k: dict) -> dict:
    """v6 → v7 (K-0011): fırın fiyatı binde-pul ve satıcı geçmişi; değirmen ve bakkal satıcı durumu; şoklar ve narh."""
    p = Parametreler.yukle(k["parametreler"])

    def satici(fiyat_binde: int) -> dict:
        return {"fiyat_binde": fiyat_binde, "uyum_binde": p.uyum_ust_binde, "gecmis": [],
                "bugun": {"satildi": 0, "pisirildi": 0, "mal_kalmadi": 0, "pahali_buldu": 0}, "sabah_gecmisi": []}

    for h in k["haneler"]:
        if h.get("firin") is not None:
            h["firin"] = dict(satici(h["firin"].pop("fiyat") * BINDE), tezgah=h["firin"].get("tezgah"))
        h["degirmen"] = satici(p.un_fiyat * BINDE) if h["tur"] == "degirmenci" else None
        h["bakkal"] = dict(satici(p.katik_fiyat * BINDE), tezgah=[]) if h["tur"] == "zengin" else None
        h.setdefault("tercih", {})
    k.update(soklar=[], fiyat_gecmisi=[], narh={})
    return k


def _goc_7_8(k: dict) -> dict:
    """v7 → v8 (K-0012): köy hesabı (göçte kesesiz açılır; köy şehre sattıkça kazanır), kervan listesi."""
    k["bakiye"].setdefault("koy", 0)
    k.update(kervanlar=[], kervan_sayac=0)
    return k


def _goc_8_9(k: dict) -> dict:
    """v8 → v9 (K-0019): partiler doğdukları günü taşır; göçte bilinmediği için kaydın günü yazılır (taze sayılır)."""
    for x in k["mal"]["partiler"]:
        x.setdefault("gun", k["gun"])
    return k


def _goc_9_10(k: dict) -> dict:
    """v9 → v10 (K-0020, G11): inanç listeleri kaynaklı bilgi kayıtlarına döner. Eski kayıtta kaynak ve an
    bilinmediği için kaynak 'eski_kayit', anlar kaydın günü."""
    an = k["gun"] * GUN_SAAT
    k["bilgiler"] = {kim: [dict(konu=tur, deger=fail, kaynak="eski_kayit", olay_an=an, ogrenme_an=an)
                           for tur, failler in d.items() for fail in failler]
                     for kim, d in k.pop("inanc", {}).items()}
    k["kapi_haberi"] = None
    return k


def _goc_10_11(k: dict) -> dict:
    """v10 → v11 (K-0024): para hareketleri kayda girer. Eski kayıtta yoktu; geçmiş boş başlar."""
    k.setdefault("hareketler", [])
    k.setdefault("hareket_sayac", 0)
    return k


def _goc_11_12(k: dict) -> dict:
    """v11 → v12 (K-0025): hanenin kişi sayısı üyelere dönüşür; açılış bileşimi kuralıyla, kayıt anına göre."""
    from .dunya import Dunya, Hane
    d = Dunya(k["tohum"], p=Parametreler.yukle(k["parametreler"]))
    d.kisiler = KisiDefteri()
    an = k["gun"] * GUN_SAAT + k["saat"]
    for h in k["haneler"]:
        hane = Hane(h["id"], h["ad"], h["tur"])
        d._uyeleri_kur(hane, h.pop("kisi"), an)
        h["uyeler"] = hane.uyeler
        h.setdefault("kese_izi", [])
    k["kisiler"] = d.kisiler.kaydet()
    return k


def _goc_12_13(k: dict) -> dict:
    """v12 → v13 (K-0028): mekanizma başına zar akışları. Eski kayıtta yoktu; akışlar tohumdan yeni başlar."""
    k.setdefault("akislar", {})
    k["katalog"] = {"meslekler": [], "hayatlar": []}   # eski dünyada katalog hanesi yoktu
    k["hayat"] = {"yukumlulukler": [], "emanetler": {}, "uretimler": [], "uretim_sayac": 0, "tezgah_durum": {},
                  "alet_gun": {}, "onarim_bekleyen": {}, "hayat_haneleri": {}}
    return k


def _goc_13_14(k: dict) -> dict:
    """v13 → v14 (K-0033): çarşı düzeni. Eski dünyada makam sahibi yoktur; kurum boş başlar, ekonomi değişmez.
    Partilerin ağırlığı ve ustası yazılmamıştı: ölçülü ve ustası bilinmeyen sayılır (Parti varsayılanı)."""
    k["carsi"] = {}
    return k


ADIMLAR = (_goc_3_4, _goc_4_5, _goc_5_6, _goc_6_7, _goc_7_8, _goc_8_9, _goc_9_10, _goc_10_11, _goc_11_12, _goc_12_13,
           _goc_13_14)   # sırayla: EN_ESKI_KAYIT → KAYIT_SURUMU
GOCLER = {EN_ESKI_KAYIT + i: f for i, f in enumerate(ADIMLAR)}
assert EN_ESKI_KAYIT + len(ADIMLAR) == KAYIT_SURUMU, "her sürüm artışı bir göç adımı ister (D2)"


def goc(k: dict) -> dict:
    """Kaydı güncel sürüme yükseltir. Bilinmeyen sürüm reddedilir (D2). Girdi değiştirilmez."""
    k = copy.deepcopy(k)
    while k.get("surum") != KAYIT_SURUMU:
        adim = GOCLER.get(k.get("surum"))
        if adim is None:
            raise ValueError(f"bilinmeyen kayıt sürümü: {k.get('surum')} (D2)")
        k = adim(k)
        k["surum"] += 1
    return k
