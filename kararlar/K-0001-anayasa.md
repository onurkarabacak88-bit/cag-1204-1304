# K-0001 · Yama yerine anayasa: sert, denetlenen kurallar

Tarih: 2026-12-20 · Durum: kabul

## Sorun
Prototip 220 KB'lık tek bir dosyada, her istek bir yama olarak eklendi. Sonuç: Fable 15. günde, Codex
10. günde sıkıldı; aynı kişi iki ayrı kod yolundan çelişen cümleler kuruyor ("selam vermiyor" diyip ertesi gün
sıcak tanışıyor); kesede para varken açlık; "çavuş adam topluyor" yazarken iş yok; çocuk yokken "küçükler".
Kurallar yalnız sohbette duruyordu ve unutuluyordu.

## Seçenekler
1. Prototipi yamalamaya devam etmek. Hızlı ama her yama yeni çelişki üretiyor; denetlenemez.
2. Kuralları yalnız bir belgeye yazmak. Okunur ama unutulur; hiçbir şey zorlamaz.
3. Kuralları koda bağlamak: her kural bir test ya da CI adımı; testler kırmızıyken ana dala giriş ve yayın yok;
   kuralı değiştirmek de bir karar dosyası ister.

## Karar
Seçenek 3. `KURALLAR.md` anayasadır; `testler/test_kurallar.py` ve `araclar/commit_denetimi.py` onu zorlar;
GitHub Actions her yüklemede çalışır; Railway "Wait for CI" ile yalnız yeşil sürümü yayına alır.
Prototip donar (S6); yeni her şey yeni çekirdekte yapılır.

## Neden
Tasarımcının isteği: "kurallarımız sert olmalı ki oyun saçma sapan ve denetlenmesi zor halde olmasın."
Hangi yapay zekâ yazarsa yazsın aynı kapılardan geçmesi, yapay zekâların birbirini ve tasarımcıyı pohpohlamasını
da anlamsızlaştırır: kod ya kapıdan geçer ya geçmez.

## Ölçüt
- `test_cekirdek_bagimliligi`, `test_yasakli_modul_yok`, `test_bakiye_yalniz_defterde`, `test_oyuncu_ozel_dal_yok`,
  `test_karar_dosyalari_tam` yeşil.
- CI kırmızıyken Railway yeni sürümü yayına almıyor.

## İtirazlar
- **Claude'un kendi itirazı:** Çok sert kural keşfi öldürür; her küçük deneme için karar yazmak oyunu yavaşlatır.
  Cevap: `deneme/` klasörü serbesttir (S5); karar yalnız çekirdeğe, motorlara ve kurallara dokunan değişiklikte istenir.
- **Fable (MIMARI analizinden):** Dosyayı bölüp aynı ortak değişkenlerle bırakmak kozmetiktir; asıl ayrım çekirdeğin
  arayüzü tanımaması ve anlatımın durumu değiştirmemesidir. Karşılık: M1 ve M6 olarak kurala ve teste bağlandı.
- **Tasarımcı:** "Google AI Studio bu işi daha iyi yaparsa o yapay zekâyı kullanalım." Karşılık: Y2; ama "daha iyi"
  izlenimle değil aynı testler ve ölçümlerle belirlenir.
