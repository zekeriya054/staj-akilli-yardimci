# 8. Hafta: İşletmeye Excel Raporu

**Amaç:** pandas ile hazırladığın özeti işletmenin açıp kullanabileceği bir Excel dosyasına dönüştürmek.
**Başlangıç kodu:** `kod/hafta-08/rapor.py`

## Hazırlık
```bash
pip install pandas openpyxl
```

## 1. gün: İlk rapor
1. `python hafta-08/rapor.py` komutunu çalıştır. `hafta-08/raporlar/` klasöründe oluşan Excel dosyasını aç.
2. Sayfaları incele: "Özet", "Kategoriler", "Tüm kayıtlar".
3. Kodda `ExcelWriter`, `to_excel` ve `sheet_name` satırlarının ne yaptığını not al.

## 2. gün: Görevler
`rapor.py` sonundaki görevleri yap:
1. Raporu belirli bir tarih aralığına göre süz (ör. yalnızca bu ay).
2. "Bekleyen işler" sayfası ekle.
3. Sütun genişliklerini ayarla ki başlıklar okunsun.
4. Dosya adına tarih ekle: `rapor_2027-03.xlsx`.

## 3. gün: İşletmeye göster ve YZ ile yorum
1. Raporu usta öğreticine göster. "Bu raporda başka ne görmek isterdiniz?" sorusunun cevabını yaz, birini ekle.
2. **YZ ile yorum deneyi:** Özet tablosunu (kişisel veri **olmadan**) YZ'ye ver: "Bu servis verilerinden 3 sonuç çıkar."
   - YZ'nin çıkardığı her sonucu tablodaki sayılarla **kontrol et**. Doğru mu, abartılı mı, uydurma mı?
   - Örnek tuzak: "Donanım arızaları artıyor." Veride gerçekten artış var mı, yoksa yalnızca çok mu?

## Kontrol listesi
- [ ] Excel dosyası 4 sayfalı, başlıklar okunuyor
- [ ] Dosya adında tarih var
- [ ] YZ yorumları tek tek kontrol edildi

## Deftere
Raporun ekran görüntüsü, usta öğreticinin isteği ve nasıl eklediğin, YZ'nin yorumları ve kontrol sonuçların.

## Kendini sına
1. Raporu CSV yerine Excel olarak vermenin işletme için faydası ne?
2. YZ'nin veriye dayanmayan bir yorumunu nasıl yakaladın?
3. Müşteri adı içeren bir raporu e-postayla göndermeden önce neye dikkat etmelisin?
