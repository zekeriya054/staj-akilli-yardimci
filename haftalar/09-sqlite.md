# 9. Hafta: SQLite ile Kayıt Takibi

**Amaç:** Verileri CSV yerine veritabanında tutmak; ekleme, listeleme, güncelleme ve silme yapmak.
**Başlangıç kodu:** `kod/hafta-09/veritabani.py`

## 1. gün: Veritabanını kur
1. `python hafta-09/veritabani.py` komutunu çalıştır. İlk açılışta CSV'deki kayıtlar veritabanına aktarılır.
2. [DB Browser for SQLite](https://sqlitebrowser.org) ile `servis.db` dosyasını aç, tabloyu incele.
3. `CREATE TABLE` komutundaki her sütunun tipini ve `PRIMARY KEY AUTOINCREMENT` ifadesinin anlamını deftere yaz.

## 2. gün: Görevler
GÖREV 1-4: durum güncelleme, silme (onaylı), arama, bugünün tarihi.

**Güvenlik notu:** Sorgulara değerleri **her zaman** `?` ile ver:
```python
# YANLIŞ: kullanıcı '; DROP TABLE kayitlar; -- yazarsa tablo silinir
baglanti.execute(f"SELECT * FROM kayitlar WHERE cihaz = '{cihaz}'")
# DOĞRU
baglanti.execute("SELECT * FROM kayitlar WHERE cihaz = ?", (cihaz,))
```

## 3. gün: YZ ile tablo tasarımı ve eleştirisi
1. YZ'ye sor: "Küçük bir teknik servis için SQLite tablo tasarımı öner: müşteriler, cihazlar, servis kayıtları."
2. Gelen tasarımı eleştir: Gereksiz sütun var mı? Kişisel veri gereğinden fazla mı tutuluyor? Bizim tek tabloluk tasarımımızla farkı ne?
3. **Karar ver ve gerekçesini yaz:** Projende tasarımı değiştirecek misin?

## Kontrol listesi
- [ ] Menüde 5 seçenek çalışıyor
- [ ] Hiçbir sorguda f-string ile değer yapıştırılmamış

## Deftere
Tablo yapısı, yazdığın UPDATE ve DELETE sorguları, SQL enjeksiyonu açıklaması, YZ tasarımı ve senin değerlendirmen.

## Kendini sına
1. `commit()` çağrılmazsa ne olur?
2. Neden kişinin adı yerine `musteri_kodu` kullanıyoruz?
