# K-0027 · Yapay zekâların rolleri ve çalışma akışı

Tarih: 2026-12-21 · Durum: kabul (tasarımcı: "hadi bakalım artık 1 haftayı kurgulayarak başlayalım")

## Sorun
Tasarımcı: "Bu bakış açılarını yapay zekâlara bir rol vererek güçlendirmeliyiz. Oyun fikir aşaması GPT ile konuşarak ilerlemeli; diğerleri rollerine göre denetlemeli, itiraz etmeli, açık bulmalı, kod yazmalı. Kimi'yi de kullan; Çinli bakış açısı da önemli."

Bugün her konuyu herkese soruyoruz. Fable bunu "süreç ağırlığı" diye eleştirdi.

## Seçenekler
- **(a) Claude'un taslağı:** sekiz kalıcı rol, her büyük işte herkes.
- **(b) Altı yapay zekânın birleşik önerisi:** küçük bir sürekli çekirdek, öbürleri çağrıyla; denemeli baş tasarım; bağımsız taslak; geri dönüş halkası. Tutanak: `raporlar/2026-12-21-rol-duzeni-tartisma.md`.

## Karar (önerilen: b)

### Sürekli çekirdek (her iş)
| Kim | Rol |
|---|---|
| **Tasarımcı** | Karar verir. Hafta testinde oyunu bizzat oynar. |
| **Codex (ChatGPT)** | Oyun tasarımı ve sistem bütünlüğü ortağı. Deneme süresi H5'in (hafta testi) sonuna kadar. Her önerisi üç şey taşır: bitti ölçütü, neyi ertelediği, hangi hayat yolunu değiştirdiği. Kendi tasarımının uygulamasını denetlemez. |
| **Claude** | Uygulama ve koordinasyon: test, kod, ölçüm, karar dosyası, tutanak. Kendi kodunu onaylamaz. |
| **Denetçi** | Bir iş için tek kişi: Fable ya da Codex sırayla. Codex'in tasarladığı işi Fable denetler. Fable art arda iki denetim yapmaz. |

### Çağrılan sesler (yön kararlarında ve dilim başlarında)
| Kim | Rol | Ne zaman |
|---|---|---|
| **Kimi** | Yapısal eleştirmen ve bağımsız taslak: hane, soy, ilişki ve yüz merkezli bakış. "Çin'den mantık al, malzeme verme." | Büyük tasarım kararlarında Codex'i görmeden ikinci taslak; dilim başlarında ilk çerçeveyi arada o açar |
| **Gemini** | Mimari ve kapsam hakemi: değişmez kurallar ve kapsam maliyeti. Fikir de önerebilir; rol dışı öneri ayrı başlıkta. | Yön kararları |
| **AI Studio** | Yapıştırılan metin üzerinden kural, sahte-yeşil test ve muhasebe/mantık denetimi (K-0005: bağlantıdan okumaz) | Karar dosyası, KURALLAR değişikliği |
| **Grok** | Serbest oyuncu: sıkıcılık ve istismar arar | Oyun testleri |
| **Mistral** | Anlaşılırlık: kural ve belge yeni gelene açık mı | Yeni dilim, ana belge değişikliği |

### Akış
**Büyük iş:**
1. **Sorun.** Oyuncunun yaşadığı somut eksiklik.
2. **Bağımsız taslaklar.** Codex ve Kimi (ya da tasarımcı), birbirini görmeden.
3. **İtiraz.** Çağrılan sesler kendi rollerinden yazar: rol başına en çok 3 itiraz, her biri kanıtlı. "İtirazım yok" geçerli bir cevaptır. Gelmeyen "cevap yok" diye yazılır; kimse veto edemez.
4. **Kâğıt üzerinde oynama.** Kod yazılmadan birkaç örnek gün.
5. **Karar.** Tasarımcı seçer; Claude karar dosyasını yazar, karşı görüşler içine girer.
6. **Test, sonra kod.** Claude yazar.
7. **Ölçüm.** Ekonomiye dokunan işlerde 10 yıl, sakin ve kıtlık karşılaştırması; keşif 5 tohum, onay 20 tohum.
8. **Denetim.** Tek denetçi.
9. **Oyun testi.** Tasarımcı ve Grok ya da Fable.
10. **Geri dönüş.** Kod hatası 6. adıma, tasarım hatası 1. adıma döner. Kırılan kural karar dosyasına işlenir. Test silinmez, eşik gevşetilmez.
11. **Kapanış.** UZLASMALAR'a yazılır.

