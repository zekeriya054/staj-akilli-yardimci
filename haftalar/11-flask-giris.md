# 11. Hafta: Flask'a Giriş, Kayıtları Web'de Göstermek

**Amaç:** Python ile bir web uygulaması çalıştırmak; veritabanındaki kayıtları HTML/CSS ile tarayıcıda göstermek.
**Başlangıç kodu:** `kod/hafta-11/` (çalışır durumda, içinde GÖREV yorumları var)
**Bu haftadan sonra:** Proje artık **tek bir Flask uygulaması**. Sonraki haftalarda hep bu uygulamaya ekleme yapacaksın.

## Klasör yapısı
```
akilli-yardimci/
├── app.py              ← adresler (route) ve sayfalar
├── db.py               ← veritabanı fonksiyonları
├── requirements.txt
├── veri/servis_kayitlari.csv
├── templates/          ← HTML şablonları (Jinja)
│   ├── base.html       ← her sayfada ortak: başlık, menü, alt bilgi
│   ├── index.html
│   └── kayitlar.html
└── static/style.css
```

## 1. gün: Çalıştır ve anla
1. `kod/hafta-11/` içindeki her şeyi projenin ana klasörüne kopyala.
2. Sanal ortam kur ve Flask'ı yükle:
   ```bash
   python -m venv .venv
   # Windows:  .venv\Scripts\activate      Linux/Mac:  source .venv/bin/activate
   pip install -r requirements.txt
   python app.py
   ```
3. Tarayıcıda `http://127.0.0.1:5000` adresini aç. Ana sayfayı ve "Servis kayıtları" sayfasını gez.
4. **Akışı takip et ve deftere çiz:**
   `Tarayıcı /kayitlar ister → app.py kayitlar() çalışır → db.tum_kayitlar() veriyi getirir → render_template kayitlar.html'yi doldurur → HTML tarayıcıya gider`
5. `app.py` içinde `ISLETME_ADI` değişkenini değiştir, sayfayı yenile.

## 2. gün: Görevler
| Görev | Dosya | Ne öğretir? |
|---|---|---|
| 1. "En çok gelen cihaz" kartı | `db.py`, `index.html` | SQL `GROUP BY`, şablona veri göndermek |
| 2. Arama | `app.py`, `kayitlar.html` | `request.args`, GET formu |
| 3. Kayıt detay sayfası | `db.py`, `app.py`, yeni `kayit_detay.html` | Değişkenli adres `/kayit/<int:kayit_no>`, 404 |
| 4. "bekliyor" rengi | `style.css` | CSS sınıfları |

Görev 3 için ipucu: `kayit_detay.html` dosyasını `kayitlar.html`'i örnek alarak yaz (`{% extends "base.html" %}` ile başla). Listedeki kayıt numarasını detay sayfasına bağlantı yap:
```html
<td><a href="{{ url_for('kayit_detay', kayit_no=kayit['kayit_no']) }}">{{ kayit["kayit_no"] }}</a></td>
```

## 3. gün: YZ ile hata ayıklama
1. `kayitlar.html` içinde bilerek bir hata yap (ör. `{% endfor %}` satırını sil). Sayfayı aç, hata mesajını oku.
2. YZ'ye **yalnızca hata mesajını** ver: "Bu Flask hatası ne anlama geliyor?" Cevap yeterli oldu mu?
3. Şimdi hata mesajıyla birlikte ilgili dosyayı da ver. Cevap nasıl değişti?
4. **Sonuç:** YZ'ye ne kadar doğru bağlam verirsen o kadar doğru cevap alırsın.

## Kontrol listesi
- [ ] Uygulama çalışıyor, 4 görev tamam
- [ ] `servis.db` GitHub'a gönderilmedi (`.gitignore`)

## Deftere
İstek akışı şeması, ana sayfa ve liste ekran görüntüsü, Görev 3'te yazdığın route, hata ayıklama deneyinin sonucu.

## Kendini sına
1. `templates/base.html` neden var? Olmasaydı ne yapmamız gerekirdi?
2. `/kayit/999` adresine gidilince ne olmalı? Senin uygulaman ne yapıyor?
3. `debug=True` işletmede gerçek kullanımda neden kapatılmalı?
