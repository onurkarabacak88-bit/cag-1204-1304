"""Testler alana göre çağrılır (K-0038): `python -m pytest -m carsi testler`. Alanı yazılmamış dosya kabul edilmez."""
import pathlib

import pytest

ALANLAR = {
    "carsi": ("test_k0032_firinci", "test_k0033_carsi_duzeni", "test_k0036_dukkan_devri", "test_k0037_muhtesip_tamam"),
    "ekonomi": ("test_k0009_bekleyen", "test_k0014_bekleyen", "test_k0015_bekleyen", "test_k0038_kazanc"),
    "para_mal": ("test_k0006", "test_mal_defteri"),
    "hayat": ("test_dilim2", "test_dilim2_bekleyen", "test_k0010", "test_k0025_codex", "test_k0025_kisi_hane",
              "test_k0026_bekleyen", "test_k0028_bekleyen", "test_k0029_k0030_bekleyen"),
    "arayuz": ("test_arayuz_canli", "test_k0031_sessiz_basarisizlik_yok", "test_turkce"),
    "cekirdek": ("test_dilim1", "test_k0002", "test_k0008", "test_k0016_bekleyen", "test_kurallar"),
}
ALANI = {dosya: alan for alan, dosyalar in ALANLAR.items() for dosya in dosyalar}


def pytest_configure(config):
    for alan in ALANLAR:
        config.addinivalue_line("markers", f"{alan}: {alan} alanının testleri")


def pytest_collection_modifyitems(items):
    for t in items:
        ad = pathlib.Path(str(t.fspath)).stem
        if ad not in ALANI:
            raise pytest.UsageError(f"{ad}: alanı yok; testler/conftest.py ALANLAR tablosuna yaz")
        t.add_marker(getattr(pytest.mark, ALANI[ad]))
