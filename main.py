"""Çağ 1204–1304 · sunucu. Evvel düzeni: FastAPI, Vite ile derlenmiş React `static/` altından sunulur."""
import pathlib

from typing import Optional

from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

from cekirdek import Dunya, pul_to_g
from arayuz import sunucu

app = FastAPI(title="Çağ 1204–1304")
KOK = pathlib.Path(__file__).parent


@app.get("/api/saglik")
def saglik():
    return {"durum": "ayakta", "dilim": 1}


@app.get("/api/dunya/ozet")
def dunya_ozet(tohum: int = 1211, gun: int = 60):
    if not (1 <= gun <= 365):
        raise HTTPException(400, "gün 1–365 arası olmalı")
    d = Dunya(tohum)
    d.calistir(gun)
    o = d.ozet()
    return {
        "tohum": tohum, "gun": o["gun"], "iz": d.ozet_izi(), "sapma_pul": o["sapma"],
        "aclik_hane": sum(1 for a in o["aclik"] if a > 0), "haksiz_aclik": d.haksiz_aclik(),
        "haneler": [{"ad": h.ad, "tur": h.tur, "kese_G": pul_to_g(d.defter.bakiye[h.hesap])} for h in d.haneler],
    }


# ── K-0028: Kayseri'de Bir Hafta, ortak dünya ──
@app.get("/hafta")
def hafta_sayfasi():
    return FileResponse(KOK / "arayuz" / "hafta.html")


@app.post("/api/hafta/yeni")
def hafta_yeni(tohum: int = 1211):
    return sunucu.oyun_kur(tohum)


@app.get("/api/hafta/{oyun}")
def hafta_durum(oyun: str):
    s = sunucu.durum(oyun)
    if s is None:
        raise HTTPException(404, "oyun yok")
    return s


@app.post("/api/hafta/{oyun}/{anahtar}")
def hafta_plan(oyun: str, anahtar: str, komutlar: str = Body(..., embed=True)):
    s = sunucu.plan_yolla(oyun, anahtar, komutlar)
    if s is None:
        raise HTTPException(404, "oyun ya da anahtar yok")
    return s


@app.post("/api/hafta/{oyun}/baslat/oyun")
def hafta_baslat(oyun: str, kurucu: str):
    if not sunucu.baslat(oyun, kurucu):
        raise HTTPException(403, "oyun yok ya da kurucu anahtarı yanlış")
    return sunucu.durum(oyun)


@app.post("/api/hafta/{oyun}/zorla/gun")
def hafta_zorla(oyun: str, kurucu: str):
    if not sunucu.gunu_zorla(oyun, kurucu):
        raise HTTPException(403, "oyun yok ya da kurucu anahtarı yanlış")
    return sunucu.durum(oyun)


@app.get("/h/{oyun}/{anahtar}", response_class=PlainTextResponse)
def hafta_metin(oyun: str, anahtar: str, k: str = "", g: Optional[int] = None):
    """Yalnız GET ile oynamak için: k boşsa ekran, doluysa plan (komutlar ';' ile). g (gün) zorunlu: aynı adres
    ikinci kez açılırsa ertesi günün planı sayılmasın."""
    if k:
        if g is None:
            raise HTTPException(400, "plan için gün de gerekli: ?g=<gün>&k=<komutlar>")
        s = sunucu.plan_yolla(oyun, anahtar, k, g)
        if s is None:
            raise HTTPException(404, "oyun ya da anahtar yok")
        hatali = any(not h.startswith("uyarı") for h in s["hatalar"])
        bas = ("Plan ALINMADI: hatalı satırları düzeltip yeniden yolla.\n\n" if hatali else
               "Gün işledi.\n\n" if s["gun_isledi"] else "Plan alındı; öbür oyuncular bekleniyor.\n\n")
        return ("\n".join(s["hatalar"]) + "\n\n" if s["hatalar"] else "") + bas + s["ekran"]
    e = sunucu.ekran(oyun, anahtar)
    if e is None:
        raise HTTPException(404, "oyun ya da anahtar yok")
    return e


@app.get("/prototip")
def prototip():
    return FileResponse(KOK / "prototip" / "index.html")


if (KOK / "static").exists():
    app.mount("/", StaticFiles(directory=KOK / "static", html=True), name="static")
