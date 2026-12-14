# 15. Hafta: Kullanıcı Testi ve Tasarım İyileştirme

**Amaç:** Uygulamayı gerçek bir kullanıcıya kullandırıp gözlemlemek ve gördüğün sorunları düzeltmek.

## 1. gün: Kullanıcı gözlemi
1. Uygulamanı usta öğreticine ya da bir çalışana **kullandır**. Ona 3 görev ver: "Yeni bir cihaz kaydet", "Bekleyen işleri bul", "Bu ayın raporunu al".
2. Sen müdahale etme, sadece izle ve not al:
   - Nerede durakladı? Neyi bulamadı? Ne sordu?
   - Her görev kaç saniye sürdü?
3. Notlardan en az 3 iyileştirme maddesi çıkar.

## 2. gün: Tasarım
1. İyileştirmeleri yap. Örnekler: renkleri işletmenin renklerine uydurmak, telefonda düzgün görünmesi, büyük düğmeler, durum rengi, boş liste mesajı, başarı mesajı ("Kayıt eklendi").
2. Tarayıcıda F12 → telefon görünümüyle dene.
3. YZ'den **tasarım fikri** iste, ama CSS'i kendin yaz:
   > "Bir teknik servis kayıt listesini daha okunur yapmak için 5 tasarım önerisi ver. Kod yazma."

## 3. gün: Tekrar test
1. Aynı kişiye (ya da başka bir çalışana) aynı 3 görevi tekrar ver. Süreleri karşılaştır.
2. `pytest` çalıştır: tasarım değişiklikleri bir şeyi bozdu mu?
3. Öncesi ve sonrası ekran görüntülerini README'ye ekle.

## Kontrol listesi
- [ ] Gözlem notları ve en az 3 iyileştirme
- [ ] Telefon görünümü düzgün
- [ ] Görev süreleri öncesi ve sonrası ölçüldü

## Deftere
Gözlem notları, görev süreleri tablosu (öncesi ve sonrası), öncesi ve sonrası ekran görüntüleri.

## Kendini sına
1. Kullanıcıyı izlerken neden müdahale etmiyoruz? Müdahale etseydin ne kaybederdin?
2. Sana kolay gelen bir ekran kullanıcıya neden zor gelebilir?
3. Görev süresini ölçmek iyileştirmenin işe yarayıp yaramadığını nasıl gösterir?
