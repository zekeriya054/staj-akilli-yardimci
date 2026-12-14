# 6. Hafta: Hata Yakalama, Doğrulama ve Dosyaya Yazma

**Amaç:** Kullanıcının yanlış girdisi programı çökertmesin; program sonuçlarını dosyaya yazabilsin.
**Başlangıç:** 5. haftadaki `oku.py` ve görevlerde yazdığın fonksiyonlar.

## 1. gün: Programı çökertmeyi dene
1. 5. haftadaki GÖREV 4 (cihaz arama) programını çalıştır. Şunları dene: boş Enter, sayı, çok uzun metin.
2. CSV'deki bir ücreti bilerek `abc` yap. Program ne oldu? Hata mesajını oku: hangi satır, hangi hata türü (`ValueError`)?
3. Hata yakalamayı öğren:
   ```python
   def ucret_oku(metin):
       """Ücret metnini sayıya çevirir. Çevrilemezse None döndürür."""
       try:
           ucret = int(metin)
       except ValueError:
           return None
       if ucret < 0:
           return None
       return ucret
   ```
4. `toplam_ucret` fonksiyonunu, hatalı satırları atlayıp kaç satırın atlandığını söyleyecek şekilde değiştir.

## 2. gün: Kullanıcıdan doğru veri almak
Aşağıdaki fonksiyonu tamamla. Kullanıcı doğru değer girene kadar tekrar sorsun:
```python
def sayi_sor(soru, en_az=0, en_cok=100000):
    while True:
        cevap = input(soru).strip()
        # GÖREV: cevap sayıya çevrilemiyorsa "Lütfen sayı girin" yaz ve tekrar sor
        # GÖREV: en_az ile en_cok arasında değilse uyar ve tekrar sor
        # Doğruysa sayıyı döndür
```
Aynı mantıkla `tarih_sor()` yaz: `YYYY-AA-GG` biçiminde değilse tekrar sorsun. İpucu: `datetime.date.fromisoformat()` hatalı tarihte `ValueError` verir.

## 3. gün: Dosyaya yazma, servis fişi
1. Bir kayıt numarası soran ve o kaydın servis fişini `fisler/fis_12.txt` dosyasına yazan bir program yaz:
   ```python
   from pathlib import Path

   def fis_yaz(kayit):
       klasor = Path("fisler")
       klasor.mkdir(exist_ok=True)
       dosya = klasor / f"fis_{kayit['kayit_no']}.txt"
       with open(dosya, "w", encoding="utf-8") as f:
           f.write("ÖRNEK BİLİŞİM TEKNİK SERVİS\n")
           f.write(f"Fiş no : {kayit['kayit_no']}\n")
           # GÖREV: tarih, müşteri kodu, cihaz, şikâyet, ücret satırlarını ekle
       return dosya
   ```
2. Fonksiyonlarını `yardimcilar.py` adında ayrı bir dosyaya taşı, ana programdan `from yardimcilar import ucret_oku, sayi_sor` ile çağır.
3. YZ'ye kodunu ver: "Bu kodda hangi hatalı girdiler programı hâlâ çökertebilir?" Bulduklarını dene, gerçekten çöküyor mu?

## Kontrol listesi
- [ ] Hatalı ücret satırları programı çökertmiyor
- [ ] `sayi_sor` ve `tarih_sor` yanlış girdide tekrar soruyor
- [ ] Servis fişi dosyası oluşuyor, Türkçe karakterler düzgün

## Deftere
Karşılaştığın hata türleri (`ValueError`, `KeyError`, `FileNotFoundError`…) ve ne zaman çıktıkları, `try/except` örneğin, fiş dosyasının çıktısı.

## Kendini sına
1. `try/except` ile bütün hataları sessizce yutmak neden kötü bir fikirdir?
2. `encoding="utf-8"` yazmasaydın fişte ne olabilirdi?
3. Kodunu birden fazla dosyaya bölmenin faydası nedir?
