# K-0002 · Oyun testlerinden sonra mimari ve anayasa revizyonu

Tarih: 2026-12-20 · Durum: kabul

## Sorun
Üç oyun testi (Fable ×2, Codex ×1) ve iki mühendislik incelemesi (Codex, Gemini) aynı kök sorunlara işaret etti
(`raporlar/2026-12-20-*.md`):
- Doğrudan zarar gören hatırlamıyor: cebine el atılan işveren ertesi gün iş veriyor; küslük yalnız üçüncü kişilerde işliyor.
- Para kaynağı görünmüyor: günde açıklamasız +0,15 G; ortaklık + hacir para basıyor; Codex 10 → 199 G'nin kaynağını bilmiyor.
- Görünen fiyat gerçek değil; para yetmezse hiç satmıyor; asgari miktar söylenmiyor.
- Meslek değişimi yarım (attar olunca rutin eski tabakhaneye); hamalın ulaşabileceği ara basamak yok.
- Mekân tutarsız: kapı kapanınca dışarıdaki engelsiz eve dönüyor; pazarda olmayan kişiden katır alınıyor.
- Orta oyun boş; iş garantisi riski siliyor.
- K-0001 anayasasında: ürün adı, oran hedeflerinin kota gibi okunması, ertelenen 11 kuralın sahte yeşil üretme riski.

## Seçenekler
1. Claude taslağı (`k0002_oneri`, A1–A8, B1–B14) olduğu gibi.
2. Taslağı üç incelemeye göre değiştirmek. Seçilen.
Maddelerin karşılaştırması aşağıda, "Karar" bölümünde her maddenin yanında kimin önerisinin alındığıyla.

## Karar

### Mimari (MIMARI.md'ye işlendi)
- **Mekân:** tek işlev `yapabilir_mi(aktor, yer, eylem, an)`; her niyet buradan geçer (Fable; Codex ve Gemini onay). G10 ile aynı kural.
- **Varlıklar:** kişi, hane, işletme ayrı. Meslek saklanmaz, varlık + beceri + işyeri + sözleşmeden türetilir; bir kişi aynı anda birden çok iş tutabilir (Codex).
  Soy şimdilik yalnız ebeveyn kimliği; soy motoru dilim 8 (Fable).
- **Defter:** her hareketin kimliği ve neden kodu var (Codex, Gemini). Mal da defterde ve **sahiplik parti düzeyinde** tutulur;
  ortaklıktaki para basma hatasının kökü buydu (Fable). Dilim 2'de hareket türleri: aktarım, tüketim, dönüşüm. Doğal üretim ve hak değişimi dilim 3–4.
- **Bilgi:** olgu / duyulma / inanılma ayrı (dilim 5). Ama bot karar işlevinin imzası bugün kilitlenir: `karar(aktor, gorunum)`; `dunya` almaz (Fable).
  Mağdur yalnız faili tanıyabildiyse hatırlar (Codex).
- **Rutin:** hane talimatı + oyuncu ile botun ortak planlayıcısı; "dükkân günü" şu anki işyerine gider; başarısız olunca yedek plan üretir (üçü de).
- **Zaman:** çekirdek yalnız mantıksal adım bilir; "1 gerçek saat = 1 gün" sunucu politikasıdır, ortak dünya deneyiyle ölçülür.
- **Çözünürlük (ilke, uygulama dilim 7):** olayın zaman damgası korunur, uzak olay ertelenmez; çözünürlük değişirken para, nüfus, stok ve sözleşme korunur (Gemini, Codex).
- **Dilim 2 genişler:** gündelik ve kira asgari sözleşme olarak (Codex); mağdur hafızasının en küçük hâli ve rutin ölçüsü (Fable).

