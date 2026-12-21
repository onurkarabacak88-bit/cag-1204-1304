# K-0022 · Ev emeği: kalabalık hanede ikinci çalışan ip eğirir, dokumacı şehirden alır (iş sırası 2 ve 3)

Tarih: 2026-12-21 · Durum: **askıda**. Fable denetimi (raporlar/2026-12-21-fable-denetim-k0017-k0022.md) 4.1–4.3 ve O1 düzelmeden kabul sayılmaz

## Sorun
10 yıllık koşuda sakin yıllarda kış açlığı %9–20 çıkıyordu. AI Studio'ya göre 100 yılın en büyük tehlikesi buydu (K-0012 denetimi).
- Claude'un teşhisi (K-0014): her haneye tek kazanç sahibi; 7 boğazlı hanenin ekmeği hamalın yıllık gelirini aşıyor.
- Fable: önce ölç; yaz fazlası kışı örtebilir, sorun fazlanın taşınması olabilir.
- Codex: dördüncü kol (ihtiyat); veresiye deneysel işaretlensin; ölçüt çalışan/bakılan oranı.

## Seçenekler
Ölçüldü (raporlar/2026-12-21-kis-olcumu.md). Kollar:
- A mevcut.
- B ikinci kazanç (köy her ipi alır).
- C veresiye.
- D ihtiyat.
- E ip dokumacıya (sınırlı alıcı).
- F ip her evde.

## Karar
E. Kalabalık hanede (`ev_emegi_esik`) ikinci bir çalışan akşam evde ip eğirir (`emek_arzi`). Dokumacı ve tüccar ham malını önce aynı sur içindeki evlerden alır, bulamazsa köyden. Kişi nesnesi haneye bağlanınca (K-0021) emek arzı yaş ve çalışabilirlikten türeyecek; eşik o zaman kalkar.

## Neden
- Kalabalık hanenin kış açlığını kaldıran tek kol ikinci kazançtı.
- Veresiye borcu büyüttü, ihtiyat büyük haneye yetmedi.
- E, B'nin gerçekçi hali: ipin bir alıcısı var ve talebi sınırlı (dokumacının üretimi). Bu, şehrin içinde bir pazar doğurur; para köye akmak yerine şehirde döner.

## Ölçüt
- `test_hane_emek_arzi_kisi_sayisindan` (bekleyenden çıktı).
- Kış ölçümü, 4 tohum, 10 yıl:
  - kalabalık hamal hanesinin kış açlığı 0,614 → 0,113;
  - toplam açlık 0,132 → 0,072;
  - haksız açlık 0, sapma 0.
- `test_kis_aclik_calisan_bagimli_orani` **beklemede kaldı:** aynı orandaki haneler arasında fark 0,42'ye kadar. İtirazlara bakın.

## Düzeltme (K-0023)
Fable'ın denetiminden sonra 20 tohumla, yün girdisiyle ve doğru taban kolla ölçüldü. Kalabalık hamal hanesinin kış açlığı 0,614 → 0,113 değil, **0,535 → 0,309**. 6 kişilik hane 0,62 → 0,49. Etki gerçek ama küçük; sorun çözülmedi.

## İtirazlar
- **Claude, Codex'in ölçütüne:** oran tek başına yetmez; ikinci çalışanın kazancı (ip, 30 pul) hamal gündeliğinin (100 pul) üçte biri. Oran kazanç gücüyle tartılmalı mı, yoksa ev emeğinin getirisi mi yetersiz? Dört yapay zekâya sorulacak (Y4).
- **Fable'ın tezi** ("yaz fazlası kışı örter"): küçük haneler için kısmen doğru (ihtiyat kolu küçük hanenin kış açlığını yarıya indirdi), büyükler için değil.
- **Kaynak:** ip fiyatı (`ham_fiyat` 30 pul) ve eşik (5 boğaz) `tahmin`. Ev emeğinin (kadının ip eğirmesi) 1211 Kayseri'sindeki yeri ve getirisi doğrulanmadı.
- **F kolu uyarısı:** herkes eğirirse sınırlı talep kalabalık haneye kalmıyor. Ev emeği genişletilirken talep tarafı (kim alır, ne kadar) da büyümeli.
