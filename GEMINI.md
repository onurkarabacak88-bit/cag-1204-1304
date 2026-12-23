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
- Üzerinde uzlaşılan her şeyin durumu `UZLASMALAR.md`'de; yeni bir uzlaşma oraya da yazılır.
- Her sayı `cekirdek/parametreler.py` sicilinde (P1–P6). Kaynak türü dürüst yazılır: tarih, kıyas, ölçüm, tahmin, tasarım.
- Piyasa ya da ekonomi değişikliği 30 günle değil, 10 yıllık koşuyla ve aynı tohumla sakin/kıtlık karşılaştırmasıyla ölçülür.
- Roller (K-0005): Google AI Studio denetçidir. Yapay zekâların verdiği tarihsel künye ve sayılar metin görülmeden kullanılmaz.
- Kaynak merdiveni (K-0035): birincil metin, yoksa ikincil, o da yoksa sisteme uygunluk; etiketi dürüst yazılır.
