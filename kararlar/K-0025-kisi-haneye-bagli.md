# K-0025 · Kişi haneye bağlanır; ev emeği geçim açığından; kış ölçütü dayanma oranı

Tarih: 2026-12-21 · Durum: kabul (ölçüm ekte); K-0022'nin boğaz eşiği bununla yerini aldı

## Sorun
- **Hane büyüklüğü:** hâlâ tek bir sayıydı (`Hane.kisi`). Kişi nesnesi (K-0021) dünyaya bağlı değildi.
- **Çocuk ve emek:** Çocuk yetişkin kadar yiyordu. Emek arzı "beş boğaz ve üstü" eşiğinden geliyordu (`ev_emegi_esik`, K-0022). Bu yüzden:
  - 2 yetişkin + 3 çocuk ile 4 yetişkin + 1 çocuk aynı sayılıyordu (Codex).
  - 4 kişilik, işsiz kalmış bir hane hiç eğiremiyordu.
- **Kış ölçütü** (`test_kis_aclik_calisan_bagimli_orani`, Codex'in K-0015 ölçütü) kişiler bağlanınca boşa düştü. Her oran grubunda tek büyüklük kaldığı için sapma hep 0 çıkıyor, test sahte yeşil oluyordu (Claude ölçtü: 4 tohumda 0,0).
- **Codex'in K-0024 denetiminden kalanlar:**
  - Rakip fiyatı ilk gün güncelleme sırasına bağlıydı.
  - Bekleyen dört test yalnız bir adın var olup olmadığını sınıyordu.
  - Haftalık katık stoklanamıyordu.
- **Şok testi** (`test_sok_sonumlenir_ve_geri_doner`) tek tohumda, tek genlikle beklenmedik şekilde geçti (XPASS). Yani sönümü hiç sınamıyordu.

## Seçenekler
**Hane büyüklüğü:**
- (a) `Hane.kisi` kalsın, kişiler yanında dursun.
- (b) Büyüklük üye listesinden türesin (Codex).

**Ev emeği:**
- (a) Yeni bir boğaz eşiği.
- (b) Fable'ın geçim oranı: tek kazanç geçimi karşılıyor mu?
- (c) Hanenin kendi kesesinin gidişi.

**Kış ölçütü:**
- (a) Çalışan/bağımlı oranı.
- (b) Fable'ın geçim oranı: net gelir ÷ zorunlu gıda gideri.
- (c) Codex'in eki: kış başı nakit de sayılsın → **dayanma oranı**.

## Karar
**Kişi ve hane:**
- `Hane.uyeler`: kişi kimlikleri. `Hane.kisi` kaldırıldı.
- Büyüklük (`uye_sayisi`), tüketim ve emek yaşayan üyelerden türer. Yaş saklanmaz; doğum anından ve dünyanın saatinden hesaplanır.
- Açılış bileşimi: `acilis_yetiskin` (2) yetişkin, gerisi çocuk. En büyük çocuk `ilk_cocuk_yas` (10), aralar `cocuk_arasi_yil` (2).
- Çocuk (`yetiskin_yasi` 15 altı) yetişkinin `cocuk_tuketim_binde` (600) kadar ekmek ve katık yer.
- `kisi_basi_ekmek_binde` artık **yetişkin eşdeğeri** olarak okunur (P&Ş'nin kişi başı ortalaması; aşağıdaki itiraza bakın).
- Emek arzı = `calisma_yasi` (12) ve üstü yaşayan üye sayısı.
- Bu yaş ve katsayıların hepsi tahmindir. 1211 Kayseri için birincil kaynak yok (Codex da doğrulayamadı).

**Ev emeği:** (c), Fable'ın (b) fikrinin hanenin bilebileceği biçimi. İkinci bir çalışabilir el varsa ve hanenin kendi kesesi son `gecim_bakis_gun` (30, tasarım) gündür eriyorsa ikinci el ip eğirir. Hane yalnız kendi kesesini bilir (G11). `ev_emegi_esik` silindi (P7 → P8).

**Kış ölçütü:** (c).
- `piyasa.gecim_orani`: dönemdeki gelen para − işin gideri, bölü zorunlu gıda gideri. Gıda gideri ihtiyaç × dönemin ortalama fiyatıyla hesaplanır; harcanan parayla değil, çünkü aç kalan az harcar.
- `piyasa.kis_dayanma_orani`: (kış başı kese + kış öncesi gelir hızıyla beklenen gelir) ÷ kışın zorunlu gideri. Kış öncesi 120 günden hesaplanır (Codex: beklenen gelir dönem öncesi gözlemden).
- Yeni ölçüt `test_kis_aclik_beklenen_net_gecim_orani`:
  - Dayanma oranı ≥ 1 olan hanenin kış açlığı < 0,05.
  - Açlığın en az %80'i oranı < 1 olan hanelerde.
  - İki grup da gözlenmeli; gözlem yoksa test geçmez.
- Eski ad (`test_kis_aclik_calisan_bagimli_orani`) eski kararların ölçütü olarak kalır. Aynı iddiayı (aynı oranda aile büyüklüğü fark etmez) dayanma oranı aralıklarıyla sınar. Şu an **kırmızı** (strict xfail, dilim 4); bulguya bakın.

**Codex'ten kalanlar:**
- Satıcının ilk ilanı açılışta yazılır; rakip fiyatı ilk gün de dünkü ilandır. Kanıt: `test_rakip_siralamasindan_bagimsiz_fiyat_karari`, ters sırayla aynı fiyatlar.
- Niyet `{"e": "ekmek_al", "katik_gun": 7}` haftalık katık alır; yarının ekmek parası yine önce ayrılır.
- Bekleyen dört test (sepet, fırsat maliyeti, rutin, yük hayvanı) artık davranış istiyor; bir adın var olması yetmiyor.

**Şok testi:** beş tohum (5–9) ve en az iki genlik ister. Dürüstçe kırmızıdır, bekler.

**Kayıt:** sürüm 12. Göç `_goc_11_12`, eski kayıttaki kişi sayısını açılış kuralıyla üyelere çevirir.

## Neden
- (b) Codex'in kuralı: aynı bilgiyi iki sayaç tutmaz. Ölüm de doğum da (dilim 8) üye listesine dokunur, ayrı bir sayıya değil.
- Ev emeği (c): "beş boğaz" yalnız sonucun vekiliydi, asıl neden tek kazancın yetmemesi. Hanenin bunu bilebileceği tek dürüst yol kendi kesesidir. Böylece işsiz kalan 4 kişilik hane de eğirir, kesesi artan 6 kişilik hane eğirmez.
- Dayanma oranı: 3 tohum × 3 yıllık keşifte (`deneme/gecim_olcumu.py`) ham geçim oranı, açlığı açıklamadı: oranı < 0,8 olan küçük haneler hiç aç kalmadı, çünkü keseleri vardı. Kese eklenince:

| Dayanma oranı | Kış açlığı |
|---|---|
| < 0,8 | ~0,42 |
| ≥ 1,5 | 0 |

## Bulgu (çözülmedi, kayda geçti)
- Aynı dayanma aralığında (0,75–1,0) 5–6 kişilik hamal hanesi kışın ~0,37 aç, 4 kişilik 0.
- Tek hane incelemesi (tohum 0):
  - 5 kişilik hane: kışta günde ~45 pul kazanıyor, ekmeği ~50 pul.
  - 4 kişilik hane: ~48 pul kazanıyor, ekmeği ~43 pul.
- Kış geliri yazınkinden düşük. Kış öncesi oran bunu görmüyor; büyük hane ise payı kaldıramıyor.
- Bu hata değil, ölçünün eksiği. Kışlık geliri öngören ölçü ya da kış ekonomisi (veresiye, iş 7) gerekiyor. Test bu yüzden bekliyor.

## Ölçüt
Yeni testler:
- `test_hane_buyuklugu_uyelerden_turer`
- `test_cocuk_yetiskin_kadar_tuketmez`
- `test_ayni_buyuklukte_farkli_bilesim`
- `test_olu_uyenin_emegi_ve_tuketimi_duser`
- `test_kisi_yas_alinca_emek_kapasitesi_degisebilir`
- `test_ikinci_yetiskin_yoksa_ip_egirilmez`
- `test_ev_emegi_gecim_acigindan`
- `test_kisi_ve_uyelik_kayitla_doner`
- `test_kis_aclik_beklenen_net_gecim_orani`
- `test_rakip_siralamasindan_bagimsiz_fiyat_karari`
- `test_haftalik_katik_stoklama`

Değişen testler:
- `test_hane_emek_arzi_kisi_sayisindan`: eğiren her hane iki el sahibi; yünü boşa gitmedi.
- `test_dokumaci_yalniz_bildigi_evden_ip_alir`: 90 gün.

10 yıllık ölçüm (20 tohum) ve duyarlılık: raporlar ekte (UZLASMALAR'da).

## İtirazlar
- **Claude, kendine (kişi başı ekmek):** P&Ş'nin 172 kg/yıl değeri nüfus ortalamasıdır, yani çocuklar içindedir. Aynı değeri yetişkin eşdeğeri saymak şehrin ekmek talebini düşürür. Ölçüldü (tohum 0, açılış): 133 kişinin günlük ekmek ihtiyacı 168 somundan 136 somuna iner (%19). Çocuklar büyüdükçe on yılda yeniden artar. Ortalamaya geri çekmek (yetişkin değerini türetmek) ayrı bir karar ister; birincil metin görülmeden sayı değişmez.
- **Codex (kese bilgisi):** uzaktaki kişi evdeki keseyi bilmemeli. Cevap: hane hâlâ tek konum taşıyor. Kese izi akşam, hane evdeyken okunuyor sayılır. Kişi kendi konumunu taşıyınca (dilim 4, kişiyi sormak) yeniden bakılacak.
- **Codex (200 koşu):** 3 tohumluk test keşif ölçüsüdür, denge kararı değildir. Cevap: kabul. Denge kararı için O1 koşusu ayrı yapılır.
- **Fable'ın geçim oranı ham haliyle:** açlığı açıklamadı (yukarıdaki keşif). Kese eklenmiş hali benimsendi.
- **Açık:** kimse yaşlanıp ölmüyor ve kimse doğmuyor. On yılda çocuklar büyüyor ama ölüm yok. 100 yıl için dilim 8 (doğum, ölüm, miras) şart.
