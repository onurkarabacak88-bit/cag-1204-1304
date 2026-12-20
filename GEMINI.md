# Bu depoda çalışan yapay zekâlar (Gemini, Google AI Studio) için kurallar

**Önce `KURALLAR.md`'yi oku. O anayasadır; testler ve CI onu zorlar. Bu dosya yalnız özettir.**

- Tasarımcıyla her zaman Türkçe konuş.
- Yama yok, karar var: `cekirdek/`, `motorlar/`, `anlatim/` ya da `KURALLAR.md`'ye dokunan her değişiklik önce
  `kararlar/K-xxxx-*.md` (şablon: `kararlar/SABLON.md`) ister; commit mesajında karar numarası olur.
- Önce test, sonra kod. `python -m pytest -q testler` kırmızıyken hiçbir şey yüklenmez.
- Prototip (`prototip/`) donmuş; yalnız `[prototip-hata]` etiketiyle oyunu kıran hata düzeltilir.
- Deneme serbest ama yalnız `deneme/` içinde.
- Gerçek tarih sabittir. Tasarımcının ve diğer yapay zekâların fikirleri doğru kabul edilmez: mantıklıysa geliştir,
  mantıksızsa itiraz et, itirazı karar dosyasına yaz. Pohpohlama yok.
- Para yalnız `Defter.aktar`, rastgelelik yalnız `Zar`, oyuncuya özel dal yok, anlatım durumu değiştirmez.
- Şifre, anahtar, kimlik bilgisi girme ve depoya koyma.
