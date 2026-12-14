# 19. Hafta: Sayısal Tahmin (Regresyon)

**Amaç:** Bir kategori değil bir **sayı** tahmin eden model kurmak (gelecek hafta kaç iş gelir?) ve modeli basit bir tahminle kıyaslamayı öğrenmek.
**Başlangıç kodu:** `kod/hafta-19/`: `tahmin.py`, `veri/haftalik_is_yuku.csv` (2 yıllık örnek)

## Sınıflandırma ve regresyon
| | Sınıflandırma (18. hafta) | Regresyon (bu hafta) |
|---|---|---|
| Tahmin ettiği | Bir kategori: donanim / yazilim / ag | Bir sayı: 27 iş |
| Başarı ölçüsü | Doğruluk (% kaç doğru) | Ortalama hata (kaç iş şaşıyor) |
| İşletmede örnek | İşi doğru ustaya yönlendirmek | Gelecek haftaya kaç personel gerektiğini planlamak |

## 1. gün: Çalıştır ve oku
1. `python tahmin.py` → çıktıyı ve `tahmin.png` grafiğini incele.
2. **Kıyas (baseline):** "Her hafta ortalama kadar iş gelir" diyen en basit tahmin. Model bundan iyi değilse işe yaramıyor demektir.
3. Katsayıları yorumla: `okul_acik +9.7` ne demek? `hafta_sirasi +0.07` ne demek (iş zamanla artıyor mu)?
4. Grafikte modelin en çok şaştığı haftaları bul. O haftalarda ne olmuş olabilir?

## 2. gün: Deneyler
Kodun sonundaki GÖREV 1-4'ü yap:

| Deneme | Ortalama hata | Not |
|---|---|---|
| Kıyas (ortalama) | 5.3 | |
| Model (3 özellik) | 3.2 | |
| `okul_acik` çıkarıldı | | Bu özellik ne kadar önemli? |
| Rastgele bölme | | Neden yanıltıcı? |

**GÖREV 4 önemli:** Zamana bağlı veride rastgele bölmek, modelin "geleceği görerek" geçmişi tahmin etmesine yol açar. Gerçek hayatta geleceği bilemeyiz.

## 3. gün: Kendi işletmenle
1. Usta öğreticinden işletmenin geçmiş haftalık (ya da aylık) iş, satış veya müşteri sayılarını iste. Yoksa 17. haftadan beri tuttuğun kayıtlardan say.
2. Yoğunluğu etkileyen ne olabilir? (Okul açılışı, bayram, kampanya, hava, maaş günü…) Bunları sütun olarak ekle.
3. Modeli kendi verinle çalıştır. Kıyastan iyi mi? İşletme bu tahmini nasıl kullanabilir?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Regresyon | Sayısal bir değer tahmin eden model |
| Ortalama mutlak hata (MAE) | Tahminlerin gerçekten ortalama ne kadar şaştığı |
| Kıyas (baseline) | Modelin geçmesi gereken en basit tahmin |
| Katsayı | Bir özelliğin tahmine ne kadar etki ettiği |

## Kontrol listesi
- [ ] Deney tablosu dolu
- [ ] Katsayılar yorumlandı
- [ ] Kendi işletmenin verisiyle (ya da nedenini yazarak örnek veriyle) bir deneme

## Deftere
Sınıflandırma ve regresyon farkı (kendi cümlelerinle), deney tablosu, grafik ve yorumu, işletme verisiyle sonuç.

## Kendini sına
1. Modelin hatası 3.2 iş/hafta. İşletme için bu iyi mi kötü mü? Neye göre karar verirsin?
2. Zamana bağlı veride neden rastgele bölmüyoruz?
3. Bayram haftası verilerde hiç yoksa model bayram haftasını doğru tahmin edebilir mi?
