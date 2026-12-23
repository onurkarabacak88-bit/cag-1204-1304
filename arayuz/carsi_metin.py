"""Çarşı düzeninin yüzü (K-0032, K-0033): komutlar, ekran bölümleri ve kayıt cümleleri. Dünyayı okur, değiştirmez.

SİNYAL YASAĞI (K-0033 madde 2): burada yazılan cümle yalnız karakterin duyduğunu, gördüğünü, tarttığını söyler.
"şüpheli", "hileli", "sahtekâr" gibi yorum sözü yazılmaz (test_ekran_supheyi_yazmaz). Yorum oyuncunundur.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from cekirdek.eylemler import DOSYA_TURLERI, KUSUR_ADI, MAKAM_ADI, MAKAM_EYLEMLERI, PAZARLAR

from .turkce import iyelik, tamlayan, yonelme

YARDIM = """
Dükkân sahibinin sabah kararları (tur harcamaz; bir kez dokunduğun iş "olağan" diyene kadar senindir):
  fiyat 12  /  fiyat olağan                  malının tanesini kaça satacağın (bir kez konunca sürer)
  gramaj 90  /  gramaj olağan                somunu ölçülünün yüzde kaçı ağırlıkta keseceğin
  karıştır 20  ·  karıştır 20 açık  ·  karıştır olağan
                                             unun yüzde kaçı arpa olacak (açık: müşteriye söyleyerek satarsın)
  un al 40  ·  odun al 3                     bu sabah depoya alınacak un (somunluk) ve odun (yük)
  pişir 45  ·  eve ayır 6                    bu sabah pişecek somun ve eve kalacak pay (söylemezsen o gün olmaz)
Dükkân:
  devral <no>                                boş duran fırını ya da değirmeni tut (çarşıda; devir bedeli eski ustaya)
  dükkânı bırak                              dükkânını boşalt; bir başkası tutabilir, tutarsa bedelini alırsın
Çarşı ve hak:
  tart <kişi>                                tezgâhındaki maldan birini terazide tarttır
  sor <kişi>                                 yanındakine çarşıda ne duyduğunu, ne gördüğünü sor
  şikayet <kişi> <sebep> [dosya no]          kâtibe adınla yazdır (gramaj, karışık, bayat, narh, istif, haksızlık, ihmal, rüşvet)
  cevap <dosya> kabul | inkar                hakkında açılan dosyaya cevabın
  itiraz <dosya>                             kesilen cezayı kadıya götür (paran bu sürede emanette bekler)
  rüşvet <dosya> <pul>  ·  hatır <dosya>     dosyana bakana gizlice teklif et (dosya başına bir kez)
  tehdit <dosya>                             dosyana bakana "bildiklerimi anlatırım" de (dosya başına bir kez)
  sus payı <kişi> <pul>                      bildiğini söylememek için para iste
  reddet <öneri no>                          sana yapılan öneriyi geri çevir"""
YARDIM_MAKAM = {
    "muhtesip": """
Muhtesip:
  gez çarşı|han                              pazarı dolaş, kim ne satıyor gör (un handa satılır)
  bildir                                     gördüğün fiyatları kadıya yaz (narhı yalnız kadı ilan eder)
  gözcü <kişi> çarşı|han                     yanındaki birini bugün için gözcü tut (ücreti kesenden)
  teftiş <kişi>                              tezgâhını tart, fiyatına ve deposuna bak
  suçla <kişi> gramaj|karışık|bayat|narh|istif
                                             görmeden dosya aç (şikâyete ya da kanaatine dayanarak)
  hüküm <dosya> bırak|öğüt|uyarı|ceza [pul]  dosyayı bağla
  hüküm <dosya> uzlaştır [pul]               kusurunu kabul eden esnaf zararı doğrudan şikâyetçiye öder
  düzen <gün 1-7> <pazar>                    kendine hatırlatma yaz (senin yerine gezmez)
  beyan [pazar]                              deftere o pazarı gezdiğini yaz""",
    "kadi": """
