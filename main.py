"""Çağ 1204–1304 · sunucu. Evvel düzeni: FastAPI, Vite ile derlenmiş React `static/` altından sunulur."""
import pathlib

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from cekirdek import Dunya, pul_to_g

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


@app.get("/prototip")
def prototip():
    return FileResponse(KOK / "prototip" / "index.html")


if (KOK / "static").exists():
    app.mount("/", StaticFiles(directory=KOK / "static", html=True), name="static")
