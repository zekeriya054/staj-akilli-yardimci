# 4. Hafta: Veri Analizi ve Anonimleştirme

**Amaç:** pandas ile veriyi özetlemek, grafik çizmek ve kişisel verileri korumayı öğrenmek.
**Başlangıç kodu:** `kod/hafta-04/analiz.py`, veriler: `kod/veri/servis_kayitlari.csv`, `kod/veri/musteri_ham.csv`

## Hazırlık
```bash
pip install pandas matplotlib
```

## 1. gün: Özet ve grafik
1. `python hafta-04/analiz.py` komutunu çalıştır. Çıktıyı ve `grafikler/kategori.png` dosyasını incele.
2. `df.head()`, `value_counts()`, `groupby()` satırlarının ne yaptığını not al.

## 2. gün: Görevler
1. GÖREV 1-3'ü yap: haftalık ücret grafiği, en sık gelen müşteriler, grafiklerden 3 sonuç.
2. Sonuçları usta öğreticinle konuş: "Bu grafik işletme için işe yarar mı?"

## 3. gün: Anonimleştirme (KVKK)
1. `musteri_ham.csv` uydurma ama **gerçek görünen** kişisel veriler içeriyor.
2. GÖREV 4 ve 5'i yap: adı maskele, e-postayı sil.
3. **Düşün ve deftere yaz:** Bir müşteri listesini olduğu gibi ChatGPT'ye yapıştırıp "analiz et" demek neden yanlıştır?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Veri seti | Modelin ya da analizin üzerinde çalıştığı düzenli veri |
| "Çöp girerse çöp çıkar" | Hatalı ya da eksik veriyle eğitilen YZ de hatalı sonuç verir |
| Kişisel veri | Bir kişiyi tanımlayan her bilgi: ad, telefon, e-posta, plaka… |
| Anonimleştirme | Verinin kime ait olduğunu anlaşılmaz hâle getirmek |

## Kontrol listesi
- [ ] İki grafik kaydedildi
- [ ] Anonim tabloda ad maskeli, e-posta yok

## Deftere
Grafikler (çıktı ya da ekran görüntüsü), 3 sonuç cümlesi, maskeleme fonksiyonun, KVKK paragrafı.

## Kendini sına
1. Telefonun yalnızca son 2 hanesini göstermek yeterli bir anonimleştirme midir? Hangi durumda değildir?
2. `groupby("cihaz")["ucret"].mean()` ne hesaplar?
