# 17. Hafta: Makine Öğrenmesine Hazırlık: Veri Toplama ve Etiketleme

**Amaç:** Bir yapay zekâ modelinin en önemli malzemesi olan **etiketli veriyi** kendi işletmenden toplamak ve etiketlerin tutarlı olmasını sağlamak.
**Hafta sonunda elinde olacaklar:** işletmeden en az 40 etiketli örnek, etiketleme kuralları, uyuşma ölçümü.

## Temel fikir
Kural yazan programcı: `if "ekran" in sikayet: kategori = "donanim"` → yüzlerce kural gerekir ve hep eksik kalır.
Makine öğrenmesi: **örnekleri** veririz (`şikâyet → doğru kategori`), model kuralları kendisi çıkarır. Model ancak verdiğimiz örnekler kadar iyi olabilir.

## 1. gün: Kategorileri ve kuralları belirle
1. Usta öğreticinle konuş: Gelen işler hangi kategorilere ayrılıyor? İşler kime yönlendiriliyor? Örnek: donanım, yazılım, ağ. Senin işletmende farklı olabilir: kırtasiye siparişi türü, randevu türü…
2. Her kategori için **etiketleme kuralı** yaz. Kararsız kalınan durumlar için de kural koy:

| Kategori | Ne zaman? | Örnek | Karışabileceği kategori ve ayırt etme kuralı |
|---|---|---|---|
| donanim | Fiziksel parça arızası | "Ekran kırık" | yazilim: Cihaz hiç açılmıyorsa önce donanım |
| … | | | |

## 2. gün: Veri topla
1. İşletmeye gelen gerçek işleri (geçmiş kayıtlardan ya da bu hafta gelenlerden) **kişisel bilgi olmadan** yaz: yalnızca şikâyet metni.
2. En az 40 örnek topla, kurallarına göre etiketle. Dosya biçimi `sikayet,kategori` (18. haftadaki `egitim_verisi.csv` ile aynı).
3. Kategorilerin sayısına bak. Bir kategoride çok az örnek varsa not et; 18. haftada bunun etkisini göreceksin.

## 3. gün: Etiketler tutarlı mı?
1. Etiketleri **gizleyerek** 20 örneği usta öğreticine (ya da bir arkadaşına) ver, o da etiketlesin.
2. Kaç tanesinde aynı etiketi verdiniz? **Uyuşma oranı** = aynı / 20.
3. Farklı etiketlenenleri konuşun. Kural eksik miydi? Kuralı düzelt.
4. **Önemli:** İki insan bile %100 uyuşamıyorsa modelden %100 başarı beklemek doğru mu?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Etiket (label) | Bir örneğin doğru cevabı (bu şikâyetin kategorisi) |
| Etiketli veri | Doğru cevabı bilinen örnekler; model bunlardan öğrenir |
| Etiketleme kuralı | Herkesin aynı etiketi vermesi için yazılı kural |
| Uyuşma oranı | İki kişinin aynı etiketi verdiği örneklerin oranı |

## Kontrol listesi
- [ ] Kategoriler ve etiketleme kuralları tablosu
- [ ] En az 40 etiketli örnek, kişisel bilgi yok
- [ ] 20 örnekte uyuşma oranı ölçüldü, kurallar düzeltildi

## Deftere
Kurallar tablosu, kategori başına örnek sayısı, uyuşma oranı ve anlaşmazlık örnekleri, kurallarda yaptığın değişiklikler.

## Kendini sına
1. Etiketleri yanlış olan bir veriyle eğitilen model ne öğrenir?
2. Uyuşma oranı %70 çıktıysa bu model için ne anlama gelir?
3. Şikâyet metinlerinde müşteri adı geçiyorsa ne yapmalısın?
