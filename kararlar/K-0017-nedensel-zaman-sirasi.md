# K-0017 · D6 nedensel zaman sırası: gün içindeki işler kendi anında

Tarih: 2026-12-21 · Durum: kabul (iş sırası 1a)

## Sorun
Codex'in K-0015'te bulduğu, Claude'un ölçtüğü sorun:
- `gun_isle` ham alımı (07:00), işlemeyi (10:00) ve köy ile kervan alımlarını günün turlarından **önce** işliyordu. Gündelik ödemesi her turda yapılıyor ama 17:00 diye yazılıyordu.
- 5 günde 7 kez, sonraki bir saatte yazılmış hareket, sabah 6'daki ekmek satışından önce işlenmişti. Akşam kazanılacak para sabahtan harcanabiliyordu.
- Usta başka yerdeyken de üretim yapıyordu.

## Seçenekler
- A) Saat damgalarını düzeltmek (hepsine sabah yazmak). Yanlış: sorunu gizler, iş yine yanlış anda yürür.
- B) Gün içindeki işleri kendi anında, turların arasında yürütmek.

## Karar
B.
- Zamanlı işler (ham alım, işleme, dış alımlar) kendi saatleri gelince turların arasında yürür. Turlardan sonraya kalan iş sofradan önce yürür.
- **İşleme yalnız usta o anda işyerindeyse olur**; değilse ham mal ertesi güne kalır ("yerinde_degil").
- Kervan gidiş-geliş sabahki pişirmeden sonra, gün başında olur.
- Dış alımlar ve gündelik ödemesi o anın saatiyle yazılır.
- `isci_pazari_saati` parametresi kaldırıldı (tanım göçü P4 → P5), çünkü gündelik iş görüldüğü turda ödenir.
- Açılış stoğu 00:00'a yazılır.
- `zaman_sirasi_denetle()`: defter ve mal hareketlerinde anı, öncekinden erken olan hareket sayısı.

## Neden
Bir insanın yarın kazanacağı parayı bugün harcayamaması dünyanın en temel kuralı. Codex: "K-0014'ün yükümlülük motorunu D6 çözülmeden kurmazdım." Vade, haciz ve iflas, o anda var olan parayı okumalı.

## Ölçüt
- `test_defter_zaman_sirasi`, `test_gelecek_gelir_sabahtan_harcanamaz` (hareketler anına göre yeniden oynatılınca hiçbir hesap eksiye düşmez), `test_ayni_anda_is_ve_uretim_yok`. Üçü de bekleyenden çıktı.
- 10 yıl, 3 tohum: sıra ihlali 0, haksız açlık 0, para sapması 0; şehir kesesi 2.900–3.100 G'de düz (önceki gibi); son yıl açlık %14–15.

## İtirazlar
- **Claude:** `ham_alim_saati` ve `isleme_saati` artık damga değil, işin saati; etkili olup olmadıkları yeni duyarlılık ölçümünde (raporlar/2026-12-21-k0019-duyarlilik.md).
- **Açık:** `test_ayni_anda_is_ve_uretim_yok` şu an korumanın kaydına bakıyor (`yerinde_olmayan_uretim`). Kişi nesnesi (1d) gelince usta ile işçi ayrı kişiler olacak, test kişiye bağlanmalı.
