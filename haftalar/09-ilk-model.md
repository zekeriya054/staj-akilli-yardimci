# 9. Hafta: İlk Makine Öğrenmesi Modeli

**Amaç:** Servis şikâyetinden kategoriyi (donanım / yazılım / ağ) tahmin eden bir model eğitmek ve başarısını ölçmek.
**Başlangıç kodu:** `kod/hafta-09/`: `model_egit.py`, `tahmin_dene.py`, `veri/egitim_verisi.csv` (90 etiketli örnek)

## Hazırlık
```bash
pip install pandas scikit-learn
```
`kod/hafta-09/` klasörünü projene `model_calismasi/` adıyla kopyala.

## Temel fikir
Kural yazan programcı: `if "ekran" in sikayet: kategori = "donanim"` → yüzlerce kural gerekir ve hep eksik kalır.
Makine öğrenmesi: **örnekleri** veririz (`şikâyet → doğru kategori`), model kuralları kendisi çıkarır.

| Kavram | Bu projede karşılığı |
|---|---|
| Özellik (feature, X) | Şikâyet metni |
| Etiket (label, y) | Kategori |
| Eğitim verisi | Modelin öğrendiği örnekler (%80) |
| Test verisi | Modelin **hiç görmediği**, sınav için ayrılan örnekler (%20) |
| Doğruluk (accuracy) | Test örneklerinin yüzde kaçını doğru bildi |
| Aşırı öğrenme (overfitting) | Eğitimde çok başarılı, yeni veride başarısız: **ezberlemiş** |

## 1. gün: Çalıştır ve yorumla
1. `python model_egit.py`
2. Çıktıyı oku. Örnek veriyle sonuç aşağı yukarı şöyle olur:
   ```
   Test doğruluğu: %72
   Eğitim doğruluğu: %100
   ```
   **Bu fark ne anlatıyor?** Model eğitim örneklerini ezberledi ama yeni cümlelerde zorlanıyor. Çünkü 90 örnek çok az.
3. Karışıklık tablosunu oku: Model en çok hangi iki kategoriyi karıştırıyor?
4. "Yanlış tahminler" listesindeki her örnek için **neden** yanılmış olabileceğini yaz. Örnek: "USB girişi gevşemiş cihazı tanımıyor" → "tanımıyor" kelimesi ağ şikâyetlerine benziyor.
5. `python tahmin_dene.py` ile kendi cümlelerini dene. Eminlik yüzdelerine dikkat et.

## 2. gün: Veri ekle, değiştir, karşılaştır
`model_egit.py` sonundaki görevleri sırayla yap. **Her denemeden sonra sonucu tabloya yaz:**

| Deneme | Örnek sayısı | Test doğruluğu | Eğitim doğruluğu | Not |
|---|---|---|---|---|
| Başlangıç | 90 | %72 | %100 | |
| +15 gerçek örnek (Görev 2) | 105 | | | |
| Yeni kategori, 3 örnek (Görev 3) | | | | Yeni kategoriyi bildi mi? |
| Yeni kategori, 15 örnek | | | | |
| `analyzer="word"` (Görev 4) | | | | |
| MultinomialNB (Görev 5) | | | | |

> **Dikkat:** Test verisi küçük (18-21 örnek). Bir örnek değişince doğruluk 5 puan oynar. Küçük farklara bakarak kesin sonuç çıkarma. Bu da önemli bir derstir.

## 3. gün: Sonuç ve tartışma
1. `tahmin_dene.py` içindeki GÖREV 6'yı yap: eminlik %50'nin altındaysa "Emin değilim".
2. Deftere tartış:
   - Model hangi durumda işletmeye **zarar** verebilir? (ör. "veri kurtarma" işi yanlışlıkla "ağ" ustasına giderse)
   - Bu yüzden model **öneri** yapmalı, son kararı insan vermeli.
3. Commit: `git commit -m "Model: şikâyet sınıflandırma, ilk sürüm"`. Model dosyası (`.joblib`) gönderilmez, kod ve veri gönderilir.

## Kontrol listesi
- [ ] Model eğitildi, `model/siniflandirici.joblib` oluştu
- [ ] Karşılaştırma tablosu en az 4 satır
- [ ] Yanlış tahminler yorumlandı

## Deftere
Kavram tablosu (kendi cümlelerinle), karşılaştırma tablosu, karışıklık tablosu ve yorumu, 3 yanlış tahmin ve nedenleri, YZ kullanım beyanı.

## Kendini sına
1. Modeli test verisiyle de eğitseydik test doğruluğu ne olurdu? Bu neden yanıltıcı olurdu?
2. Bir kategoride 3, ötekilerde 30 örnek varsa model ne yapmaya eğilimli olur?
3. "Model %95 doğru" demek işletmede her gün 100 kayıtta ne anlama gelir?
