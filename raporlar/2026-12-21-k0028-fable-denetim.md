# Fable denetimi: K-0028 uygulaması (d648eab)

Tarih: 2026-12-21 · Denetçi: Fable (K-0027, tek denetçi) · Cevaplar: `kararlar/K-0028-bir-hafta-tasarimi.md`, "Denetim" bölümü.
Aşağıda denetim metni aynen. Satır numaraları d648eab'a göredir.

---

Dosya değiştirmedim, commit yapmadım. Tam test takımını çalıştırmadım; aşağıdaki her şey okuduğum satıra ya da kendi çalıştırdığım koşuya dayanıyor.

## Ana itirazlar

### 1. "İlk hafta oynanır" iddiası tutmuyor: 2–4. günlerde şehirde ekmek yok
- Botlarla 7 gün, tohum 1211: aç yatan hane sayısı günlere göre 0, 31, 25, 22, 11, 6, 1 (40 hane). Pişen ekmek 147, 15, 39, 65, 101, 124, 141; ihtiyaç 147.
- Tohum 0, 1, 2, 3'te aynı desen: 2. gün her seferinde 31 hane aç.
- Neden: herkes 4 açılış ekmeğiyle başlıyor (`cekirdek/parametreler.py:106`), 1. gün kimse almıyor, fırınlar 2. gün neredeyse hiç pişirmiyor.
- Bunu K-0028 yaratmadı: önceki commit'te (0784f69) de 0, 25, 22, 19, 11, 6, 1. Ama oynatılacak hafta tam bu geçiş.
- Oynadığım Hatice 2., 3. ve 4. gün aç yattı; kesesinde 84–198 pul vardı. 2. gün `ekmek al`'ı on bir turun hepsinde ayrı ayrı denedim; dört fırının tezgâhı da 0'dı.
- Karardaki "sekiz hayatın sekizi de geçiniyor, Hatice aç kaldığı gün 1" cümlesi bunu gizliyor: Vartan, Hasan, Yakub ve Meryem ilk hafta 2–3 gün aç.
- G3 sayacı 0 kalıyor, çünkü fırında ekmek yok. Hafta testi (H5) bu haliyle tasarımı değil, açılış geçişini ölçer.

### 2. Rızasız söz ve rızasız satış (G6, G11)
- `cekirdek/hayat.py:550-562` (`_topla`): tüccar, üreticinin özel girdi stoğunu okuyor (satır 553), avansı kesesine koyuyor ve onun adına mal borcu açıyor. Üretici hiçbir niyet vermedi.
- Oyunda 3. gün ekranda "söz verdin: 1 eğrilmiş ip → Tüccar Meryem (siparis)" çıktı. Böyle bir komut vermedim; 5. gün ikincisi geldi.
- Teslim etmezsem `soz_bozdu` bana yazılır ve krediyi düşürür. İpim de sözle kilitleniyor.
- Aynı desen `hayat.py:577-578`'de (`_onarim_birak`): usta kabul etmeden teslim borcuna giriyor.
- `cekirdek/dunya.py:559-566`: dokumacı, evde eğirdiğim ipi sabah 7'de 30 pula alıyor. Tezgâh fiyatım 40'tı ve satmaya karar vermedim.
- G6 "her bağlayıcı karar bir seçimdir" diyor; G11 aktörün yalnız kendi görünümünden karar vermesini istiyor. Avans kararı planlayıcıda değil eylemin içinde, başkasının gizli durumuna bakarak veriliyor.

### 3. `test_kredi_kanaatten_turur` sahte yeşil (`testler/test_k0028_bekleyen.py:81-91`)
- `kredi_dusus=0` ile aynı senaryoyu koştum: test yine geçiyor.
- Sınır, söz açılır açılmaz 150'den 0'a düşüyor (açık borç 806 pul), henüz hiçbir söz bozulmadan.
- Yani test "bozulan söz krediyi azaltır"ı değil, "açık borç krediyi azaltır"ı ölçüyor. G5'in tek makine kanıtı boş.
- Düzeltme: borç kapandıktan sonra sınırın hâlâ düşük olduğunu ölçmek.

## Kural taraması
- **G8, para:** temiz. hayat.py'deki bütün para hareketleri `aktar` ya da `satis` üzerinden. 20 günlük koşuda sapma 0.
- **G5, `_kanaat`:** gizli sayı değil. Kayda girmiyor, yüklemede bilgilerden yeniden kuruluyor (`hayat.py:762-767`). 20. günde bilgilerden elle yeniden türettim: 102 çiftin hepsi eşit.
- **D1/D2:** `Dunya(3)`, 10 gün, kaydet, JSON'a çevir, yükle, 10 gün daha. İz 516ac6cbfc9166d7, kesintisiz 20 günle aynı. İz dışındaki durumu da karşılaştırdım (alt zarlar, emanet, üretim, tezgâh, alet, kanaat): hepsi eşit.
- **D3:** başka hane adına niyet `PermissionError` veriyor.
- **Anlatım saflığı:** `ekran()` ve `cevir()` öncesi ve sonrası iz ile bütün zar durumları aynı.
- **S7/G11, planlayıcı:** `hayat_plani` statik, yalnız görünümü okuyor. İstisna 2. itirazdaki eylem içi karar.
- **Oyuncuya özel dal:** bulmadım (`dunya.py:757-758`, tek fark niyetin kaynağı).
- **M9:** hayat.py'de meslek adı yok.
- **"kendi_tarlasi" ekmeği (`hayat.py:354-357`):** biçimsel olarak G8'e uyuyor, neden kodu var. Korunum açısından savunmuyorum: buğdaysız, emeksiz, bedelsiz ve "eksik kadar" üretiliyor; kıtlık çarpanı ona uygulanmıyor. İlyas beş tohumda da hiç aç kalmadı. H1'i ("kıtlık yoksulu daha çok vurur") çarpıtır. Karar dosyasına "geçici, hasat motoruna kadar" diye yazılmalı.

