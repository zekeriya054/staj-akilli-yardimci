# Staj Defteri: Günlük Kayıt Şablonu

```
Tarih / Hafta / Gün :
Yapılan iş           : (başlık)
Amaç                 : Bu iş neden yapıldı, işletmeye ne faydası var?
Kullanılan araçlar   : (dil, program, kütüphane)
Yapılış adımları     : 1) …  2) …  3) …
Karşılaşılan sorun   : …  → Çözüm: …
Öğrenilen kavramlar  : (en az 2 terim ve kendi cümlelerimle açıklaması)
Kanıt                : ekran görüntüsü / kısa kod parçası / GitHub commit bağlantısı
YZ kullanım beyanı   : Hangi aracı kullandım? Ne sordum (prompt)?
                       Ne aldım? Neyi değiştirdim veya düzelttim?
                       (YZ kullanmadıysam: "Kullanılmadı")
Usta öğretici imzası :
```

## Örnek kayıt (18. hafta, 2. gün)

**Tarih:** 2027-04-07 · 18. hafta · 2. gün
**Yapılan iş:** Servis şikâyetlerini otomatik sınıflandıran modelin geliştirilmesi
**Amaç:** Yeni kayıt girilirken kategori seçimini hızlandırmak, işi doğru ustaya yönlendirmek.
**Kullanılan araçlar:** Python, pandas, scikit-learn, VS Code
**Yapılış adımları:**
1. İşletmede bu hafta gelen 15 şikâyeti (kişisel bilgi olmadan) `egitim_verisi.csv` dosyasına ekledim.
2. Modeli yeniden eğittim. Test doğruluğu %72'den %76'ya çıktı.
3. "yazici" adında yeni bir kategori ekledim. 3 örnekle modelin bu kategoriyi hiç bilemediğini gördüm, 15 örnekle 3 testten 2'sini bildi.

**Sorun:** `KeyError: 'kategori'` hatası aldım. → **Çözüm:** CSV'nin ilk satırına yanlışlıkla boşluk koymuşum (`kategori `). Boşluğu silince düzeldi.
**Öğrenilen kavramlar:**
- *Veri dengesi:* Bir kategoride çok az örnek olursa model o kategoriyi öğrenemez.
- *Aşırı öğrenme:* Eğitim doğruluğu %100, test %76. Model örnekleri ezberliyor, daha çok veri gerekiyor.

**Kanıt:** karşılaştırma tablosu ekte, commit: github.com/…/commit/a1b2c3
**YZ kullanım beyanı:** ChatGPT'ye "KeyError: 'kategori' pandas" diye sordum. Sütun adlarını `print(veri.columns)` ile kontrol etmemi önerdi. Böyle yapınca boşluğu gördüm. Kodu YZ yazmadı.
