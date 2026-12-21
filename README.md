# Çağ 1204–1304

Kayseri, Temmuz 1211'den başlayan tarihî yaşam ve ticaret simülasyonu. Gerçek tarih sabittir; oyuncu menüden
değil dünyadan öğrenir; her bot, ileride bir oyuncunun oturabileceği bir koltuktur.

Evvel ile aynı altyapı: FastAPI + Vite/React, Railway'de Dockerfile ile.

## Kayseri'de Bir Hafta (K-0028): yeni çekirdekle oyna

`/hafta` adresinde **Yeni oyun kur** düğmesi sekiz hayatın bağlantısını verir: Hamal Hasan, Saraç Vartan, Köylü İlyas,
Dul Hatice, Fırıncı Yusuf, Değirmenci Yakub, Tüccar Meryem, Debbağ Mihran. Her bağlantı bir oturumdur; aynı dünyada
herkes kendi hanesini görür. Her gün planını yazarsın (`git çarşı; tezgah aç; öde 3; ekmek al; rutin`). Katılan herkes
planını yollayınca gün işler. Katılmayan hayatları botlar aynı kurallarla yaşatır.

Yalnız metinle oynamak için (web okuyabilen yapay zekâlar): `GET /h/<oyun>/<anahtar>` ekranı verir,
`GET /h/<oyun>/<anahtar>?k=git çarşı;ekmek al` planı yollar. Komutlar için plana `yardım` yaz.

## Klasörler

- `cekirdek/` · yeni motor (saat, defter, dünya, hayat mekanizmaları, katalog). Arayüzü tanımaz.
- `arayuz/` · metin oturumu ve ortak dünya sunucusu (K-0028). Çekirdeği okur, değiştirmez.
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

## Prototipin bilinen hataları (S6: donmuş, düzeltilmiyor; yeni çekirdekte testle kapanıyor)

- Kuşatma dışında her gün kaynağı yazılmayan yaklaşık +0,15 G (G8).
- Ortaklık + hacir: borç ortağın sermayesinden ödenince üstü oyuncuya kalıyor (M3, parti sahipliği).
- Görünen fiyat ile istenen fiyat arasında yuvarlama farkı; para yetmezse hiç satılmaması (G9).
- Attar olduktan sonra "dükkân günü" eski tabakhaneye gidiyor (planlayıcı, dilim 2).
- Kapılar kapanınca sur dışındaki oyuncunun engelsiz eve dönmesi; pazarda olmayandan alım (G10).
- Doğrudan mağdurun failden habersiz davranması (G7).
- Zindan (3–7 gün) ortak dünya saatiyle birleşince oyuncu gerçek zamanda saatlerce kilitli kalıyor: 8–31. günler kriz günü, her biri yaklaşık 10 saat. Geçici çare: "Ortak dünya saati" kutusunu kapatmak. Yeni çekirdekte kapalı kalınan günler özetle geçmeli (tasarımcı gözlemi, 24 Temmuz 1211).
