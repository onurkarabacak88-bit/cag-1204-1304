"""Türkçe ek ve adlar (K-0038 mantık taraması): sayıya ve ada gelen ek ses uyumuna uyar; defterdeki neden kodları okunur yazılır."""
from __future__ import annotations

KALIN = {"a": "ı", "ı": "ı", "o": "u", "u": "u", "e": "i", "i": "i", "ö": "ü", "ü": "ü"}
BIRLER = ("sıfır", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz")
ONLAR = ("", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan")

HESAP_ADI = {
    "arpa_alim": "arpa unu", "avans": "avans", "carsi_harci": "çarşı harcı", "ceza": "ceza", "ceza_iadesi": "ceza iadesi",
    "deri_satisi": "deri", "devir_bedeli": "devir bedeli", "ekmek": "ekmek", "girdi_alim": "köyden girdi", "gozcu_ucreti": "gözcü ücreti",
    "gundelik": "gündelik", "haciz": "haciz", "haciz_nakit": "haciz", "ham_alim": "köyden ip", "ham_toplama": "ip", "hirsizlik": "hırsızlık",
    "ifa_gundelik": "gündelik borcu", "ifa_onarim_ucreti": "onarım ücreti", "ifa_siparis_bakiyesi": "sipariş bakiyesi",
    "ifa_veresiye": "veresiye borcu", "ip_satisi": "ip", "kadi_ucreti": "kadı ücreti", "katik": "katık", "katik_alim": "toptan katık",
    "kervan_gundelik": "kervan gündeliği", "kosum_toplama": "koşum", "koy_alimi": "köye satış", "luks_alimi": "kervandan lüks",
    "makam_cezasi": "makam cezası", "mal_satisi": "kervana satış", "odun_alim": "köyden odun", "odun_satisi": "odun",
    "rusvet": "rüşvet", "sus_payi": "sus payı", "un_bugday": "un ve buğday", "uzlasma": "uzlaşma", "yun_alim": "köyden yün",
    "yun_satisi": "yün", "zarar_iadesi": "zarar iadesi",
}
DAYANAK_ADI = {"gundelik": "gündelik", "siparis": "sipariş", "onarim": "onarım", "onarim_ucreti": "onarım ücreti",
               "siparis_bakiyesi": "sipariş bakiyesi", "veresiye": "veresiye"}


def okunus(ad: str) -> str:
    """Rakamla biten adın (zengin-31) son sözcüğü: eki belirleyen okunuştur."""
    rakam = ad[len(ad.rstrip("0123456789")):]
    if not rakam:
        return ad
    n = int(rakam)
    return "yüz" if n and n % 100 == 0 else (BIRLER[n % 10] if n % 10 or not n else ONLAR[n % 100 // 10])


def _unlu(ad: str) -> tuple:
    s = okunus(ad).replace("I", "ı").replace("İ", "i").lower()
    son = next((c for c in reversed(s) if c in KALIN), "e")
    return son, bool(s) and s[-1] in KALIN


def _ek(ad: str, unluden_sonra: str, ek: str) -> str:
    return f"{ad}'{unluden_sonra if _unlu(ad)[1] else ''}{ek}"


def tamlayan(ad: str) -> str:
    """Yusuf'un, Mihran'ın, zengin-31'in."""
    return _ek(ad, "n", KALIN[_unlu(ad)[0]] + "n")


def yonelme(ad: str) -> str:
    """Yusuf'a, Hatice'ye."""
    return _ek(ad, "y", "a" if _unlu(ad)[0] in "aıou" else "e")


def iyelik(ad: str) -> str:
    """yüzde 80'i, yüzde 77'si, yüzde 79'u."""
    return _ek(ad, "s", KALIN[_unlu(ad)[0]])
