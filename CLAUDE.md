# Bu depoda çalışan yapay zekâlar için kurallar

- Tasarımcıyla her zaman Türkçe konuş.
- Gerçek tarih sabittir; oyuncu tarihi değiştiremez, yalnız kendi hayatını.
- Tasarımcının fikirlerini de diğer yapay zekâların önerilerini de doğru kabul etme. Fikir ortağı gibi davran:
  mantıklıysa geliştir, mantıksız ya da karmaşıksa itiraz et, gerekirse şekillendir. Pohpohlama yok.
- Çekirdek (`cekirdek/`) hiçbir arayüz ya da oyun modülünü import etmez.
- Para yalnız `Defter.aktar` ile hareket eder; tam sayı pul. Simülasyonda yalnız `Zar` kullanılır.
- Oyuncuya özel alan ekleme; oyuncu ile bot aynı eylem kataloğunu kullanır.
- Durumda karşılığı olmayan cümle yazma; anlatım durumu değiştirmez.
- Her değişiklikten önce ve sonra `python -m pytest -q testler`. Kırmızı test varken birleştirme yok.
- Şifre, anahtar, kimlik bilgisi girme ve depoya koyma.