Kadı:
  hükmet <dosya> onayla|boz                  önüne gelen itirazı karara bağla
  narh ilan  ·  narh ekmek 9                 ekmeğe ve una tavan koy (usulünce ya da ekmeği sen söyleyerek)
  narh kaldır                                yürürlükteki narhı kaldır"""}

TUR_ADI = {"gramaj": "eksik ağırlık", "narh": "narhı aşan fiyat", "istif": "un saklayıp fırın yakmama", "haksizlik": "haksızlık",
           "ihmal": "pazarı boşlama", "rusvet": "rüşvet", "karisim": "söylemeden karışık un", "bayat": "bayatı taze diye satma"}
SEBEP = {"gramaj": "gramaj", "karisik": "karisim", "karisim": "karisim", "bayat": "bayat", "agirlik": "gramaj", "narh": "narh", "fiyat": "narh", "istif": "istif", "haksizlik": "haksizlik",
         "ihmal": "ihmal", "rusvet": "rusvet"}
KARAR = {"birak": "birak", "ogut": "ogut", "uyari": "uyari", "uyar": "uyari", "ceza": "ceza", "uzlastir": "uzlastir"}
HUKUM_ADI = {"birak": "bıraktın", "ogut": "öğüt", "uyari": "uyarı", "ceza": "ceza", "uzlastir": "uzlaşma"}
BASAMAK = {"haber": "temsilci işini soruyor", "uyari": "yazılı uyarı aldın", "hesap": "huzura çağrıldın, hesap verdin",
           "azil": "görevden alındın"}
DUKKAN_ADI = {"firin": "fırın", "degirmen": "değirmen"}
YER_ADI = {"carsi": "çarşı", "han": "han"}
YERI = {"carsi": "çarşıyı", "han": "hanı"}


def _kat(s: str) -> str:
    for a, b in zip("çşığüöâ", "csiguoa"):
        s = s.replace(a, b)
    return s


def yuzde(binde) -> str:
    return f"yüzde {binde // 10}"


# ── komutlar ──
def kisi_bul(ot, sozcuk: str) -> Optional[int]:
    """Adıyla, lakabıyla ya da makamıyla: yusuf, firinci-26, muhtesip, kadı."""
    d, s = ot.d, _kat(sozcuk.lower())
    if s in d.makamlar:
        return d.makamlar[s] if d.makamlar[s] != ot.hane else None
    return next((h.id for h in d.haneler if h.id != ot.hane and _kat(h.ad.lower().replace("i̇", "i")) == s), None)


def _sayi(k: List[str], i: int) -> Optional[int]:
    v = k[i].strip("#") if len(k) > i else ""
    return int(v) if v.isdigit() else None


def _gunluk(e: str, k: List[str], i: int, ornek: str):
    if len(k) > i and k[i] == "olagan":
        return {"e": e}, ""
    n = _sayi(k, i)
    return ({"e": e, "adet": n}, "") if n is not None else (None, f"kaç? (ör. {ornek})")


def _hedefli(ot, e: str, k: List[str], **ek):
    h = kisi_bul(ot, k[1]) if len(k) > 1 else None
    return ({"e": e, "hedef": h, **ek}, "") if h is not None else (None, f"kimi? (ör. {k[0]} yusuf)")


def komut(ot, k: List[str]) -> Optional[Tuple[Optional[dict], str]]:
    """Çarşı komutlarından biriyse (niyet, hata) döner; değilse None. k: Türkçe harfleri sadeleşmiş sözcükler."""
    bas, iki = k[0], k[:2]
    firinci = ot.h.firin is not None
    if bas == "fiyat":
        kalan = k[1:]
        mal = ot._mal_adi([kalan[0]]) if kalan and not kalan[0].isdigit() and kalan[0] != "olagan" else None
        son = kalan[-1] if kalan else ""
        if son != "olagan" and not son.isdigit():
            return None, "kaç pul? (ör. fiyat 12 ya da fiyat olağan)"
        return {"e": "fiyat", "mal": mal, "pul": int(son) if son.isdigit() else None}, ""
    if bas == "gramaj":
        if len(k) > 1 and k[1] == "olagan":
            return {"e": "gramaj"}, ""
        n = _sayi(k, 1)
        return ({"e": "gramaj", "binde": n * 10}, "") if n is not None else (None, "yüzde kaç? (ör. gramaj 100)")
    if bas == "karistir":
        if len(k) > 1 and k[1] == "olagan":
            return {"e": "karistir"}, ""
        n = _sayi(k, 1)
        if n is None:
            return None, "yüzde kaç arpa? (ör. karıştır 20)"
        return {"e": "karistir", "binde": n * 10, "acik": "acik" in k[2:]}, ""
    if firinci and (iki in (["un", "al"], ["al", "un"])):
        return _gunluk("un_al", k, 2, "un al 40")
    if firinci and (iki in (["odun", "al"], ["al", "odun"])):
        return _gunluk("odun_al", k, 2, "odun al 3")
    if bas == "pisir":
        return _gunluk("pisir", k, 1, "pişir 45")
    if iki == ["eve", "ayir"]:
        return _gunluk("eve_ayir", k, 2, "eve ayır 6")
    if bas == "devral":
        no = _sayi(k, 1)
        return ({"e": "devral", "dukkan": no}, "") if no is not None else (None, "hangi dükkân? (ör. devral 1)")
    if [_kat(x) for x in iki] == ["dukkani", "birak"]:
        return {"e": "dukkan_birak"}, ""
    if bas in ("tart", "sor"):
        return _hedefli(ot, bas, k)
    if bas == "teftis":
        return _hedefli(ot, "teftis", k)
    if bas == "sikayet":
        sebep = next((SEBEP[x] for x in k[2:] if x in SEBEP), None)
        if sebep is None:
            return None, "neden? (gramaj, karışık, bayat, narh, istif, haksızlık, ihmal, rüşvet)"
        dosya = next((int(x.strip("#")) for x in k[2:] if x.strip("#").isdigit()), None)
        return _hedefli(ot, "sikayet", k, sebep=sebep, **({"dosya": dosya} if dosya else {}))
    if bas == "sucla":
        tur = next((SEBEP[x] for x in k[2:] if SEBEP.get(x) in DOSYA_TURLERI), None)
        return _hedefli(ot, "sucla", k, tur=tur) if tur else (None, "neyle? (gramaj, karışık, bayat, narh, istif)")
    if iki == ["sus", "payi"]:
        h, pul = (kisi_bul(ot, k[2]) if len(k) > 2 else None), _sayi(k, 3)
        if h is None or not pul:
            return None, "kimden, kaç pul? (ör. sus payı yusuf 40)"
        return {"e": "teklif", "tur": "sus_payi", "hedef": h, "pul": pul}, ""
    if bas == "bildir":
        return {"e": "bildir"}, ""
    if bas == "gozcu":
        yer = next((x for x in k[2:] if x in PAZARLAR), PAZARLAR[0])
        return _hedefli(ot, "gozcu", k, yer=yer)
    if bas == "narh":
        if "kaldir" in k[1:]:
            return {"e": "narh", "kaldir": True}, ""
        pul = next((int(x) for x in k[1:] if x.isdigit()), None)
        if "ekmek" in k[1:] and not pul:
            return None, "ekmek kaç pul olsun? (ör. narh ekmek 9)"
        return ({"e": "narh", "pul": pul}, "") if pul or "ilan" in k[1:] else (None, "narh ilan, narh ekmek 9 ya da narh kaldır")
    if bas in ("cevap", "itiraz", "rusvet", "hatir", "tehdit", "hukum", "hukmet"):
        no = _sayi(k, 1)
        if no is None:
            return None, f"hangi dosya? (ör. {bas} 3)"
        if bas == "cevap":
            c = k[2] if len(k) > 2 else ""
            return ({"e": "cevap", "dosya": no, "cevap": c}, "") if c in ("kabul", "inkar") else (None, "kabul mü, inkar mı?")
        if bas == "itiraz":
            return {"e": "itiraz", "dosya": no}, ""
        if bas in ("rusvet", "hatir", "tehdit"):
            m, pul = ot.d.makamlar.get("muhtesip"), _sayi(k, 2)
            if m is None or m == ot.hane:
                return None, "dosyana bakan bir muhtesip yok"
            if bas == "rusvet" and not pul:
                return None, "kaç pul? (ör. rüşvet 3 40)"
            return {"e": "teklif", "tur": bas, "hedef": m, "dosya": no, "pul": pul if bas == "rusvet" else 0}, ""
        if bas == "hukum":
            karar = KARAR.get(k[2]) if len(k) > 2 else None
            if karar is None:
                return None, "ne hüküm? (bırak, öğüt, uyarı, ceza 60, uzlaştır 40)"
            return {"e": "hukum", "dosya": no, "karar": karar, **({"pul": _sayi(k, 3)} if _sayi(k, 3) else {})}, ""
        karar = k[2] if len(k) > 2 else ""
        return ({"e": "hukmet", "dosya": no, "karar": karar}, "") if karar in ("onayla", "boz") else (None, "onayla mı, boz mu?")
    if bas == "reddet":
        no = _sayi(k, 1)
        return ({"e": "reddet", "oneri": no}, "") if no is not None else (None, "hangi öneri? (ör. reddet 4)")
    if bas in ("gez", "beyan"):
        return {"e": bas, "yer": k[1] if len(k) > 1 else PAZARLAR[0]}, ""
    if bas == "duzen":
        gun = _sayi(k, 1)
        if gun is None or not 1 <= gun <= ot.d.p.hafta_gun:
            return None, f"kaçıncı gün? (1–{ot.d.p.hafta_gun}; ör. düzen 3 çarşı)"
        return {"e": "duzen", "gun_no": gun, "yer": k[2] if len(k) > 2 else None}, ""
    return None


def yeri(ot, n: dict):
    """Eylemin gidileceği yer kümesi (plan o yer açıkken yapılsın diye); her yerde yapılıyorsa None."""
    if n["e"] in ("git", "gez"):
        return {n["yer"]} if n.get("yer") else None
    if n["e"] == "teftis":
        return {ot.d.haneler[n["hedef"]].isyeri}
    return None


def uyarilar(ot, kararlar: List[dict]) -> List[str]:
    """Sahibinin üstüne aldığı ama bugün emrini vermediği işler: yapılmayacağını önceden söyler."""
    f = ot.h.firin
    verilen = {n["e"] for n in kararlar}
    if f is None:
        return []
    ad = {"pisir": ("pişirme", "pisir"), "un": ("un alımı", "un_al")}
    return [f"uyarı: {ad[x][0]} senin üstünde ve bugün söylemedin; bu sabah yapılmayacak"
            for x in f.get("devir", ()) if x in ad and ad[x][1] not in verilen]


# ── ekran bölümleri ──
def tellal(g: Dict) -> List[str]:
    from .oturum import _mal
    n = g.get("narh") or {}
    return ["Tellal: narh var, " + ", ".join(f"{_mal(m)} en çok {v} pul" for m, v in n.items())] if n else []


def bolumler(ot, g: Dict) -> List[str]:
    return _dukkan(g.get("dukkan") or {}) + _bos_dukkanlar(ot, g.get("bos_dukkanlar") or {}) + _dosyalarim(ot, g.get("carsi") or {}) + _makam(ot, g.get("carsi") or {})


def _dukkan(k: Dict) -> List[str]:
    if not k:
        return []
    from .oturum import _mal
    sat = [f"Dükkânın: {_mal(k['mal'])} {k['fiyat']} pul ({'fiyatı sen koydun' if k['fiyat_bende'] else 'olağan düzen koyuyor'})"]
    if k["dun"]:
        sat[0] += f" · dün {k['dun']['satildi']} sattın"
    if "un" in k:
        sen = {"un": "un alımı", "odun": "odun", "pisir": "pişirme", "ev": "eve ayırma"}
        satir = f"  depoda {k['un']} somunluk un, {k['odun']} yük odun · bir somun bir ölçü un ister, bir yük odun {k['somun_odun']} somun pişirir"
        if k["son_un"]:
            pul, adet = k["son_un"]
            satir += f" · son un alışın: {adet} ölçü, {pul} pul"
        sat.append(satir)
        sat.append("  senin üstündeki işler: " + (", ".join(sen[x] for x in k["devir"]) or "yok, dükkân olağan düzende")
                   + (f" · somunu ölçülünün {iyelik(yuzde(k['gramaj']))} kesiyorsun" if k["gramaj"] else "")
                   + (f" · ununun {iyelik(yuzde(k['karisim']))} arpa" if k["karisim"] else ""))
    return sat


def _bos_dukkanlar(ot, b: Dict) -> List[str]:
    return [f"Boş dükkân #{x['no']}: {DUKKAN_ADI[x['tur']]}, eski ustası {'sensin' if x['eski'] == ot.hane else ot._ad(x['eski'])}, "
            + (f"devir bedeli {x['bedel']} pul" if x["bedel"] else "bedelsiz geri açabilirsin")
            + (f" — devral {x['no']}" if b["alabilir"] else "") for x in b.get("liste", [])]


def _delil(ot, d: Dict) -> str:
    if not d["deliller"]:
        return "delil yazılmamış"
    tarti = [str(x["deger"] // 10) for x in d["deliller"] if x["tur"] == "tarti"]
    ad = {"tarti": lambda x: "terazide yüzde " + ", ".join(dict.fromkeys(tarti)) + " geldi", "ilan": lambda x: f"ilan ettiği fiyat {x['deger']} pul",
          "depo": lambda x: f"depoda {x['deger']} ölçü un görüldü", "hamur": lambda x: f"hamurunun {iyelik(yuzde(x['deger']))} arpa", "yas": lambda x: f"{x['deger']} günlük ekmek taze fiyatına",
          "tanik": lambda x: f"tanık: {ot._ad(x['kim'])}"}
    return ", ".join(dict.fromkeys(ad[x["tur"]](x) for x in d["deliller"]))


def _dosyalarim(ot, c: Dict) -> List[str]:
    sat = []
    for d in c.get("dosyalarim", []):
        if d["durum"] == "acik":
            ne = "cevap bekliyor" if not d["cevap"] else f"cevabın: {d['cevap']}"
        elif d["durum"] == "ceza":
            ne = f"{d['ceza']} pul ceza, emanette; {d['itiraz_son'] + 1}. gün akşamına kadar itiraz edebilirsin"
        elif d["durum"] == "itiraz":
            ne = f"{d['ceza']} pul emanette, kadıyı bekliyor"
        else:
            continue
        sat.append(f"  dosya #{d['no']} ({TUR_ADI[d['tur']]}): {_delil(ot, d)} — {ne}")
    return ["Hakkındaki dosyalar:"] + sat if sat else []


def _makam(ot, c: Dict) -> List[str]:
    m = c.get("makam")
    if not m:
        return []
    sat = [f"Makamın: {MAKAM_ADI[m['ad']]}" + (f" · son: {BASAMAK[m['basamak']]}" if m["basamak"] else "")]
    if m["ad"] == "muhtesip":
        sat.append("  bugün için düzenin: " + (YER_ADI.get(m["duzen"], m["duzen"]) if m["duzen"] else "yazmadın"))
        sat += [f"  şikâyet: {ot._ad(s['kim'])} → {ot._ad(s['hedef'])}, {TUR_ADI[s['sebep']]} ({s['gun'] + 1}. gün)" for s in m["sikayetler"]]
        gor = m["gordugu"]
        if gor:
            ad = {"bugday": "buğday kapıda", "ekmek": "en pahalı ekmek", "un": "en pahalı un"}
            sat.append("  gördüğün fiyatlar: " + ", ".join(f"{ad[a]} {f} pul ({gun + 1}. gün)" for a, (gun, f) in gor.items()))
    for r in m.get("raporlar", [])[-1:]:   # en son yazı; eskileri fiyatı artık söylemez
        ad = {"bugday": "buğday", "ekmek": "ekmek", "un": "un"}
        sat.append(f"  muhtesibin yazısı #{r['no']} ({r['gun'] + 1}. gün): " + ", ".join(f"{b} {r[a]} pul" for a, b in ad.items() if a in r))
    for d in m["dosyalar"]:
        ek = "" if m["ad"] == "kadi" else (" · hükme hazır" if d["hukme_hazir"] else " · esnafın cevap süresi sürüyor")
        sat.append(f"  dosya #{d['no']}: {ot._ad(d['sanik'])}, {TUR_ADI[d['tur']]}; {_delil(ot, d)}"
                   + (f"; cevabı: {d['cevap']}" if d["cevap"] else "") + (f"; ceza {d['ceza']} pul" if d["ceza"] else "") + ek)
    return sat


def sofra(ot) -> str:
    """Her gün yazılır; cümlenin varlığı değil içeriği bilgidir (Fable: seçim de yorumdur)."""
    s = ot.d.son_sofra.get(ot.hane)
    if not s or s[0] != ot.d.saat.gun - 1 or not s[1]:
        return ""
    return f"sofrada {s[1]} somun yendi, " + ("herkes doydu" if s[2] else "doymadan kalkıldı") + _renk(ot, s)


def _renk(ot, s) -> str:
    if len(s) < 4 or not s[3]:
        return ""
    return "; ekmek esmerdi" + (", ustası arpa kattığını söylüyor" if all(ot.d._acik_karisik(u) for u in s[3]) else "")


def oneri(ot, o: Dict) -> Optional[str]:
    kim = ot._ad(o["veren"])
    metin = {"rusvet": f"{kim} dosya #{o.get('dosya')} kapansın diye {o.get('pul')} pul uzatıyor",
             "hatir": f"{kim} dosya #{o.get('dosya')} için hatırını sayıyor: \"aramızdaki hukuka bakıver\"",
             "tehdit": f"{kim} dosya #{o.get('dosya')} için \"bildiklerimi anlatırım\" diyor",
             "sus_payi": f"{kim} hakkında bildiğini söylememek için {o.get('pul')} pul istiyor"}.get(o["tur"])
    return metin and f"Gizli teklif #{o['no']}: {metin} — kabul {o['no']} ya da reddet {o['no']}"


def ustalar(ot, bilgiler, kaynak: Dict[str, str]) -> List[str]:
    """Tartı bilgisi ustaya göre toplanır: her gün için bir söz, kendi gördüğü söylentiden önce gelir."""
    sira = {"kendi": 0, "gordu": 1}
    gunler: Dict[int, Dict[int, tuple]] = {}
    for b in bilgiler:
        if b.konu not in ("hafif", "tarti", "tartisi_dogru"):
            continue
        p = [int(x) for x in str(b.deger).split(":")]
        ne = "doğru" if b.konu == "tartisi_dogru" else (yuzde(p[2]) if len(p) > 2 and p[2] else "hafif")
        yeni = (sira.get(b.kaynak, len(sira)), "tarttırdın" if b.konu == "tarti" else kaynak[b.kaynak], ne)
        g = gunler.setdefault(p[0], {})
        g[p[1]] = min(g.get(p[1], yeni), yeni)
    return [f"{tamlayan(ot._ad(u))} somunu: " + ", ".join(f"{g + 1}. gün {ne} ({k})" for g, (_, k, ne) in sorted(v.items())[-3:])
            for u, v in gunler.items()]


def bilgi(ot, b, kaynak: str) -> Optional[str]:
    if b.konu in ("bos_dukkan", "hafif", "tarti", "tartisi_dogru"):
        return ""   # ekranda kendi bölümünde ya da ustaya göre toplu durur (ustalar)
    if b.konu != "rusvet":
        return None
    p = [int(x) for x in str(b.deger).split(":")]
    return f"{ot._ad(p[1])}, {ot._ad(p[0])} ile dosya #{p[2]} için para alıp verdi ({kaynak})"


# ── kayıt cümleleri: (eylem, sonuç) → k'dan cümle ──
def kayit(ot, k: Dict) -> Optional[str]:
    kim = lambda a: ot._ad(k[a]) if isinstance(k.get(a), int) else "biri"
    e, s, no, neden = k["e"], k["sonuc"], k.get("dosya"), k.get("neden", "")
    from .oturum import _mal
    if s == "olmadi" and (e in EYLEM or e in ("kabul",)):
        return f"{EYLEM.get(e, e)}: olmadı ({neden})"
    tur = TUR_ADI.get(k.get("tur"), k.get("tur"))
    teklif = {"rusvet": "para", "hatir": "hatır", "tehdit": "tehdit", "sus_payi": "sus payı"}.get(k.get("tur"))
    if e == "gez" and s == "gezdi":
        satan = "; ".join(f"{ot._ad(a)} {_mal(b)} {c} pul" for a, b, c in k["tezgahlar"]) or "açık tezgâh yoktu"
        return f"{YERI.get(k['yer'], k['yer'])} gezdin: {satan}" + (
            "; kapalı fırınlar: " + ", ".join(ot._ad(x) for x in k["kapali"]) if k["kapali"] else "")
    if e == "teftis":
        olcu = f"terazide {yuzde(k['olcu'])}" if k.get("olcu") is not None else (
            f"tezgâhı kapalıydı, depoda {k['un']} ölçü un vardı" if k.get("un") is not None else (f"unu {k['un_fiyat']} pula veriyor" if k.get("un_fiyat") else "tartılacak mal yoktu")) + (", ekmeği esmerdi" if k.get("esmer") else "")
        return f"{kim('hedef')} teftiş edildi: {olcu}" + ("; dosya açıldı" if s == "bulgu" else "")
    if (e, s) == ("gozcu", "anlatti"):
        satir = [f"{ot._ad(a)}: " + ("bakamadım" if f is None else f"{f} pul" + (f", terazide {yuzde(o)}" if o is not None else "")
                                     + (", ekmeği esmer" if esmer else "")) for a, f, o, esmer in k["gordu"]]
        return f"gözcün {kim('muhatap')} {YER_ADI.get(k['yer'], k['yer'])} için anlattı: " + ("; ".join(satir) or "açık dükkân görmedim")
    if (e, s) == ("sor", "anlatti") or (e, s) == ("kulak_ver", "duydu") and k.get("konu") in ("hafif", "rusvet"):
        a = "muhatap" if e == "sor" else "kimden"
        p = [int(x) for x in str(k["deger"]).split(":")]
        ne = (f"{tamlayan(ot._ad(p[0]))} somunu {p[1] + 1}. gün hafif geldi" if k["konu"] == "hafif"
              else f"{ot._ad(p[1])}, {yonelme(ot._ad(p[0]))} dosya kapansın diye para verdi")
        kaynak = {"gordu": "gözümle gördüm", "kendi": "gözümle gördüm"}.get(k.get("kaynak"), "ben de duydum")
        return f"{kim(a)} anlattı: \"{ne}\"" + (f" ({kaynak})" if e == "sor" else "")
    return {
        ("fiyat", "kondu"): f"fiyatını koydun: {_mal(k.get('mal'))} {k.get('pul')} pul",
        ("fiyat", "olagan"): "fiyatı olağan düzene bıraktın",
        ("gramaj", "kondu"): f"somunu ölçülünün {iyelik(yuzde(k.get('binde', 0)))} ağırlıkta kestin",
        ("karistir", "kondu"): f"ununa {yuzde(k.get('binde', 0))} arpa katıyorsun" + (", müşteriye söylüyorsun" if k.get("acik") else ""),
        ("karistir", "olagan"): "has undan pişiriyorsun",
        ("bildir", "yazdi"): f"gördüğün fiyatları kadıya yazdın (#{k.get('no')})",
        ("narh", "ilan_etti"): f"narh ilan ettin: ekmek en çok {k.get('ekmek')}, un en çok {k.get('un')} pul",
        ("narh", "kaldirdi"): "narhı kaldırdın",
        ("gozcu", "gonderdi"): f"{kim('muhatap')} bugün {YER_ADI.get(k.get('yer'), '')} için gözcün",
        ("gozcu", "bulamadi"): f"{kim('muhatap')} yanında değildi, gözcü tutamadın",
        ("dosya", "uzlastir"): f"dosya #{no}: uzlaştınız, şikâyetçiye {k.get('pul')} pul ödedin",
        ("gramaj", "olagan"): "gramajı olağan düzene bıraktın",
        ("un_al", "aldi"): f"{k.get('adet')} ölçü un aldın (istediğin {k.get('istenen')}); depoda {k.get('depo')} oldu",
        ("un_al", "olagan"): "un alımını olağan düzene bıraktın", ("odun_al", "olagan"): "odunu olağan düzene bıraktın",
        ("pisir", "olagan"): "pişirmeyi olağan düzene bıraktın", ("eve_ayir", "olagan"): "eve ayırmayı olağan düzene bıraktın",
        ("firin", "yakmadi"): f"fırını yakmadın; depoda {k.get('un')} ölçü un duruyor",
        ("firin", "un_bozuldu"): f"depoda {k.get('adet')} ölçü un bozuldu, atıldı",
        ("devral", "aldi"): f"{DUKKAN_ADI.get(k.get('tur'))} senin oldu" + (f", {kim('muhatap')} ustaya {k['pul']} pul devir bedeli verdin" if k.get("pul") else "")
                            + "; yarın sabahtan itibaren kararlar sende",
        ("devral", "devredildi"): f"dükkânını {kim('muhatap')} tuttu, {k.get('pul')} pul devir bedeli aldın",
        ("dukkan_birak", "birakti"): f"{DUKKAN_ADI.get(k.get('tur'))} işini bıraktın; dükkân boş, isteyen tutabilir",
        ("tart", "tartti"): f"{kim('hedef')} tezgâhından bir {_mal(k.get('mal'))} tarttırdın: ölçülünün {iyelik(yuzde(k.get('olcu', 0)))}" + (", rengi esmer" if k.get("esmer") else ""),
        ("sor", "bilmiyor"): f"{kim('muhatap')}: \"bir şey bilmiyorum\" dedi", ("sor", "bulamadi"): f"{kim('muhatap')} orada değildi, soramadın",
        ("sikayet", "yazdirdi"): f"{kim('hedef')} hakkında şikâyetini yazdırdın ({TUR_ADI.get(k.get('sebep'))}), "
                                 + {"muhtesip": "muhtesibe gidecek", "temsilci": "sultanın temsilcisine gidecek",
                                    "sultan": "dilekçen yola çıktı"}.get(k.get("merci"), ""),
        ("sikayet", "zaten"): f"{kim('hedef')} hakkında aynı şikâyeti yakında yazdırmıştın",
        ("cevap", "verdi"): f"dosya #{no} için cevabın: {k.get('cevap')}", ("itiraz", "etti"): f"dosya #{no} için kadıya itiraz ettin",
        ("dosya", "acildi"): f"hakkında dosya #{no} açıldı ({tur})", ("dosya", "birak"): f"dosya #{no} kapandı",
        ("dosya", "ogut"): f"dosya #{no}: muhtesip öğüt verip kapattı", ("dosya", "uyari"): f"dosya #{no}: uyarıldın ({tur})",
        ("dosya", "ceza"): f"dosya #{no}: {k.get('pul')} pul ceza kesildi ({tur}), para emanete girdi",
        ("dosya", "dustu"): f"dosya #{no} sonuçsuz düştü", ("dosya", "iade"): f"şikâyetin haklı çıktı: zararın {k.get('pul')} pul sana ödendi",
        ("dosya", "bozuldu"): f"dosya #{no}: kadı cezayı bozdu, {k.get('pul')} pul geri geldi",
        ("dosya", "onaylandi"): f"dosya #{no}: kadı cezayı onayladı",
        **({("oneri", "yapti"): f"{kim('muhatap')} kişisine gizlice teklif ettin ({teklif}, #{k.get('no')})"} if teklif else {}),
        ("teklif", "kabul_edildi"): f"{kim('muhatap')} teklifini kabul etti ({teklif})",
        ("teklif", "reddedildi"): f"{kim('muhatap')} teklifini geri çevirdi ({teklif})",
        ("reddet", "etti"): f"{kim('muhatap')} teklifini geri çevirdin",
        ("hukum", "verdi"): f"dosya #{no}, {kim('hedef')}: hükmün {HUKUM_ADI.get(k.get('karar'))}" + (f", {k.get('pul')} pul" if k.get("pul") else ""),
        ("hukmet", "verdi"): f"dosya #{no}, {kim('hedef')}: cezayı {'bozdun' if k.get('karar') == 'boz' else 'onayladın'}",
        ("sucla", "acti"): f"{kim('hedef')} hakkında dosya #{no} açtın (tanık: {k.get('tanik')})",
        ("duzen", "yazdi"): f"düzenine yazdın: {k.get('gun_no')}. gün {YER_ADI.get(k.get('yer'), 'boş')}",
        ("beyan", "yazdi"): "deftere pazarı gezdiğini yazdın",
        ("makam", "atandi"): f"{MAKAM_ADI.get(k.get('makam'))} makamına getirildin", ("makam", "ovgu"): "hizmetin övüldü",
        ("makam", "sorusturma"): "sultanın görevlisi şehre geldi, hükümlerini soruşturuyor", ("makam", "aklandi"): "soruşturma bitti, aklandın",
        ("arz", "asilsiz"): "sultana yazdığın dilekçe asılsız bulundu", ("sofra", "doymadi"): "",
        **{("makam", b): f"{m} ({KUSUR_ADI.get(k.get('kusur'))})" for b, m in BASAMAK.items()},
    }.get((e, s))


EYLEM = {"fiyat": "fiyat", "gramaj": "gramaj", "un_al": "un al", "odun_al": "odun al", "karistir": "karıştır", "bildir": "bildir", "gozcu": "gözcü", "narh": "narh", "pisir": "pişir", "eve_ayir": "eve ayır",
         "devral": "devral", "dukkan_birak": "dükkânı bırak", "tart": "tart", "sor": "sor", "sikayet": "şikâyet", "cevap": "cevap", "itiraz": "itiraz", "teklif": "teklif",
         "reddet": "reddet", "duzen": "düzen", "gez": "gez", "teftis": "teftiş", "sucla": "suçla", "hukum": "hüküm",
         "beyan": "beyan", "hukmet": "hükmet"}
assert MAKAM_EYLEMLERI <= set(EYLEM)
