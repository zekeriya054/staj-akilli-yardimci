# 3. Hafta: GitHub ve Markdown

**Amaç:** Projeni sürüm kontrolüyle saklamak ve projeyi anlatan bir README yazmak.
**Hafta sonunda elinde olacaklar:** GitHub deposu, README, düzenli commit alışkanlığı.

## 1. gün: Git ve GitHub
1. [github.com](https://github.com) üzerinde hesap aç. Kullanıcı adın ciddi olsun; ileride özgeçmişinde kullanacaksın.
2. `akilli-yardimci` adıyla yeni bir depo (repository) aç. "Add a README" seçeneğini işaretle.
3. Bilgisayarına Git ve VS Code kur. Git'e kendini tanıt:
   ```bash
   git config --global user.name "Ad Soyad"
   git config --global user.email "github-e-postan@ornek.com"
   ```
4. Depoyu klonla:
   ```bash
   git clone https://github.com/KULLANICI_ADIN/akilli-yardimci.git
   cd akilli-yardimci
   ```
5. Öğretmeninin deposundaki `.gitignore` dosyasını klasöre kopyala. Bu dosya, GitHub'a gönderilmeyecek dosyaları (veritabanı, şifreler) belirler.

## 2. gün: Markdown ve README
1. Markdown'ın temel yazımını dene: `#` başlık, `**kalın**`, `- madde`, `[bağlantı](adres)`, kod bloğu.
2. `README.md` dosyasını şu şablonla doldur:
   ```markdown
   # Akıllı Yardımcı
   **İşletme:** (işletme türü, ör. "bilgisayar teknik servisi". Adını yazıp yazmamayı usta öğreticine sor.)
   **Çözdüğü sorun:** (1-2. haftada seçtiğin iş)
   **Kullanılan teknolojiler:** Python, Flask, SQLite, scikit-learn, Ollama
   **Geliştiren:** Ad Soyad, 12. sınıf Bilişim Teknolojileri
   ```
3. 2. haftadaki ekran taslağının fotoğrafını `docs/` klasörüne koy ve README'de göster.
4. Değişikliği kaydet ve gönder:
   ```bash
   git add README.md .gitignore docs/
   git commit -m "Proje başlangıcı: README ve ekran taslağı"
   git push
   ```

## 3. gün: Geçmiş ve geri alma
1. README'de bir şey değiştir, `git status` ve `git diff` ile farkı gör.
2. `git log --oneline` ile geçmişi incele.
3. Bir dosyayı bilerek boz, `git restore dosya_adi` ile geri getir.
4. **Kural:** Bundan sonra her staj gününün sonunda en az bir commit yapacaksın. Commit mesajı ne yaptığını anlatsın: "düzeltme" değil, "Kayıt listesine tarih sütunu eklendi".

## Kontrol listesi
- [ ] GitHub deposu açık, README dolu, ekran taslağı görünüyor
- [ ] En az 3 commit var, mesajları anlamlı

## Deftere
Depo bağlantısı, kullandığın git komutları ve ne işe yaradıkları, `.gitignore` dosyasının neden gerekli olduğu.

## Kendini sına
1. `git commit` ile `git push` arasındaki fark nedir?
2. Veritabanı dosyasını ya da bir şifreyi GitHub'a göndersen ne olur? Nasıl önlersin?
3. İyi bir commit mesajı ile kötü bir commit mesajına birer örnek ver.
