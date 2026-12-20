# K-0011 · Piyasa dilim 3a0 ve 3a: katık, satıcının fiyat ve miktar kararı, müşteri seçimi, yalnız kıtlıkta narh, iflas

Tarih: 2026-12-20 · Durum: kabul (K-0009'un uygulaması)

## Sorun
K-0009'da dört yapay zekâ ile tartışılan ve tasarımcının üç kararıyla (katık şimdi, hırsızlık dilim 5'te, narh yalnız kıtlıkta ve suistimalde) kabul edilen piyasa tasarımının ilk iki dilimini uygulamak: 3a0 (birim ve kaynaklı değerler, katık) ve 3a (fırın ve değirmenin fiyat ve miktar kararı, müşteri seçimi, narh).

## Seçenekler
K-0009'da tartışıldı (A sabit fiyat, B merkezî denge, C satıcı karar verir; C seçildi). Bu dosya uygulama sırasında çıkan seçimleri kayda geçirir.

## Karar
**3a0**
- Kişi başı ekmek 1,12 somun (`kisi_basi_ekmek_binde` = 1120). Alım yukarı yuvarlanır. Parametre tanımı P3; eski `kisi_basi_ekmek` göçle × 1000 çevrilir.
- Buğday 5, un 6, ekmek 9 pul açılış değeri (`kiyas`, kaynak tablosuna atıf).
- **Katık** ayrı mal: tüccar hanesi (zengin) bakkallık yapar. Köyden toptan 1 pula alır, çarşıda kendi fiyatıyla satar. Hane yarının ekmek parasını ayırdıktan sonra katık alır. Katık yoksa açlık olmaz, "katıksız gün" kaydı düşer (sağlık motoru dilim 8).
- Kaynak türü `kiyas` eklendi. Kayıt sürümü 7, göç `_goc_6_7`.

**3a**
- **Fiyat bir satıcının kararıdır** (`cekirdek/piyasa.py`, saf işlev, S7): fiyat binde-pul olarak tutulur (Fable: tam sayı kilidi), ödeme pul ile yapılır.
  - Fiyatı yalnız **eli boş dönen** müşteri yükseltir, yalnız **pahalı bulup giden** müşteri düşürür (Codex: iki ayrı sinyal).
  - Satılamayan mal fiyatı değil, **miktarı** azaltır (Fable).
  - Küçük sinyale tepki yok (ölü bant); son 3 günün ortalamasına bakılır; her satıcının uyum hızı farklıdır (Fable).
  - Sinyal yoksa fiyat maliyet × (1 + kâr payı) hedefine ve rakip ortalamasına doğru çekilir.
  - **Girdi maliyeti hemen yansır;** sabah fiyatı yenileme maliyetinin altına inmez. Yavaş uyum yalnız kâr payındadır.
  - Satacak malı olmayanın fiyatı değişmez.
