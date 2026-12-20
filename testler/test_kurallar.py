"""KURALLAR.md'nin denetimleri. Bir kuralın testi yoksa o kural yoktur."""
import ast
import pathlib
import re
import subprocess
import sys

import pytest

KOK = pathlib.Path(__file__).resolve().parent.parent
CEKIRDEK = KOK / "cekirdek"
MOTORLAR = KOK / "motorlar"
YASAKLI = {"random", "time", "uuid", "secrets", "socket", "subprocess", "urllib", "http", "requests"}


def py_dosyalari(*klasorler):
    for k in klasorler:
        if k.exists():
            yield from sorted(k.rglob("*.py"))


def importlar(p):
    agac = ast.parse(p.read_text(encoding="utf-8"))
    for d in ast.walk(agac):
        if isinstance(d, ast.Import):
            for a in d.names:
                yield a.name.split(".")[0], 0, d
        elif isinstance(d, ast.ImportFrom):
            yield (d.module or "").split(".")[0], d.level, d


# M1
def test_cekirdek_bagimliligi():
    std = set(sys.stdlib_module_names) | {"__future__"}
    for p in py_dosyalari(CEKIRDEK):
        for ad, seviye, _ in importlar(p):
            if seviye > 0 or ad == "cekirdek":
                continue
            assert ad in std, f"{p.name}: çekirdek '{ad}' import ediyor (M1)"


# M4
def test_yasakli_modul_yok():
    for p in py_dosyalari(CEKIRDEK, MOTORLAR):
        for ad, _, _ in importlar(p):
            assert ad not in YASAKLI, f"{p.relative_to(KOK)}: '{ad}' yasak; Zar/Saat kullan (M4)"
        metin = p.read_text(encoding="utf-8")
        assert not re.search(r"\b(datetime|date)\.(now|today)\(", metin), f"{p.name}: gerçek saat okunuyor (M4)"
        assert not re.search(r"(?<![\w.])open\(|os\.environ|os\.getenv", metin), f"{p.name}: dosya ya da ortam okuyor (M1)"