## Küçük bulgular
- **D1:** `ozet()` yalnız ana zarı kapsıyor (`dunya.py:1083-1096`). Rastgeleliğin çoğu artık alt akışlarda; emanet, üretim ve alet günü de izde yok. Kural "iz zar durumunu kapsar" diyor.
- **Ölçüt değişikliği:** süreç dürüst. xfail yerinde duruyor, eşik gevşetilmemiş, değişiklik açıkça yazılmış. Ama yerine konanlar zayıf:
  - `test_ilk_halka_haftada_soz_yasar` tam 3/4 ile geçiyor (Hasan'da söz yok). Hatice ve Vartan'ın sözleri 2. itirazdaki rızasız siparişten geliyor.
  - `test_vadesi_gelen_soz_yarinki_plana_girer` planlayıcının koşullarını aynen tekrarlıyor (ayna test). Boş değil: tohum başına 12–13 doğrulama yapıyor.
  - Özgün ölçüt karşılanmadı; "kabul" sayılmamalı.
- `test_bakim_emegi_cifte_sayilmaz`'ın ikinci doğrulaması tanım gereği doğru (`hayat.py:292-294`).
- `test_sekiz_hayat_oynanabilir` tek bir defter hareketiyle geçiyor.
- **M9 kokusu:** `hayat.py:490` mal adlı fiyat sözlüğü; her ev emeği "egirme" kaydı ve `egirme_saat` ile işleniyor (683-694); `odun_stok_siniri` bütün doğal mallara uygulanıyor (375-378).
- `arayuz/oturum.py:276`: öde/iste bütün sözlerde arıyor. Başkasının söz numarası kabul ediliyor, olmayan numara "yok" diyor; numaradan başkalarının sözü sızıyor.
- `main.py`: `baslat` ve `zorla` anahtarsız; oyun kimliğini bilen herkes günü işletebilir. GET ile plan yollamak durum değiştiriyor.
- `IS_SIRASI.md`'nin "Sırada" listesinde uzun koşu açlık gerilemesi yok.

## Oyun notları (Hatice, tohum 1211, 5 gün)
- Komutların hepsi çalıştı: git, ekmek al, tezgah aç, al yün, kulak ver, öde, iste, rutin.
- 1. gün 2 yün aldım, 3 ip eğirdim. 2. gün Meryem üçünü 120 pula topladı. Bu kısım iyi; bakım saati hissediliyor (9 saat, 3 ip).
- `ekmek al` sonuç kaydı bırakmıyor. Aç yattım ama ekran nedenini söylemedi; fırının boş olduğunu kodu sararak öğrendim.
- Yarın için ekmek stoklanamıyor: `ekmek al 7` yalnız katığı çoğaltıyor.
- Ekran "Elinde: eğrilmiş ip 1" derken "satacak malın yoktu" diyor. İpin sözle kilitli olduğu yazmıyor.
- 30 pulluk ip satışları "Dün"de görünmüyor, yalnız "kesene 60 pul girdi" var. G8 her hareketin görünen hesapta yer almasını ister.
- Yanlış söz numarası (`öde 1`) hatasız plana girdi. Ertesi gün ekranda çevrilmemiş "ode: olmadi", "talep: olmadi" çıktı.
- Başlıkta yıl sabit 1211 (`oturum.py:81`). İlk turun neden boş kaldığı (çarşı 6'da açılıyor) söylenmiyor. Plan içindeki `yardım` bütün planı reddettiriyor.
- İyi olan: "Sözlerin" bloğu, vade günü ve "(gördün / yaşadın)" kaynak etiketleri okunaklı. `rutin` 5. gün sözü ödeyip alacağı istedi.

## 10 yıllık gerileme (açlık 0,079 → 0,125)
- Ölçümün yapılıp gerilemenin açıkça yazılması doğru. Yorumun kendisi eksik:
  - Ayar 30 günlük koşuya göre yapılmış (yedi "tahmin" parametresi). CLAUDE.md bunu açıkça yasaklıyor.
  - `koy_alet_binde` için 3, 6 ve 10 denenip 6 seçilmiş. Bu O1'in yasakladığı elle denge ayarı.
  - 5 tohum var, O1 en az 200 koşu istiyor.
  - Köylü aç kalamadığı için 0,125 gerçek etkiyi az gösteriyor.
  - Dul sürenin %67–71'inde, tüccar %84–92'sinde aç. Bu "sınırda" değil, hayatın çalışmaması demek.
- Yalnız `/hafta` deneyi olarak yayın savunulabilir. "Ekonomi eşdeğer" ya da "dilim ölçütü geçti" diye savunulamaz.

## Hüküm
Mekanizmalar, defter, zar ve kayıt sağlam ve dürüstçe raporlanmış; ama açılış ekmek çöküşü, rızasız sözler ve sahte yeşil kredi testi düzelmeden K-0028 "oynanır" diye onaylanamaz, insan deneyi (H5) başlatılmamalı.
