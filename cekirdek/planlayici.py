"""Planlayıcı: oyuncunun rutini de botun kararı da buradan çıkar (A4, A5).

`karar(aktor, gorunum)` dünyayı değil, aktörün görünümünü alır: kendi hanesi, kendi işyeri, kendi bildikleri,
herkesin bildiği gün çizelgesi (`saatler`) ve yerlerin açık saatleri (`acik`).
K-0010: planlayıcı saat bilir. Sabit uzunlukta bir çizelge döner; her tur bir saate denk gelir. Boş tur "bekle"dir.
Ekmek, işten sonraki ilk açık çarşı turunda alınır; çarşının son açık turunda bir "son çağrı" daha yapılır.
"""
from __future__ import annotations

from typing import Dict, List, Optional

BEKLE = {"e": "bekle"}
SERBEST = ("bekle",)   # yedek planın üzerine yazabileceği adımlar


def acik_turlar(gorunum: Dict, yer: str) -> List[int]:
    acilis, kapanis = gorunum["acik"].get(yer, (0, max(gorunum["saatler"]) + 1))
    return [i for i, s in enumerate(gorunum["saatler"]) if acilis <= s < kapanis]


def _ilk(turlar: List[int], sonra: int = -1) -> Optional[int]:
    return next((t for t in turlar if t > sonra), None)


def karar(aktor, gorunum: Dict) -> List[dict]:
    """Planlayıcı yalnız görünümü bilir (S7)."""
    n = len(gorunum["saatler"])
    plan: List[dict] = [dict(BEKLE) for _ in range(n)]
    carsi = acik_turlar(gorunum, "carsi")
    han = acik_turlar(gorunum, "han")
    tur = gorunum["tur"]
    isyeri = gorunum.get("isyeri")
    is_bitti = -1   # işin bittiği tur; ekmek ondan sonra alınır

    if gorunum.get("firin"):
        if carsi:
            plan[carsi[0]] = {"e": "firin_isle"}       # tezgâh açılır, çarşı kapanana kadar fırıncı orada
            is_bitti = carsi[0]
    elif tur == "hamal" or gorunum.get("darda"):
        t = _ilk(han)
        if t is not None:
            plan[t] = {"e": "is_ara"}
            is_bitti = t
    elif gorunum.get("isci_alir"):
        t = _ilk(han)
        if t is not None:
            plan[t] = {"e": "isci_al"}
            if t + 1 < n:
                plan[t + 1] = {"e": "git", "yer": isyeri or "carsi"}
            is_bitti = t + 1
    else:
        plan[0] = {"e": "git", "yer": isyeri or "carsi"}
        is_bitti = 0

    son_cagri = carsi[-1] if carsi else None
    if gorunum.get("firin"):
        # fırıncı evinin ekmeğini tezgâhı kurarken ayırır (dünya yapar); yetmezse son çağrıda başka fırından alır
        if son_cagri is not None and son_cagri != carsi[0]:
            plan[son_cagri] = {"e": "ekmek_al", "son_cagri": True}
        if son_cagri is not None and son_cagri + 1 < n:
            plan[son_cagri + 1] = {"e": "git", "yer": "ev"}
        return plan
    ilk_alim = _ilk(carsi, is_bitti)
    if ilk_alim is not None and ilk_alim != son_cagri:
        plan[ilk_alim] = {"e": "ekmek_al"}
    if son_cagri is not None:
        plan[son_cagri] = {"e": "ekmek_al", "son_cagri": True}   # ekmek işten önce gelir (G3)
        if son_cagri + 1 < n:
            plan[son_cagri + 1] = {"e": "git", "yer": "ev"}
    return plan


def yedek(aktor, gorunum: Dict) -> List[dict]:
    """İş bulunamayınca: sur dışı açıksa bağlardan odun, değilse bekler. Son çağrının üstüne yazılmaz (dünya yerleştirir)."""
    if not gorunum.get("kapilar_kapali") and not gorunum.get("odun_dolu") and acik_turlar(gorunum, "bag"):
        return [{"e": "odun"}]
    return []


plan = karar
