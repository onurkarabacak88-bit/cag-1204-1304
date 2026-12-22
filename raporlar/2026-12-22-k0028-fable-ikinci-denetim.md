# Fable ikinci denetimi: K-0028 düzeltmeleri (2742f8e)

Tarih: 2026-12-22 · Denetçi: Fable · Cevaplar: `kararlar/K-0028-bir-hafta-tasarimi.md`, "İkinci denetim" bölümü.
Özet (Claude). Fable'ın cümleleri tırnak içinde; tam metin oturum kaydında.

## Kapanış tablosu (Fable)

| Birinci denetimdeki itiraz | Durum | Kanıt |
|---|---|---|
| Açılış ekmek çöküşü | Kapandı | Botlarla 7 gün, aç hane sayısı: tohum 1211 → 0,1,2,2,1,1,2; tohum 0 → 0,0,2,2,1,2,1. Sekiz hayattan aç kalan yok. |
| Sipariş ve onarımda rıza | Kapandı | Söz `_kabul_et`'te doğuyor; kabul edilmeyince söz açılmıyor. |
| Tüccarın gizli stoğu okuması | Kapandı | Küçük bir kalıntı var: tüccar, tezgâh açıkken üreticinin bütün serbest çıktısını görüyor. |
| Dokumacının ip alımı | Kapandı | İp yalnız tezgâhtan ve tezgâh fiyatından alınıyor. |
| Kabulde "aynı yer" şartı | Kısmen | Bkz. yeni bulgu 3. |
| Öneriyi reddetme | Kısmen | Ret komutu yok; öneri ertesi günün sonunda düşüyor ve kimseye bildirilmiyor. |
| Kredi testi | Kapandı | `kredi_dusus=0` ile test kırmızı oluyor. |
| İz (D1) | Kapandı | Kaydedip yükleyince aynı iz. |

## Yeni ana bulgular
1. **Mesleksiz bir hayatta `üret` dünyayı kalıcı olarak bozuyor.** `m.gunluk` boş bir meslek kaydı üzerinden okunuyor. Sunucuda gün yarıda kalıyor; yeniden denenince fırınlar ikinci kez pişiriyor ve ardından `ValueError` geliyor. Bundan sonra oyun bir daha ilerlemiyor.
2. **Ekmek her gün 7–8 somun eksik pişiyor ve sabah 7:15'te tükeniyor.** Fırının pişirdiği ile sattığı arasındaki fark tam fırıncının kendi sofrası; üretim bu yüzden hiç artmıyor. Kimin aç kalacağını yalnız komut sırası belirliyor.
3. **Evde "aynı yer" şartı boşta kalıyor.** `konum` herkes için "ev" döndürüyor. Hatice sabah 5'te kendi evinden Meryem'in önerisini kabul edebildi.

## Küçükler
- Bot onarım önerisini hiç kabul etmiyor.
- Gece küf ayıklaması ekonomiyi değiştirmiyor, ama küflenen ekmek hiçbir kayda geçmiyor.
- Test değişiklikleri dürüst.
- `acilis_ekmek=0`'ın başka bir yan etkisi yok.
- `rutin` ve kurucunun günü zorlaması, oyuncu adına öneri kabul ediyor.
- Öneri ekranında ücret, vade ve gereken girdi eksik.
- Pasif üç hayat (Hasan, Yusuf, Yakub).
- Hasan'ın `bekle` turlarına "odun" kaydı yazılıyor.
- Plan gün numarası taşımıyor: aynı istek iki kez gelirse ertesi günün planı sayılıyor.
- Bir bot hayatının ekranını okumak onu "bekleyen" yapıyor.
- Boş `topla` kayıt bırakmıyor; kese satırında neden kodu yön göstermiyor.

## Oyun
- Vartan ile 8 gün oynandı. Onarım zinciri baştan sona çalıştı: öneri, kabul, emanet, onarım, teslim, ödeme.
- Ortak dünyada üç hayat 4 gün birlikte oynandı. Sapma 0, haksız açlık 0.
- "Rıza düzeltmesi yama değil, gerçek bir nesne olmuş."

## Hüküm
"Üç ana itirazım kapandı, ama sekiz yapay zekâlık hafta şimdi başlatılmamalı: tek bir `üret` komutu ortak dünyayı geri dönüşsüz kilitliyor; bu, ekmek açığı ve evdeki 'aynı yer' boşluğu düzelince başlatılabilir."
