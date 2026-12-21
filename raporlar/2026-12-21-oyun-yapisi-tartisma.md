# Oyun yapısı tartışması: "Sığ mı, nasıl bir oyun olmalı?" (21 Aralık 2026)

Soru: `raporlar/2026-12-21-oyun-yapisi-tartisma-istegi.md`.
- AI Studio, Gemini ve Mistral'e metin yapıştırıldı.
- Codex GitHub'dan okudu.
- Fable depoyu okudu.
- Grok sınır kalkınca sorulacak. Kimi giriş istediği için dışarıda kaldı.

Aşağıda her yapay zekânın cevabı Claude'un özetiyle yazıldı (ses ve yargılar onların).

## AI Studio (Google)
1. **Sığ mı:**
   - **Haklı olan:** oynanan deneyim sığ (Grok'un bulguları). Borç, hukuk, ölüm-miras ve büyüme olmadığı için yükselme-düşme gerilimi yok.
   - **Haksız olan:** "her şey saçma" sözü. Ortada kötü bir oyun yok; henüz oyun katmanı giydirilmemiş sağlam bir iktisadi motor var.
2. **Kimlik:** şehir kurma değil, "tarihî kent yaşamı ve hane/meslek yükseliş-düşüş simülasyonu".
   - **Alınacaklar:** CK'den aile, kuşak ve borç-minnet bağları. M&B/Kenshi'den oyuncunun tanrı değil sıradan aktör olması. DF'den her olayın arkasında gerçek kayıt. Victoria'dan fiyatın ve sınıf baskısının nüfus-hammadde dengesinden türemesi.
   - **Kaçınılacaklar:** Banished/Medieval Dynasty gibi oyuncuyu bütün şehri planlayan valiye çevirmek. RimWorld'ün dışarıdan rastgele felaket atan "drama yönetmeni". DF'nin detay şişkinliği.
3. **Bir hafta mı, 100 yıl mı:** ikisi de saf hâliyle tuzak.
   - "Oynanabilir 1 mevsimlik (90 gün) dikey dilim + 100 yılla uyumlu sade kurallar."
   - Önce haftalık ritim: pazar, cuma, borç vadesi, hammadde-üretim-satış, muhtesip/kadı müdahalesi.
4. **Botlar:** 6 çekirdek rol:
   - esnaf/üretici,
   - hamal/gündelikçi,
   - tüccar/kervancı/sermaye sahibi,
   - kadı ve muhtesip/subaşı,
   - fırsatçı/suçlu ("kötü ırk" değil; yoksulluk ve düşük yakalanma riskiyle suça kayan),
   - bina ustası.

   **İlk:** esnaf-hammadde-tüccar zinciri, hemen ardından kadı ve muhtesip.

   **Karar:** her rol için ayrı yapay zekâ yazılmasın; tek karar motoru çalışsın: acil ihtiyaç → bildiği işlerin net getirisi → güven süzgeci → ceza riski.
5. **Büyüme:** arka planda ama oyuncunun hayatına dokunan sahne olmalı: kira artışı, yeni komşu, sermaye biriktirenin dükkân yaptırması, salgın ve göçle emeğin pahalanması. Bina yerleştirme ekranı yok.
6. **Tekrar oynanabilirlik:** yalnız farklı meslekte doğmak 3 oyunda tükenir. Gerekenler:
   - şokların zamanlaması ve sınıflara farklı etkisi,
   - bağlayıcı ağ (borç, kefalet, sır, tanıklık),
   - para dışı yükseliş (esnaf kethüdalığı, muhtesip yardımcılığı, kadılık),
   - kuşak geçişi.
7. **İlk üç iş:**
   1. Yaşayan çarşı: fiyat ayrışması, odun ve hammadde akışı, sessiz eylemler, günlük-para senkronu.
   2. Yükümlülük (borç, vade, kefil) + asgari kadı/muhtesip döngüsü.
   3. Doğum-ölüm-miras + olaya dayalı hafıza/diyalog.
8. **Başarısızlık yolları:**
   - kapsam patlaması,
   - çekirdek ile oyuncunun gördüğü yüz arasındaki kopukluk,
   - aşırı kuralcılık ve tarihsel mikro-detay takıntısı.
9. **Puan:** vizyon 9 · derinlik 4 · teknik 8 · eğlence potansiyeli 7,5.

## Gemini (Google)
1. **Sığ mı:**
   - **Haklı olan:** deneyim sığ, 2–3 oyunda tükenme riski yüksek. Muhasebe doğruluğu tek başına dramatik sürtünme (çatışma, rol, sonuç) üretmez.
   - **Haksız olan:** "her şey saçma" sözü çekirdeğe haksızlık.
2. **Referanslar:**
   - **DF/RimWorld:** çıktıların çarpışması alınsın; arayüz ve mikromanaj duvarından kaçınılsın.
   - **CK:** soy, miras, husumet alınsın; harita boyamaya kayılmasın.
   - **M&B/Kenshi:** oyuncusuz dönen dünya, yol tehlikesi, sokak seviyesinde yükseliş alınsın; savaş döngüsü ticareti ezmesin.
   - **Banished/Victoria:** kıtlık ve mevsim zinciri alınsın; oyuncu "Excel yöneticisi"ne dönmesin.
   - **Medieval Dynasty:** hane ritmi alınsın; risksiz doğrusal ilerlemeden kaçınılsın.
3. **Bir hafta mı, 100 yıl mı:** karışım: "dikey dilim + çok ölçekli tik". 100 yılın kaba iskeleti üstünde 7–14 günlük kriz pencereleri: kıtlık, borç vadesi, mahkeme, baskın.
4. **Botlar:**
   - **En az roller:** üretici, taşıyıcı (hamal/kervancı), tefeci/alacaklı, kadı/muhtesip, subaşı/zabit, hırsız/kaçakçı.
   - **İlk:** kredi/borç + denetim, sonra hamal/kervancı. İnşaatçı en sona.
   - **Karar sırası:** ihtiyaç → çıkar → ilişki/bilgi → risk/ceza.
5. **Büyüme:** arka planda ama görünür sonuçlarla: kira artışı, barınma sınırı, iş rekabeti, miras bölünmesi. İnşaat simülatörü değil.
6. **Tekrar oynanabilirlik:**
   - asimetrik ve kırılgan başlangıçlar (borçla, sakatlıkla, düşmanlıkla başlamak),
   - tek "en iyi rota" bırakmayan çapraz sistemler,
   - önceki kuşakların izleri.
7. **İlk üç iş:**
   1. Defter-arayüz-eylem senkronu.
   2. Yükümlülük + karşı teklif + mağdur hafızası.
   3. Kadı/subaşı/muhtesip + tek sokakta 7 günlük kriz döngüsü.
8. **Başarısızlık yolları:**
   - "muhasebe mükemmelliği tuzağı": yıllarca test yazıp oynanabilir bir "ilk 30 dakika" çıkaramamak,
   - kural ve şablon şişmesi,
   - çok oyunculuya ya da görsele erken sıçrama.
9. **Puan:** vizyon 8,5 · derinlik 4,5 · teknik 7 · eğlence 6.

## Mistral Small 4 (Duck.ai)
1. **Sığ mı:**
   - **Haklı olan:** ekonomik tutarsızlıklar, botların tekdüzeliği, haftalık olay yoğunluğunun eksikliği.
   - **Haksız olan:** 100 yıl fikri ve ekonomik temel.
2. **Referanslar:**
   - **Alınacaklar:** DF/RimWorld'den kişilikli botlar, zaman akışı, inşa. CK3'ten siyasi ve sosyal ilişki, hukuk. Banished'tan nüfus ve kaynak. Medieval Dynasty'den gündelik yaşam.
   - **Kaçınılacaklar:** tekdüzelik ve aşırı karmaşıklık.
3. **Bir hafta mı, 100 yıl mı:** önce bir hafta ayrıntılı kurulsun: ekonomik, sosyal, siyasi ve doğa olayları.
4. **Roller:**
   - **Sıra:** esnaf/fırıncı/zanaatkâr → kadı/zabit/vergi memuru → tüccar → hekim/ebe → din adamı.
   - **Botlar:** kişilik + hedef + bilgi sınırı.
5. **Büyüme:** arka planda ama önemli.
6. **Tekrar oynanabilirlik:** rastgele olaylar, farklı başlangıçlar, çok oyunculu rekabet, kısa ve uzun hedefler.
7. **Sıra:** önce bir haftalık olay yoğunluğu, sonra bot çeşitliliği, sonra hukuk.
8. **Başarısızlık yolları:** gerçeklik hissinin kaybı, aşırı karmaşa, tekdüzelik.
9. **Puan:** vizyon 9 · derinlik 6 · teknik 8 · eğlence 7.
10. **Claude'un notu:** cevap öbürlerinden daha genel; somut mekanizma ve kanıt az. Küçük model.

## Codex (OpenAI, GPT-6.3 Astra)
Dört dosyanın tamamını okudu. Kendi 60 günlük oyununu (İbrahim) da kanıt olarak kullandı.

**1. Sığ mı?** Oynanış bakımından evet, simülasyon altyapısı bakımından hayır.
- **Derinlik vaat eden kanıtlar:**
  - Stok sınırı (8 istenir, 4 verilir).
  - Ham maddesi bitince saracın kazancının düşmesi.
  - Codex'in kendi oyunu: Değirmenci Kasım'ın kesesini geri verdikten 17 gün sonra onun aleyhine şahitlik etmesi gerçek bir ahlaki ikilem yarattı. Hovhannes'e kefil oldu; Hovhannes 15 gün sonra ödeyemedi, borcu Codex kendi kesesinden ödedi.
- **Kaygıyı doğrulayanlar:**
  - Deri yok, odun alınamıyor.
  - Attar dükkânı kiralamak hayatını değiştirmedi; rutin onu eski işine geri götürdü.
  - Fable 70 günde ciddi bir düşüş yaşamadan 296 G'ye ulaştı; Codex 10 G'den 199 G'ye çıktı ve son 20 günü yalnız testi bitirmek için oynadı.
- **Ortak sorun:** "Oyuncunun bir amacı olduğunda dünya ona yeterince karşılık vermiyor."
- **Grok'a itirazı:** Dört fırının aynı fiyatta olması tek başına hata değil. Asıl sorun, "pahalı" denen fırıncının farkının ne davranışta ne üründe görünmesi.

**2. Kimlik:** Tarihî dünyada aile ve toplumsal yükseliş merkezli, açık uçlu bir hayat simülasyonu. Oyuncu yönetici değil, şehirde yer edinmeye çalışan biri.
- **En yakın referanslar:** The Guild 2 ve Kenshi, artı CK'nin aile ilkeleri.
- **Kingdom Come:** toplumsal konumun ve davranışın önem taşıması alınsın.
- **Tablo, kısaca:**

| Oyun | Alınacak | Kaçınılacak |
|---|---|---|
| Dwarf Fortress | Bağlı sistemler | Oyuncunun anlayamayacağı gizli hesap |
| Crusader Kings | Akrabalık ve miras | Her hayatı entrikaya çevirmek |
| RimWorld | Küçük sorunların birbirine bağlanması | Yapay felaket göndermek |
| Bannerlord | Sıradan bireyden yükselmek | Savaşı nihai hedef yapmak |
| Kenshi | Oyuncudan bağımsız yaşayan dünya, yenilgiden sonra devam | Angarya |
| Banished | Mevsim-konut-nüfus bağı | Bütün emeği oyuncuya yönettirmek |
| Victoria 3 | Hayat standardı | İnsanı istatistiğe indirgemek |
| Medieval Dynasty | Ev ve aile kurmak | Her ihtiyacı oyuncuya ürettirmek |
| The Guild 2 | İşletme, aile itibarı, kamusal makam | Makamı satın alınan basamak yapmak |

- **Özgün fark:** Tarihî sonuç değişmez; kuşatma olur. Oyuncunun o sırada ne yaşadığı kendi hayatının sonucudur.

**3. Bir hafta mı, 100 yıl mı:** Kesin tercihi önce oynanabilir bir hafta; 100 yıllık sınama da sürsün. Ama "her ayrıntı" mümkün değil, seçim yapılmalı.
- **"Kayseri'de yaşayan yedi gün":** beş başlangıç rolü (hamal, saraç, fırıncı, küçük tüccar, köylü) birbirine gerçekten ihtiyaç duysun.
- **Örnek bir hafta (takvime sabitlenmeden, sistemlerden doğmalı):** kervan gelir, sipariş için deri eksik kalır, kira vadesi gelir, bir çatı çöker, teslim gecikir, çarşıda eksik tartı kavgası çıkar, düğün olur.
- **Bitti ölçütü:**
  - her meslek gerçekten yapılabilir;
  - her ihtiyacın birden fazla karşılanma yolu var;
  - bir karar sonraki günlere yansır;
  - oyuncu olmadan da şehir yaşar;
  - aynı hafta farklı karakterle farklı geçer.
- **Ölçek merdiveni:**

| Süre | Sınanacak soru |
|---|---|
| 7 gün | Eğlenceli mi? |
| 30 gün | Kararlar kalıcı mı? |
| 1 yıl | Mevsimler stratejiyi değiştiriyor mu? |
| 10 yıl | İşletme, servet ve nüfus hareketli mi? |
| 100 yıl | Kuşaklar ve kurumlar birbirinin yerini alıyor mu? |

**4. Botlar ve kurumlar:** İlk oynanabilir şehirde yaklaşık 16 işlevsel rol (tasarım önerisi).

| Grup | Roller | Öncelik |
|---|---|---|
| Gıda | Köylü, değirmenci, fırıncı, kasap | 1 |
| Emek ve nakliye | Hamal, oduncu, kervancı | 1 |
| Üretim | Debbağ, saraç, dokumacı | 1 |
| Ticaret | Tüccar, sarraf | 1 |
| Barınma | Yapı ustası | 2 |
| Düzen | Kadı, muhtesip, güvenlik görevlisi | 2 |

- **Hırsız ve yağmacı:** "Şehirde üç hırsız olsun" demeye itiraz ediyor. Hırsızlık önce bir davranış olmalı: borçlu hamal çalar, tüccar çalıntı mal alır.
- **Kurumlar duruma göre uyanır:**
  - kadı: başvuru ve delil gelince,
  - muhtesip: şikâyet ve tartı denetimi,
  - güvenlik görevlisi: ihbar ve devriye,
  - yapı ustası: onarım ihtiyacı.

  Hepsinin zamanı sınırlıdır: kadı bir günde 50 davaya bakamaz.
- **Botun karar soruları (sırayla):**
  1. Bugün neye ihtiyacım var?
  2. Kime sözüm var?
  3. Neye erişebilirim?
  4. Ne biliyorum, hangi bilgim eskidi?
  5. Ne kazanır, ne kaybederim?
  6. Kime güvenirim?
  7. Uzun vadede neye ulaşmak istiyorum?

  Son madde bugün en çok eksik olan: botların kendi gelecek planları olmalı (ör. oğluna dükkân almak için üç yıldır para biriktiren saraç).

**5. Büyüme:** Şehrin değişimi simülasyonun merkezinde olmalı, şehrin yönetimi değil.
- **En küçük konut sistemi:** sahip, oturan hane, kapasite, kira, fiziksel durum, mahalle.
- **Zincir:** göç → konut talebi → kira baskısı → birlikte oturma ya da taşınma → inşaat → işçilik ve malzeme.
- **35 haneyi 100 yıl sabit tutmak "büyük hata":** haneler bölünmeli, birleşmeli, göç etmeli, bitmeli.

**6. Tekrar oynanabilirlik:** daha fazla rastgele olay değil, altı farklılık kaynağı:
- **A. Başlangıç hayatı:** aynı meslekte iki hamal bile farklı başlasın (bekâr/üç çocuklu, borçsuz/kefalet borçlu, eşekli/kiracı, tanıdıklı/yabancı, sağlıklı/eski yaralı).
- **B. Geçmişi olan dünya:** ödenmemiş borçlar, yarım ortaklıklar, süren davalar.
- **C. Birden fazla başarı tanımı:** servet, aile güvenliği, nüfuz, ustalık, kamu hizmeti.
- **D. Başarısızlıktan sonra oynanabilir hayat:** iflas eden usta yeniden kalfa olur. Codex bunu en önemli madde sayıyor.
- **E. Birbirine bağlanan olaylar:** çırak hastalanır → fırın az ekmek çıkarır → müşteri gider → borç ödenemez → kayınbiraderi kefil olur → sizin deri paranız gecikir.
- **F. Kararların hatırlanması:** Bunun binlerce farklı cümle yazmaktan daha değerli olduğunu söylüyor.

**7. Sıra:** Ekonomiyle başlamak doğruydu; ama oynanışı sınamayı sürekli ertelemek yanlış.
- **IS_SIRASI'nda iki tutarsızlık:** metin arayüzü yan işte duruyor (ana iş olmalı); işletme muhasebesi "en öncelikli" denip 10. sırada.
- **İlk üç iş:**
  1. **Çekirdeği hemen oynanabilir yapmak:** donmuş prototipten bağımsız sade bir metin arayüzü (durum, konum, bilinen kişiler, eylemler, tarihli bilgiler, günlük hesap, verilmiş sözler, sonuçlar, başarısızlık nedeni). Bitti ölçütü: beş meslekten biriyle gerçek bir oyuncu yardımsız yedi gün yaşar ve parasının nereden geldiğini açıklayabilir.
  2. **Saraç üzerinden bir haftalık işletme ve aile hayatı:** deri, müşteri, sipariş, hastalık, sabit gider.
  3. **Söz ve yükümlülük:** bul, teklif et, pazarlık et, söz ver, teslim et ya da gecik, öde ya da ödeyeme, mühlet iste. Bitti ölçütü: 1. gün verilen karar, 7. gün aynı kişinin sana davranışını değiştirir.

**8. Başarısızlık yolları:**
1. **Simülasyonun oyun deneyiminden kopması.** En büyük risk. Önlem: her dilim gerçek bir insan oyuncunun deneyimiyle kapansın. Ölçülecekler: ilk kaç dakikada amaç ediniyor, ne zaman sıkılıyor, hangi adları hatırlıyor, geri dönmek istiyor mu.
2. **Kapsam patlaması.** Kural: "yeni mekanizma ancak mevcut hayat yollarından en az birini anlamlı biçimde değiştiriyorsa eklenir."
3. **Gerçekçiliğin angaryaya dönmesi.** Çözüm: güvenilir hane talimatları ("evde iki günlük ekmekten az kalmasın, kira parasına dokunma"). Bunları gerçek karakterler uygular.

**9. Puan:** vizyon 9 · şimdiki oynanış derinliği 4,5 · teknik 7 · eğlence potansiyeli 8,5.

**K-0025 eki:**
- **Doğru bulduğu:** hane büyüklüğünün üyelerden türemesi, çocuk tüketimi, eşiğin kaldırılması, kese birikiminin hesaba katılması, sahte yeşilin fark edilmesi, çözülemeyen bulgunun saklanmaması.
- **İtirazları:**
  1. İp eğirme yalnız kesesi eriyen evle sınırlı olmamalı; birikim, çeyiz, dükkân hedefi de çalıştırır.
  2. Bütün hanelerin "iki yetişkin + çocuk" olması geçici kalmalı: dul, bekâr, yaşlı, geniş aile.
  3. Ekmek talebi %19 değiştiği için eski denge sonuçları yeni sürüme taşınmamalı.

**Son tavsiye:** Bir sonraki büyük hedefin adı "Kayseri'de Bir Hafta" olsun. Başarı, oyuncunun yedinci gün kendiliğinden şöyle düşünmesiyle ölçülsün: "Yarın önce Vartan'ı bulmam lazım. Söz verdiği deriyi getirmezse siparişi yetiştiremem. Karım kardeşinden borç almamı istemiyor. Hancı Bekir'in teklifini kabul etseydim..."

## Fable (Anthropic)
Depoyu okudu; iddialarını dosya:satır ile verdi.

**1. Sığ mı?** "Ekonomi derin, hayat sığ."
- **Kanıtlar:**
  - Botun kararı sabit bir çizelge; dallanma yalnız meslek etiketine göre (`planlayici.py:35-53`). İhtiyaç, çıkar, ilişki ya da hırs yok.
  - Kişide beceri, hafıza, ilişki yok (`kisi.py`).
  - `motorlar/` boş, `anlatim/` klasörü yok.
  - Prototipte 70 günde 6 olay şablonu 15 kez döndü; Fable 60. günde bırakmak istedi.
  - Çekirdek henüz oynanamıyor.
- **"Saçma" değil:** Kalabalık hanenin kış açlığı senaryodan değil kurallardan doğdu. Kış raporunun düzeltilmesini "övgüyü hak eden dürüstlük" diye anıyor.
- **Claude'a itiraz:** "Çekirdek bu sorunların çoğunu zaten kapattı" sözü fazla iyimser. Kural yazıldı ama G8 eki ve G12 testleri dilim 4'te bekliyor. **Kabul edildi, Grok raporu düzeltildi.**

**2. Yön:** "Bir sülalenin şehirde yüz yılı." Oyuncu bir kişiyi oynar, ölünce vârisine geçer; şehir ondan bağımsız yaşar. En yakın akraba The Guild 2.
- **Kaçınılacaklar:**
  - durumdan türemeyen olay pencereleri,
  - nedeni gösterilemeyen derinlik,
  - RimWorld gibi olay üretmek (yalnız neyin gösterileceği seçilmeli; yoksa "anlatım durumu değiştirmez" kuralı bozulur),
  - tablo oyunu olmak.

**3. Bir hafta mı:** Karışım. Fable'a göre "tasarımcının sezgisi sıra konusunda Claude'unkinden daha doğru".
- **Saf "bir hafta" yanlış:** elle doldurulan hafta senaryodur; prototip tam bunu yaptı ve 70 günde tükendi.
- **Saf "kaba 100 yıl" da yanlış:** kimsenin oynamadığı simülasyonun doğruluğu bilinemez.
- **Öneri:**
  - Hafta, içerik değil **ölçüt** olsun ("hafta testi"): tek mahallede 7 gün, en az 5 farklı türde, nedeni durumdan izlenebilen ve elle yazılmamış karar.
  - Yanında kaba 100 yıl iskeleti: doğum, ölüm, miras kaba oranlarla, yılda bir adım. Amaç kimliğin ve defterin 100 yılda kırılmadığını görmek. Bunun dilim 8-9'a bırakılmasını riskli buluyor: "oyunun tek ayırt edici vaadi en sona kalmış".

**4. Botlar:** "Yaşıyor" hissi rol sayısından değil, botun bir şey istemesinden gelir. "Bugünkü bot hiçbir şey istemiyor."
- **En az 9 rol, sırayla:** muhtesip (`_muhtesip` zaten var), kadı, subaşı, alacaklı/sarraf, hırsız (dara düşen hanenin seçeneği), tellal/haber taşıyan, usta-çırak, ev sahibi/vakıf mütevellisi, yapı ustası. Yağmacı kuşatma dilimine kalabilir.
- **Karar düzeni:** ihtiyaç, çıkar, ilişki, bilgi; seçim zarla ama ağırlıklı.
- **Tarih uyarısı:** "esnaf kethüdası" 1211 için doğrulanmadı, sonraki dönemin terimi olabilir. Ahilik de doğrulanmadı.

**5. Büyüme:** Merkezde değil, ama görünür ve geri dönüşsüz.
- Asgari: boş ev, kira, yeni hane kurma, göç.
- Salgın ve kıtlık kuşak başına bir iki kez yaşanmalı ve iz bırakmalı.
- Kuşak değişimi merkezde: oyuncunun asıl uzun vadeli kararı çocuğunu kime çırak vereceği, kiminle evlendireceği.

**6. Tekrar oynanabilirlik:**
- iki sınıf iki ayrı oyun olsun, ikisinde de hem çıkış hem düşüş yolu bulunsun;
- kalıcı sonuç: yükümlülük, husumet, itibar, miras;
- botların kendi yükseliş ve düşüşü;
- sabit tarih, değişen kişisel sonuç;
- oyun sonunda "sülalenin 100 yılı" kroniği.

Olay kotasına karşı.

**7. İlk üç iş:**
1. Çekirdeğe metin arayüzü ve hafta testi (`niyet_ver` hazır).
2. Yükümlülük ve kişiyi bulmak, hemen ardından ince bir hukuk (kadı, subaşı, muhtesip). Hukuku 13. sırada bırakmak "sığlığın çaresini en sona atmak" demek.
3. Planlayıcının getiri ve ihtiyaçtan seçmesi, asgari işletme muhasebesiyle. IS_SIRASI'ndaki "en öncelikli ama 10. sırada" çelişkisini Codex gibi o da gördü.

Ertelenebilecekler: mudarebe, açılış keseleri, 200 koşuluk kış inceliği.

**8. Başarısızlık yolları:**
1. Oynanmayan simülasyon.
2. **Süreç ağırlığı:** 25 karar dosyası ve beş yapay zekâ tartışması, yaklaşık 2.500 satırlık çekirdek için. Test takımının 10 dakika sürmesi de 100 yıllık performansın şimdiden ölçülmesi gerektiğini gösteriyor.
3. Derinliğin oyuncuya görünmemesi.

**9. Puan:** vizyon 8 · derinlik 4 · teknik 8 · eğlence 6.

**Tek cümleyle:** "Temel doğru atılmış, ama üstüne henüz ev yapılmadı. 'Bir hafta' isteği içerik olarak değil ölçüt olarak alınırsa doğru düzeltmedir."

---

## Birleşik sonuç (Claude)

### Puanlar
| | Vizyon | Şimdiki derinlik | Teknik | Eğlence potansiyeli |
|---|---|---|---|---|
| AI Studio | 9 | 4 | 8 | 7,5 |
| Gemini | 8,5 | 4,5 | 7 | 6 |
| Codex | 9 | 4,5 | 7 | 8,5 |
| Fable | 8 | 4 | 8 | 6 |
| Mistral | 9 | 6 | 8 | 7 |
| **Ortalama (5)** | **8,7** | **4,6** | **7,6** | **7,0** |

### Beşinin ortak sonucu
1. **Tasarımcının kaygısı haklı:** oynanan deneyim sığ. Ama "her şey saçma" değil: ekonomi temeli sağlam ve özgün.
2. **En büyük tehlike** (dördü kelimesi kelimesine aynı yerde): kusursuz çalışan ama oynanmayan bir simülasyon ("muhasebe mükemmelliği tuzağı").
3. **Bot, rol başına ayrı yapay zekâ olmasın.** Tek karar motoru: ihtiyaç → çıkar → ilişki/güven → bilgi → risk. Bot bir şey istemeli; uzun vadeli hedefi olmalı.
4. **Hırsızlık ayrı bir meslek değil, dara düşenin davranışı** (Codex, Fable, AI Studio).
5. **Oyuncu şehri yöneten vali değil.** Büyüme oyuncunun hayatına kira, komşu, iş ve miras olarak dokunur.
6. **Tekrar oynanabilirliği** rastgele olay değil, kalıcı sonuç, farklı başlangıçlar, kuşak geçişi ve hatırlanan kararlar üretir.

### Ayrıldıkları yerler
- **Bir hafta:**
  - Mistral ve Codex: önce bir hafta.
  - Fable: hafta ölçüt olsun.
  - AI Studio: bir mevsim.
  - Gemini: 7–14 günlük kriz pencereleri.

  **Ortak payda:** 100 yıl iskelet olarak dururken, oynanabilir kısa bir dilim (bir hafta) kabul ölçütü olsun ve içerik elle değil sistemlerden doğsun.
- **Şehrin değişimi:**
  - Codex: merkezde; 35 sabit hane "büyük hata".
  - Öbürleri: arka planda ama görünür.

  **Claude:** asgari konut sistemi (sahip, kiracı, kira, kapasite) ve hanelerin bölünüp kurulabilmesi ilk 100 yıl iskeletine girmeli. Şehir yönetimi ekranı hiç olmamalı.
- **İlk iş:**
  - AI Studio ve Gemini: önce prototipteki çarşı düzelsin.
  - Codex ve Fable: çekirdeğe metin arayüzü.

  **Claude:** Prototip donmuş ve yerini çekirdek alacak. Prototipe yatırım değil, çekirdeğe metin arayüzü. Prototipin oyuncuyu yanıltan hataları (`[prototip-hata]`) ayrıca küçük işler olarak kapanabilir.

### Claude'un görüşü ve itirazları
- **Fable'ın "süreç ağırlığı" eleştirisi haklı.**
  - Her madde için dört yapay zekâ turu artık hızı yiyor.
  - Önerim: büyük yön kararlarında (bunun gibi) herkes; uygulama denetimlerinde tek denetçi (dönüşümlü Codex ya da Fable); karar ölçümleri 5 tohumla keşif, 20 tohumla onay (tasarımcı kabul etti).
- **Fable'ın tarih uyarısı kayda geçsin:** "esnaf kethüdası" ve ahilik 1211 için doğrulanmadı. AI Studio'nun "esnaf kethüdalığı" önerisi bu yüzden kurum adı olarak kullanılmaz.
- **Codex'in K-0025 itirazları kabul:**
  - hane bileşimi çeşitlensin (dul, bekâr, yaşlı, geniş aile);
  - ev emeği yalnız kese erimesiyle sınırlı kalmasın;
  - eski denge sonuçları yeni sürüme taşınmasın.
- **Codex'in "oyuncu yedinci gün kendi kendine 'Vartan'ı bulmam lazım' der" ölçütünü** bütün yolun başarı tanımı olarak öneriyorum.

### Önerilen yeni iş sırası (tasarımcının onayına)
**"Kayseri'de Bir Hafta"**: bir sonraki büyük hedef.
1. **Çekirdeğe metin arayüzü.** Durum, konum, bilinen kişiler, eylemler, sözler, günlük hesap ve her eylemin sonucu (başarısızlık nedeniyle). Herhangi bir yapay zekâ ve insan aracısız oynar.
2. **İsteyen bot.** Planlayıcı çizelgeden ihtiyaç → çıkar → ilişki → bilgi düzenine geçer; uzun hedef alanı eklenir. Asgari işletme muhasebesi de bu adıma girer.
3. **Söz ve yükümlülük + kişiyi bulmak + ince hukuk** (muhtesip, kadı, subaşı yalnız bu yükümlülüklerin üstünde). Hırsızlık, dara düşen hanenin seçeneği olarak.
4. **Saraç zinciri:** deri, sipariş, müşteri, sabit gider. İlk tam meslek hayatı.
5. **Hafta testi:**
   - 5 meslekten biriyle 7 gün, en az 5 türde durumdan doğan karar.
   - İnsan oyuncu ve en az bir başka yapay zekâ oynar.
   - Codex'in ölçütü: 1. gün verilen karar, 7. gün aynı kişinin sana davranışını değiştirir.
6. **Yanında kaba 100 yıl iskeleti:** doğum, ölüm, miras, hane kurma ve bölünme, asgari konut ve kira. Yılda bir adım, kaba oranlarla (tahmin). Amaç kimliğin ve defterin 100 yılda kırılmaması.

Ertelenenler: mudarebe, açılış keseleri, 200 koşuluk kış inceliği, inşaat simülasyonu, çok oyunculu, görsel.

## Grok (xAI)
(sınır kalkınca)
