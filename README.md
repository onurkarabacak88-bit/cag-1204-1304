# Çağ 1204–1304

Kayseri, Temmuz 1211'den başlayan tarihî yaşam ve ticaret simülasyonu. Gerçek tarih sabittir; oyuncu menüden
değil dünyadan öğrenir; her bot, ileride bir oyuncunun oturabileceği bir koltuktur.

Evvel ile aynı altyapı: FastAPI + Vite/React, Railway'de Dockerfile ile.

## Klasörler

- `cekirdek/` · yeni motor (saat, defter, dünya). Arayüzü tanımaz.
- `testler/` · dilim kapıları (`python -m pytest -q testler`).
- `prototip/index.html` · oynanabilir eski prototip; dilim dilim yeni çekirdeğe taşınıyor. `/prototip` adresinde.
- `src/` · React arayüz (şimdilik çekirdeğin durum ekranı).
- `MIMARI.md` · mimari, yapım sırası, tuzaklar.
- `CLAUDE.md` · bu depoda çalışan yapay zekâlar için kurallar.

## Yerelde çalıştırma

```
pip install -r requirements.txt pytest
python -m pytest -q testler
uvicorn main:app --reload --port 8000
npm install && npm run dev
```

## Railway

Evvel'den ayrı bir servis olarak eklenir: yeni proje → bu depo → Dockerfile ile derlenir. Veritabanı henüz gerekmiyor;
ortak dünya dilimine gelince Postgres eklenecek.
