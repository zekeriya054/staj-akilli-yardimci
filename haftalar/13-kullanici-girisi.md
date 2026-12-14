# 13. Hafta: Kullanıcı Girişi ve Şifre Güvenliği

**Amaç:** Uygulamayı yalnızca işletme çalışanlarının kullanabilmesi için giriş sayfası eklemek; şifrelerin nasıl güvenli saklandığını öğrenmek.
**Başlangıç:** 12. haftadaki uygulaman.

## 1. gün: Şifre nasıl saklanır?
1. **Asla düz metin değil.** Veritabanı çalınırsa bütün şifreler okunur. Şifrenin yalnızca **özeti (hash)** saklanır.
2. Python konsolunda dene:
   ```python
   from werkzeug.security import generate_password_hash, check_password_hash
   h = generate_password_hash("gizli123")
   print(h)                                  # her çalıştırmada farklı (tuz / salt)
   print(check_password_hash(h, "gizli123")) # True
   print(check_password_hash(h, "Gizli123")) # False
   ```
3. Aynı şifreyi iki kez özetle. Çıktılar neden farklı? (Cevap: rastgele **tuz**. İki kullanıcının aynı şifresi aynı görünmez.)

## 2. gün: Giriş sayfası
**1) `db.py` dosyasına ekle:**
```python
from werkzeug.security import check_password_hash, generate_password_hash


def kullanici_tablosu_hazirla():
    with baglan() as baglanti:
        baglanti.execute("""CREATE TABLE IF NOT EXISTS kullanicilar (
                                kullanici_adi TEXT PRIMARY KEY,
                                sifre_ozeti   TEXT NOT NULL)""")


def kullanici_ekle(kullanici_adi, sifre):
    with baglan() as baglanti:
        baglanti.execute("INSERT INTO kullanicilar VALUES (?, ?)",
                         (kullanici_adi, generate_password_hash(sifre)))


def sifre_dogru_mu(kullanici_adi, sifre):
    with baglan() as baglanti:
        satir = baglanti.execute("SELECT sifre_ozeti FROM kullanicilar WHERE kullanici_adi = ?",
                                 (kullanici_adi,)).fetchone()
    return satir is not None and check_password_hash(satir["sifre_ozeti"], sifre)
```
`veritabani_hazirla()` fonksiyonunun sonuna `kullanici_tablosu_hazirla()` çağrısını ekle.

**2) `kullanici_olustur.py` (yeni dosya; kullanıcıyı komut satırından ekler):**
```python
from getpass import getpass

import db

db.veritabani_hazirla()
ad = input("Kullanıcı adı: ").strip()
sifre = getpass("Şifre (ekranda görünmez): ")
if len(sifre) < 8:
    raise SystemExit("Şifre en az 8 karakter olmalı.")
db.kullanici_ekle(ad, sifre)
print("Kullanıcı eklendi.")
```

**3) `app.py`: importlara `os`, `session`, `functools.wraps` ekle ve şunları yaz:**
```python
import os
from functools import wraps
from flask import session

# Oturum çerezini imzalayan gizli anahtar. Koda yazılmaz, ortam değişkeninden okunur.
app.secret_key = os.environ.get("GIZLI_ANAHTAR", "yalnizca-gelistirme-icin")


def giris_gerekli(fonksiyon):
    @wraps(fonksiyon)
    def sarmalayici(*args, **kwargs):
        if "kullanici" not in session:
            return redirect(url_for("giris", sonra=request.path))
        return fonksiyon(*args, **kwargs)
    return sarmalayici


@app.route("/giris", methods=["GET", "POST"])
def giris():
    hata = None
    if request.method == "POST":
        ad = request.form.get("kullanici_adi", "").strip()
        if db.sifre_dogru_mu(ad, request.form.get("sifre", "")):
            session["kullanici"] = ad
            sonra = request.args.get("sonra", "")
            # Yalnızca uygulamanın kendi sayfalarına yönlendir (başka siteye değil)
            return redirect(sonra if sonra.startswith("/") and not sonra.startswith("//") else url_for("ana_sayfa"))
        hata = "Kullanıcı adı veya şifre yanlış."   # hangisinin yanlış olduğunu söyleme!
    return render_template("giris.html", isletme=ISLETME_ADI, hata=hata)


@app.route("/cikis")
def cikis():
    session.clear()
    return redirect(url_for("giris"))
```
Korumak istediğin her route'un üstüne `@giris_gerekli` ekle (route satırının **altına**):
```python
@app.route("/kayitlar")
@giris_gerekli
def kayitlar():
    ...
```

**4) `templates/giris.html`:**
```html
{% extends "base.html" %}

{% block icerik %}
  <h2>Giriş</h2>
  {% if hata %}<p class="hata">{{ hata }}</p>{% endif %}
  <form method="post" class="form">
    <label>Kullanıcı adı <input name="kullanici_adi" required autofocus></label>
    <label>Şifre <input name="sifre" type="password" required></label>
    <button type="submit">Giriş yap</button>
  </form>
{% endblock %}
```
**5)** `base.html` menüsüne: `{% if session.kullanici %}<a href="{{ url_for('cikis') }}">Çıkış ({{ session.kullanici }})</a>{% endif %}`

## 3. gün: Dene ve saldır
1. `python kullanici_olustur.py` ile kendine kullanıcı aç. Giriş yapmadan `/kayitlar` adresine gitmeyi dene.
2. DB Browser'da `kullanicilar` tablosuna bak: şifren okunuyor mu?
3. Yanlış şifre mesajında neden "kullanıcı adı **veya** şifre yanlış" diyoruz? Ayrı ayrı söyleseydik saldırgan ne öğrenirdi?
4. YZ'ye sor: "Bu giriş sisteminin zayıf noktaları neler?" Gelen önerilerden birini (ör. 5 hatalı denemede bekletme) uygula ya da neden uygulamadığını yaz.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Kimlik doğrulama | Kullanıcının söylediği kişi olduğunu kontrol etmek |
| Hash (özet) | Geri çevrilemeyen tek yönlü dönüşüm; şifreler böyle saklanır |
| Tuz (salt) | Aynı şifrelerin farklı özet vermesi için eklenen rastgele değer |
| Oturum (session) | Giriş yapan kullanıcının sayfalar arasında hatırlanması |

## Kontrol listesi
- [ ] Giriş yapmadan kayıt sayfaları açılmıyor
- [ ] Veritabanında şifre değil özet var
- [ ] `GIZLI_ANAHTAR` koda yazılmadı

## Deftere
Hash ile şifrelemenin farkı, giriş akışı şeması, veritabanındaki özetin ekran görüntüsü (şifren görünmeden), YZ'nin önerisi ve kararın.

## Kendini sına
1. Şifreleri neden düz metin saklamıyoruz? Veritabanı çalınırsa fark ne olur?
2. `secret_key` başkasının eline geçerse ne olabilir?
3. `@giris_gerekli` satırını bir sayfada unutursan ne olur? Bunu nasıl fark edersin?
