# K-0018 · Katık: teklif nesnesinden satış, mutabakat, görünüm

Tarih: 2026-12-21 · Durum: kabul (iş sırası 1e)

## Sorun
Fable'ın 43 ve 60 numaralı bulguları: prototipte katık beş alımın beşinde stoğa girmedi.

Yeni çekirdekte (Fable, Claude doğruladı):
- Katık stoğa giriyor.
- Ama hiçbir testte "katık" geçmiyor.
- Hane kendi katığını görünümünde göremiyor.
- Katık teklif nesnesinden değil, doğrudan `satis` ile satılıyor (G9'un uygulaması dar).

## Seçenekler
- A) Yalnız test eklemek.
- B) Test, görünüm ve teklif yolu birlikte.

## Karar
B.
- Bütün çarşı satışları (ekmek, katık) `Dunya._kabul` üzerinden bir `Teklif` nesnesiyle geçer.
- `teklifsiz_satislar()` bunu ölçer.
- `mal_mutabakati(mal)`: üretilen − tüketilen − kayıp − dönüşüme giren + dönüşümden çıkan = eldeki.
- `gorunum` katığı içerir.

## Neden
G8 (açıklanmayan mal sıfır) ve G9 (teklif bir nesnedir) her mal için geçerli. Denetlenmeyen yol bozulduğunda kimse fark etmez.

## Ölçüt
`test_katik_alim_tuketim_mutabakati`, `test_her_satis_teklif_nesnesinden` (bekleyenden çıktı).

## İtirazlar
- **Codex:** haftalık stoklama talimatı da mümkün olmalı; hane bugün yalnız günlük eksiği alıyor. Açık, planlayıcının katık kararıyla birlikte (yan iş).
