# K-0020 · G11 bilgi sınırı: kaynaklı ve anlı bilgi kaydı; kapı bilgisi kanaldan

Tarih: 2026-12-21 · Durum: kabul (iş sırası 1b)

## Sorun
Fable (K-0015 T3) iki şey buldu:
- Çekirdek G11'i şimdiden çiğniyordu: `gorunum["kapilar_kapali"]` herkese anında veriliyordu.
- Bilinenlerin (`inanc`) kaynağı ve öğrenme anı yoktu.

Prototipte kişiler haberi duyurudan 6–31 saat önce biliyordu.

## Seçenekler
- A) Kapı bilgisini görünümden çıkarmak. Aktör bilgisiz kalır, ama nasıl öğreneceği tanımsız olur.
- B) Bilgiyi bir kayıt nesnesi yapmak (konu, değer, kaynak, olay anı, öğrenme anı) ve kanalları tanımlamak.

## Karar
B.
- `cekirdek/bilgi.py`: `Bilgi` nesnesi. Öğrenme anı olay anından önce olursa nesne kurulamaz.
- Kaynaklar: gördü, duydu, söylenti, kendi, eski kayıt.
- `Dunya.inanc` yerine `Dunya.bilgiler`. Hırsızı yakalayan mağdur "gördü" kaynağıyla, olayın anında öğrenir (G7 aynen sürer).
- Kapılar:
  - `kapilari_ayarla` kapıyı değiştirir.
  - Kapıdan geçmeye çalışan hemen görür.
  - Şehrin geri kalanı ertesi sabah tellaldan duyar.
  - O zamana kadar aktörün görünümünde kapı bilgisi yoktur; planlayıcı kapıları açık sanır, kapıya gidince öğrenir.
- Kayıt sürümü 10. Göçte eski inançlar "eski_kayit" kaynağıyla bilgiye döner.

## Neden
Dördü de: hiçbir bilgi olaydan ya da kanaldan önce bilinmez. Bilgi farkı oyunun kendisidir; Codex'e göre beklentiye dayalı fiyat meşrudur, kesinleşmiş olay bilgisi değildir.

## Ölçüt
`test_bilgi_kaynagi_ve_zamani`, `test_gorunumde_kanalsiz_bilgi_yok` (kapı kapanır; o gün kimsenin görünümünde yok; ertesi sabah herkeste, kaynaklı ve anlı). İkisi de bekleyenden çıktı.

## İtirazlar
- **Claude:** "tellal ertesi sabah" bir tasarım varsayımı; 1211 Kayseri'sinde kapı kapanışının nasıl duyurulduğu doğrulanmadı.
- **Açık:** söylenti kanalı (yanlış olabilen bilgi) ve haberin kişiden kişiye yayılması dilim 5'te. Anlatımın da bu sınıra uyması (G11 eki, K-0016) anlatım katmanı kurulunca.
