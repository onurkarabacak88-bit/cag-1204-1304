# K-0030 · Tarih motoru, kâhya ve ölüm (gerçek oyunculu sunucu vizyonu)

Tarih: 2026-12-22 · Durum: kabul (yön; kod yok, ileride) · 3. madde aşağıdaki uzlaşmayla değişti

## Sorun
Oyun ileride yalnız gerçek kişilerin oynadığı sunucularda (Travian benzeri) yaşanacak: şehirler, kervanlar, savaşlar,
sunucular arası göç. Gerçek tarih sabittir (CLAUDE.md). Üç soru açık: tarihteki olay oyuncuların içinden nasıl
gerçekleşir; gelmeyen oyuncunun hanesine ne olur; ölüm.

## Seçenekler
1. Tarih yalnız arka planda akar; oyuncular olayların içinde yer almaz.
2. Olay sabit, aktörleri oyuncuların ve botların içinden çıkar (tasarımcının yönü; aşağıda).

## Karar (tasarımcı, 2026-12-22)
1. **Olay sabittir.** O tarihte isyan, kuşatma, azil olmuşsa oyunda da olur. Sonuç tarihteki gibidir (isyan bastırıldıysa
   bastırılır).
2. **Aktör biliniyorsa o rol yapar.** Kaynakta isyanı başlatan bir meslek ya da makam yazıyorsa o rolü tutan oyuncu olayı
   başlatır.
3. **Aktör bilinmiyorsa isyan kurgulanır:** o tarihte en mutsuz ve isyan çıkarabilecek güçte olan hane (dünya
   durumundan ölçülür: açlık, borç, vergi, haksızlık, ün, adam sayısı) başlatıcı olur. Başlatıcı olayı yapmak zorundadır;
   nasıl yapacağını (kimi çağıracağı, nerede toplanacağı) o seçer.
4. **Öbür haneler katılır ya da katılmaz.** Bu oyuncunun gerçek kararıdır ve riski vardır.
5. **Sonuç tarihe göre, bedel duruma göre.** Kaynaklar ölenlerin adını çoğu zaman yazmaz; oyun ölenleri katılıma, role ve
   şansa (`Zar`) göre seçer: haneler ölebilir. Merkez kadıyı bir gecede azledip idam edebilir; tarih akar.
6. **Kâhya bottur ve ölebilir.** Gelmeyen oyuncunun hanesini kâhya aynı komutlarla yürütür (oyuncuya özel dal yok, M5);
   ama yoktan var etmez. Açlık ve susuzluk sınırları vardır: yoksul ve sahipsiz hane ölebilir. Uzun yoklukta devir ya
   da göç (IS_SIRASI "ileride").
7. **Aynı hanede birden çok gerçek oyuncu** yaşayabilir (reis, eş, oğul, çırak).
8. **Dünya karışıktır (tasarımcı, 2026-12-22):** hanelerin ve hane üyelerinin bir kısmı bot, bir kısmı gerçek kişidir.
   Bir hanede reis gerçek, eşi bot olabilir; şehirde gerçek ve bot haneler yan yana yaşar. Bot ile gerçek kişi aynı
   kurallarla, aynı komutlarla, aynı bilgi sınırıyla oynar (M5, G11, S7); dışarıdan kimin bot olduğu belli değildir.
   Gerçek kişi geldikçe bir botun yerine geçer (devir), gidince yerini kâhya/bot alır.

## Uzlaşma (22 Aralık 2026, yedi rolün itirazı ve tasarımcının kabulüyle)
3. madde şöyle değişti: olay ve tarihteki ana sonuç sabittir. Başlatıcı tek bir hane değil, **görünen olaylarla**
(aç yatılan gün, satamama, kırılan söz, el konan mal, haksız hüküm; G5: gizli sayı yok) eşiği geçen haneler kümesidir.
Onlara olaydan önce örgütlenme, destek verme ya da uzak durma seçeneği sunulur. Kimse üstlenmezse olay adı bilinmeyen bir
topluluk ya da bot haneler eliyle olur. Katılan da kaçan da kendi seçiminin bedelini öder. Motor hatasından doğan olaylar
(sessiz başarısızlık gibi) eşiğe sayılmaz.

## Neden
Tarih sabit kalır, ama her sunucuda olayı farklı insanlar farklı yaşar. Çoğu oyuncu ayrıntılı tarihi bilmez; olayın
kimin eliyle olduğu oyunun kendi durumundan doğar, uydurma bir isim değildir.

## Ölçüt (ileride)
- `test_isyan_tarihinde_olur_baslatici_dunya_durumundan` (aynı tohum aynı başlatıcı, D1).
- `test_katilmayan_hane_isyan_bedeli_odemez`.
- `test_kahya_oyuncudan_iyi_oynamaz_ve_yoktan_var_etmez`.
- `test_birden_cok_oyuncu_ayni_hanede_tek_defter`.

## İtirazlar
- (Claude) Belirli bir oyuncuyu olaya zorlamak oyuncunun kararını en önemli anında elinden alır. Cevap (tasarımcı):
  olay ve başlatıcı zorunlu, ama başlatıcı nasıl yapacağını seçer; öbürleri katılıp katılmamayı seçer. Uzlaşma: "ne ve
  kim" dünyanın, "nasıl" oyuncunun.
- (Claude) Başlatıcıyı seçen ölçü gizli bir "mutsuzluk sayısı" olmamalı (G5: tek itibar sayısı yok). Ölçü, oyuncunun da
  görebileceği olaylardan kurulmalı (aç yatılan günler, el konan mal, vergi, haksız hüküm). Oyuncu kendi hanesinin
  öfkesini görebilmeli; isyan sürpriz olmamalı.
- Açık: kâhyanın ölebilmesi için susuzluk ve sağlık motoru gerekiyor (dilim 8). O gelene kadar ölüm yalnız açlık ve
  olaylardan.
- Açık: dönemin isyanları ve aktörleri birincil kaynakla araştırılacak (K-0005).
