# 11. Hafta: Kodsuz Görüntü Sınıflandırma (Teachable Machine)

**Amaç:** Görüntüyle çalışan bir model eğitmek ve veri dengesinin, önyargının sonuca etkisini **deneyerek** görmek.
**Araç:** [Teachable Machine](https://teachablemachine.withgoogle.com), tarayıcıda çalışır, kurulum gerekmez.

## 1. gün: Fikir ve veri toplama
1. İşletmene uygun 2-3 sınıflı bir problem seç. Örnekler:
   - RAM / sabit disk / ekran kartı (parça tanıma)
   - Sağlam kablo / hasarlı kablo
   - İşletmede satılan 3 ürün
2. **Kural:** Fotoğraflarda insan yüzü, müşteri cihazındaki kişisel bilgi (ekran içeriği, etiket) olmasın.
3. Teachable Machine → "Image Project" → "Standard". Her sınıfa web kamerasıyla ya da yüklemeyle **en az 30** fotoğraf ekle. Farklı açı, ışık ve zeminde çek.

## 2. gün: Eğit, dene, boz
1. "Train Model" → sağdaki önizlemede dene.
2. **Deney 1, dengesiz veri:** bir sınıfı 5 fotoğrafa düşür, tekrar eğit. Ne oldu?
3. **Deney 2, önyargı:** bir sınıfın bütün fotoğraflarını **aynı zeminde** (ör. mavi masa) çek, ötekini farklı zeminde. Sonra nesneyi değiştirip yalnızca zemini göster. Model neye bakarak karar veriyor?
4. Sonuçları tabloya yaz:

| Deneme | Sınıf başına fotoğraf | Sonuç / gözlem |
|---|---|---|
| Dengeli | 30 / 30 / 30 | |
| Dengesiz | 30 / 30 / 5 | |
| Aynı zemin | | |

## 3. gün: Gerçek hayatla bağlantı
1. Modeli tekrar dengeli verilerle eğit. "Export Model" → "Upload (shareable link)" ile paylaşım bağlantısı al ve README'ye ekle.
2. Deftere tartış: Yüz tanıma sistemleri bazı insan gruplarında neden daha çok hata yapabilir? Bu hafta yaptığın deneyle bağlantısı ne?
3. *İsteğe bağlı (güçlü öğrenciler):* Export ekranındaki "Tensorflow.js" kodunu `templates/` içinde yeni bir sayfaya koyup Flask uygulamandan aç.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Yapay sinir ağı | Görüntüdeki desenleri katman katman öğrenen model |
| Veri dengesi | Her sınıfta benzer sayıda ve çeşitlilikte örnek olması |
| Önyargı (bias) | Modelin veriden yanlış ya da adaletsiz bir kalıp öğrenmesi |
| Transfer öğrenme | Önceden milyonlarca resimle eğitilmiş modelin üzerine az veriyle yeni sınıf öğretmek (Teachable Machine bunu yapar) |

## Deftere
Deney tablosu, ekran görüntüleri, önyargı paragrafı, model bağlantısı.

## Kendini sına
1. Neden 30 fotoğraf yetti? (İpucu: transfer öğrenme)
2. Modelin "zemine bakıyor" olduğunu nasıl anladın?
