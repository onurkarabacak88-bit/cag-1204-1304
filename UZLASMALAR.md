# Uzlaşmalar kaydı

Bu dosya tasarımcının ve yapay zekâların (Claude, Fable, Codex, Gemini, Google AI Studio) **üzerinde uzlaştığı** her şeyin tek listesidir: kim önerdi, kim itiraz etti, ne kararlaştırıldı, bugün durumu ne. Kararın tam metni ilgili `kararlar/K-xxxx` dosyasındadır.

Kural: bir uzlaşma ancak ölçütündeki test yeşile dönünce **uygulandı** sayılır. Uygulanmamış uzlaşmanın bir dilimi ya da bekleyen testi vardır.

Son güncelleme: 2026-12-20 (K-0011 sonrası).

## Çalışma biçimi
| Uzlaşma | Kaynak | Durum |
|---|---|---|
| Tasarımcının ya da bir yapay zekânın fikri doğru kabul edilmez; mantıklıysa geliştirilir, değilse itiraz edilir, itiraz karar dosyasına yazılır | Tasarımcı, K-0001 | Kuralda (Y1) |
| Yama yok, karar var: önce karar dosyası, önce kırmızı test, sonra kod | Tasarımcı, K-0001 | Kuralda, CI zorluyor |
| Bir yapay zekâ "daha iyi yaparsa" o işe o kurgulanır; ölçerek karar verilir | Tasarımcı | K-0005'te ölçüldü |
| **Google AI Studio denetçidir, uygulayıcı değildir** (kodu çalıştıramadığı ortamda) | K-0005 sonucu, AI Studio'nun kendi önerisi | Geçerli |
| Yapay zekâların verdiği tarihsel künye ve sayılar birincil metin görülmeden kullanılmaz (AI Studio iki kez uydurdu) | K-0005, K-0009 | Geçerli |
| Her büyük karar en az bir başka yapay zekâya denetletilir (Y4) | K-0001 | K-0008, K-0009'da yapıldı |
| Her piyasa değişikliği uzun koşuyla (10 yıl) ve aynı tohumla sakin/kıtlık karşılaştırmasıyla ölçülür | Fable, Gemini, Codex (K-0009) | Geçerli; 10 yıllık rapor var |

## Mal ve para
| Uzlaşma | Öneren / itiraz | Durum |
|---|---|---|
| Mal da para gibi defterde; parti bazlı, paylı sahiplik | K-0005 | Uygulandı (K-0006) |
| Haciz: önce nakit, sonra mal satılıp bedeli alacaklıya; ortağın hakkı küsuratına kadar korunur | Gemini (sıra), Fable ve Codex (ortak payı), AI Studio (ayrıştırma fikri) | Uygulandı (K-0006) |
| Bölünemeyen ortak mal: yalnız tam sayı pay satılır, küsurat hakkı payda kalır; ortaklığın feshi ayrı eylem | Codex itiraz etti (hepsini sat), kısmen kabul | Uygulandı; fesih dilim 4 |
| Her işlem önce doğrular, sonra yazar; yarım işlem yok | Codex, Fable | Uygulandı (K-0006) |
| Ekmek zinciri tek kaynak: mal defteri; çift sayaç yok | Codex, Fable | Uygulandı (K-0007) |
| Teklif partiye bağlı; görünen = gerçek | K-0007 | Uygulandı |

