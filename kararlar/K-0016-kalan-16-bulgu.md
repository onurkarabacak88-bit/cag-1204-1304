# K-0016 · K-0015'te temaya girmeyen 16 bulgu: G12, G1 eki, G11 eki; katık mutabakatı ve kişi arama öne alındı

Tarih: 2026-12-21 · Durum: kabul. Tasarımcı: "80 küsur kusur buldu, hepsini tartışmaya açtın mı?" Cevap hayırdı; bu kararla 80 bulgunun hepsi tartışıldı.

## Sorun
K-0015'te Fable'ın 80 bulgusunun 64'ü 16 temaya ayrıldı. 16 bulgu hiç tartışılmadı: 5, 11, 18, 29, 35, 36, 43, 47, 56, 57, 58, 60, 71, 74, 76, 77.

## Seçenekler
- A) Temaya girmediği için önemsiz saymak. Reddedildi: Codex'in en önemli bulduğu (77, kişiyi aramak) ve yeni bir kural doğuran (11) bunların içinde.
- B) Tek tek dört yapay zekâya sormak. Tutanak: raporlar/2026-12-21-k0016-tartisma.md.

## Karar
B. Anayasaya üç ekleme:
- **G12 (yeni):** geçici olayların yaşam döngüsü (Codex).
- **G1 eki:** zorunluluğun uygulanabilir yolu var.
- **G11 eki:** anlatım da bilgi sınırına uyar.

İş sırası:
- **1e katık mutabakatı (hemen).** Her satış teklif nesnesinden geçer, görünüm katığı içerir.
- **4b kişiyi sormak**, emanetten önce.
- **10'a:** iflas ödenemeyen yükümlülükten doğar; son fırın koruması devralmayla kalkar.
- **13'e:** dava maliyeti; hükmedilen, tahsil edilen ve kalan alacak ayrı.
- **14'e:** iyilik ve küslük haberle.
- **Kişi nesnesine:** taşınan kese.

## Neden
Prototipteki 16 hatanın çoğu çekirdekte zaten G4, G8, G9 ya da G10 ile yasak. Ama üç yerde kural yoktu:
- cevap bekleyen olayın ömrü;
- oyunun kendi zorunluluğunun uygulanabilirliği;
- anlatımın bilgi sınırı.

Ayrıca iki şey denetimsiz kalmıştı, Claude doğruladı:
- Katık hiçbir testte geçmiyor, görünümde yok.
- İflas nakitten değil pişirememekten doğuyor.

## Ölçüt
- `test_katik_alim_tuketim_mutabakati`, `test_her_satis_teklif_nesnesinden` (beklemede: dilim 3)
- `test_suresi_dolan_olay_tekrar_cozulmez`, `test_baska_aktor_olayi_cozebilir`, `test_uyuyan_aktor_dunyayi_durdurmaz`, `test_zorunlu_islemin_uygulanabilir_yolu_var`, `test_anlatim_bilinmeyen_nedeni_aciklamaz`, `test_kisi_sorulur_cevap_kaynakli_ve_yanilabilir`, `test_son_firinci_iflas_edebilir_firin_devredilebilir`, `test_yankesici_yalniz_tasinan_paraya_erisir` (beklemede: dilim 4)

## İtirazlar
- **Codex, Claude'a (57):** aramanın süresini tartıştın, asıl çelişkiyi atladın ("dünün ordugâhı" denirken 6 gün geçmişti); bulunan mal sonlu olmalı. Kabul.
- **Codex, Claude'a (47):** nedenin oyuncuya otomatik gösterilmesine karşı; araştırmak oyunun parçası. Kabul, G11 eki.
- **Fable, Claude'a (71):** "iflas var" demek eksikti; iflas nakde bakmıyor. Kabul, doğrulandı.
- **Codex (71):** son fırını kapatmamak geçici bir önlem; işletmeci batabilmeli, bina kalmalı. Kabul, iş 10.
- **AI Studio ve Gemini (76):** asgari dava tutarı konsun. **Fable ve Codex karşı:** eşik yama olur, küçük davayı dava açmanın maliyeti eler; 0,03 G'nin arkasında yıllık husumet olabilir. **Karar:** eşik yok.
- **AI Studio (36):** "hazır bulunma" kuralı istedi. G10 zaten kapsıyor (G10 kendisine verilen metinde yoktu). Yeni kural yok.
- **Gemini (60):** ayrı madde değil, test açığı. Kabul, 43 ile birleşti.
- **Fable, kendine (29):** "itibar etkisi" beklentisi G5'e aykırıydı; geri aldı.
