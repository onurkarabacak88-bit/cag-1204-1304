# K-0004 · Google AI Studio denetiminin uygulanması

Tarih: 2026-12-20 · Durum: kabul

## Sorun
Google AI Studio (Gemini Hydrogen) çekirdek kodunu ve testleri URL bağlamıyla okudu (`raporlar/2026-12-20-aistudio.md`) ve
dört yapay zekânın kaçırdığı gerçek açıklar buldu:
- M5 delinmişti: `oyuncu` alanı ve dalı `# niyet-kaynagi` yorumuyla testten kaçıyordu; dışarıdan verilen niyet yalnız bir hane için okunuyordu.
- Fırında yoktan mal: değirmenci buğdayı ödeyemese de ekmek üretiliyordu; kısmi un ödemesinde artık pul ekmeksiz kalıyordu (D4, G8).
- Kayıtsız mal erimesi (dünkü ekmek, akşam bayatlayan ekmek); kayıt dosyası olay günlüklerini taşımıyordu (D1).
- İşçi pazarı `yapabilir_mi`'den geçmiyordu; akşam herkes zorla eve taşınıyordu (prototipteki "kapı kapanınca eve dönme" hatasının aynısı).
- Meslek hâlâ `tur` alanından okunuyordu; `niyet_ver` hedefi doğrulamıyordu; `kabul` istenen ≤ 0 ve eksi fiyatı denetlemiyordu.
- Hırsızlığın zarı ana akışı kaydırıyordu (ikiz tohum saf karşı-olgu değildi).
- Üç test izole nesneleri sınıyordu (sahte yeşil): `test_mekan_tutarliligi`, `test_kapasite`, `test_rutin_guncel_isyeri`.

## Seçenekler
1. Bulguları dilim 3'e bırakmak. Reddedildi: hepsi kapanmış sayılan kuralların içinde.
2. Hemen düzeltmek, testleri dünya düzeyine çıkarmak, eksik kalanları `xfail` ile işaretlemek. Seçildi.

## Karar
- `oyuncu` alanı ve dalı kaldırıldı; dış niyet her hane için aynı yoldan okunur. M5 testi AST tabanlı, muafiyetsiz.
- Fırın: un ve buğday tek işlemde (`Defter.islem`), iki tarafın karşılayabileceği kadar; artık pul yok; pişirme ve bayatlama kaydedilir.
- Akşam: yalnız `yapabilir_mi` izin verirse eve dönülür; kapı kapalıysa dışarıda kalınır ve bu açlık "haksız" sayılmaz.
- İşçi pazarı `yapabilir_mi(... karsi=işçi)` ile.
- Meslek `Dunya.meslek(h)` ile işyeri ve araçtan türetilir; görünüm ve planlayıcı bunu kullanır.
- `niyet_ver` hedef ve yer doğrular; `kabul` istenen ≤ 0 ve eksi fiyatı reddeder.
- Hırsızlığın sonucu ayrı bir olay zarıyla belirlenir; ana zar akışı değişmez.
- Kayıt sürüm 3: olay günlükleri dahil; kayıt yalnız gün başında alınır.
- Testler dünya düzeyine çıktı: kapı kapalıyken dışarıdaki hamal işlem yapamaz ve dışarıda kalır; hiçbir fırın pişirdiğinden fazlasını satamaz; yalnız işyeri değişince plan değişir.
- Kapanmayan: dış dünyadan gelen paranın mal karşılığı (`mal_satisi`, `odun`, `kervan`) → `test_dis_akisi_mal_karsiligi` (`xfail`, dilim 2, mal defteriyle).
- KURALLAR: S3'ün denetimi "kısmi" olarak dürüstçe etiketlendi; D5 araç cümlesi dilim 3'e; G7 kapsamı (iş şimdi, borç ve kefalet dilim 4).
- MIMARI: dilim 6'ya kuşatma sonrası baskı döngüsü, dilim 5'e fırsat sinyalleri, dilim 4'e anlatım modülü için Y2 yarışması (AI Studio kendini önerdi).

## Neden
Y4: kimse kendi işini denetimsiz onaylayamaz. Claude'un yazdığı ve "yeşil" dediği kodda başka bir yapay zekâ yedi gerçek açık buldu.

## Ölçüt
`test_oyuncu_ozel_dal_yok`, `test_mekan_tutarliligi`, `test_kapasite`, `test_rutin_guncel_isyeri`, `test_kayit_yalniz_gun_basinda_ve_gunlukle`,
`test_niyet_hedefi_dogrulanir`, `test_firinda_yoktan_mal_ve_artik_pul_yok` yeşil; `test_dis_akisi_mal_karsiligi` beklemede: dilim 2.

## İtirazlar
- **Claude, AI Studio'nun "DIS'ten hayalet gelir" bulgusuna kısmen itiraz:** dış dünyadan para girişi tek başına E1 ihlali değil (kervan gerçekten
  şehre para getirir); E1 kapalı döngülerle ilgili. Ama karşılığında mal ya da hizmet olmaması G8'in ruhunu çiğniyor. Bu yüzden ayrı bir bekleyen test açıldı.
- **Claude:** ikiz tohumun tam saf karşı-olgu olması için her olayın kendi zarı olmalı; bugün yalnız hırsızlık ayrıldı. Genel çözüm dilim 5'te.
