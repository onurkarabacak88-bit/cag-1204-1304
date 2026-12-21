"""Bilgi kaydı (G11, K-0020): her aktör yalnız kendi görünümünden karar verir; görünümdeki her bilgi bir kaynak ve
bir öğrenme anı taşır. Öğrenme anı olayın anından önce olamaz. Söylenti ayrı bir kaynaktır ve yanlış olabilir.

Anlar mutlak saattir: gün × GUN_SAAT + saat.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Union

KAYNAKLAR = ("gordu", "duydu", "soylenti", "kendi", "eski_kayit")


@dataclass(frozen=True)
class Bilgi:
    konu: str                      # ör. "hirsiz", "kapilar"
    deger: Union[int, bool, str]   # ör. failin hane kimliği, kapıların kapalı olması
    kaynak: str                    # KAYNAKLAR'dan biri
    olay_an: int                   # olayın gerçekleştiği an
    ogrenme_an: int                # aktörün öğrendiği an

    def __post_init__(self):
        if self.kaynak not in KAYNAKLAR:
            raise ValueError(f"bilinmeyen bilgi kaynağı: {self.kaynak}")
        if self.ogrenme_an < self.olay_an:
            raise ValueError("bilgi olaydan önce öğrenilemez (G11)")


class BilgiMixin:
    """Aktörün bilgileri (G11): öğrenme, sorgu ve hız için dizin. K-0028'de dunya.py'den ayrıldı."""

    def bildikleri(self, h) -> List[Bilgi]:
        return list(self.bilgiler.get(h.id, []))

    def bilir(self, kim: int, konu: str, deger) -> bool:
        return (konu, deger) in self._dizin(kim)["kume"]

    def _dizin(self, kim: int):
        """K-0028 (hız): aktörün bilgilerinin dizini; liste değişince yeniden kurulur (kayıttan yükleme dahil)."""
        liste = self.bilgiler.get(kim, [])
        d = self.__dict__.setdefault("_bilgi_dizini", {}).get(kim)
        if d is None or d["n"] != len(liste):
            s: Dict[str, list] = {}
            for b in liste:
                if b.konu != "kapilar" and b.deger not in s.setdefault(b.konu, []):
                    s[b.konu].append(b.deger)
            d = {"n": len(liste), "kume": {(b.konu, b.deger) for b in liste}, "sozluk": s}
            self._bilgi_dizini[kim] = d
        return d

    def _ogren(self, kim: int, konu: str, deger, kaynak: str, olay_an: int) -> None:
        """G11: bilgi kaynağıyla ve öğrenme anıyla yazılır; öğrenme anı şimdidir, olaydan önce olamaz."""
        if not self.bilir(kim, konu, deger) or konu == "kapilar":
            liste = self.bilgiler.setdefault(kim, [])
            liste.append(Bilgi(konu, deger, kaynak, olay_an, self.an()))
            d = self._bilgi_dizini[kim]   # bilir dizini kurdu; yerinde güncellenir
            d["kume"].add((konu, deger))
            if konu != "kapilar" and deger not in d["sozluk"].setdefault(konu, []):
                d["sozluk"][konu].append(deger)
            d["n"] = len(liste)

    def _bildikleri_sozluk(self, h) -> Dict[str, list]:
        return {k: list(v) for k, v in self._dizin(h.id)["sozluk"].items()}