# M3
def test_bakiye_yalniz_defterde():
    for p in py_dosyalari(CEKIRDEK, MOTORLAR, KOK / "anlatim"):
        if p.name == "defter.py":
            continue
        agac = ast.parse(p.read_text(encoding="utf-8"))
        for d in ast.walk(agac):
            hedefler = []
            if isinstance(d, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                hedefler = d.targets if isinstance(d, ast.Assign) else [d.target]
            for h in hedefler:
                assert "bakiye" not in ast.unparse(h), f"{p.name}:{d.lineno} bakiye defter dışında yazılıyor (M3)"


# M2
def test_motor_ic_cagri_yok():
    for p in py_dosyalari(MOTORLAR):
        kendi = p.parent.name
        for ad, _, d in importlar(p):
            if isinstance(d, ast.ImportFrom) and d.module and d.module.startswith("motorlar."):
                hedef = d.module.split(".")[1]
                if hedef != kendi:
                    for a in d.names:
                        assert not a.name.startswith("_"), f"{p.name}: başka motorun iç işlevi '{a.name}' (M2)"


# M5
def test_oyuncu_ozel_dal_yok():
    for p in py_dosyalari(CEKIRDEK, MOTORLAR):
        agac = ast.parse(p.read_text(encoding="utf-8"))
        belge = {id(d.body[0].value) for d in ast.walk(agac)
                 if isinstance(d, (ast.Module, ast.FunctionDef, ast.ClassDef)) and d.body
                 and isinstance(d.body[0], ast.Expr) and isinstance(getattr(d.body[0], "value", None), ast.Constant)}
        satirlar = p.read_text(encoding="utf-8").splitlines()
        for i, s in enumerate(satirlar, 1):
            kod = s.split("#")[0]
            if "oyuncu" in kod and '"""' not in s and "# niyet-kaynagi" not in s and not s.strip().startswith(("#", '"', "'")):
                pytest.fail(f"{p.name}:{i} oyuncuya özel kod; yalnız niyet kaynağı olabilir (M5): {s.strip()}")


# M7
def test_motor_dort_parca():
    if not MOTORLAR.exists():
        return
    for k in sorted(x for x in MOTORLAR.iterdir() if x.is_dir() and not x.name.startswith("_")):
        assert (k / "KURAL.md").exists(), f"{k.name}: KURAL.md yok (M7)"
        assert list(k.glob("veri.*")), f"{k.name}: veri tablosu yok (M7)"
        assert list(k.glob("test_*.py")) or list((KOK / "testler").glob(f"test_{k.name}*.py")), f"{k.name}: test yok (M7)"
        assert (k / "olcum.py").exists(), f"{k.name}: olcum.py yok (M7)"


# S5
def test_deneme_izole():
    for p in py_dosyalari(CEKIRDEK, MOTORLAR, KOK / "anlatim", KOK / "testler"):
        for ad, _, _ in importlar(p):
            assert ad != "deneme", f"{p.relative_to(KOK)}: deneme/ import edilemez (S5)"
    for p in [KOK / "main.py"]:
        assert "deneme" not in "".join(a for a, _, _ in importlar(p)), "main.py deneme/ import ediyor (S5)"
    assert "deneme" not in (KOK / "Dockerfile").read_text(), "deneme/ yayına kopyalanıyor (S5)"


# S2, S3
GEREKLI = ["## Sorun", "## Seçenekler", "## Karar", "## Neden", "## Ölçüt", "## İtirazlar"]


def karar_dosyalari():
    return sorted((KOK / "kararlar").glob("K-[0-9][0-9][0-9][0-9]-*.md"))


def test_karar_dosyalari_tam():
    dosyalar = karar_dosyalari()
    assert dosyalar, "en az bir karar dosyası olmalı"
    for p in dosyalar:
        m = p.read_text(encoding="utf-8")
        for g in GEREKLI:
            assert g in m, f"{p.name}: '{g}' bölümü yok (S2)"
        itiraz = m.split("## İtirazlar", 1)[1].strip()
        assert len(itiraz) > 40, f"{p.name}: itiraz bölümü boş (S2, Y4)"


def test_karar_olcutleri_var():
    testler = "\n".join(p.read_text(encoding="utf-8") for p in (KOK / "testler").glob("test_*.py"))
    for p in karar_dosyalari():
        olcut = p.read_text(encoding="utf-8").split("## Ölçüt", 1)[1].split("## ", 1)[0]
        adlar = re.findall(r"`(test_[a-z0-9_]+)`", olcut)
        assert adlar or "beklemede" in olcut, f"{p.name}: ölçüt bir test adı vermiyor (S3)"
        for a in adlar:
            assert f"def {a}(" in testler, f"{p.name}: ölçütteki {a} testi yok (S3)"


# G5
def test_rep_yok():
    for p in py_dosyalari(CEKIRDEK, MOTORLAR):
        assert not re.search(r"\.rep\b", p.read_text(encoding="utf-8")), f"{p.name}: tek itibar sayısı (G5)"


# Y5
GIZLI = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
         r"postgres(ql)?://[^\s:]+:[^\s@]+@"]


def test_gizli_bilgi_yok():
    try:
        dosyalar = subprocess.run(["git", "ls-files"], cwd=KOK, capture_output=True, text=True, check=True).stdout.split()
    except Exception:  # noqa: BLE001
        pytest.skip("git yok")
    for f in dosyalar:
        p = KOK / f
        if not p.is_file() or p.suffix in {".png", ".jpg", ".lock"} or p.name == "package-lock.json":
            continue
        metin = p.read_text(encoding="utf-8", errors="ignore")
        for desen in GIZLI:
            assert not re.search(desen, metin), f"{f}: gizli bilgiye benzeyen içerik (Y5)"


# Kuralların hepsinin bir denetimi var mı?
def test_her_kuralin_denetimi_var():
    kurallar = (KOK / "KURALLAR.md").read_text(encoding="utf-8")
    numaralar = re.findall(r"^\| ([SMGOYDE]\d+) \|", kurallar, re.M)
    assert len(numaralar) >= 25
    for satir in kurallar.splitlines():
        if re.match(r"^\| [SMGOYDE]\d+ \|", satir):
            assert satir.rstrip().endswith("|") and len(satir.split("|")[-2].strip()) > 3, f"denetimi yazılmamış kural: {satir[:40]}"