**Küçük iş:** yalnız 6–8. adımlar.

**Büyük iş tanımı (nesnel, Claude'un takdirine bırakılmaz):** KURALLAR'a, katalog şemasına, yeni bir mekanizmaya ya da ekonomi parametresine dokunan iş.

**Rol yemini:** Her yapay zekâ cevabına rol adıyla başlar; yeminini ihlal eden bulgu geçersizdir.

| Kim | Yemin |
|---|---|
| Codex | "Kendi önerimi, oyuncunun gerçekten yaşadığına dair kanıt olmadan tasarım başarısı ilan etmeyeceğim." |
| Fable | "Dosyasını ve satırını ya da oynadığım günü gösteremediğim hiçbir şeyi bulgu diye yazmayacağım." |
| Gemini | "Oyun hatırına kural esnetmeyecek, görünmeyen kodu onaylamayacağım." |
| AI Studio | "Önüme tam metin olarak yapıştırılmamış hiçbir şeyi okumuş gibi davranmayacağım." |
| Kimi | "Kanıtı olmayan tarihî ayrıntıyı oyunun kanıtı gibi sunmam." |
| Mistral | Tarihî ve mantıksal tutarlılık (tarih denetimi K-0005 gereği kaynakla yapılır). |
| Claude | "Kendi yazdığım kodu onaylamayacağım, kimsenin sözünü özette çarpıtmayacağım; tam metin raporda kalır." |

**Gözden geçirme:** H5 sonunda roller performansa göre yeniden değerlendirilir.

### Başarı ölçütü (Codex ve Fable)
Hafta testinde oyuncuya hiçbir şey söylenmez. Oyuncu yedinci gün kendiliğinden, adı olan bir kişiye ve bir yükümlülüğe bağlı bir plan kurar ("yarın önce Vartan'ı bulmam lazım"), ve bu plan defterden izlenebilir.

Kimi'nin eki: "Ne istiyorsun?" sorusuna yalnız "para" cevabını veren oyuncu için simülasyon ölüdür. İstek hanenin konumundan, itibardan ve soydan da doğmalı.

## Neden
- Altı yapay zekânın en az dördü şunlarda birleşti: sürekli çekirdek küçük olsun, Codex denemeli olsun, çıpa etkisine karşı bağımsız taslak, Gemini'ye fikir yasağı yok, Kimi'nin uzmanlığı menşeinden gelmez, akışa geri dönüş ve ölçüm eklensin.
- Böylece tasarımcının istediği keskinlik elde edilirken Fable'ın "süreç ağırlığı" eleştirisi de karşılanır.

## Ölçüt
- **H5 sonunda gözden geçirme:** Codex'in önerdiği "bitti" ölçütlerinin kaçı oyun testinde doğrulandı? Kimi'nin bağımsız taslağı kaç kararı değiştirdi? Tur başına süre ne kadar?
- **Hafta testi** (`test_hafta_testi`) ve tasarımcının oyunu.

## İtirazlar
- **Mistral:** kodu iki yapay zekâ yazsın. Cevap: hayır. Denetçinin bağımsızlığı bozulur; denetim zaten ayrı modelde.
- **Mistral:** tarih denetimi Mistral'e ya da Gemini'ye verilsin. Cevap: hayır. K-0005 gereği tarih bir modelin sözüyle değil, birincil metinle doğrulanır.
- **Mistral:** çok oyunculu ve grafik şimdiden planlansın. Cevap: K-0026'da bilerek ertelendi. Yalnız M5 (oyuncuya özel dal yok) ve kayıt düzeni bunlara bugünden hazırlıktır.
- **Kimi:** denetçi değil, erken aşama tasarım ortağı olmak istiyor. Cevap: kabul, "bağımsız taslak" rolüyle.
- **Claude, kendine:** Bütün bu akışı ben yürütüyorum ve özetleri ben yazıyorum. Özet çarpıtabilir. Önlem: her cevap raporda kalır, tasarımcı aslına bakabilir.
