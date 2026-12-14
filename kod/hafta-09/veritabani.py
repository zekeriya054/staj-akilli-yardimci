"""9. hafta: SQLite ile kayıt takibi (konsol uygulaması).

Çalıştırmak için (kod klasöründen):  python hafta-09/veritabani.py
"""
import csv
import sqlite3
from pathlib import Path

KLASOR = Path(__file__).parent
VERITABANI = KLASOR / "servis.db"
ORNEK_VERI = KLASOR.parent / "veri" / "servis_kayitlari.csv"

baglanti = sqlite3.connect(VERITABANI)
baglanti.row_factory = sqlite3.Row

baglanti.execute(
    """CREATE TABLE IF NOT EXISTS kayitlar (
           kayit_no     INTEGER PRIMARY KEY AUTOINCREMENT,
           tarih        TEXT NOT NULL,
           musteri_kodu TEXT NOT NULL,
           cihaz        TEXT NOT NULL,
           sikayet      TEXT NOT NULL,
           kategori     TEXT,
           ucret        INTEGER DEFAULT 0,
           durum        TEXT DEFAULT 'bekliyor'
       )"""
)

# Tablo boşsa örnek verileri CSV'den aktar
if baglanti.execute("SELECT COUNT(*) FROM kayitlar").fetchone()[0] == 0:
    with open(ORNEK_VERI, encoding="utf-8") as dosya:
        for s in csv.DictReader(dosya):
            baglanti.execute(
                "INSERT INTO kayitlar (tarih, musteri_kodu, cihaz, sikayet, kategori, ucret, durum)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (s["tarih"], s["musteri_kodu"], s["cihaz"], s["sikayet"],
                 s["kategori"], int(s["ucret"]), s["durum"]),
            )
    baglanti.commit()
    print("Örnek veriler aktarıldı.")


def listele():
    for k in baglanti.execute("SELECT * FROM kayitlar ORDER BY kayit_no"):
        print(f"{k['kayit_no']:>3} | {k['tarih']} | {k['cihaz']:<9} | {k['sikayet'][:35]:<35} | {k['durum']}")


def ekle():
    tarih = input("Tarih (YYYY-AA-GG): ")
    musteri = input("Müşteri kodu: ")
    cihaz = input("Cihaz: ")
    sikayet = input("Şikâyet: ")
    # Soru işaretli (?) yazım SQL enjeksiyonunu önler. Değerleri asla
    # f-string ile sorgunun içine yapıştırma!
    baglanti.execute(
        "INSERT INTO kayitlar (tarih, musteri_kodu, cihaz, sikayet) VALUES (?, ?, ?, ?)",
        (tarih, musteri, cihaz, sikayet),
    )
    baglanti.commit()
    print("Kayıt eklendi.")


while True:
    print("\n1) Listele  2) Ekle  0) Çıkış")
    secim = input("Seçim: ")
    if secim == "1":
        listele()
    elif secim == "2":
        ekle()
    elif secim == "0":
        break
    # GÖREV 1: "3) Durum güncelle" seçeneği ekle (UPDATE kayitlar SET durum = ? WHERE kayit_no = ?)
    # GÖREV 2: "4) Sil" seçeneği ekle. Silmeden önce "Emin misin? (e/h)" diye sor.
    # GÖREV 3: "5) Ara" seçeneği ekle (WHERE sikayet LIKE ?  ->  f"%{kelime}%")
    # GÖREV 4: Tarih boş bırakılırsa bugünün tarihi yazılsın (datetime.date.today()).

baglanti.close()
