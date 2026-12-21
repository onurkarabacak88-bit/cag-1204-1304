"""Kişi (D7, K-0021): kişinin kimliği tekildir ve devredilmez; ölü kişi eylem yapamaz, yeni yükümlülük altına giremez;
terekesi tasfiye edilene kadar tereke adına dava sürer.

Bu asgari sürümdür: kimlik, doğum anı, ölüm anı, tereke durumu. Hanenin emek arzı, yaş ve çalışabilirlik
(iş sırası 3) ve doğum, evlilik, miras (dilim 8) bunun üstüne kurulur. Anlar mutlak saattir.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class Kisi:
    kimlik: int
    dogum_an: int
    olum_an: Optional[int] = None
    tereke_acik: bool = False      # ölümden sonra tasfiye bitene kadar True
    hane: Optional[int] = None     # K-0025: bağlı olduğu hane (hane büyüklüğü üye listesinden türer)

    def yas(self, an: int, yil_saat: int) -> int:
        """Tamamlanmış yıl. Yaş saklanmaz; doğum anından ve dünyanın saatinden türer."""
        return (an - self.dogum_an) // yil_saat

    def yasiyor(self, an: int) -> bool:
        """Yaşam aralığı doğum dahil, ölüm hariç (Codex: doğmamış kişi çalışamaz, borçlanamaz)."""
        return self.dogum_an <= an and (self.olum_an is None or an < self.olum_an)

    def eylem_yapabilir(self, an: int) -> bool:
        """D7: ölü kişi eylem yapamaz (prototipte asılan adam 3 gün sonra dağdaydı)."""
        return self.yasiyor(an)

    def yukumluluk_alabilir(self, an: int) -> bool:
        """D7: ölü kişi yeni yükümlülük altına giremez; terekesi ancak var olanların tasfiyesine taraftır."""
        return self.yasiyor(an)

    def davada_taraf_olabilir(self, an: int) -> bool:
        """D7 (Codex): ölümden sonra tereke tasfiye edilene kadar tereke adına dava sürer."""
        return self.yasiyor(an) or self.tereke_acik


@dataclass
class KisiDefteri:
    kisiler: Dict[int, Kisi] = field(default_factory=dict)

    def ekle(self, k: Kisi) -> Kisi:
        if k.kimlik in self.kisiler:
            raise ValueError(f"kimlik tekildir, devredilmez: {k.kimlik}")   # D7
        self.kisiler[k.kimlik] = k
        return k

    def oldu(self, kimlik: int, an: int) -> None:
        k = self.kisiler[kimlik]
        if k.olum_an is not None:
            raise ValueError("ölüm bir kez yazılır; geriye ya da ileriye yazılamaz (Codex)")
        if an < k.dogum_an:
            raise ValueError("ölüm doğumdan önce olamaz")
        k.olum_an, k.tereke_acik = an, True

    def tereke_kapandi(self, kimlik: int) -> None:
        self.kisiler[kimlik].tereke_acik = False

    def yeni_kimlik(self) -> int:
        return max(self.kisiler, default=-1) + 1

    def kaydet(self) -> list:
        from dataclasses import asdict
        return [asdict(k) for k in self.kisiler.values()]

    @classmethod
    def yukle(cls, liste: list) -> "KisiDefteri":
        return cls({k["kimlik"]: Kisi(**k) for k in liste})
