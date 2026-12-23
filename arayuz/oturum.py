"""Metin arayüzü (K-0026 H1, K-0028): bir oturum, bir hanenin gözünden dünyayı görür ve o hanenin gününü planlar.

İlkeler:
  · Ekran saf işlevdir: dünyayı okur, değiştirmez (anlatım durumu değiştirmez). Yalnız hanenin kendi durumunu,
    kendi kayıtlarını ve kaynaklı bildiklerini gösterir (G11). Başkasının kesesi, gizli sözü görünmez.
  · Oyuncu ile bot arasında tek fark niyetin kaynağıdır (M5): komutlar dünyanın eylemlerine çevrilir, aynı
    niyet_ver kapısından (D3) geçer. "rutin" komutu, botun aynı planlayıcısını hanenin talimatı olarak kullanır.
  · Aynı dünyada birden çok oturum olabilir; her oturum yalnız kendi hanesi adına niyet verir.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from cekirdek.defter import PUL_PER_G
from cekirdek.eylemler import KARARLAR, MAKAM_ADI
from cekirdek.mekan import EYLEM_YERI, YERLER, acik_saatler
from cekirdek.planlayici import BEKLE

from . import carsi_metin
from .turkce import DAYANAK_ADI, HESAP_ADI

AYLAR = ("", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık")
YER_DE = {"ev": "evdesin", "carsi": "çarşıdasın", "han": "handasın", "kapi": "kapıdasın", "bag": "bağlardasın"}
YER_ADI = {"ev": "evin", "carsi": "çarşı", "han": "han", "kapi": "kapı", "bag": "bağlar"}
MAL_ADI = {"ekmek": "ekmek", "katik": "katık", "odun": "odun yükü", "yun": "yün", "ham": "eğrilmiş ip", "deri": "deri",
           "ham_deri": "ham deri", "kosum": "koşum", "kosum_yipranmis": "yıpranmış koşum", "ticaret_mali": "ticaret malı",
           "zanaat_mali": "zanaat malı", "un": "un", "bugday": "buğday", "luks": "lüks mal"}
YARDIM = """Komutlar (her satır ya da ';' ile ayrılan her komut, günün sıradaki bir turudur):
  git çarşı | git han | git bağ | git ev      yürü
  iş ara                                     handa gündelik iş ara (hamal)
  işçi al                                    handa gündelikçi tut
  ekmek al  /  ekmek al 7                    çarşıda ekmek ve katık al (7: haftalık katık)
  odun topla                                 bağlardan odun (sur dışı)
  al <mal> [adet]                            çarşıda açık bir tezgâhtan al (para yetmezse tanıdık veresiye verebilir)
  tezgah aç [mal]                            çarşıda malını sat
  üret                                       işyerinde girdinle iş başlat (ya da emanetteki aleti onar)
  öde <söz no> [miktar]                      borcunu öde (karşındaki aynı yerde olmalı)
  iste <söz no>                              alacağını iste
  topla                                      (tüccar) tezgâhlardan mal topla, üreticiye avans ver
  onarıma bırak                              yıpranmış aletini ustaya emanet bırak
  kulak ver                                  çevrende konuşulanı dinle
  kabul <öneri no>                           sana yapılan sipariş ya da onarım önerisini kabul et
  bekle                                      bu turu boş geç
  rutin                                      kalan turları hanenin olağan düzeniyle doldur (senin yerine karar vermez)""" + carsi_metin.YARDIM


def pul_metni(pul: int) -> str:
    g, p = divmod(pul, PUL_PER_G)
    return f"{g} G {p} pul" if g else f"{p} pul"


EYLEM_ADI = {"topla": "topla", "uret": "üret", "kulak_ver": "kulak ver", "tezgah_ac": "tezgâh aç", "al": "al",
             "onarim_birak": "onarıma bırak", "kabul": "kabul", "ode": "öde", "talep": "iste"}


def _mal(m: Optional[str]) -> str:
    if not m:   # mesleği olmayan hanenin "tezgah aç"ı mal adı taşımaz (canlı oyun, 2. gün: ekran çöktü)
        return "mal"
    return MAL_ADI.get(m, m.replace("_", " "))


class Oturum:
    """Bir hanenin oturumu. Dünyayı paylaşır; kendi hanesi dışındaki hiçbir şeye niyet veremez."""

    def __init__(self, dunya, hane: int):
        self.d = dunya
        self.hane = hane

    @classmethod
    def yeni(cls, tohum: int, hayat: str) -> "Oturum":
        from cekirdek import Dunya
        d = Dunya(tohum)
        return cls(d, d.hayat_haneleri[hayat])

    # ── görünen ──
    @property
    def h(self):
        return self.d.haneler[self.hane]

    def _ad(self, hane: int) -> str:
        h = self.d.haneler[hane]
        hy = next((x for x in self.d.katalog.hayatlar if x.ad == h.ad), None)
        makam = self.d.makami(hane)
        return hy.lakap if hy else (MAKAM_ADI[makam] if makam else h.ad)

    def ekran(self) -> str:
        d, h = self.d, self.h
        g = d.gorunum(h)
        an, ys = d.an(), d._yil_saat()
        uyeler = d.yasayan_uyeler(h)
        yetiskin = sum(1 for k in uyeler if k.yas(an, ys) >= d.p.yetiskin_yasi)
        sat = []
        yil = 1211 + (d.p.baslangic_ayi - 1 + d.saat.gun // 30) // 12
        sat.append(f"══ Kayseri · {d.saat.gun + 1}. gün · {AYLAR[d.ay()]} {yil} · {self._ad(h.id)} ══")
        sat.append(f"Hane: {len(uyeler)} kişi ({yetiskin} yetişkin, {len(uyeler) - yetiskin} çocuk) · "
                   f"Kese: {pul_metni(g['kese'])} · Evde ekmek: {g['ekmek']} (günde {d.ihtiyac(h)} gerek) · Katık: {g['katik']}")
        if g.get("meslek"):
            m = g["meslek"]
            sat.append(f"İşin: {m['cikti'] and _mal(m['cikti'])} · işyerin: {YER_ADI.get(h.isyeri, h.isyeri)}"
                       + (f" · girdin: {_mal(m['girdi'])}" if m.get("girdi") else ""))
        elde = {k: v for k, v in g.get("stok", {}).items() if v}
        if elde:
            sat.append("Elinde: " + ", ".join(f"{_mal(k)} {v}" for k, v in elde.items()))
        if g.get("uretimde"):
            sat.append(f"Süren işin: {g['uretimde']} parti (bitmeden satılamaz)")
        for no, sahip in g.get("emanet_onda", []):
            sat.append(f"Emanetin: {_mal(d.mal.partiler[no].mal)} şu an {self._ad(sahip)} elinde")
        for no in g.get("emanet_bende", []):
            x = d.mal.partiler[no]
            sat.append(f"Sende emanet: {_mal(x.mal)} ({self._ad(int(next(iter(x.sahipler))[1:]))} malı)")
        sozler = g.get("yukumlulukler", [])
        if sozler:
            sat.append("Sözlerin:")
            for y in sozler:
                ne = pul_metni(y["kalan"]) if y["edim"] == "pul" else f"{y['kalan']} {_mal(y['edim'])}"
                yon = f"borcun: {ne} → {self._ad(y['karsi'])}" if y["ben_borclu"] else f"alacağın: {ne} ← {self._ad(y['karsi'])}"
                durum = " — VADESİ GEÇTİ" if y["durum"] == "gecikti" else ""
                sat.append(f"  #{y['no']} {yon} ({DAYANAK_ADI.get(y['dayanak'], y['dayanak'])}), vade: {y['vade'] + 1}. gün akşamı{durum}")
        sat += carsi_metin.tellal(g) + carsi_metin.bolumler(self, g)
        for o in g.get("oneriler", []):
            if carsi_metin.oneri(self, o):
                sat.append(carsi_metin.oneri(self, o))
                continue
            ne = (f"sipariş: 1 {_mal(o['mal'])}, {o['avans']} pul peşin, kalan {o['bakiye']} pul teslimde"
                  if o["tur"] == "siparis" else f"onarım: {_mal(o['mal'])} sende emanet kalsın, onar")
            sat.append(f"Öneri #{o['no']} ({self._ad(o['veren'])}): {ne} — kabul için: kabul {o['no']} (aynı yerde olmalısınız)")
        dun = self._dun()
        if dun:
            sat.append("Dün:")
            sat += [f"  · {x}" for x in dun]
        bilinen = self._bildikleri()
        if bilinen:
            sat.append("Bildiklerin:")
            sat += [f"  · {x}" for x in bilinen]
        sat.append(f"Şimdi {YER_DE.get(g['konum'], g['konum'])}. Çarşı {g['acik']['carsi'][0]}–{g['acik']['carsi'][1]}, "
                   f"han {g['acik']['han'][0]}–{g['acik']['han'][1]} arası açık. Gün {len(g['saatler'])} tur.")
        return "\n".join(sat)

    def _dun(self) -> List[str]:
        d, gun = self.d, self.d.saat.gun - 1
        if gun < 0:
            return []
        cik = []
        for k in d.gunluk_kayit:
            if k["gun"] != gun or k["hane"] != self.hane or k["e"] in ("kulak_ver",) and k["sonuc"] != "duydu":
                continue
            cik.append(self._kayit_metni(k))
        if carsi_metin.sofra(self):
            cik.append(carsi_metin.sofra(self))
        hesap: Dict[str, int] = {}   # G8: her para hareketi görünen hesapta (neden koduna göre)
        for x in d.defter.hareketler:
            if x.gun == gun and self.h.hesap in (x.kaynak, x.hedef):
                hesap[x.tur] = hesap.get(x.tur, 0) + (x.pul if x.hedef == self.h.hesap else -x.pul)
        if hesap:
            cik.append("kese: " + ", ".join(f"{HESAP_ADI.get(k, k.replace('_', ' '))} {'+' if v >= 0 else '−'}{pul_metni(abs(v))}"
                                            for k, v in hesap.items()))
        ac = [o for o in d.saat.gunluk if o.gun == gun and o.tur == "aclik" and o.aktor == self.hane]
        if ac:
            neden = ("fırında ekmek vardı ve paran yetiyordu" if ac[0].veri.get("haksiz")
                     else "çarşıda ekmek bulamadın ya da paran yetmedi")
            cik.append(f"akşam sofrada {ac[0].veri.get('eksik')} ekmek eksik kaldı, hane aç yattı ({neden})")
        return [c for c in cik if c]

    def _kayit_metni(self, k: dict) -> str:
        e, s = k["e"], k["sonuc"]
        carsi = carsi_metin.kayit(self, k)
        if carsi is not None:
            return carsi
        if e == "ekmek_al" and s == "aldi" and not k.get("adet"):   # ekmeği yetiyordu, katığa bakmıştı
            return f"{k['katik']} günlük katık aldın" if k.get("katik") else "ekmek gerekmedi, katık alamadın"
        kim = lambda a: self._ad(k[a]) if isinstance(k.get(a), int) and 0 <= k[a] < len(self.d.haneler) else "biri"
        metin = {
            ("is_ara", "isverene"): f"{kim('veren')} seni gündeliğe tuttu",
            ("is_ara", "kervan"): "kervanda iş buldun",
            ("is_ara", "bos"): "iş bulamadın",
            ("gundelik", "vadeli"): f"gündeliğinin bir kısmı vadeye kaldı (işveren: {kim('veren')})",
            ("al", "aldi"): f"{k.get('adet')} {_mal(k.get('mal', ''))} aldın",
            ("al", "alamadi"): f"{_mal(k.get('mal', ''))} alamadın (para ya da kredi yetmedi)",
            ("al", "bulamadi"): f"çarşıda {_mal(k.get('mal', ''))} satan bulamadın",
            ("tezgah_ac", "acti"): f"tezgâh açtın: {k.get('adet')} {_mal(k.get('mal', ''))}, tanesi {k.get('fiyat')} pul",
            ("tezgah_ac", "mal_yok"): "satacak malın yoktu",
            ("uret", "basladi"): f"iş başladı ({_mal(k.get('cikti', ''))}), {k.get('bitis', 0) + 1}. gün biter",
            ("uret", "bitti"): f"işin bitti: {k.get('miktar')} {_mal(k.get('cikti', ''))}",
            ("uret", "onardi"): "emanetteki aleti onardın",
            ("uret", "onarima_basladi"): "emanetteki aletin onarımına başladın",
            ("uret", "olmadi"): f"üretemedin ({k.get('neden', '')})",
            ("uret", "yerinde_degil"): "işyerinde değildin, üretemedin",
            ("ode", "odedi"): f"söz #{k.get('y')} için ödedin, kalan {k.get('kalan')}",
            ("ode", "teslim_etti"): f"emanet aleti sahibine teslim ettin (#{k.get('y')})",
            ("ode", "olmadi"): f"ödeyemedin ({k.get('neden', '')})",
            ("talep", "olmadi"): f"isteyemedin ({k.get('neden', '')})",
            ("kabul", "etti"): f"öneriyi kabul ettin ({k.get('tur')}, {kim('muhatap')})",
            ("kabul", "bulamadi"): f"öneriyi kabul edemedin: {kim('muhatap')} orada değildi",
            ("kabul", "olmadi"): f"öneri kabul edilemedi ({k.get('neden', '')})",
            ("oneri", "yapti"): f"öneri yaptın: {k.get('tur')} → {kim('muhatap')} (#{k.get('no')})",
            ("ode", "bulamadi"): f"ödemek istedin ama alacaklın ({kim('muhatap')}) orada değildi",
            ("talep", "istedi"): f"alacağını istedin (borçlu: {kim('muhatap')})",
            ("talep", "bulamadi"): f"borçlunu bulamadın ({kim('muhatap')})",
            ("soz", "verdi"): f"söz verdin: {k.get('miktar')} {_mal(k.get('edim', ''))} → {kim('alacakli')} ({DAYANAK_ADI.get(k.get('dayanak'), k.get('dayanak'))})",
            ("soz", "gecikti"): f"söz #{k.get('y')} vadesinde ödenmedi",
            ("topla", "aldi"): f"{k.get('adet')} {_mal(k.get('mal', ''))} topladın (satan: {kim('satici')})",
            ("topla", "avans_verdi"): f"sipariş için {k.get('avans')} pul avans verdin (üretici: {kim('muhatap')})",
            ("emanet", "birakti"): f"{_mal(k.get('mal', ''))} emanet bıraktın (bırakılan: {kim('elinde')})",
            ("egirme", "yapti"): f"evde {k.get('adet')} ip eğirdin ({k.get('saat')} saatin vardı)",
            ("egirme", "yapamadi"): f"ip eğiremedin (saat: {k.get('saat')}, yün: {k.get('girdi')})",
            ("alet", "yiprandi"): f"{_mal(k.get('alet', ''))} yıprandı",
            ("isleme", "tasindi"): f"tuttuğun gündelikçi yükünü taşıdı (+{k.get('adet')})",
            ("kulak_ver", "duydu"): None,
            ("git", "olmadi"): f"gidemedin ({k.get('neden', '')})",
            ("ekmek", "kuflendi"): f"evde {k.get('adet')} ekmek küflendi, atıldı",
            ("odun", "topladi"): "bağlardan odun topladın",
            ("odun", "stok_dolu"): "odun toplamadın: evdeki odun stoğu dolu",
            ("ekmek_al", "aldi"): f"{k.get('adet')} ekmek aldın" + (f", {k.get('katik')} günlük katık" if k.get("katik") else ""),
            ("ekmek_al", "eksik"): (f"{k.get('adet')} ekmek alabildin, {k.get('eksik')} eksik kaldı ({k.get('neden', '')})"
                                    + (f"; {k.get('katik')} günlük katık aldın" if k.get("katik") else "")),
            ("firin", "bayat_eve"): f"satılmayan {k.get('adet')} ekmek bayatladı, eve aldın",
            ("kulak_ver", "bir_sey_duymadi"): "kulak verdin ama kayda değer bir şey duymadın",
            ("onarim_birak", "olmadi"): f"onarıma bırakamadın ({k.get('neden', '')})",
            ("onarim_birak", "bulamadi"): f"onarıma bırakamadın: usta ({kim('muhatap')}) orada değildi",
            ("gundelik", "calismadi"): "tutulduğun işe gitmediğin için gündelik alamadın",
            ("is_ara", "calisiyor"): "zaten gündelikteydin, başka iş arayamadın",
            ("ekmek_al", "calisiyor"): "gündelikteyken çarşıya çıkamadın, ekmek alınamadı",
            ("ekmek_al", "gerek_yok"): "ekmek almadın: evde yetecek ekmek ve katık vardı",
            ("tezgah_ac", "zaten_acik"): f"tezgâhın zaten açıktı: {k.get('adet')} {_mal(k.get('mal'))}, tanesi {k.get('fiyat')} pul",
            ("tezgah_ac", "olmadi"): f"tezgâh açamadın ({k.get('neden', '')})",
            ("iflas", "dukkan_kapandi"): "dükkânın kapandı: un alacak paran kalmadı, gündeliğe düştün",
            ("iflas", "degirmen_kapandi"): "değirmenin kapandı: buğday alacak paran kalmadı, gündeliğe düştün",
            ("firin", "pisirdi"): f"fırında {k.get('adet')} somun pişti",
        }.get((e, s))
        if metin is None and (e, s) == ("kulak_ver", "duydu"):
            return ""
        if metin is None and s == "calisiyor":
            return f"{EYLEM_ADI.get(e, e)}: gündelikteydin, yapamadın"
        if metin is None and s == "bos":   # K-0031: yapacak bir şey bulamayan eylem
            return f"{EYLEM_ADI.get(e, e)}: olmadı ({k.get('neden', '')})"
        return metin if metin is not None else f"{e}: {s}"

    def _bildikleri(self) -> List[str]:
        d = self.d
        cik, gorulen = [], set()
        kaynak = {"gordu": "gördün", "duydu": "duydun", "soylenti": "söylenti", "kendi": "yaşadın", "eski_kayit": "eskiden"}
        for b in d.bilgiler.get(self.hane, [])[-40:]:
            anahtar = (b.konu, str(b.deger))
            if anahtar in gorulen:
                continue
            gorulen.add(anahtar)
            parca = str(b.deger).split(":")
            carsi = carsi_metin.bilgi(self, b, kaynak[b.kaynak])
            if carsi is not None:
                cik += [carsi] if carsi else []
            elif b.konu == "satar" and int(parca[1]) == self.hane:
                continue   # kendi sattığını söylentiden öğrenmez
            elif b.konu == "satar":
                cik.append(f"{self._ad(int(parca[1]))} {_mal(parca[0])} satıyor ({kaynak[b.kaynak]})")
            elif b.konu == "soz_bozdu" and int(parca[0]) != self.hane:
                cik.append(f"{self._ad(int(parca[0]))} bir sözünü vadesinde tutmadı ({kaynak[b.kaynak]})")
            elif b.konu == "soz_tuttu" and int(parca[0]) != self.hane:
                cik.append(f"{self._ad(int(parca[0]))} sözünü tuttu ({kaynak[b.kaynak]})")
            elif b.konu == "talep":
                cik.append(f"biri söz #{parca[0]} için alacağını istedi ({kaynak[b.kaynak]})")
            elif b.konu == "hirsiz":
                cik.append(f"{self._ad(b.deger)} yankesici ({kaynak[b.kaynak]})")
            elif b.konu == "ip_egirir":
                cik.append(f"{self._ad(b.deger)} evinde ip eğiriyor ({kaynak[b.kaynak]})")
        cik = list(dict.fromkeys(cik))[-12:] + carsi_metin.ustalar(self, d.bilgiler.get(self.hane, [])[-60:], kaynak)
        kapi = [b for b in d.bilgiler.get(self.hane, []) if b.konu == "kapilar"]
        if kapi:
            cik.append("kapılar kapalı" if kapi[-1].deger else "kapılar açık")
        return cik

    # ── komut ──
    def cevir(self, metin: str) -> Tuple[List[dict], List[str]]:
        """Metni günün planına çevirir. Hatalı satır plana girmez, hatası döner."""
        d, g = self.d, self.d.gorunum(self.h)
        satirlar = [s.strip() for s in metin.replace("\n", ";").split(";") if s.strip()]
        adimlar, hatalar, rutin = [], [], False
        for s in satirlar:
            n, hata = self._komut(s.lower())
            if hata:
                hatalar.append(f"'{s}': {hata}")
            elif n == "rutin":
                rutin = True
            elif n is not None:
                adimlar.append(n)
        saatler, acik = g["saatler"], g["acik"]
        kararlar = [n for n in adimlar if n["e"] in KARARLAR]   # K-0032: sabah kararı tur harcamaz
        adimlar = [n for n in adimlar if n["e"] not in KARARLAR]
        plan = d.olagan_plan(self.h) if rutin else [dict(BEKLE) for _ in saatler]
        t = 0
        for n in adimlar:
            yerler = EYLEM_YERI.get(n["e"]) or carsi_metin.yeri(self, n)
            while t < len(saatler):
                uygun = plan[t]["e"] == "bekle" or not rutin
                if uygun and (not yerler or any(acik.get(y, (0, 99))[0] <= saatler[t] < acik.get(y, (0, 99))[1]
                                                 for y in yerler)):
                    break
                t += 1
            if t >= len(saatler):
                hatalar.append(f"'{n['e']}' için gün yetmedi")
                break
            plan[t] = n
            t += 1
        if not any(x["e"] == "ekmek_al" for x in plan) and g["ekmek"] < d.ihtiyac(self.h):
            hatalar.append("uyarı: bugün ekmek almıyorsun ve evde yetmiyor")
        return kararlar + plan, hatalar + carsi_metin.uyarilar(self, kararlar)

    def _komut(self, s: str) -> Tuple[Optional[object], str]:
        k = s.replace("ç", "c").replace("ş", "s").replace("ı", "i").replace("ğ", "g").replace("ü", "u").replace("ö", "o").split()
        if not k:
            return None, ""
        yer = {"carsi": "carsi", "han": "han", "bag": "bag", "baglar": "bag", "ev": "ev", "eve": "ev", "kapi": "kapi"}
        bas = k[0]
        carsi = carsi_metin.komut(self, k)
        if carsi is not None:
            return carsi
        if bas == "rutin":
            return "rutin", ""
        if bas == "bekle":
            return {"e": "bekle"}, ""
        if bas == "git":
            if len(k) < 2 or k[1] not in yer:
                return None, "nereye? (çarşı, han, bağ, ev)"
            return {"e": "git", "yer": yer[k[1]]}, ""
        if s.startswith(("is ara", "iş ara")) or k[:2] == ["is", "ara"]:
            return {"e": "is_ara"}, ""
        if k[:2] == ["isci", "al"]:
            return {"e": "isci_al"}, ""
        if k[:2] == ["ekmek", "al"]:
            gun = int(k[2]) if len(k) > 2 and k[2].isdigit() else 1
            return {"e": "ekmek_al", "katik_gun": gun}, ""
        if k[:2] == ["odun", "topla"]:
            return {"e": "odun"}, ""
        if bas == "al":
            if len(k) < 2:
                return None, "ne alacaksın? (ör. al deri 2)"
            mal = self._mal_adi(k[1:])
            adet = next((int(x) for x in k[1:] if x.isdigit()), 1)
            return {"e": "al", "mal": mal, "adet": adet}, ""
        if bas == "tezgah" or k[:2] == ["tezgah", "ac"]:
            mal = self._mal_adi(k[2:]) if len(k) > 2 else None
            return {"e": "tezgah_ac", "mal": mal}, ""
        if bas == "uret":
            return {"e": "uret"}, ""
        if bas in ("ode", "iste"):
            no = next((int(x.strip("#")) for x in k[1:] if x.strip("#").isdigit()), None)
            if no is None:
                return None, "hangi söz? (ör. öde 7)"
            y = next((y for y in self.d.acik_yukumlulukler(self.hane) if y.no == no), None)   # yalnız kendi sözlerin
            if y is None:
                return None, f"#{no} diye açık bir sözün yok"
            if (bas == "ode") != (y.borclu == self.hane):
                return None, f"#{no} için {'borçlu değilsin' if bas == 'ode' else 'alacaklı değilsin'}"
            if bas == "ode":
                miktar = next((int(x) for x in k[2:] if x.isdigit()), None)
                return {"e": "ode", "y": no, "muhatap": y.karsi_taraf(self.hane), **({"miktar": miktar} if miktar else {})}, ""
            return {"e": "talep", "y": no, "muhatap": y.karsi_taraf(self.hane)}, ""
        if bas == "kabul":
            no = next((int(x.strip("#")) for x in k[1:] if x.strip("#").isdigit()), None)
            o = next((o for o in self.d.oneriler if o["no"] == no and o["alan"] == self.hane), None)
            if o is None:
                return None, "hangi öneri? (ekranda 'Öneri #' ile görünür)"
            return {"e": "kabul", "oneri": no, "muhatap": o["veren"]}, ""
        if bas == "topla":
            return {"e": "topla"}, ""
        if bas.startswith("onarim"):
            return {"e": "onarim_birak"}, ""
        if k[:2] == ["kulak", "ver"]:
            return {"e": "kulak_ver"}, ""
        if bas in ("yardim", "?"):
            return None, ""   # plan içindeki yardım isteği planı bozmaz; yardım ayrıca istenir
        return None, "bilinmeyen komut (yardım için: yardım)"

    @staticmethod
    def _mal_adi(sozcukler: List[str]) -> str:
        metin = " ".join(x for x in sozcukler if not x.isdigit())
        ters = {"ip": "ham", "egrilmis ip": "ham", "ham deri": "ham_deri", "yun": "yun", "deri": "deri", "kosum": "kosum",
                "odun": "odun", "katik": "katik", "ekmek": "ekmek", "yipranmis kosum": "kosum_yipranmis"}
        return ters.get(metin, metin.replace(" ", "_"))

    def gonder(self, metin: str) -> List[str]:
        """Planı bu günün niyeti olarak verir (D3: yalnız kendi hanesi adına). Hatalar ve uyarılar döner."""
        plan, hatalar = self.cevir(metin)
        if any(not h.startswith("uyarı") for h in hatalar):
            return hatalar
        self.d.niyet_ver(self.d.saat.gun, self.hane, plan, aktor=self.hane)
        return hatalar

    # ── K-0026 hafta testi yardımcıları ──
    def yedi_gun_karar_turleri(self) -> List[str]:
        raise NotImplementedError("hafta testi insan deneyidir (K-0028 §4); tutanakla yürür")
