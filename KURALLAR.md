# Çağ 1204–1304 · Anayasa (sert kurallar)

Bu belge yama yapmayı bitirmek için var. Buradaki her kural ya bir testle ya da bir CI adımıyla denetlenir.
Denetlenmeyen kural kural değildir; ya denetimi yazılır ya da kural silinir.

**Değişmezlik:** Bu dosya yalnız bir karar kaydıyla (`kararlar/K-xxxx-*.md`) değiştirilir. Kuralı gevşetmek de bir karardır.

Her yapay zekâ (Claude, Codex, Gemini, Fable, Google AI Studio) ve her insan bu depoda bu kurallarla çalışır.
`CLAUDE.md`, `AGENTS.md`, `GEMINI.md` bu dosyaya yönlendirir.

---

## A. Süreç: yama yok, karar var

| No | Kural | Denetim |
|---|---|---|
| S1 | `cekirdek/`, `motorlar/` ya da `KURALLAR.md`'ye dokunan her commit mesajında bir karar numarası (`K-0001`) bulunur. Karar dosyası `kararlar/` altında vardır. | CI: `araclar/commit_denetimi.py` |
| S2 | Her karar dosyasında şu başlıklar zorunludur: **Sorun**, **Seçenekler**, **Karar**, **Neden**, **Ölçüt** (nasıl anlaşılacak ki işe yaradı), **İtirazlar** (en az bir yapay zekânın ya da insanın itirazı ve cevabı). | `test_kurallar.py::test_karar_dosyalari_tam` |
| S3 | Önce test, sonra kod. Yeni bir motor ya da kural, önce kırmızı bir testle gelir. | İnceleme: karar dosyasının "Ölçüt" bölümü test adını verir; `test_karar_olcutleri_var` |
| S4 | Testler kırmızıyken hiçbir şey ana dala girmez ve yayına çıkmaz. | GitHub Actions + Railway "Wait for CI" |
| S5 | Deneme serbesttir ama yalnız `deneme/` klasöründe. Oradaki kod hiçbir yerden import edilemez ve yayına çıkmaz. | `test_deneme_izole` ve Dockerfile'da `deneme/` kopyalanmaz |
| S6 | Prototip (`prototip/`) donmuştur: yalnız oyunu kıran hata düzeltilir, yeni özellik eklenmez. Yeni her şey yeni çekirdekte yapılır. | CI: prototip değişen commit `[prototip-hata]` etiketi taşır |

## B. Mimari: motorların sınırları

