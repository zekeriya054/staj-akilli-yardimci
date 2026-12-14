# 29. Hafta: İşletmeden Geri Bildirim ve İyileştirme

**Amaç:** Uygulamayı işletmede bir hafta "deneme kullanımı"na açmak ve gelen geri bildirimle geliştirmek.

## 1. gün: Deneme kullanımı
1. Usta öğreticinle konuş: Uygulama işletmede bir bilgisayarda açık kalabilir mi? Gerçek müşteri verisi girilecekse **müşteri kodu** kullanılmalı, ad ve telefon girilmemeli.
2. Kısa bir geri bildirim formu hazırla (kâğıt yeterli):
   - En çok işe yarayan özellik hangisi?
   - Neyi zor buldunuz?
   - Eksik olan bir şey var mı?
   - YZ'nin kategori önerisi ne kadar doğruydu?

## 2. gün: Önceliklendirme ve geliştirme
1. Gelen istekleri tabloya yaz ve önceliklendir:

| İstek | Ne kadar faydalı? (1-3) | Ne kadar zor? (1-3) | Bu hafta yapılacak mı? |
|---|---|---|---|

2. Faydalı ve kolay olanlardan başla. Her değişiklikten sonra `pytest` çalıştır.

## 3. gün: Sürüm notu ve ikinci tur geri bildirim
1. Bu hafta yaptığın değişiklikleri bir **sürüm notu** olarak yaz (`DEGISIKLIKLER.md`): tarih, ne eklendi, ne düzeltildi.
2. Uygulamayı yeni hâliyle işletmeye kur (28. haftadaki gibi), yedek almayı unutma.
3. Aynı kişilere kısa bir soru sor: "İstediğiniz değişiklik işinize yaradı mı?"
4. GitHub'da sürüm etiketi: `git tag -a v2.0 -m "İşletme geri bildirimiyle 2. sürüm"`

## Deftere
Geri bildirim formları, önceliklendirme tablosu, yapılan değişiklikler, sürüm notu.

## Kendini sına
1. Bir isteği "faydalı ama zor" diye ertelemek ne zaman doğru, ne zaman yanlış bir karardır?
2. Her değişiklikten sonra `pytest` çalıştırmak neden önemli? Bir örnek ver.
3. Gerçek kullanımdaki model doğruluğu test doğruluğundan farklı çıktıysa nedeni ne olabilir?
