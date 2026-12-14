# 5. Hafta: Python ile Veri Okuma

**Amaç:** İşletme verisini Python'la okuyup basit hesaplar yapmak. YZ'yi kod **açıklatmak** için kullanmak.
**Başlangıç kodu:** `kod/hafta-05/oku.py`, veri: `kod/veri/servis_kayitlari.csv`

## Hazırlık
- Python 3.11 veya üstü yüklü olmalı. Terminalde kontrol et: `python --version`
- `kod/veri` ve `kod/hafta-05` klasörlerini kendi projene kopyala.

## 1. gün: Veriyi tanı
1. `servis_kayitlari.csv` dosyasını VS Code'da aç. Sütunları incele.
2. **Kendi işletmen farklıysa:** aynı biçimde kendi verini hazırla (ör. stok: `urun_kodu, urun, kategori, adet, fiyat`). **Gerçek müşteri adı ve telefonu yazma**, müşteri kodu kullan.
3. Programı çalıştır:
   ```bash
   python hafta-05/oku.py
   ```

## 2. gün: Görevleri yap
`oku.py` içindeki GÖREV 1-4'ü sırayla yap. Her görevden sonra çalıştır ve commit et.

**YZ kuralı:** Bir görevde takılırsan YZ'den **çözümü değil ipucunu** iste:
> "Python'da bir sözlükte sayaç tutmak istiyorum. Kodu yazma, sadece hangi yöntemi kullanmam gerektiğini ve mantığını anlat."

## 3. gün: Kod açıklatma deneyi
1. YZ'ye şunu yaz: "Aşağıdaki Python kodunu 12. sınıf öğrencisine satır satır açıkla" ve `kayitlari_oku` fonksiyonunu yapıştır.
2. Açıklamadaki `with`, `encoding="utf-8"` ve `DictReader` kısımlarını deftere **kendi cümlelerinle** yaz.
3. Bir satırı bilerek boz (ör. `encoding`'i sil). Hata mesajını oku, nedenini anla.

## Kontrol listesi
- [ ] 4 görev tamam, program hatasız çalışıyor
- [ ] Her görev için ayrı commit

## Deftere
Yazdığın fonksiyonlardan biri ve açıklaması, karşılaştığın hata ve çözümü, YZ kullanım beyanı (ne sordum, ne aldım, neyi kendim yaptım).

## Kendini sına
1. `kayit["ucret"]` neden `int()` ile çevriliyor?
2. YZ'nin yazdığı ama anlamadığın bir kodu projene koyarsan ne gibi sorunlar çıkabilir?