| No | Kural | Denetim |
|---|---|---|
| M1 | `cekirdek/` yalnız Python standart kütüphanesini ve kendini import eder. Arayüz, sunucu, motor tanımaz. | `test_cekirdek_bagimliligi` |
| M2 | `motorlar/` birbirinin iç (`_` ile başlayan) işlevini kullanamaz; yalnız çekirdeği ve diğer motorların dışa açık işlevini kullanır. | `test_motor_ic_cagri_yok` |
| M3 | Para yalnız `Defter.aktar` ile hareket eder; tam sayı pul. `bakiye` yalnız `defter.py` içinde yazılır. | `test_bakiye_yalniz_defterde` + `test_para_sapmasi_sifir` |
| M4 | Simülasyonda rastgelelik ve zaman yalnız `Zar` ve `Saat` üzerinden. `random`, `time`, `datetime.now`, `uuid` çekirdekte ve motorlarda yasak. | `test_yasakli_modul_yok` |
| M5 | Oyuncuya özel alan ya da dal yok. `oyuncu` kelimesi motor kodunda yalnız "niyetin kaynağı" olarak geçer. | `test_oyuncu_ozel_dal_yok` |
| M6 | Anlatım saf işlevdir: durum okur, durum yazmaz. `anlatim/` hiçbir şeyi değiştiremez. | `test_anlatim_saf` (anlatımdan önce ve sonra dünya izi aynı) |
| M7 | Her motorun klasöründe dört şey bulunur: `KURAL.md` (ne yapar, ne yapmaz), veri tablosu, değişmez testleri, ölçümü (eşikleriyle). | `test_motor_dort_parca` |
| M8 | Tarih sabittir. Tarihî olaylar `tarih/` altında veridir; hiçbir motor bir tarihî olayı iptal edemez ya da kaydıramaz. | `test_tarih_degismez` (dilim 5'te yazılacak) |

## C. Oyun gerçekliği: saçmalık yasağı

| No | Kural | Denetim |
|---|---|---|
| G1 | Durumda karşılığı olmayan cümle yazılmaz. Her şablon hangi durum alanını okuduğunu bildirir. | `test_sablon_durum_okur` (dilim 4) |
| G2 | Çelişki sıfır: küs kişi dostça konuşmaz, çocuk yokken "küçükler" denmez, "adam topluyor" denirken iş yok denmez. | Çelişki dedektörü, 200 koşu (dilim 4) |
| G3 | Haksız ölüm sıfır: fırında ekmek varken kesesi yeten kimse aç kalmaz. | `test_haksiz_aclik_yok` |
| G4 | Her fırsat durumdan türer (bir hanenin gerçek borcu, gerçek malı). Yoktan fırsat üretilmez. | `test_firsat_kaynakli` (dilim 3) |
| G5 | Tek itibar sayısı yok. Görüş, her hanenin inancından hesaplanır. | Kod incelemesi + `test_rep_yok` |
| G6 | Sohbet oyuncu adına karar vermez; her bağlayıcı karar bir seçimdir. | `test_sohbet_karar_vermez` (dilim 4) |

## D. Ölçüm: hiçbir şey hisle onaylanmaz

| No | Kural | Denetim |
|---|---|---|
| O1 | Denge kararları en az 200 koşuyla verilir; 12 koşu yasak. | `araclar/olcum.py` çıktısı karar dosyasına eklenir |
| O2 | Yapay zekâ oyuncu raporu tek başına ölçü değildir. Yanında sert ölçüler zorunlu: gün başına gerçek karar sayısı, rutinin en iyi seçenek olduğu günlerin oranı, yeni şablon oranı, tekrar oranı. | Oyuncu paneli (dilim 7) |
| O3 | Her dilimin "bitti" ölçütü `MIMARI.md`'de yazılıdır; ölçüt geçmeden sonraki dilime geçilmez. | Karar dosyası + CI |

## E. Yapay zekâlarla çalışma: en iyi araç, ölçülerek seçilir

| No | Kural | Denetim |
|---|---|---|
| Y1 | Hiçbir yapay zekânın ve tasarımcının sözü doğru kabul edilmez. Her öneri: mantıklıysa geliştirilir, mantıksızsa itiraz edilir. Pohpohlama yok. | Karar dosyasında "İtirazlar" zorunlu (S2) |
| Y2 | Bir işi hangi yapay zekânın yapacağına alışkanlık değil sonuç karar verir. Şüphede aynı iş iki yapay zekâya verilir; ikisinin çıktısı aynı testlerden ve ölçümlerden geçirilir; kazanan birleştirilir. Örneğin Google AI Studio bir motoru daha iyi kuruyorsa o kullanılır. | Karar dosyasında "Seçenekler" bölümüne karşılaştırma yazılır |
| Y3 | Hangi yapay zekâ yazarsa yazsın kod aynı kapılardan geçer. Hiçbir yapay zekâ kapıyı atlayamaz, testi silemez, eşiği gevşetemez; bunlar ancak bir kararla olur. | CI + S1 |
| Y4 | Bir yapay zekâ başka birinin denetimi olmadan kendi işini onaylayamaz. Büyük kararlar en az bir başka yapay zekâya denetletilir. | Karar dosyası "İtirazlar" |
| Y5 | Hiçbir yapay zekâ şifre, anahtar ya da kimlik bilgisi girmez ve depoya koymaz. | `test_gizli_bilgi_yok` |

---

Kural eklemek kolaydır; asıl iş denetimini yazmaktır. Henüz yazılmamış denetimler (dilim 3–7'ye bağlı olanlar)
`test_kurallar.py` içinde `beklemede` olarak işaretlidir ve ilgili dilim kapanmadan kapanamaz.
