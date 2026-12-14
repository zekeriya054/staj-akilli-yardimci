# 14. Hafta: Otomatik Test (pytest)

**Amaç:** Uygulamanın çalıştığını her seferinde elle denemek yerine, bunu bilgisayara yaptırmak.
**Başlangıç kodu:** `kod/hafta-14/test_uygulama.py`

## Neden test?
Bir yeri düzeltirken başka bir yeri bozmak çok kolaydır. Otomatik testler her değişiklikten sonra bütün uygulamayı birkaç saniyede kontrol eder. Profesyonel yazılım ekiplerinde test yazmak işin bir parçasıdır.

## 1. gün: İlk testler
1. `test_uygulama.py` dosyasını `app.py`'nin yanına kopyala.
2. ```bash
   pip install pytest
   pytest -v
   ```
3. Testler geçici bir veritabanı kullanır (`tmp_path`). Gerçek kayıtlarına dokunmaz.
4. **13. haftada giriş eklediysen** bazı testler kırmızı olacak: sayfalar girişe yönlendiriyor. Dosyadaki açıklamaya göre testte önce giriş yap. Bu tam olarak testlerin işidir: bir değişikliğin başka yeri etkilediğini gösterdi.
5. Bir testin yapısını incele: **hazırla** (fixture) → **yap** (`istemci.get`) → **kontrol et** (`assert`).

## 2. gün: Kendi testlerin
Dosyanın sonundaki görevleri yap:
1. Girişsiz erişimin engellendiğini test et.
2. Form ile kayıt ekleme testi: `istemci.post("/yeni", data={...})`, sonra listede görünüyor mu?
3. Boş şikâyetle kayıt **eklenemediğini** test et.
4. Kodu bilerek boz (ör. `ozet()` sorgusunda `!=` yerine `=`). Test yakaladı mı? Sonra düzelt.

## 3. gün: YZ'ye test yazdırmak
1. GÖREV 3: YZ'ye bir fonksiyonunu ver ve test yazdır.
2. Her testi değerlendir:

| YZ'nin testi | Çalıştı mı? | Gerçekten bir şeyi kontrol ediyor mu? | Tutayım mı? |
|---|---|---|---|

   Tuzak: `assert True` ya da yalnızca "hata vermedi" diye kontrol eden testler hiçbir şeyi kanıtlamaz.
3. **Kural:** Bundan sonra her commit'ten önce `pytest` çalıştır.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Birim testi | Kodun küçük bir parçasını tek başına deneyen test |
| assert | "Bu doğru olmalı" demek; değilse test başarısız olur |
| Fixture | Her testten önce hazırlanan ortam (ör. geçici veritabanı) |
| Gerileme (regression) | Eskiden çalışan bir şeyin yeni değişiklikle bozulması |

## Kontrol listesi
- [ ] En az 8 test, hepsi yeşil
- [ ] Kod bilerek bozulunca en az bir test kırmızı oluyor
- [ ] YZ testleri değerlendirme tablosu

## Deftere
Yazdığın 2 test ve ne kontrol ettikleri, bozma deneyinin sonucu, YZ testleri tablosu.

## Kendini sına
1. Testler neden gerçek veritabanı yerine geçici veritabanı kullanıyor?
2. Bütün testler geçiyorsa uygulamada hiç hata yok mu demektir?
3. Hiçbir şeyi kontrol etmeyen bir teste örnek ver.
