# K-0035 · Kaynak merdiveni: birincil, yoksa ikincil, o da yoksa sisteme uygunluk

Tarih: 2026-12-23 · Durum: kabul (tasarımcı kararı, 23 Aralık 00:36)

## Sorun
Bugüne kadar bir tarihî bilgi birincil metin görülmeden oyuna giremiyordu (K-0005). 1211 Kayseri'si için çoğu konuda birincil metin yok ya da ulaşılamıyor. Kural bu hâliyle oyunu durduruyor. Tasarımcı: "Tarihte birincil metinlerde kanıt alınamıyorsa ikincil metin, o da yoksa sisteme uygunluğu kabul görsün. Bu arada her şeyi oturtamayız o döneme."

## Seçenekler
1. Birincil metin şartı sürer: dürüst ama yavaş, birçok mekanizma hiç yazılamaz.
2. Kaynak aranmaz: hızlı, ama uydurma bilgi tarih diye oyuna girer.
3. **Merdiven:** önce birincil, yoksa ikincil, o da yoksa sisteme uygunluk; her basamak kendi adıyla yazılır.

## Karar
Seçenek 3.
| Basamak | Ne zaman | Sicildeki etiketi |
|---|---|---|
| 1. Birincil metin | Metin görüldüyse | `tarih` (eser, sayfa) |
| 2. İkincil metin | Birincil bulunamadıysa; makale ya da ansiklopedi gerçekten okunduysa | `kiyas` (künye ve "ikincil" notu) |
| 3. Sisteme uygunluk | İkisi de yoksa; mekanizmayla tutarlı, döneme açıkça aykırı değil | `tasarim` ya da `tahmin` |

- Üçüncü basamak kabul için yeterlidir; iş kaynak bekleyerek durmaz.
- Daha iyi bir kaynak bulununca değer yükselir; bu yeni bir karardır.
- **Değişmeyen:** bir yapay zekânın hatırladığı künye kaynak sayılmaz, uydurulmuş olabilir. Okunmayan metin birinci ya da ikinci basamağa yazılmaz.
- Büyük tarihî olaylar (savaş, kuşatma, tahta çıkış) en az ikinci basamak ister (M8, K-0034).

## Neden
Oyunun amacı belge yayımlamak değil, döneme sadık ve işleyen bir dünya kurmaktır. Dürüst etiket, boşluğu saklamadan ilerlemeyi sağlar.

## Ölçüt
`test_parametre_kimlikleri_tam` ve `test_kaynak_kiyas_atifli`: kaynağı `tarih` ya da `kiyas` olan her değer künye taşır; dayanaksız değer bu etiketleri alamaz.

## İtirazlar
- **Claude:** Merdiven "yok" ile "aramadım"ı karıştırma tehlikesi taşır. Bu yüzden üçüncü basamağa inen karar, neyin arandığını bir cümleyle yazar.
