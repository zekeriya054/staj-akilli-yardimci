"""Akıllı Yardımcı - 11. hafta: Flask'a giriş.

Çalıştırmak için:   python app.py
Tarayıcıda aç:      http://127.0.0.1:5000
"""
from flask import Flask, render_template

import db

app = Flask(__name__)

# Uygulama açılırken veritabanı yoksa oluşturulur.
db.veritabani_hazirla()

# Sayfa başlığında görünecek işletme adı. Kendi işletmenin adını yaz.
ISLETME_ADI = "Örnek Bilişim Teknik Servis"


@app.route("/")
def ana_sayfa():
    """Ana sayfa: özet bilgiler."""
    return render_template("index.html", isletme=ISLETME_ADI, ozet=db.ozet())


@app.route("/kayitlar")
def kayitlar():
    """Bütün servis kayıtlarının listesi."""
    liste = db.tum_kayitlar()
    return render_template("kayitlar.html", isletme=ISLETME_ADI, kayitlar=liste)


# GÖREV 2: Arama özelliği ekle.
#   1) En üste şunu ekle:  from flask import request
#   2) kayitlar() içinde aranan kelimeyi al:  aranan = request.args.get("ara", "")
#   3) Aranan kelime şikâyette veya cihazda geçen kayıtları süz:
#        liste = [k for k in liste if aranan.lower() in k["sikayet"].lower()]
#   4) kayitlar.html'deki arama formunun yorum işaretlerini kaldır.

# GÖREV 3: Kayıt detay sayfası ekle.
#   @app.route("/kayit/<int:kayit_no>")
#   def kayit_detay(kayit_no):
#       kayit = db.kayit_getir(kayit_no)
#       ...  (kayıt yoksa: return "Kayıt bulunamadı", 404)
#       return render_template("kayit_detay.html", isletme=ISLETME_ADI, kayit=kayit)


if __name__ == "__main__":
    # debug=True: kodu kaydedince sunucu kendini yeniler, hatayı tarayıcıda gösterir.
    # İşletmede gerçek kullanıma geçerken debug=False yapılmalı.
    app.run(debug=True)
