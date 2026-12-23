"""Mal defteri (K-0005): mal da defterde, sahiplik parti düzeyinde (M3, G8).

Bir parti: tek tür mal, miktar, sahipler (binde pay, toplam 1000). Ortaklık bir partinin birden çok sahibi olmasıdır;
borçlunun payı ile ortağın payı hiçbir zaman karışmaz.

Hareket türleri (K-0002 A3): uretim (doğal üretim, alım), donusum_girdi, donusum_cikti, tuketim, kayip, bolme.
Korunum: her mal için üretim + dönüşüm çıktısı − dönüşüm girdisi − tüketim − kayıp = eldeki (denetle() → 0).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Tuple

from .parametreler import BINDE


@dataclass
class Parti:
    no: int
    mal: str
    miktar: int
    sahipler: Dict[str, int]  # hesap -> binde pay
    gun: int = 0              # K-0019: malın doğduğu gün (üretim, dönüşüm); bölünen parti yaşını taşır
    agirlik: int = BINDE      # K-0033: ölçülü birime göre gerçek ağırlık (binde). Hile ayrı işaret değildir; söz ile bunun farkıdır
    karisim: int = 0          # K-0037: unundaki ucuz tahılın payı (binde); rengi herkes görür, adını oyun koymaz
    usta: Optional[int] = None   # K-0033: malı yapan hane; bölünen parti taşır (kimin somunu olduğu bellidir)


@dataclass(frozen=True)
class MalHareketi:
    no: int
    tur: str          # neden kodu (G8)
    cins: str         # uretim | donusum_girdi | donusum_cikti | tuketim | kayip | bolme | paylasma
    parti: int
    mal: str
    miktar: int
    gun: int
    saat: int
    aciklama: str = ""


def _tamsayi(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _gecerli_paylar(s: Dict[str, int]) -> bool:
    return (isinstance(s, dict) and bool(s) and all(isinstance(k, str) and k for k in s)
            and all(_tamsayi(v) and v > 0 for v in s.values()) and sum(s.values()) == BINDE)


def _bos_mu(tur: str, miktar) -> bool:
    """Azaltma yöntemleri için: tür ve tip hatası istisna atar; 0 veya eksi miktar zararsız bir hiçtir (0 döner)."""
    _dogrula(tur)
    if not _tamsayi(miktar):
        raise ValueError(f"miktar tam sayı olmalı: {miktar!r}")
    return miktar <= 0


def _dogrula(tur: str, miktar=1, mal: str = "x") -> None:
    """K-0006: her yöntem önce doğrular, sonra yazar; hata durumunda hiçbir şey değişmez (D4, G8)."""
    if not isinstance(tur, str) or not tur:
        raise ValueError("her mal hareketinin bir neden kodu olmalı (G8)")
    if not _tamsayi(miktar) or miktar <= 0:
        raise ValueError(f"miktar pozitif tam sayı olmalı: {miktar!r}")
    if not isinstance(mal, str) or not mal:
        raise ValueError("mal adı boş olamaz")


@dataclass
class MalDefteri:
    partiler: Dict[int, Parti] = field(default_factory=dict)
    hareketler: List[MalHareketi] = field(default_factory=list)
    _sayac: int = 0

    def _yeni_no(self) -> int:
        self._sayac += 1
        return self._sayac

    def _yaz(self, tur, cins, parti, mal, miktar, gun, saat, aciklama="") -> None:
        self.hareketler.append(MalHareketi(len(self.hareketler) + 1, tur, cins, parti, mal, miktar, gun, saat, aciklama))

    def uret(self, sahipler: Dict[str, int], mal: str, miktar: int, tur: str, gun: int, saat: int, aciklama: str = "") -> int:
        _dogrula(tur, miktar, mal)
        if not _gecerli_paylar(sahipler):
            raise ValueError("geçersiz paylar")
        p = Parti(self._yeni_no(), mal, miktar, dict(sahipler), gun)
        self.partiler[p.no] = p
        self._yaz(tur, "uretim", p.no, mal, miktar, gun, saat, aciklama)
        return p.no

    def _azalt(self, parti_no: int, miktar: int, tur: str, cins: str, gun: int, saat: int) -> int:
        p = self.partiler.get(parti_no)
        if p is None or miktar <= 0 or p.miktar < miktar:
            return 0
        p.miktar -= miktar
        self._yaz(tur, cins, parti_no, p.mal, miktar, gun, saat)
        if p.miktar == 0:
            del self.partiler[parti_no]  # boşalan parti budanır; hareketleri defterde kalır
        return miktar

    def tuket(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        """Stok yetmezse hiçbir şey düşmez ve 0 döner (sessiz kırpma yok)."""
        if _bos_mu(tur, miktar):
            return 0
        return self._azalt(parti_no, miktar, tur, "tuketim", gun, saat)

    def kayip(self, parti_no: int, miktar: int, tur: str, gun: int, saat: int) -> int:
        if _bos_mu(tur, miktar):
            return 0
        return self._azalt(parti_no, miktar, tur, "kayip", gun, saat)

    def bol(self, parti_no: int, miktar: int, yeni_sahipler: Dict[str, int], tur: str = "aktarim", gun: int = 0, saat: int = 0) -> Optional[int]:
        """Partiden miktar ayırıp yeni sahiplere geçirir. Toplam miktar değişmez."""
        if _bos_mu(tur, miktar):
            return None
        p = self.partiler.get(parti_no)
        if p is None or p.miktar < miktar or not _gecerli_paylar(yeni_sahipler):
            return None
        p.miktar -= miktar
        if p.miktar == 0:
            del self.partiler[parti_no]
        y = Parti(self._yeni_no(), p.mal, miktar, dict(yeni_sahipler), p.gun, p.agirlik, p.karisim, p.usta)
        self.partiler[y.no] = y
        self._yaz(tur, "bolme", y.no, p.mal, miktar, gun, saat, f"{parti_no} → {y.no}")
        return y.no

    def donustur(self, girdiler: List[Tuple[int, int]], cikti_mal: str, cikti_miktar: int, tur: str, gun: int, saat: int,
                 agirlik: int = BINDE, usta: Optional[int] = None, karisim: int = 0) -> Optional[int]:
        """Atomik: bütün girdilerin sahipleri aynı olmalı, hepsi yetmeli; yoksa hiçbir şey değişmez (D4)."""
        if _bos_mu(tur, cikti_miktar):
            return None
        _dogrula(tur, cikti_miktar, cikti_mal)
        if not girdiler:
            return None
        sahip = None
        gerek: Dict[int, int] = {}
        for no, m in girdiler:
            p = self.partiler.get(no)
            if p is None or not _tamsayi(m) or m <= 0:
                return None
            if sahip is None:
                sahip = p.sahipler
            elif p.sahipler != sahip:
                return None
            gerek[no] = gerek.get(no, 0) + m
        if any(self.partiler[no].miktar < m for no, m in gerek.items()):
            return None
        for no, m in gerek.items():
            self._azalt(no, m, tur, "donusum_girdi", gun, saat)
        y = Parti(self._yeni_no(), cikti_mal, cikti_miktar, dict(sahip), gun, agirlik, karisim, usta)
        self.partiler[y.no] = y
        self._yaz(tur, "donusum_cikti", y.no, cikti_mal, cikti_miktar, gun, saat)
        return y.no

    def pay_ayir(self, parti_no: int, hesap: str, tur: str, gun: int, saat: int) -> Optional[int]:
        """Ortak partiden hesabın hakkının tam sayı kısmını tek sahipli yeni partiye ayırır (K-0006).

        Hak = miktar × binde pay. Kalan partide herkesin hakkı aynen korunur: paylar kalan miktara göre yeniden
        hesaplanır; hesabın küsurat hakkı kalan partide küçük bir pay olarak durur. Binde yuvarlama artığı
        hesap dışındaki ilk ortağa gider. Ayrılacak tam birim yoksa None.
        """
        _dogrula(tur)
        p = self.partiler.get(parti_no)
        if p is None or hesap not in p.sahipler:
            return None
        if p.sahipler == {hesap: BINDE}:
            return p.no
        haklar = {h: p.miktar * v for h, v in p.sahipler.items()}   # birim × binde
        tam = haklar[hesap] // BINDE
        if tam <= 0:
            return None
        kalan = p.miktar - tam
        haklar[hesap] -= tam * BINDE
        if kalan > 0:
            yeni = {h: k // kalan for h, k in haklar.items() if k // kalan > 0}
            artik = BINDE - sum(yeni.values())
            digerleri = sorted(h for h in p.sahipler if h != hesap)
            alan = digerleri[0] if digerleri else hesap
            yeni[alan] = yeni.get(alan, 0) + artik
        p.miktar = kalan
        y = Parti(self._yeni_no(), p.mal, tam, {hesap: BINDE}, p.gun, p.agirlik, p.karisim, p.usta)
        self.partiler[y.no] = y
        self._yaz(tur, "bolme", y.no, p.mal, tam, gun, saat, f"{parti_no} → {y.no} ({hesap} payı)")
        if kalan == 0:
            del self.partiler[parti_no]
        else:
            eski = sorted(p.sahipler.items())
            p.sahipler = yeni
            self._yaz(tur, "paylasma", parti_no, p.mal, 0, gun, saat, f"{eski} → {sorted(yeni.items())}")
        return y.no

    def miktar(self, hesap: str, mal: str) -> int:
        """Hesabın tek başına sahibi olduğu partilerdeki miktar (ortak partiler sayılmaz)."""
        return sum(p.miktar for p in self.partiler.values() if p.mal == mal and p.sahipler == {hesap: BINDE})

    def tek_sahipli(self, hesap: str, mal: Optional[str] = None) -> List[Parti]:
        """Hesabın tek başına sahip olduğu dolu partiler; mal verilmezse her maldan (K-0012)."""
        # partiler sözlüğü artan parti numarasıyla doldurulur (yeni no hep büyür), sıralamaya gerek yok
        return [p for p in self.partiler.values()
                if (mal is None or p.mal == mal) and p.sahipler == {hesap: BINDE} and p.miktar > 0]

    def denetle(self) -> Dict[str, int]:
        hesap: Dict[str, int] = {}
        for h in self.hareketler:
            isaret = {"uretim": 1, "donusum_cikti": 1, "donusum_girdi": -1, "tuketim": -1, "kayip": -1, "bolme": 0, "paylasma": 0}[h.cins]
            hesap[h.mal] = hesap.get(h.mal, 0) + isaret * h.miktar
        for p in self.partiler.values():
            hesap[p.mal] = hesap.get(p.mal, 0) - p.miktar
        return hesap

    def kaydet(self) -> dict:
        return {"partiler": [asdict(p) for p in self.partiler.values()], "hareketler": [asdict(h) for h in self.hareketler], "sayac": self._sayac}

    @classmethod
    def yukle(cls, k: dict) -> "MalDefteri":
        md = cls()
        md.partiler = {p["no"]: Parti(**p) for p in k["partiler"]}
        md.hareketler = [MalHareketi(**h) for h in k["hareketler"]]
        md._sayac = k["sayac"]
        return md