## Sayılar ve dayanak
| Uzlaşma | Öneren / itiraz | Durum |
|---|---|---|
| Kodda gömülü sayı yok; her sayı sicilde, birimi, aralığı, kaynağıyla | Tasarımcı ("100 yıllık, çok parametreli"), K-0008 | Uygulandı, test zorluyor |
| Kaynak türleri: tarih, kıyas, ölçüm, tahmin, tasarım; sahte "tarih" yazılamaz | K-0008, K-0009 (kıyas) | Uygulandı |
| Parametreler arası tutarlılık (çelişen küme reddedilir) | AI Studio | Uygulandı |
| Somun = 0,42 kg buğday girdisi (Karatay vakfiyesi) | Claude; Codex (girdi, pişmiş değil); AI Studio (müdd 100–120 kg itirazı) | Uygulandı, **birincil metinle doğrulanacak** |
| Kişi başı ekmek 1,12 somun, katık ayrı mal | Fable (hesap düzeltmesi), tasarımcı (katık şimdi) | Uygulandı (K-0011) |
| Buğday 5 pul (aralık 5–8), un 6, ekmek 9 açılış değeri | Claude; Fable (5–8 aralığı) | Uygulandı; ekmek/buğday oranı (1,8'e karşı tarihî 1–1,3) **açık** |
| Etkisiz parametreye sahte etki eklenmez; etki gerçek mekanizmadan gelir, yoksa silinir ya da "dilim N bekliyor" | Tasarımcı (etkisi olmalı) + Codex ve Fable (sahte olmasın) uzlaşması | Kısmen: `mal_satis_saati` silindi, saatler etkili oldu; kalanlar senaryo ölçümünü bekliyor |
| 100 yılda parametre yalnız tarih kaydıyla değişir (dönem değeri) | K-0008 (P6) | Dilim 6 |
| Hayatın gerçekliği bantları (yükselme, düşme, servet devri, kıtlığın yoksulu vurması) ölçülür | Tasarımcı, AI Studio (ek ölçütler) | Dilim 8 |

## Gün ve planlayıcı
| Uzlaşma | Öneren | Durum |
|---|---|---|
| Planlayıcı saat bilir; turlar gün başından sofraya yayılır | Fable, Codex, AI Studio (kapanışlar sınanmıyordu) | Uygulandı (K-0010) |
| "Son çağrı": çarşının son açık turunda eksik ekmek alınır | Claude | Uygulandı |
| Parası olan aç kalmaz, her geçerli parametrede | Tasarımcı, K-0008 bulgusu | Uygulandı; 60 rastgele kümede 0 |
| Gerçek eylem süreleri (pişirmek saatler sürer) | Codex | Dilim 3a devamı / kapasite |
| İşçi pazarı: sabah tutma, akşam ödeme | Fable, Codex | Açık (dilim 4, sözleşmelerle) |

## Piyasa
| Uzlaşma | Öneren / itiraz | Durum |
|---|---|---|
| Fiyat satıcının kararı (C), merkezî denge değil | Dördü de | Uygulandı (K-0011) |
| Eli boş dönmek fiyatı yükseltir, pahalı bulup gitmek düşürür; satılamayan mal miktarı azaltır | Codex, Fable | Uygulandı |
| Ölü bant, 3 günlük ortalama, satıcıya göre farklı uyum hızı | Fable | Uygulandı |
| Fiyat binde-pul (tam sayı kilidi yok) | Fable | Uygulandı |
| Girdi maliyeti hemen yansır; yenileme maliyeti esas | Fable, Codex, AI Studio (maliyet tabanı) | Uygulandı |
| Müşteri alıştığı satıcıya gider; bağlılık kişiden kişiye değişir | Fable | Uygulandı |
| Maliyet altı satış yasak değil, gerekçeli | Codex | Uygulandı |
| Akşam indirimi yalnız kapanış turunda | Fable | Uygulandı |
| Narh yalnız kıtlıkta ve suistimalde | Tasarımcı kararı (AI Studio, Gemini önerisi) | Uygulandı |
| Una da narh; narh yenilenir | Fable | Uygulandı |
| Narh somun ağırlığını da kapsar | Codex | Açık |
| 10× tavan değil, inceleme eşiği; şok iki kez sayılmaz | Codex | Uygulandı (tavan yok, şok yalnız köy fiyatında) |
| Değirmenci buğdayı kendi sermayesiyle alır | Ölçümde bulundu | Uygulandı |
| Batan fırıncı gündelikçiliğe düşer (düşüş yolu) | Tasarımcının "düşme de olmalı" isteği | Uygulandı |
| **Dükkânın devralınması (yükseliş yolu)** | 10 yıllık koşu bulgusu; tasarımcı "evet çöz", 23 Aralık | **Uygulandı**, K-0036. Yeni bina yapılması hâlâ açık |
| Ambar, hasat, ihtikâr maliyetleri | Codex, Fable | Açık (dilim 3b) |
| Sınırlı dış dünya: kervan bütçesi, kapasite, mevsim; köy de alıcı; dış ticaret hesabı | Dördü de; 10 yıllık koşu (para 47 kat) | Uygulandı (K-0012): şehir kesesi 10 yılda düz |
| Gündelik ve mal alımı ayrı bütçeler | Fable, Codex | Uygulandı (K-0012) |
| İşçi yalnız gerekince tutulur ve üretir | Ölçümde bulundu | Uygulandı (K-0012) |
| Batan değirmen de kapanır | Ölçümde bulundu | Uygulandı (K-0012) |
| Para stoğu ölçütü | Fable; Claude ısınmayla gevşetti; AI Studio itiraz etti (K-0013) | Fable'ın ölçütü geri kondu (bekliyor, dilim 4); ayrıca `test_para_stogu_kacmaz` |
| AI Studio denetimindeki iki kod hatası (lüks adedi, son çağrı tekrarı) | AI Studio | Uygulandı (K-0013) |
| Köy sınırsız mal kuyusu | AI Studio | Açık (dilim 3b) |
| Ürün ve işçi kararı `tur`'dan değil işletmeden türer | AI Studio | Açık (dilim 4) |
| Etkisiz parametrelerin gerekçesi sicilde | Fable, Codex (P5) | Uygulandı (K-0013), 10 parametre |
| Açılış keseleri dengenin altıda biri: düzeltilsin mi? | 10 yıllık ölçüm | Açık (kaynakla) |
| Kışın hamal açlığı %9–20 | 10 yıllık ölçüm; AI Studio: en büyük tehlike | Açık. Kök neden ölçüldü: her haneye tek kazanç sahibi; 7 boğazlı hanenin ekmeği hamalın yıllık gelirini aşıyor. Öneri: emek arzı hanedeki çalışabilir kişiden türesin; önce dört kollu ölçüm |
| Yakacak ölçülmeden eklenmez | Fable, Codex, Gemini (K-0014) | Uzlaşıldı |
| Yükümlülük nesnesi türlü (para, mal, emanet, hizmet); kalan miktar; kefil onaylı ve rücu | Fable, Codex, AI Studio (K-0014) | Uzlaşıldı, dilim 4 |
| "Zor kullan", gasp, yaralanma dilim 5'e | Dördü de (K-0014) | Uzlaşıldı |
| Pazarlık: tek karşı teklif, fiyat ve vade; tezgâh ekmeği hariç | Dördü de (K-0014) | Uzlaşıldı, dilim 4 |
| "Planlayıcı yalnız görünümden" kuralı anayasada yok (S7 sanılıyordu) | Codex | Açık: anayasaya eklenecek |
| İlk adım: gündelik sözü (Codex), hemen ardından emanet (Fable, Gemini), sonra kefil (AI Studio) | K-0014 | Uzlaşıldı: `IS_SIRASI.md` |
| Katık alım kararı planlayıcıya taşınır | Claude (S7 borcu) | Açık |

## Ertelenenler (bilerek)
| Konu | Neden | Dilim |
|---|---|---|
| Botların hırsızlığı | Tasarımcı kararı: kadı ve itibarla birlikte | 5 |
| Kaçak satış (narh altında gizli satış) | Hukuk motoru gerekir | 5 |
| Açlığın sonucu (ölüm, göç), katıksızlığın sağlığa etkisi | Nesil ve sağlık motoru | 8 |
| Veresiye, borç, kira | Sözleşme motoru | 2 (kira), 4 |

## K-0015 (21 Aralık 2026): Fable'ın 81 ölçümü ve tasarımcının 6 gözlemi
Tutanak: raporlar/2026-12-21-k0015-tartisma.md (22 madde, her birinde dört görüş).

| Konu | Kim | Durum |
|---|---|---|
| G8 eki: her hareket görünen hesapta tam bir kez | Dördü | Anayasada; test dilim 4 |
| G11 bilgi sınırı: kaynaklı ve anlı bilgi | Dördü | Anayasada; test dilim 3 |
| D4 eki: rehin mahsubu, çifte tahsil yok | Dördü | Anayasada; test dilim 4 |
| D6 nedensel zaman sırası | Codex; Claude ölçtü (5 günde 7 ihlal) | Anayasada; test dilim 3, iş sırası 1a |
| D7 kişi sürekliliği | Dördü | Anayasada; test dilim 3 |
| Varlık fiyatı getiriden türer | Fable önerdi; Codex, AI Studio itiraz | Kural değil, bant |
| Olay kotası | Dördü karşı | Yok; yalnız tekrar oranı |
| İşletme muhasebesi en öncelikli ekonomik madde | Dördü; sıra Codex'ten | İş sırası 10 |
| Usta hamallığı etiketle değil getiriyle seçer | Tasarımcı sordu; Codex uyardı | İş sırası 10 |
| Kış ölçütü çalışan/bağımlı oranıyla | Codex | K-0014 ölçütünün yerine |
| Mutluluk puanı yok; aile üyesi kendi ihtiyacı ve emeğiyle aktör | Dördü; Codex geliştirdi | İş sırası 3 |
| AI Studio'ya metin yapıştırılır, URL'ye güvenilmez | Claude (üçüncü uydurma) | Uygulanıyor |

## K-0016 (21 Aralık 2026): temaya girmeyen 16 bulgu
Tutanak: raporlar/2026-12-21-k0016-tartisma.md. Bununla Fable'ın 80 bulgusunun hepsi tartışıldı.

| Konu | Kim | Durum |
|---|---|---|
| G12 geçici olayların yaşam döngüsü | Codex; dördü aynı özde | Anayasada; test dilim 4 |
| G1 eki: zorunluluğun uygulanabilir yolu | Codex | Anayasada |
| G11 eki: anlatım gizli nedeni açıklamaz | Codex | Anayasada |
| Katık mutabakatı, katık teklif nesnesinden | Fable, Codex | İş 1e (hemen) |
| Kişiyi sormak, emanetten önce | Codex, Fable | İş 4b |
| İflas yükümlülükten; son fırın koruması geçici | Fable, Codex | İş 10 |
| Asgari dava tutarı | AI Studio, Gemini istedi; Fable, Codex karşı | Yok; dava maliyeti |

## Uygulama (21 Aralık 2026): iş sırası 1a–1e
| İş | Karar | Durum |
|---|---|---|
| 1a D6 zaman sırası | K-0017 | Bitti: sıra ihlali 0; usta işyerinde değilse üretmez |
| 1b G11 bilgi sınırı | K-0020 | Bitti: bilgi kaynaklı ve anlı; kapı bilgisi kapıda ya da ertesi sabah tellaldan |
| 1c Ekmek yaşı | K-0019 | Bitti: bayat ekmek atılmaz; küf yaşa ve mevsime bağlı |
| 1d Kişi nesnesi (asgari) | K-0021 | Bitti; haneye bağlama iş 3'te |
| 1e Katık mutabakatı | K-0018 | Bitti: katık teklif nesnesinden, mutabakat 0, görünümde |

## Fable denetimi (K-0023, 21 Aralık 2026)
| Konu | Durum |
|---|---|
| Gündelik iş görülmeden sabah ödeniyordu | Düzeltildi: akşam, çarşının son turunda |
| İşçi üretimi handa, kayıtsız | Düzeltildi: akşam, kayıtla |
| Tellal gecikmesi fiilen 0 | Düzeltildi: ertesi gün |
| İp yoktan üretiliyordu | Düzeltildi: yün köyden, 15 pul |
| Kış raporu yeniden üretilemiyordu; etki abartılıydı | Düzeltildi: 20 tohum; kalabalık hamal 0,535 → 0,309 (0,113 değil) |
| Sahte yeşil testler | Sıkılaştırıldı |
| K-0022 | Askıda (O1 200 koşu, AI Studio denetimi) |
| Kanalsız bilgi (rakip fiyatı, tercihler, ip yeri) | Düzeltildi (K-0024): dünkü ilan, satış geçmişi, çarşıda görerek |
| Kapalı kapıdan köy ve kervan işlemleri | Düzeltildi (K-0024) |

## Codex denetimi (K-0024, 21 Aralık 2026)
Codex onay vermedi; deneyle gösterdiği bulgular Claude tarafından yeniden ölçüldü.
| Bulgu | Durum |
|---|---|
| Aynı işçiye aynı gün birden çok gündelik | Düzeltildi: günde bir iş |
| İşyerini terk eden işçinin üretimi sayılıyor | Düzeltildi: iş bitene dek iş başında; ayrılan çalışmamış sayılır |
| Erken kapanan çarşıda gündelik iş bitmeden ödeniyor | Düzeltildi: asla işleme saatinden önce |
| Kaydet-yükle para geçmişini siliyor | Düzeltildi: geçmiş ve kimlik sayacı kayıtta (sürüm 11) |
| Doğmamış kişi eylem yapıyor; ölüm geriye yazılıyor | Düzeltildi |
| Kapıyı görmek eylem yoluna bağlı | Düzeltildi: tek geçiş noktası |
| Küflü ekmek önce yeniyor | Düzeltildi: sofradan önce ayıklanır |
| Biriken ham bir günde işleniyor | Düzeltildi: `usta_gunluk_isleme` |
| Hane görmediği fiyatlardan ekmek parası ayırıyor | Düzeltildi: yalnız gördüğü teklifler |
| Üç sahte yeşil test | Sıkılaştırıldı |
| G11: kese ve takvim için Bilgi kaydı mı? | Uzlaşıldı: hayır; kendi / kamusal / kaynaklı üç sınıf |
| Rakip fiyatı için "dünkü fiyat" yetmez | Kabul; şehir içi her gün açık tezgâh için geçerli, şehir dışı dilim 4 |
| Kış ölçütü: geçim oranı, 200 koşu, kümelenmiş güven aralığı, takvim | Takvim ve aralık düzeltildi; geçim oranı ölçütü ve 200 koşu açık |
| Nedensellik denetimi (her sonuç önkoşuluna bağlı) | İş 4 ile |


## Ölçüm süresi (tasarımcı, 21 Aralık 2026)
| Konu | Durum |
|---|---|
| Keşif ölçümü | 5 tohum yeter (tasarımcı: "olur deneyelim") |
| Karar ölçümü | Onaydan önce 20 tohum; denge kararı O1 gereği 200 koşu (değişmedi) |

## K-0025: kişi haneye bağlı (21 Aralık 2026)
| Konu | Durum |
|---|---|
| Hane büyüklüğü üyelerden | Bitti |
| Çocuk az yer, emek yaşla gelir | Bitti (yaşlar tahmin) |
| Ev emeği boğaz eşiği yerine geçim açığından | Bitti; K-0022'nin eşiği silindi |
| Kış ölçütü: dayanma oranı | Bitti (`test_kis_aclik_beklenen_net_gecim_orani`) |
| Aynı oranda kalabalık hane daha aç | Açık bulgu; eski adlı test bekliyor (dilim 4) |
| Rakip sırasından bağımsız fiyat, haftalık katık | Bitti |
| Doğum, ölüm, evlilik | Dilim 8 |

## Grok (xAI) oyun testi (21 Aralık 2026)
Rapor: `raporlar/2026-12-21-grok-oyun.md`. Puanlama Grok'un ücretsiz sınırı kalkınca alınacak.

## K-0026: Kayseri'de Bir Hafta ve katalog (21 Aralık 2026)
| Konu | Durum |
|---|---|
| Yön: oynanabilir hafta ölçüt, 100 yıl iskelet | Tasarımcı onayladı ("yeniden bağla") |
| Genişleme: meslek, mal, bina, ihtiyaç, eylem katalogda (M9) | Tasarımcı istedi; cırcır testi yeşil, hedef dilim 4 |
| İhtiyaç katmanları: zenginleşen hane üst katmana harcar (lüks artar) | Uzlaşıldı (tasarımcı ve beş yapay zekâ) |
| Konut: büyütme, kira, sur içi arsa sınırı, varoş | Uzlaşıldı (tasarımcı, Codex, Fable) |
| Süreç: yön kararına herkes, uygulamaya tek denetçi (Codex ve Fable sırayla) | Uzlaşıldı (Fable önerdi) |

## Roller, tasarımcının gözlemi (21 Aralık 2026)
| Konu | Durum |
|---|---|
| Tasarımcı: "ChatGPT fikir aşamasında hepsinden daha çok geliştirme ve yön gösterme üzerine kurgulamış konuşmayı" | Kayda geçti |
| Yön ve tasarım tartışmalarında ilk fikir ortağı | Codex (ChatGPT) |
| Kodu okuyarak denetim (dosya:satır) | Fable ve Codex sırayla |
| Kural denetçisi (K-0005) | AI Studio, değişmedi |

## K-0028: Bir Hafta tasarımı (21 Aralık 2026)
| Konu | Durum |
|---|---|
| İskelet Codex'ten (alternatif maliyeti, borç/iyilik/kanaat, yükümlülük–emanet–parti) | Uzlaşıldı (Fable, Gemini, AI Studio; tasarımcı kabul) |
| Kimi'den: bilgi sınırlı ekran, komşu iyiliği ve söylenti hafızası, tek ortak baskı | Uzlaşıldı |
| Selam-borç, `plan yaz`, hasada bağlı 7 günlük zincir testi | Reddedildi (G8, D4, sahte-yeşil) |
| Sekiz hayat, bu dilimde; iki halka sıralaması | Tasarımcı kararı |
| Mekanizma başına ayrı zar | Tasarımcı kabul (Fable önerisi) |
| Varış sırası niyet akışına | Ertelendi (çok oyunculu dilim) |
| "Kendiliğinden plan" pytest değil, insan deneyi | Uzlaşıldı (Fable, AI Studio, Gemini) |
| Uygulama (21 Aralık akşamı): altı madde koda geçti, `/hafta` ortak dünya | Claude; denetim bekliyor (Fable) |
| Hasan haftada söz yaşamıyor | Bulgu; H6 (konut, kira) ile |

## Sekiz yapay zekâ haftası ve revizyon (22 Aralık 2026)
| Konu | Durum |
|---|---|
| Canlı oyun, iki gün, sekiz yapay zekâ (raporlar/2026-12-22-sekiz-yapay-zeka-bir-hafta.md) | Yapıldı; 3. günde ekran çöküşü, düzeltildi |
| K-0029: kötü oyun oyuncuyu batırır, oyunu çökertmez | Tasarımcı kabul; rollerin düzeltmeleriyle (un çoğul kaynak, büyüme girdi/kredi sınırlı, "haksız açlık" tanımlanır, test ikiye bölünür) |
| K-0030 T7: olay sabit; başlatıcı görünen olaylarla eşiği geçen haneler kümesi; kimse üstlenmezse adsız topluluk ya da botlar; katılan da kaçan da bedel öder | Tasarımcı kabul (yedi rolün itirazıyla uzlaşma) |
| Bir haftalık revizyon planı (11 madde) ve mimari: çekirdekte yedi genel parça, meslek kod değil katalog; dunya.py küçülür | Tasarımcı kabul (raporlar/2026-12-22-revizyon-plani-ve-mimari.md) |
| Oranlar (40 hane dağılımı) yalnız başlangıç dünyası, "tasarım" etiketiyle; büyümeyi piyasa belirler | Uzlaşıldı (Codex, Gemini, AI Studio, Fable) |
| Gerçek dünya çeşitliliği: piyasa el değiştirir, zorunlu göç, açlıktan ölüm, hastalık, işsizlik ve işsizlikten taşınma isteği, kötü tercihle iş kurup batma, hatalı ticaretle iflas; kadı/muhtesip fahiş fiyata müdahale eder, cezalandırır ya da gözden kaçırır | Tasarımcı ilkesi (22 Aralık); her biri ayrı karar ve dilimle |
| Bilgi herkese açık değil, keşif ölmez. Hafıza gerçek dünya gibidir: duyulan şey önemsenmezse unutulur, yeniden duyulunca hatırlanır; işe yarayan tanıdık akılda kalır, yaramayan bir anlık sohbettir; sevilen yere sık gidilir; müşteri bölgedeki fırıncıları bilir ama her fırıncı her müşteriyi hatırlamaz | Tasarımcı ilkesi (22 Aralık); görünürlük işleri (fiyat hafızası, Bildiklerin) buna uyar: görülen fiyat bilinir ama eskir ve unutulur |
| Fırıncı kendi işinin sahibidir: fiyatı, un alımını, pişirmeyi kendisi belirler; oyun öneri fiyatı vermez, ustanın kendi hafızası görünür; kalem kalem devralma | Tasarımcı (T10–T13) + yedi rol; K-0032 |
| Un stoklanabilir; bozulma ve depo sınırı parametredir; kod stoku yasaklamaz | Tasarımcı (T14) + yedi rol; K-0032 |
| Narh kimseyi kesmez: ilan edilir, tavanı aşan herkes eşit kaydedilir, sonuç muhtesip/kadı hükmüyle (Şeyzerî: muhtesip fiyat koymaz) | Tasarımcı kararı, 22 Aralık; 10 yıllık ölçüm şartıyla |
| Fırıncı pişirmemeyi seçebilir; tekrarında muhtesip uyarır, sonra ceza | Tasarımcı kararı, 22 Aralık |
| Ev ekmeği ve hamuru ücretle pişiren çarşı fırını sıraya girer | Tasarımcı kararı, 22 Aralık |
| Muhtesip bir kişidir (makam / kişi / onu oynayan ayrı); önce bot, insan sonra; gözü sınırlı; ceza parası hazineye, muhtesip harçla geçinir; atama sultanın temsilcisi, görünür ölçüt | Altı rol + tasarımcı, 22 Aralık; raporlar/2026-12-22-muhtesip-tartisma-sonuc.md |
| Pişirmeyen fırın ceza değil inceleme sebebi; muhtesip teftişle nedenini ayırt eder, kasıt (istif) bulursa uyarır (K-0032 madde 7'yi yumuşatır) | Tasarımcı kabulü, 22 Aralık 18:02 |
| İlk aşamada arif yok; haber muhtesibin turundan ve şikâyet eden komşudan gelir | Tasarımcı kabulü, 22 Aralık 18:02 |
| Yakalanan esnaf rüşvet teklif edebilir ya da dostluğuna güvenebilir; muhtesip göz yumabilir | Tasarımcı kararı, 23 Aralık; K-0033 madde 5 |
| Muhtesip haksız karar verebilir; bu huzuru bozar ve kadıya gidebilir. "Kanıtsız ceza yok" koddan çıkar, kadının ölçütü olur | Tasarımcı kararı, 23 Aralık (Mistral ve Grok istemişti, Claude karşıydı); K-0033 madde 6 |
| Oyun sinyal vermez; araştırma gözcü, şahit ve şüpheli durumla ilerler | Tasarımcı kararı, 23 Aralık; K-0033 madde 2 |
| Turlar asla otomatik olmaz; muhtesip kendi düzenini kurabilir | Tasarımcı kararı, 23 Aralık; K-0033 madde 4 ("tek komutla tur" önerisi geri çekildi) |
| Kötü çalışan muhtesibi (hata, haksızlık, ihmal, tek pazara takılma) merkez uyarır, sonunda cezalandırır | Tasarımcı kararı, 23 Aralık; K-0033 madde 7 |
| Bereketli ve adaletli çarşı ileride şehri geliştirir ve zenginleştirir | Tasarımcı yönü, 23 Aralık; K-0033 madde 9 |
| Sultan oyuncu eliyle değişmez. Kadı ya da devlet erkânı sürekli hata yapar, zulme ve huzursuzluğa sebep olursa sultanın kulağına gider ve cezalandırılır | Tasarımcı kararı, 23 Aralık; K-0033 madde 7b, K-0034 |
| Sır hilecinin değil görenin ağzından çıkar; şehrin hikâyesi sunucuya ait; haksızlığın üç sınırı | Claude önerisi, tasarımcı kabulü ("kurguyu kodla", 23 Aralık 00:33); K-0033 madde 3 ve 6, K-0034 |
| Oyuncu hiçbir şey yapmayabilir ama sonucunu yaşar: bakılmayan dosya, gezilmeyen pazar, yakılmayan fırın sonuç doğurur | Tasarımcı kararı, 23 Aralık 00:33; K-0033, uygulandı |
| Kaynak merdiveni: birincil, yoksa ikincil, o da yoksa sisteme uygunluk; her şey döneme oturtulamaz | Tasarımcı kararı, 23 Aralık 00:36; K-0035 |
| Narhı yalnız kadı ilan eder; muhtesip gördüğünü yazar. Yazılmazsa kadı bilmez, kadı uyursa kıtlıkta tavan olmaz | K-0033'ün kalan maddesi, tasarımcı "tek tek düzelt", 23 Aralık; K-0037, uygulandı |
| Olağan düzen hile yapmaz: hafif kesmek, arpa katmak, narhı aşmak bir karardır; rutin oynayan oyuncunun adına verilmez | Claude, K-0037; uygulandı |
| Kazanç yapılan işe göre dengelenir; maaş, tavan ya da destekle değil, dengesizliğin nedeni düzeltilerek | Tasarımcı kararı, 23 Aralık 14:32; K-0038, uygulandı |
| Kod ve testler alan alan denetlenir (Evvel'deki gibi) | Tasarımcı sorusu, 23 Aralık 12:46; K-0038 madde 11, uygulandı |
| Kira ve giyim birlikte, ayrı kararda | Claude itirazı, K-0038 madde 9; tasarımcı onayına açık |
| Üç pazar yerine iki (çarşı ve han); vekil makamı düştü | Claude itirazı, K-0037; tasarımcı onayına açık |
