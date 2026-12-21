# K-0019 · Ekmek yaşı: bayat ekmek atılmaz, küf yaşa ve mevsime bağlı

Tarih: 2026-12-21 · Durum: kabul (iş sırası 1c)

## Sorun
Dördü de aynı şeyi buldu (K-0015 T15):
- Evde artan ekmeğin yarısı her gece siliniyordu (`ev_ekmegi_kalan` = 500 binde, `tahmin`).
- Fırının dünkü tezgâh ekmeği şafakta tamamen yok ediliyordu.
- Prototipte 40 saatte %67 fire.

Bu, kış ölçümünün "yazdan kışa ihtiyat" kolunu doğrudan bozar.

## Seçenekler
- A) Oranı düşürmek. Yine sabit, yaştan bağımsız bir fire olur.
- B) Partinin yaşını izlemek.

## Karar
B.
- Mal partisi doğduğu günü taşır (`Parti.gun`); bölünen parti yaşını taşır.
- Ev ekmeği yaşı `ekmek_kuf_yaz_gun` (3) ya da `ekmek_kuf_kis_gun` (6) olunca küflenir. Bu ayrı bir mal hareketidir ("kuflendi").
- Sıcak ay `sicak_ay_bas` ile `sicak_ay_son` arası (5–9).
- Önce eski ekmek yenir.
- Fırının dünkü ekmeği atılmaz, bayat olarak fırıncının evine kalır. Değeri düşmüştür, ertesi gün satılmaz.
- `ev_ekmegi_kalan` kaldırıldı (tanım göçü P5).
- Kayıt sürümü 9: göçte partilere kaydın günü yazılır.

## Neden
Bayat ekmek o dönemde atılmazdı. Fire yaştan ve mevsimden doğmalı, sabit bir orandan değil (Codex: "aynı gece alınmış ile iki günlük ekmek aynı oranda bozulmamalı").

## Ölçüt
`test_ekmek_parti_yasi_ve_fire` (bekleyenden çıktı). Göç: `test_eski_kayit_goc_eder` (v3, v4, v5 kayıtları v9'a).

## İtirazlar
- **Dördü de:** küf süreleri `tahmin`, birincil kaynak yok (doğrulanmadı).
- **Codex:** bayatlama değer düşürmeli. Şu an değer düşüşü fırıncının kendi evine kalması ve ertesi gün satılmaması. Bayat ekmeğin indirimli satışı ileride (pazarlıkla birlikte).
