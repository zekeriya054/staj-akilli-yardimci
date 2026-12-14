# 16. Hafta: İşletmeden Geri Bildirim ve İyileştirme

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

## 3. gün: İsteğe bağlı genişletme (yalnızca isteyen ve zamanı olan öğrenciler)
Aşağıdakilerden **yalnızca birini** seç:
- **Model yenileme:** 10. haftadaki geri bildirim döngüsüyle biriken gerçek verilerle modeli yeniden eğit, önceki doğrulukla karşılaştır.
- **Haftalık rapor:** `/rapor` sayfası: bu haftanın kayıt sayısı, kategoriler, ciro (4. haftadaki pandas bilgisiyle).
- **C# veya Android:** Aynı `servis.db` dosyasını okuyan basit bir C# formu ya da Flask'tan JSON (`jsonify`) alan basit bir Android liste ekranı.

## Deftere
Geri bildirim formları, önceliklendirme tablosu, yapılan değişiklikler, (varsa) genişletmenin sonucu.

## Kendini sına
1. Bir isteği "faydalı ama zor" diye ertelemek ne zaman doğru, ne zaman yanlış bir karardır?
2. Her değişiklikten sonra `pytest` çalıştırmak neden önemli? Bir örnek ver.
3. Gerçek kullanımdaki model doğruluğu test doğruluğundan farklı çıktıysa nedeni ne olabilir?
