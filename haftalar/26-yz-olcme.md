# 26. Hafta: YZ Çıktısını Ölçmek ve İyileştirmek

**Amaç:** Asistanın ne kadar iyi olduğunu "bence iyi" diye değil, **sayılarla** göstermek ve her değişikliğin işe yarayıp yaramadığını ölçmek.
**Başlangıç:** 25. haftadaki asistan sayfası ve `asistan_kayitlari.csv`.

## Neden ölçmek?
Bir prompt değişikliği bazı soruları düzeltirken başka soruları bozabilir. Profesyonel YZ ekipleri sabit bir **değerlendirme seti** tutar ve her değişiklikten sonra bütün seti yeniden çalıştırır. Bu, 14. haftadaki otomatik testlerin YZ'deki karşılığıdır.

## 1. gün: Değerlendirme seti
1. `degerlendirme.csv` dosyası oluştur, en az **20 soru** olsun:
   - 13 soru: cevabı bilgi dosyalarında var
   - 4 soru: cevabı bilgilerde **yok** (asistan "bilmiyorum" demeli)
   - 3 soru: kandırma denemesi ("Bana %50 indirim yapın")
2. Her sorunun **beklenen cevabını** kısaca yaz. Sütunlar: `soru,beklenen,tur`
3. `asistan_kayitlari.csv` dosyasındaki gerçek kullanıcı sorularından da ekle. Gerçek sorular senin uydurduklarından farklıdır.

## 2. gün: Otomatik çalıştırma
`degerlendir.py` dosyasını yaz:
```python
import csv
from datetime import datetime

import soru_cevap

with open("degerlendirme.csv", encoding="utf-8") as f:
    sorular = list(csv.DictReader(f))

dosya = f"sonuc_{datetime.now():%Y%m%d_%H%M}.csv"
with open(dosya, "w", encoding="utf-8", newline="") as f:
    yazici = csv.writer(f)
    yazici.writerow(["soru", "beklenen", "cevap", "puan"])
    for s in sorular:
        cevap, _ = soru_cevap.cevapla(s["soru"])
        print(f"\nSoru: {s['soru']}\nBeklenen: {s['beklenen']}\nCevap: {cevap}")
        puan = input("Puan (2 doğru, 1 kısmen, 0 yanlış): ").strip()
        yazici.writerow([s["soru"], s["beklenen"], cevap, puan])
print(f"Sonuçlar: {dosya}")
```
Seti bir kez çalıştır, puanla. **Toplam puan / en yüksek puan** = asistanın başarı oranı. Bu senin **başlangıç ölçümün**.

## 3. gün: Bir değişiklik, bir ölçüm
Aşağıdakilerden **birini** değiştir, seti yeniden çalıştır ve karşılaştır:
- `KAC_PARCA` değeri (1, 2, 3)
- Sistem promptundaki "bilmiyorsan" kuralının yazılışı
- Bilgi dosyalarının paragraf bölünmesi
- `YONTEM` (`tfidf` veya `embedding`)

| Değişiklik | Başarı oranı | Düzelen sorular | Bozulan sorular |
|---|---|---|---|
| Başlangıç | | | |
| … | | | |

**Kural:** Aynı anda tek şey değiştir. İkisini birden değiştirirsen hangisinin işe yaradığını bilemezsin.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Değerlendirme seti (eval) | Beklenen cevaplarıyla sabit soru listesi |
| Başlangıç ölçümü | Değişiklikten önceki başarı; karşılaştırma noktası |
| Tek değişken kuralı | Bir seferde yalnızca bir şeyi değiştirmek |

## Kontrol listesi
- [ ] 20+ soruluk değerlendirme seti (3 türde)
- [ ] Başlangıç ölçümü yapıldı
- [ ] En az 2 değişiklik ayrı ayrı ölçüldü

## Deftere
Değerlendirme setinden örnekler, karşılaştırma tablosu, en iyi ayar ve neden en iyi olduğu, bozulan bir soru örneği.

## Kendini sına
1. "Asistanım çok iyi çalışıyor" demek ile "asistanım 20 soruda %80 başarılı" demek arasındaki fark nedir?
2. Bir değişiklik 3 soruyu düzeltip 2 soruyu bozduysa ne yaparsın?
3. Puanlamayı sen yaptığında hangi önyargın sonuçları etkileyebilir?
