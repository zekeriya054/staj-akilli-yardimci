# 10. Hafta: SQL ile Raporlar ve Tablo Birleştirme

**Amaç:** Veritabanından GROUP BY ve JOIN ile rapor çıkarmak; YZ'nin yazdığı SQL'i doğrulamayı öğrenmek.
**Başlangıç kodu:** `kod/hafta-10/sorgular.py`, veri: `kod/veri/musteriler.csv`

## 1. gün: İkinci tablo ve JOIN
1. `python hafta-10/sorgular.py` komutunu çalıştır. Program veritabanına `musteriler` tablosunu ekler ve 3 rapor yazdırır.
2. `musteriler.csv` dosyasına bak: ad ve telefon yok, yalnızca **müşteri kodu, türü, ilçe**. Neden? (İşe yaramayan kişisel veriyi tutmamak, KVKK'nın "veri en aza indirme" ilkesidir.)
3. DB Browser'da iki tabloyu yan yana aç. `JOIN ... ON m.musteri_kodu = k.musteri_kodu` satırının iki tabloyu nasıl eşleştirdiğini kâğıda çiz.

## 2. gün: Görevler
Kodun sonundaki GÖREV 1-4'ü yap. Her sorgunun sonucunu deftere yaz.
GÖREV 4 önemli: `JOIN` ile `LEFT JOIN` farkını kendi gözünle gör.

## 3. gün: YZ'ye SQL yazdırmak ve doğrulamak
1. YZ'ye tablo yapını ver (CREATE TABLE satırları, **veri değil**) ve iste:
   > "Kurumsal müşterilerin bu ayki toplam ücretini veren SQLite sorgusunu yaz."
2. Sorguyu çalıştırmadan önce **oku**: Hangi tabloları birleştiriyor? Tarih koşulu doğru mu?
3. Sonucu elle doğrula: aynı sayıyı DB Browser'da filtreleyerek ya da Excel'de bul. İki sonuç aynı mı?
4. YZ'den 3 sorgu daha iste. Kaçı ilk denemede doğruydu? Yanlış olanlarda hata neydi?

## Kavramlar
| Kavram | Açıklama |
|---|---|
| GROUP BY | Satırları bir sütuna göre gruplayıp sayma, toplama, ortalama alma |
| JOIN | İki tabloyu ortak bir sütun üzerinden birleştirmek |
| LEFT JOIN | Sol tablodaki her satırı, eşi olmasa da getiren birleştirme |
| Veri en aza indirme | Yalnızca gerçekten gerekli kişisel veriyi toplamak (KVKK ilkesi) |

## Kontrol listesi
- [ ] 4 görev sorgusu çalışıyor
- [ ] JOIN ile LEFT JOIN farkı deneyle gösterildi
- [ ] YZ'nin 4 sorgusu elle doğrulandı

## Deftere
Kendi yazdığın sorgular ve sonuçları, JOIN çizimin, YZ sorgularının doğrulama tablosu (sorgu, YZ sonucu, elle bulduğun sonuç, doğru mu?).

## Kendini sına
1. Müşterinin adını kayıtlar tablosuna yazmak yerine neden ayrı bir tabloda ve kodla tutuyoruz?
2. JOIN sonucunda bazı kayıtlar kaybolduysa nedeni ne olabilir?
3. YZ'nin yazdığı sorgu hata vermeden çalıştıysa doğru olduğu anlamına gelir mi?
