"""Planlayıcı: oyuncunun rutini de botun kararı da buradan çıkar (A4, A5).

`karar(aktor, gorunum)` dünyayı değil, aktörün görünümünü alır: kendi hanesi, kendi işyeri, kendi bildikleri.
Gün eşzamanlı turlarla işler; aynı sıradaki niyetler aynı turda yürür (işçi pazarı 1. turda kapanır).
"""
from __future__ import annotations

from typing import Dict, List

from .parametreler import VARSAYILAN

TUR = VARSAYILAN.tur_sayisi  # geriye uyum; dünya kendi parametresinden okur


def karar(aktor, gorunum: Dict) -> List[dict]:
    """Planlayıcı yalnız görünümü bilir (S7); alışkanlık sayıları da görünümün 'aliskanlik' alanından gelir."""
    aliskanlik = gorunum.get("aliskanlik", {})
    tur = gorunum["tur"]
    isyeri = gorunum.get("isyeri")
    if tur == "hamal":
        n = [{"e": "git", "yer": "han"}, {"e": "is_ara"}, {"e": "git", "yer": "carsi"}, {"e": "ekmek_al"}, {"e": "git", "yer": "ev"}]
    elif gorunum.get("isci_alir"):
        n = [{"e": "git", "yer": "han"}, {"e": "isci_al"}, {"e": "git", "yer": isyeri or "carsi"}, {"e": "bekle"},
             {"e": "git", "yer": "carsi"}, {"e": "ekmek_al"}, {"e": "git", "yer": "ev"}]
    elif gorunum.get("firin"):
        n = [{"e": "git", "yer": "carsi"}, {"e": "firin_isle"}] + [{"e": "bekle"}] * aliskanlik.get("firinci_bekleme", VARSAYILAN.firinci_bekleme) + [{"e": "ekmek_al"}, {"e": "git", "yer": "ev"}]
    else:
        n = [{"e": "git", "yer": isyeri or "carsi"}, {"e": "bekle"}, {"e": "git", "yer": "carsi"}, {"e": "ekmek_al"}, {"e": "git", "yer": "ev"}]
    return n


def yedek(aktor, gorunum: Dict) -> List[dict]:
    """İş bulunamayınca: sur dışı açıksa bağlardan odun, değilse doğrudan çarşı."""
    if not gorunum.get("kapilar_kapali"):
        return [{"e": "git", "yer": "bag"}, {"e": "odun"}]
    return []


plan = karar
