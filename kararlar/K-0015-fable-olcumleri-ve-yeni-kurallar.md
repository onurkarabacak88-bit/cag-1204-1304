# K-0015 · Fable'ın 81 ölçümü ve tasarımcının gözlemleri: beş yeni kural, iş sırasının yeniden düzeni

Tarih: 2026-12-21 · Durum: kabul. Tasarımcı: "ilk bulguları fikir açısından açın, fikirlerden sonra düzenlemeler yapılsın"; "bütün maddeleri tek tek tartışmaya açarak, atlamadan ilerleyin."

## Sorun
- Fable prototipte 70 gün oynadı, 81 mantıksız ya da aşırı şey ölçtü (raporlar/2026-12-20-fable-oyun-3.md). Bunlar 16 temaya ayrıldı.
- Tasarımcı kendi oyunundan 6 tema daha ekledi:
  - hane içi hayat;
  - servete göre davranış;
  - canlı hayvan;
  - fırsat sinyali;
  - yükseliş;
  - işletme gideri.
- Soru: bu hataların yeni çekirdekte doğamaması için ne gerekir?

## Seçenekler
- A) Her bulguyu ayrı bir yama ya da şablonla düzeltmek. Dördü de reddetti: aynı hatalar yeni biçimde döner (T6, O1).
- B) Ortak kök nedenleri anayasaya, ölçülecekleri bantlara, gerisini iş sırasına koymak. Tartışma: raporlar/2026-12-21-k0015-tartisma.md, 22 madde, her birinde dört görüş.

## Karar
B. Anayasaya beş ekleme:
- **G8 eki:** her hareket, ilgili hanenin gördüğü hesapta tam bir kez yer alır.
- **G11 bilgi sınırı:** aktör yalnız kendi görünümünden karar verir; her bilginin kaynağı ve öğrenme anı vardır, öğrenme anı olaydan önce değildir.
- **D4 eki:** hiçbir alacak kalanından fazla tahsil edilmez; rehin mahsup edilir, fazlası döner.
- **D6 nedensel zaman sırası** (Codex): sonuç gerçekleşme anından önce kullanılamaz; hareketler anlarına göre sırayla işlenir.
- **D7 kişi sürekliliği:** kimlik tekil; ölü kişi eylem yapamaz; tereke tasfiyesi sürer.

İş sırası yeniden düzenlendi (`IS_SIRASI.md`). Önemli değişiklikler:
- Kış ölçümünden önce üç iş geliyor: D6, ekmek yaşı ve kişi nesnesi.
- K-0014'ün kış ölçütü Codex'in ölçütüyle değişti.
- İşletme muhasebesi (T22) en öncelikli ekonomik madde.

## Neden
- Bulguların çoğu üç ortak kök nedene iniyor:
  - zamanın sırası (D6, G11);
  - kişinin yokluğu (D7, kişi nesnesi);
  - işletmenin muhasebesizliği (T22).
- Bunlar düzelmeden yapılan uzun koşu ölçümleri yanıltıcı olur. Örneğin bugün akşam yazılan ham alım sabahki satıştan önce işleniyor.
- Claude ölçtü: 5 günde 7 kez zaman sırası bozuluyor. Bu, D6'nın kırmızı testi.

## Ölçüt
- `test_defter_zaman_sirasi`, `test_gelecek_gelir_sabahtan_harcanamaz`, `test_ayni_anda_is_ve_uretim_yok`, `test_bilgi_kaynagi_ve_zamani`, `test_gorunumde_kanalsiz_bilgi_yok`, `test_olu_kisi_eylem_yapamaz`, `test_kis_aclik_calisan_bagimli_orani`, `test_ekmek_parti_yasi_ve_fire` (beklemede: dilim 3)
- `test_gorunum_defter_birebir`, `test_rehin_mahsup_ve_fazla_iadesi`, `test_sepet_teklif_tahsilat_ayni`, `test_isletme_kar_zarar_ve_nakit`, `test_servet_ve_firsat_maliyeti_eylem_dagilimi`, `test_rutin_karar_gerektiginde_durur`, `test_yuk_hayvani_kapasite_ve_yem` (beklemede: dilim 4)

## İtirazlar
- **Codex, Fable'a (T8):** "varlık fiyatı getiriden türer" kural olmasın; zorunlu satış ve bilgi farkı bunu bozar. AI Studio Codex'e, Gemini Fable'a katıldı. **Karar:** bant (kural değil).
- **Codex, Fable'a (T22):** "çekirdekte kira dışında gider yok" yanlış; ham madde, yakıt, buğday, katık, gündelik var. Eksik olan sabit gider, aşınma, işletme muhasebesi. **Karar:** Codex haklı.
- **Codex, tasarımcıya (T18):** "parası olan hamallık yapmaz" sabitlenirse toplumsal hareketlilik ölür. **Karar:** etiketle değil, getiri ve fırsat maliyetiyle.
- **Codex, Claude'a (K-0014 kış ölçütü):** aile büyüklüğünden bağımsız açlık gerçekçi değil. **Karar:** kabul, `test_kis_aclik_calisan_bagimli_orani`.
- **Gemini, Fable'a (T10):** "çekirdekte doğru" denetlenmeden kabul edilmez. **Karar:** Claude denetledi, `test_narh_tavan` geçiyor.
- **Fable, Claude'a (T6):** ayda olay bandı yama olur (O1). Dördü de aynı görüşte; kota yok, yalnız tekrar oranı.
- **Codex'in T7 önerisi** (eylem süresi D5'e kural): azınlıkta kaldı, iş sırasına girdi.
- **AI Studio:** K-0015'te üçüncü kez uydurdu. Okuduğunu söylediği URL'lerdeki temalar yerine kendi temalarını yazdı. Metin yapıştırılınca doğru cevap verdi. **Karar:** bundan sonra AI Studio'ya metin her zaman yapıştırılır, URL'ye güvenilmez. Denetçi rolü (K-0005) sürer ama her denetimi alıntıyla sınanır.
