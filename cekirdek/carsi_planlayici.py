"""Çarşı düzeninde botun kararları (K-0033). SAF işlevler: yalnız görünümü okur, dünyayı bilmez (S7, G11).

Bot malın gerçek ağırlığını, başkasının sırrını, kimin hile yaptığını OKUYAMAZ; oyuncunun ekranında ne varsa onu bilir.
Bir botun davranışını değiştirmek için yalnız bu dosyaya bakılır.
"""
from __future__ import annotations

from typing import Dict, List

from .eylemler import DOSYA_TURLERI, KADI, MUHTESIP
from .planlayici import acik_turlar


def plan_ekle(plan: List[dict], g: Dict) -> List[dict]:
    """Taban planın boş çarşı turlarına çarşı işlerini yazar. Yazılı işin üstüne yazmaz; sığmayan yarına kalır."""
    c = g.get("carsi")
    if not c:
        return plan
    makam = c["makam"]
    adimlar = kendi_dosyasi(c, g) + teklif_cevabi(c, g)
    if makam and makam["ad"] == MUHTESIP:
        adimlar += muhtesip_gunu(makam, c)
    elif makam and makam["ad"] == KADI:
        adimlar += kadi_gunu(makam)
    else:
        adimlar += musteri(c)
    turlar = [t for t in acik_turlar(g, "carsi") if plan[t]["e"] in ("bekle", "kulak_ver")
              and (makam or g["saatler"][t] > c["is_bitis"])]   # gündelikçi işini bırakıp çarşıya koşmaz
    for t, a in zip(turlar, adimlar):
        plan[t] = a
    return plan


def kendi_dosyasi(c: Dict, g: Dict) -> List[dict]:
    """Hakkında dosya açılan esnaf: huyuna ve kesesine göre rüşvet dener ya da kusurunu kabul eder; delilsiz cezaya itiraz eder."""
    cik = []
    for d in c["dosyalarim"]:
        if d["durum"] == "acik" and not d["cevap"] and not d["teklif"]:
            if c["egri"] and d["delil"] and g["kese"] > c["ceza_birim"] + c["ceza_birim"]:
                cik.append({"e": "teklif", "tur": "rusvet", "hedef": c["muhtesip"], "pul": c["ceza_birim"], "dosya": d["no"]})
            else:
                cik.append({"e": "cevap", "dosya": d["no"], "cevap": "kabul" if d["delil"] else "inkar"})
        elif d["durum"] == "ceza" and not d["delil"]:
            cik.append({"e": "itiraz", "dosya": d["no"]})
        elif d["haksiz"] and not d["arz"] and c["kadi"] is not None:
            cik.append({"e": "sikayet", "hedef": c["kadi"], "sebep": "haksizlik", "dosya": d["no"]})
    return cik


def teklif_cevabi(c: Dict, g: Dict) -> List[dict]:
    """Gelen gizli teklif: eğri huylu alır, doğru olan geri çevirir; hatır yalnız sözünü tutmuş tanıdığa işler."""
    cik = []
    for o in g.get("oneriler", []):
        if o["tur"] == "rusvet":
            al = c["egri"]
        elif o["tur"] == "hatir":
            al = o["veren"] in c["dostlar"]
        elif o["tur"] == "sus_payi":
            al = c["egri"] and o["pul"] <= c["ceza_birim"] and g["kese"] >= o["pul"]
        else:
            continue
        cik.append({"e": "kabul" if al else "reddet", "oneri": o["no"]})
    return cik


def muhtesip_gunu(m: Dict, c: Dict) -> List[dict]:
    """Önce açık dosyalar, sonra pazar; teftişte önce şikâyet edilen, sonra en uzun süredir bakılmayan dükkân."""
    cik = [{"e": "hukum", "dosya": d["no"], **hukum_sec(d, c)} for d in m["dosyalar"] if d["hukme_hazir"]]
    sikayetli = [s["hedef"] for s in m["sikayetler"] if s["sebep"] in DOSYA_TURLERI and s["asilsiz"] <= 1]
    if not (m["gezi_gunu"] or sikayetli):
        return cik
    cik.append({"e": "gez", "yer": m["pazar"]})
    acik = {d["sanik"] for d in m["dosyalar"]}
    sira = sikayetli + ([x for x, _ in sorted(m["dukkanlar"], key=lambda a: (a[1], a[0]))] if m["gezi_gunu"] else [])
    hedefler = [x for x in dict.fromkeys(sira) if x not in acik]
    return cik + [{"e": "teftis", "hedef": x} for x in hedefler[:m["teftis_gunluk"]]]


def hukum_sec(d: Dict, c: Dict) -> Dict:
    """İlk kusura ve kaza sayılacak küçük eksiğe uyarı, tekrarına ceza; reddedilmiş rüşvet teklifi doğrudan ceza ister. Delil yoksa bırakır."""
    if d["goz_yumuldu"] or not d["delil"]:
        return {"karar": "birak"}
    agir = d["sabika"] + (1 if d["teklif_reddedildi"] else 0)
    if not agir or (d["tur"] == "gramaj" and d["hafif_eksik"]):
        return {"karar": "uyari"}
    return {"karar": "ceza", "pul": min(c["ceza_ust"], c["ceza_birim"] * agir)}


def kadi_gunu(m: Dict) -> List[dict]:
    """Kadı yalnız dosyadaki delile bakar: güçlü delil varsa onaylar, yoksa bozar."""
    return [{"e": "hukmet", "dosya": d["no"], "karar": "onayla" if d["delil"] else "boz"}
            for d in m["dosyalar"][:m["kadi_gunluk"]]]


def musteri(c: Dict) -> List[dict]:
    """Sofrası birkaç kez yetmeyen ya da söz duyan hane ekmeğini tarttırır; eksik bulursa adıyla şikâyet eder."""
    cik = []
    e = c["ekmekci"]
    if e is not None and e not in c["taze_tarti"] and (c["doymadi"] >= c["supheli"] or e in c["duyulan"]):
        cik.append({"e": "tart", "hedef": e})
    for usta, eksik in c["taze_tarti"].items():
        if eksik and usta not in c["sikayetim"] and c["muhtesip"] is not None:
            cik.append({"e": "sikayet", "hedef": usta, "sebep": "gramaj"})
    if c["gordugu_rusvet"] and not c["egri"] and c["muhtesip"] is not None and c["muhtesip"] not in c["sikayetim"]:
        cik.append({"e": "sikayet", "hedef": c["muhtesip"], "sebep": "rusvet"})
    return cik


def bot_gramaji(egri: bool, eriyor: bool, korkuyor: bool, olculu: int, hafif: int) -> int:
    """Usta ancak üç şey bir araya gelince hafif keser: huyu, sıkışan kesesi ve yakın zamanda yakalanmamış olması."""
    return hafif if egri and eriyor and not korkuyor else olculu


def gezi_gunu(gun: int, bosluk: int, sans: float) -> bool:
    """Bot muhtesibin alışkanlığı: her `bosluk` günde bir dinlenir, ama hangi gün olacağı arada kayar (gözleyen öğrenir, ezberleyemez)."""
    return int(sans * bosluk) != gun % bosluk
