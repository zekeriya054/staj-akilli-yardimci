# 24. Hafta: İşletme Bilgileriyle Soru-Cevap (RAG)

**Amaç:** Dil modelinin **uydurmasını azaltmak** için ona işletmenin kendi bilgilerini vermek.
**Başlangıç kodu:** `kod/hafta-24/`: `soru_cevap.py` ve `bilgi/` klasörü (3 örnek dosya)

## Sorun
22. haftada model "Pazar açık mısınız?" sorusuna büyük ihtimalle bir şey **uydurdu**. Model işletmeni tanımıyor. Bütün bilgileri sistem promptuna yazmak da olmaz: bilgi çoğaldıkça prompt uzar, model karışır.

## Çözüm: RAG (bilgi getirerek cevap üretme)
```
Soru ──► 1) Bilgi parçaları arasından soruya en benzer 2 parçayı BUL
         2) "Yalnızca bu bilgilere göre cevapla" + parçalar + soru ──► Dil modeli ──► Cevap
```

## Hazırlık
```bash
pip install requests scikit-learn
ollama pull gemma3:4b
ollama pull embeddinggemma   # 3. gün için (embedding modeli, ~0,6 GB)
```

## 1. gün: Çalıştır, getirme adımını incele
1. `python soru_cevap.py` → şunları sor: "Pazar günü açık mısınız?", "Garanti süresi ne kadar?", "Taksit var mı?"
2. Her soruda "Bulunan parçalar" listesine bak. Puan (0-1) benzerliği gösterir. Doğru parça bulundu mu?
3. Ollama açık değilse bile getirme adımı çalışır. Bu adım dil modeline bağlı değildir.

## 2. gün: Kendi bilgilerin ve test listesi
1. GÖREV 1: `bilgi/` dosyalarını kendi işletmenin bilgileriyle değiştir. **Her paragraf tek bir konu** anlatsın. Parçalama paragrafa göre yapılıyor.
2. GÖREV 2: 10 soruluk test listesi hazırla ve doldur:

| # | Soru | Doğru parça bulundu mu? | Cevap doğru mu? | Not |
|---|---|---|---|---|
| 1 | | ✅ / ❌ | ✅ / ⚠️ / ❌ | |
| … | | | | |
| 9 | (bilgilerde olmayan) | – | "Bilgim yok" dedi mi? | |

## 3. gün: Yöntem karşılaştırma
1. GÖREV 3: `YONTEM = "embedding"` yap, aynı 10 soruyu sor.
   - TF-IDF **harf benzerliğine** bakar: "Pazar açık mı" ile "pazar günü kapalıyız" eşleşir, ama "hafta sonu çalışıyor musunuz" eşleşmeyebilir.
   - Embedding **anlam benzerliğine** bakar: "hafta sonu" ile "cumartesi, pazar" yakındır.
2. GÖREV 4: RAG'sız deneme. Model ne uydurdu?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Embedding | Bir metni anlamını temsil eden sayı dizisine (vektöre) çevirmek |
| Kosinüs benzerliği | İki vektörün ne kadar aynı yöne baktığı: 1 çok benzer, 0 ilgisiz |
| Parçalama (chunking) | Belgeleri küçük, tek konulu parçalara bölmek |
| RAG | Önce ilgili bilgiyi bul, sonra modelin o bilgiye göre cevaplamasını iste |

## Deftere
RAG şeması (kendi çizimin), 10 soruluk test tablosu (iki yöntem için), RAG'lı ve RAG'sız karşılaştırma, "RAG halüsinasyonu tamamen bitirir mi?" sorusuna cevabın.

## Kendini sına
1. Doğru parça bulunduğu hâlde cevap yanlış olabilir mi? Örnek ver.
2. Bilgi dosyasında fiyat değişirse ne yapmak gerekir? Modeli yeniden eğitmek gerekir mi?