- **Miktar kararı:** müdavimlerin ihtiyacından başlar, satışa ve eli boş dönene göre ayarlanır. Zarar görünce hemen kesilir, büyümeye yarı yolda gidilir (miktarda örümcek ağı salınımı ölçülerek bulundu). Fırıncı en az kendi evine yetecek kadar pişirir.
- **Müşteri seçimi:** herkesin bir mahalle fırını ve bakkalı, her fırının bir değirmeni vardır (açılışta tohumlu zarla). Bağlılık kişiden kişiye değişir (%3–%30). Müşteri alıştığı satıcıyı ancak fiyat farkı bağlılığını aşınca bırakır. Fırını o gün hiç açılmadıysa ekmeği bulduğu fırına geçer. Fırını erken tükenmişse bırakmaz; fırın müdavim kaybını öğrenir.
- **Akşam indirimi** yalnız çarşının son açık turunda; maliyet altına inerse "bayatlama" gerekçesiyle kaydedilir.
- **Narh yalnız kıtlıkta ve suistimalde:**
  - Kıtlık: köy buğdayı olağanın 1,5 katı.
  - Suistimal: açık bir fırının fiyatı un maliyetinin 2 katı.
  - Muhtesip un ve ekmek tavanı ilan eder; tavan girdi maliyetinin %50 üstüdür (emek, odun, kâr).
  - 30 gün sürer. Girdi maliyeti tavanı aşarsa yenilenir (Fable'ın "narh yenileme" önerisi; kıtlık şoku ölçümünde yenileme olmadan değirmenciler batıyordu).
- **Değirmenci buğdayı kendi sermayesiyle alır** (defter mahsup yapmaz, D4). Alıştığı değirmenin sermayesi yetmezse fırın kalanı öbür değirmenden alır.
- **İflas (düşüş yolu):** 3 gün girdi alamayan fırın kapanır ve hane gündelikçiliğe düşer. Şehrin son fırını kapanmaz.
- **Kıtlık şoku** dışarıdan verilir: `kitlik_soku(gun, carpan, sure)` → `Dunya(olaylar=[...])`. Hasat motoru dilim 3b'de.

## Neden
K-0009'un tartışma sonucu ve tasarımcının kararları. Uygulama sırasında her adım ölçüldü. Önce sezgiyle yapılan dört düzeltme kök nedeni bulmadı. Sonra günlük arz, talep, satış ve eli boş dönen tablosu kurularak beş gerçek kök neden bulundu:
1. Sahte kıtlık sinyali (başka fırından alan müşteri de "mal kalmadı" sayılıyordu).
2. Müşteri uçurumu (herkesin bağlılığı aynıydı).
3. Alışveriş döngüsünde alışkanlığın üzerine yazılması (kod hatası).
4. Değirmenci sermayesinin hesaba katılmaması (mahsup varsayımı).
5. Narhın yenilenmemesi.

## Ölçüt
- `test_maliyet_alti_satis_gerekceli`
- `test_kitlikta_ekmek_pahalanir`
- `test_fiyat_yapiskan`
- `test_narh_tavan`
- `test_fiyat_kurali_saf_ve_kilitsiz`
- `test_kaynak_kiyas_atifli`
- `test_haksiz_aclik_her_gecerli_parametrede`
- `test_rastgele_gecerli_takvimde_haksiz_aclik_yok`
- `test_eski_kayit_goc_eder`
- `test_kapasite` (satış artık mal defterinden sayılıyor)
- `test_firinda_yoktan_mal_ve_artik_pul_yok` (fiyattan bağımsız)
- 8 tohum × 90 gün karşılaştırması (sabit fiyata karşı piyasa): açlık oranı 0,234'ten 0,141'e iniyor, haksız açlık 0, para ve mal sapması 0. Raporda.
- Bekleyenler:
  - `test_sok_sonumlenir_ve_geri_doner`: fiyat şoktan sonra bandına iniyor, ama tepe-çukur genliği her zaman azalmıyor; yapışkanlık ayarı 3b'de hasatla birlikte.
  - 3c: `test_dis_dunya_sinirli`, `test_para_stogu_uzun_kosu`, `test_dis_ticaret_hesabi`.
  - Duyarlılık: `test_etkisiz_parametre_yok`.

## İtirazlar
- **Fable'ın uyarısı gerçekleşti:** eşzamanlı kural sürü ve salınım üretti. Bunları kişiden kişiye farklı bağlılık, satıcıdan satıcıya farklı uyum hızı ve asimetrik miktar kuralı önlüyor. 100 yıllık davranış ancak uzun koşuyla bilinir (rapor).
- **Tekelleşme eğilimi:** her tohumda fırınların bir kısmı batıyor, pazar bir ya da iki fırında toplanıyor. Muhtesip fiyatı maliyete göre sınırlıyor, ama **yeni fırın açılmıyor** (yükseliş yolu, dilim 4: meslek değişimi ve sermaye). Bu, 100 yılda tek fırınlı bir şehir demek. Gerçekçi değil; dilim 4'ün ilk işi olmalı.
- **İflas eden fırıncı** dükkânını kaybediyor, ama dükkân bir varlık olarak satılmıyor ya da kiraya verilmiyor (dilim 4: mülk ve kira).
- **Ekmek/buğday oranı:** Fable'ın bildiği tarihsel oran 1–1,3, bizim açılış oranımız 1,8. Narh tavanı (girdi + %50) bu oranı 1,65'e çekiyor. Doğrulanmadı.
- **Katık alım kararı** (yarının ekmek parasını ayırma) dünyada duruyor; aslında hane kararıdır ve planlayıcıya taşınmalı (S7 borcu).
