"""Ortak dünya sunucusu (K-0028): aynı Kayseri'de sekiz hayat, her biri ayrı bir oturumdan.

Akış: oyun kurulur → her hayatın bir anahtarı olur → oyuncular katılır (ekranı ilk okuyuş katılmaktır) →
oyunu kuran "başlat" der (ya da sekiz hayatın sekizi katılır) → katılan bütün oturumlar planını yollayınca gün işler.
Muhtesip ve Kadı koltuklarının da anahtarı vardır; beklenmezler, boşsa bot oturur.
Katılmayan hayatları botlar aynı kurallarla yaşatır (M5). Başlamadan yollanan plan ilk günün planıdır.
Yalnız GET ile de oynanır (web okuyabilen yapay zekâlar için): /h/{oyun}/{anahtar} ekran, ?k=komutlar plan.
Anahtar bir oturum ayırıcısıdır, kimlik bilgisi değildir; oyun bellekte durur, sunucu yeniden başlarsa silinir.
"""
from __future__ import annotations

import secrets
import threading
from typing import Dict, Optional

from cekirdek import Dunya
from cekirdek.eylemler import MAKAM_ADI

from .carsi_metin import YARDIM_MAKAM
from .oturum import YARDIM, Oturum

KILIT = threading.Lock()
OYUNLAR: Dict[str, dict] = {}
EN_COK_OYUN = 20


def oyun_kur(tohum: int) -> dict:
    with KILIT:
        if len(OYUNLAR) >= EN_COK_OYUN:
            eski = sorted(OYUNLAR, key=lambda k: OYUNLAR[k]["sira"])[0]
            OYUNLAR.pop(eski)
        d = Dunya(tohum)
        oyun = secrets.token_hex(4)
        makamlar = {MAKAM_ADI[m]: h for m, h in d.makamlar.items()}   # K-0037: anahtar kişiye aittir; azledilen hanesiyle sürdürür
        haneler = {**d.hayat_haneleri, **makamlar}
        anahtarlar = {secrets.token_hex(6): ad for ad in haneler}
        kurucu = secrets.token_hex(6)
        OYUNLAR[oyun] = {"d": d, "anahtar": anahtarlar, "haneler": haneler, "kurucu": kurucu, "katilan": set(), "hazir": set(), "sira": len(OYUNLAR),
                         "tohum": tohum, "basladi": False}
        return {"oyun": oyun, "tohum": tohum, "kurucu": kurucu, "hayatlar": {ad: a for a, ad in anahtarlar.items() if ad not in makamlar},
                "makamlar": {ad: a for a, ad in anahtarlar.items() if ad in makamlar}}


def _bul(oyun: str, anahtar: str):
    o = OYUNLAR.get(oyun)
    if o is None or anahtar not in o["anahtar"]:
        return None, None
    d = o["d"]
    return o, Oturum(d, o["haneler"][o["anahtar"][anahtar]])


def katil(oyun: str, anahtar: str) -> Optional[str]:
    with KILIT:
        o, ot = _bul(oyun, anahtar)
        if o is None:
            return None
        o["katilan"].add(anahtar)
        return ot.ekran()


def durum(oyun: str) -> Optional[dict]:
    o = OYUNLAR.get(oyun)
    if o is None:
        return None
    d = o["d"]
    return {"gun": d.saat.gun + 1, "basladi": o["basladi"], "katilan": sorted(o["anahtar"][a] for a in o["katilan"]),
            "hazir": sorted(o["anahtar"][a] for a in o["hazir"]),
            "bekleyen": sorted(o["anahtar"][a] for a in o["katilan"] - o["hazir"])}


def ekran(oyun: str, anahtar: str) -> Optional[str]:
    with KILIT:
        o, ot = _bul(oyun, anahtar)
        if o is None:
            return None
        o["katilan"].add(anahtar)
        bekleyen = sorted(o["anahtar"][a] for a in o["katilan"] - o["hazir"])
        alt = (f"\n\nBu günün planını {'yolladın; ' if anahtar in o['hazir'] else 'henüz yollamadın; '}"
               f"planı bekleyenler: {', '.join(bekleyen) or 'kimse'}."
               + ("" if o["basladi"] else " Oyun henüz başlamadı: oyuncular katılıyor.")
               + f"\nPlan yollarken günü de yaz: ?g={o['d'].saat.gun + 1}&k=komutlar")
        return ot.ekran() + alt


