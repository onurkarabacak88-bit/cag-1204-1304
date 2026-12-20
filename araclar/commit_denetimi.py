"""CI: S1 ve S6. Kullanım: python araclar/commit_denetimi.py <eski_sha> <yeni_sha>

· cekirdek/, motorlar/, anlatim/ ya da KURALLAR.md'ye dokunan her commit mesajı var olan bir karar numarası (K-0001) taşır.
· prototip/'e dokunan her commit mesajı [prototip-hata] etiketini taşır.
"""
import pathlib
import re
import subprocess
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
KORUNAN = ("cekirdek/", "motorlar/", "anlatim/", "KURALLAR.md", "esikler.toml")


def git(*a):
    return subprocess.run(["git", *a], cwd=KOK, capture_output=True, text=True, check=True).stdout


def main(eski, yeni):
    if not eski or set(eski) == {"0"}:
        aralik = [yeni]
    else:
        aralik = git("rev-list", f"{eski}..{yeni}").split()
    hatalar = []
    for sha in aralik:
        mesaj = git("log", "-1", "--format=%B", sha)
        dosyalar = git("show", "--name-only", "--format=", sha).split()
        if any(f.startswith(KORUNAN) for f in dosyalar):
            numaralar = re.findall(r"K-\d{4}", mesaj)
            if not numaralar:
                hatalar.append(f"{sha[:7]}: korunan alana dokunuyor ama mesajda karar numarası yok (S1)")
            for n in numaralar:
                if not list((KOK / "kararlar").glob(f"{n}-*.md")):
                    hatalar.append(f"{sha[:7]}: {n} karar dosyası yok (S1)")
        if any(f.startswith("prototip/") for f in dosyalar) and "[prototip-hata]" not in mesaj:
            hatalar.append(f"{sha[:7]}: prototip donmuş; yalnız [prototip-hata] etiketiyle değişir (S6)")
    # O5: test sayısı azalamaz (azalıyorsa karar gerekir)
    def test_sayisi(ref):
        try:
            dosyalar = git("ls-tree", "-r", "--name-only", ref, "testler").split()
        except subprocess.CalledProcessError:
            return 0
        return sum(git("show", f"{ref}:{f}").count("\ndef test_") for f in dosyalar if f.endswith(".py"))
    if aralik and eski and set(eski) != {"0"}:
        once, sonra = test_sayisi(eski), test_sayisi(yeni)
        if sonra < once and not any(re.search(r"K-\d{4}", git("log", "-1", "--format=%B", s)) for s in aralik):
            hatalar.append(f"test sayısı {once} → {sonra} azaldı ve karar numarası yok (O5)")
    for h in hatalar:
        print("KURAL İHLALİ:", h)
    print(f"{len(aralik)} commit denetlendi, {len(hatalar)} ihlal.")
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "", sys.argv[2] if len(sys.argv) > 2 else "HEAD"))
