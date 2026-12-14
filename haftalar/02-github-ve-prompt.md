# 2. Hafta: GitHub ve Prompt Yazma

**Amaç:** Projeni sürüm kontrolüyle saklamak ve bir dil modeline doğru soru sormayı öğrenmek.
**Hafta sonunda elinde olacaklar:** GitHub deposu (README ile), prompt karşılaştırma tablosu.

## 1. gün: Git ve GitHub
1. [github.com](https://github.com) üzerinde hesap aç. Kullanıcı adın ciddi olsun; ileride özgeçmişinde kullanacaksın.
2. `akilli-yardimci` adıyla yeni bir depo (repository) aç. "Add a README" seçeneğini işaretle.
3. Bilgisayarına Git ve VS Code kur. Depoyu klonla:
   ```bash
   git clone https://github.com/KULLANICI_ADIN/akilli-yardimci.git
   cd akilli-yardimci
   ```
4. Öğretmeninin verdiği `.gitignore` dosyasını klasöre kopyala.

## 2. gün: README ve ilk commit
1. `README.md` dosyasını şu şablonla doldur:
   ```markdown
   # Akıllı Yardımcı
   **İşletme:** (işletme türü, ör. "bilgisayar teknik servisi". Adını yazıp yazmamayı usta öğreticine sor.)
   **Çözdüğü sorun:** (1. haftada seçtiğin iş)
   **Kullanılan teknolojiler:** Python, Flask, SQLite, scikit-learn, Ollama
   **Geliştiren:** Ad Soyad, 12. sınıf Bilişim Teknolojileri
   ```
2. Değişikliği kaydet ve gönder:
   ```bash
   git add README.md .gitignore
   git commit -m "Proje başlangıcı: README eklendi"
   git push
   ```
3. **Kural:** Bundan sonra her staj gününün sonunda en az bir commit yapacaksın. Commit geçmişin çalışmanın kanıtıdır.

## 3. gün: Prompt deneyi
Bir sohbet botuna (ChatGPT, Gemini, Copilot… öğretmeninin izin verdiği hangisiyse) **aynı isteği 3 farklı biçimde** sor:

| | Prompt |
|---|---|
| A (belirsiz) | `servis için fiş yaz` |
| B (bağlamlı) | `Bir bilgisayar teknik servisi için müşteriye verilecek servis fişi şablonu hazırla.` |
| C (rol + kural + biçim) | `Sen deneyimli bir teknik servis yöneticisisin. Müşteriye verilecek bir servis fişi şablonu hazırla. Şunlar olsun: tarih, müşteri kodu, cihaz, şikâyet, tahmini teslim tarihi, garanti notu. KVKK gereği müşterinin yalnızca adı ve telefonu istensin. Tablo biçiminde ver.` |

Üç cevabı karşılaştır ve tabloya yaz: Hangisi işe yaradı? Hangisinde **uydurulmuş** bir bilgi vardı (ör. yanlış bir kanun maddesi)?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Prompt | Modele verdiğin talimat ya da soru |
| Token | Modelin metni işlediği küçük parçalar (yaklaşık bir hece ya da kelime parçası) |
| Bağlam penceresi | Modelin aynı anda "aklında tutabildiği" metin miktarı |
| Halüsinasyon | Modelin kendinden emin bir şekilde **yanlış bilgi uydurması** |

## Kontrol listesi
- [ ] GitHub deposu açık, README dolu, en az 2 commit var
- [ ] 3 prompt ve cevapların karşılaştırması yapıldı

## Deftere
Depo bağlantısı, kullandığın git komutları ve anlamları, prompt karşılaştırma tablosu, "İyi bir prompt şunları içerir: …" sonucu.

## Kendini sına
1. Model neden halüsinasyon yapar? Kendi cümlelerinle açıkla.
2. `git commit` ile `git push` arasındaki fark nedir?