### Anayasa (KURALLAR.md'ye işlendi)
- **M1 sıkılaşır, gevşemez (Fable'ın itirazı kabul):** somut ihtiyaç yok; stdlib kalır ve çekirdekte `open`, `socket`, `os.environ`,
  `subprocess` da yasak. Bir kütüphane gerçekten gerekince o gün karar yazılır. (Codex ve Gemini gevşetme istedi; gerekçe "ileride lazım olabilir" — bugün kanıtı yok.)
- **S5 gevşer:** ana koddan import yok, yayına çıkmaz; `deneme/` kendi testlerini çalıştırabilir.
- **Y2:** ürün adı çıkar.
- **O1 bant:** oranlar kota değil bozukluk bandı. Bir parametre bandın içine girsin diye ayarlanmaz (Fable). Uç bant (ör. %0 ya da %100) CI'da kırmızı;
  arada kalan sapma inceleme başlatır, kök neden karar dosyasına yazılır (Codex).
- **Yeni D1 belirlenimcilik:** N adım + kaydet + yükle + M adım = N+M kesintisiz; iz zar durumunu ve niyet sırasını kapsar (Fable, Gemini, Codex).
- **Yeni D2 şema:** kayıt sürümlü, bilinmeyen sürüm reddedilir; göç işlevi ilk şema değişikliğinde zorunlu.
- **Yeni D3 yetki:** aktör yalnız kendi hanesi ya da işletmesi adına niyet verir; vekâlet ve ortaklık payı dilim 4.
- **Yeni D4 işlem bütünlüğü:** başarısız işlem yarım para, mal ya da hak aktarımı bırakmaz (Codex, Gemini).
- **Yeni D5 kapasite:** bir kişi aynı anda iki yerde olamaz; aynı mal iki alıcıya satılamaz (Codex). Dilim 2.
- **Yeni G7 mağdurun hafızası:** ikiz tohum testi — aynı tohum olaylı ve olaysız koşulur; olayı bilen mağdurun failin teklifine
  cevabı iki koşuda aynıysa kırmızı. Anlatım ve karar aynı inanç kaydından okur (Fable).
- **G8 = M3'ün genişlemesi:** her hareketin neden kodu var; gün sonu hesabı defterden türetilir (ayrı veri değil); açıklanmayan pul ve mal 0.
  Hane, işletme ve kurum kasalarını kapsar.
- **Yeni G9 teklif nesnesi:** kimlik, fiyat, miktar, asgari miktar, son geçerlilik anı. Kabul edilince aynı nesne icra edilir; koşul değişirse
  teklif geçersiz olur ve söylenir; para yetmezse karşılanabilen en büyük miktar satılır (Fable, Codex, Gemini).
- **G10 mekân tutarlılığı:** `yapabilir_mi` dışında işlem yok; bulunmayan karşı tarafla işlem 0; kapalı kapıdan geçiş 0.
- **E1 para pompası (B12 yerine):** keyfî sayı sınırı yok. Kredi durumdan türer; rastgele eylem dizilerinde doğal üretim dışında
  hiçbir kapalı döngü toplam serveti artırmaz (Fable, Codex, Gemini).
- **O4 eşikler tek dosyada:** `esikler.toml`; bu dosyadaki her değişiklik karar numarası ister. **O5 test sayısı azalamaz** (CI). Elle dosya listesi istenmez (Fable).
- **S7 bekleyen testler:** sahte yeşil yerine `xfail(strict=True, reason="dilim N")`. Kapanan dilime ait `xfail` kalırsa kırmızı (Fable, Gemini).
- **G1 yeni kodda baştan:** dilim 2'de yazılan her yeni şablon okuduğu durum alanlarını bildirir; isim tekilliği testi (Fable).
- **O2 dilim 2'den başlar:** gün başına gerçek karar ve rutinin baskın olduğu gün oranı ölçülür (Fable).

### Prototip
Para basma ve açıklamasız +0,15 G oyunu kırmıyor; S6'ya göre düzeltilmez, README'de "bilinen hatalar" olarak listelenir (Fable).

## Neden
Üç bağımsız inceleme aynı kök sorunları buldu; anayasa bunları ilk dilimden testle zorlarsa yeni çekirdekte tekrar edemezler.
Erken dondurma riskine karşı (Codex'in genel itirazı): yalnız dilim 2'nin kilitlediği arayüzler (karar imzası, teklif nesnesi, `yapabilir_mi`)
bugün sözleşme olur; geri kalan kurallar `xfail` ile kendi diliminde etkinleşir.

## Ölçüt
- `test_yasakli_modul_yok` (genişledi), `test_kaydet_yukle_ayni_iz`, `test_bilinmeyen_surum_reddedilir`, `test_yetki_yalniz_kendi_hanesi`,
  `test_islem_butunlugu`, `test_her_hareketin_nedeni_var`, `test_gun_sonu_hesabi_defterden`, `test_para_pompasi_yok`,
  `test_isimler_tekil`, `test_bekleyen_testler_dilimli` yeşil.
- Dilim 2 testleri (`test_magdur_ikiz_tohum`, `test_teklif_nesnesi`, `test_mekan_tutarliligi`, `test_kapasite`, `test_rutin_guncel_isyeri`)
  bugün `xfail(strict)`; K-0003 ile kapanır.

## İtirazlar
- **Codex (genel):** "Henüz çalışmayan sistemlerin kurallarını bugünden fazla ayrıntılı dondurmayın." Karşılık: yalnız üç arayüz bugün
  sözleşme; kalanlar `xfail` olarak dilimine bağlı.
- **Codex ve Gemini (B1):** stdlib kuralını gevşetin. Reddedildi: somut ihtiyaç yok; Fable'ın "önceden gevşetme" itirazı haklı. Gerekince karar yazılır.
- **Gemini (A8):** 9 dilimlik yol haritası çok dallı, sadeleştirin. Kısmen kabul: dilim 9–10 (Sivas, ortak dünya) "sonra" başlığında, ölçütleri dilim 8'e kadar bağlayıcı değil.
- **Codex (B4):** bant dışı doğrudan test başarısızlığı sayılmasın. Kısmen kabul: yalnız uç bant kırmızı, arada inceleme.
- **Gemini (B9):** "açıklanmayan pul = 0" vergi, yıpranma gibi kalemlerde testleri gereksiz kırar. Karşılık: o kalemler de neden kodlu
  hareket olarak deftere girer; kırılan test gerçek bir açıklanmayan hareketi gösterir.
- **Fable (B13):** elle dosya listesi bürokrasi. Kabul: yerine test sayısı ve eşik dosyası denetimi.
