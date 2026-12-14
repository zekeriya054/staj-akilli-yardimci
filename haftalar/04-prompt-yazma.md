# 4. Hafta: Dil Modelleriyle Çalışmak, Prompt Yazma

**Amaç:** Bir dil modeline doğru soru sormayı öğrenmek ve verdiği cevabı doğrulamayı alışkanlık hâline getirmek.
**Hafta sonunda elinde olacaklar:** prompt karşılaştırma tablosu, kendi "iyi prompt" kontrol listen.

## 1. gün: Aynı istek, üç farklı prompt
Bir sohbet botuna (ChatGPT, Gemini, Copilot… öğretmeninin izin verdiği hangisiyse) **aynı isteği 3 farklı biçimde** sor:

| | Prompt |
|---|---|
| A (belirsiz) | `servis için fiş yaz` |
| B (bağlamlı) | `Bir bilgisayar teknik servisi için müşteriye verilecek servis fişi şablonu hazırla.` |
| C (rol + kural + biçim) | `Sen deneyimli bir teknik servis yöneticisisin. Müşteriye verilecek bir servis fişi şablonu hazırla. Şunlar olsun: tarih, müşteri kodu, cihaz, şikâyet, tahmini teslim tarihi, garanti notu. KVKK gereği müşterinin yalnızca adı ve telefonu istensin. Tablo biçiminde ver.` |

Üç cevabı karşılaştır ve tabloya yaz: Hangisi işe yaradı? Neden?

## 2. gün: Teknikler
Kendi işletmenle ilgili bir iş seç (ör. ürün açıklaması, müşteriye bilgilendirme mesajı, stok sayım listesi) ve şu teknikleri dene:
1. **Örnek vermek (few-shot):** "Şu iki örneğe benzer 5 tane daha yaz: …"
2. **Adım adım istemek:** "Önce eksik bilgileri sor, sonra yaz."
3. **Biçim belirlemek:** "Tablo olarak", "en fazla 3 cümle", "madde madde".
4. **Sınır koymak:** "Bilmiyorsan uydurma, 'bilmiyorum' de."

Her teknik için prompt ve sonucu deftere yaz.

## 3. gün: Halüsinasyon avı
1. Modele doğruluğunu kontrol edebileceğin 5 soru sor. Örnekler: KVKK'da kişisel verinin tanımı, işletmenin bulunduğu ilçenin nüfusu, bir Python fonksiyonunun parametreleri.
2. Her cevabı güvenilir bir kaynaktan kontrol et (resmî site, Python belgeleri).
3. Tablo: soru, modelin cevabı, doğru cevap, kaynak.
4. Kendi **"iyi prompt" kontrol listeni** yaz (5 madde). Dönem boyunca kullanacaksın.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Prompt | Modele verdiğin talimat ya da soru |
| Token | Modelin metni işlediği küçük parçalar (yaklaşık bir hece ya da kelime parçası) |
| Bağlam penceresi | Modelin aynı anda "aklında tutabildiği" metin miktarı |
| Halüsinasyon | Modelin kendinden emin bir şekilde **yanlış bilgi uydurması** |

## Kontrol listesi
- [ ] 3 prompt karşılaştırması
- [ ] 4 teknik denendi
- [ ] 5 sorunun doğrulaması yapıldı, kaynaklar yazıldı

## Deftere
Prompt karşılaştırma tablosu, tekniklerin sonuçları, halüsinasyon tablosu, "iyi prompt" kontrol listen.

## Kendini sına
1. Model neden halüsinasyon yapar? Kendi cümlelerinle açıkla.
2. "Bilmiyorsan uydurma" demek halüsinasyonu tamamen önler mi? Deneyinde ne gördün?
3. Bir YZ cevabını işletmede kullanmadan önce hangi durumlarda mutlaka kontrol etmelisin?
