# Çarşı düzeni: neyi nerede değiştiririm? (K-0032, K-0033, K-0037)

| Değiştirmek istediğin | Dosya | Not |
|---|---|---|
| Ceza tutarı, süre, eşik, harç, un ömrü | `parametreler.py`, grup `carsi` ve `usta` | Tek satır; aralık dışı değer reddedilir |
| Yeni eylem | `eylemler.py` tablosu → `carsi_duzeni.py` içinde `_e_ad` → `arayuz/carsi_metin.py` | `test_her_eylemin_isleyeni_ve_cumlesi_var` eksik olanı söyler |
| Yeni hile ya da dosya türü | `eylemler.py` `DOSYA_TURLERI` ve teftişte bulgu | Hangi delilin ispat sayıldığı da orada |
| Denetlenen pazar eklemek | `eylemler.py` `PAZARLAR`, yer yoksa `mekan.py` `YERLER` | İhmal her pazar için ayrı sayılır |
| Narhın tavanı ve süresi | `parametreler.py` (`narh_*`); kim ilan eder: `_e_narh` | Bot muhtesip ne zaman yazar: `rapor_yazmali` |
| Ceza basamakları, kusurlar | `eylemler.py` `BASAMAKLAR`, `carsi_duzeni.py` `_kusurlar` | |
| Botların huyu ve kararı | `carsi_planlayici.py` | Saf işlev; dünyaya dokunmaz |
| Fırıncının sabahı | `usta.py` | |
| Dükkânın kapanması, bırakılması, devralınması | `kiraci.py` | Yeni devredilebilir dükkân türü: `DUKKANLAR` tablosuna bir satır |
| Ekrandaki cümle, komutun yazılışı | `arayuz/carsi_metin.py` | "Şüpheli", "hileli" yazılamaz, test yakalar |
| Kurumu bütünüyle kapatmak | `makam_muhtesip=0, makam_kadi=0, hamur_sapma_binde=0, devir_acik=0` | Dünya eskisiyle birebir aynı işler |

**Yeni kalıcı alan** eklersen: `carsi_duzeni.py` `_carsi_baslat` içinde boş değerini ver, adını `ALANLAR` ya da `HANE_ALANLARI`'na yaz.
Eski kayıtta yoksa boş başlar; kayıt sürümü artmaz.

**Ekonomiye dokunan her değişiklikte** önce makamsız dünyanın aynı kaldığını, sonra 10 yıllık sakin/kıtlık koşusunu ölç.