def _gun_isle(o: dict) -> Optional[str]:
    """Günü bir bütün olarak işletir: hata olursa dünya gün başındaki kayda döner, yarım gün kalmaz (Fable)."""
    yedek = o["d"].kaydet()
    for a in o["katilan"] - o["hazir"]:   # K-0033: gelmeyenin evini olağan düzeni yaşatır; onun yerine karar verilmez
        h = o["d"].haneler[o["haneler"][o["anahtar"][a]]]
        o["d"].niyet_ver(o["d"].saat.gun, h.id, o["d"].olagan_plan(h))
    try:
        o["d"].calistir(1)
    except Exception as e:   # noqa: BLE001 — her hata aynı geri dönüşü ister
        o["d"] = Dunya.yukle(yedek)
        o["hazir"] = set()
        return f"gün işlenemedi, dünya gün başına döndü; planları yeniden yollayın ({type(e).__name__}: {e})"
    o["hazir"] = set()
    return None


def plan_yolla(oyun: str, anahtar: str, metin: str, gun: Optional[int] = None) -> Optional[dict]:
    """Planı verir. Katılan herkes hazırsa gün işler. Dönen: hatalar, gün işledi mi, yeni ekran.
    gun verilirse dünyanın bugünkü günüyle aynı olmalı: aynı istek iki kez gelirse ertesi güne plan olmaz."""
    with KILIT:
        o, ot = _bul(oyun, anahtar)
        if o is None:
            return None
        bugun = o["d"].saat.gun + 1
        if gun is not None and gun != bugun:
            return {"hatalar": [f"bu plan {gun}. gün için, dünya {bugun}. günde; plan alınmadı"], "gun_isledi": False,
                    "ekran": ot.ekran()}
        if metin.strip().lower() in ("yardim", "yardım", "?"):
            return {"hatalar": [YARDIM + YARDIM_MAKAM.get(ot.d.makami(ot.hane), "")], "gun_isledi": False, "ekran": ot.ekran()}
        o["katilan"].add(anahtar)
        hatalar = ot.gonder(metin)
        if any(not h.startswith("uyarı") for h in hatalar):
            return {"hatalar": hatalar, "gun_isledi": False, "ekran": ot.ekran()}
        o["hazir"].add(anahtar)
        isledi = False
        if {a for a, ad in o["anahtar"].items() if ad in o["d"].hayat_haneleri} <= o["katilan"]:
            o["basladi"] = True
        if o["basladi"] and o["katilan"] <= o["hazir"]:
            hata = _gun_isle(o)
            if hata:
                return {"hatalar": [hata], "gun_isledi": False, "ekran": Oturum(o["d"], ot.hane).ekran()}
            isledi = True
        return {"hatalar": hatalar, "gun_isledi": isledi, "ekran": Oturum(o["d"], ot.hane).ekran()}


def baslat(oyun: str, kurucu: str) -> bool:
    """Oyunu kuran (kurucu anahtarıyla), bekleyen hayatları botlara bırakıp oyunu başlatır; hazırsa ilk gün işler."""
    with KILIT:
        o = OYUNLAR.get(oyun)
        if o is None or kurucu != o["kurucu"]:
            return False
        o["basladi"] = True
        if o["katilan"] and o["katilan"] <= o["hazir"]:
            _gun_isle(o)
        return True


def gunu_zorla(oyun: str, kurucu: str) -> bool:
    """Plan yollamayanları beklemeden gün işler (yalnız kurucu); onların hanesini o gün kendi talimatları yürütür."""
    with KILIT:
        o = OYUNLAR.get(oyun)
        if o is None or kurucu != o["kurucu"]:
            return False
        o["basladi"] = True
        return _gun_isle(o) is None
