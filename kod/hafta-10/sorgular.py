"""10. hafta: SQL ile raporlar ve tablo birleştirme (JOIN).

9. haftadaki veritabanına bir "musteriler" tablosu ekler, sonra örnek rapor
sorgularını çalıştırır. Müşteri tablosunda ad ve telefon YOK: yalnızca kod,
müşteri türü ve ilçe var (KVKK: işe yaramayan kişisel veriyi tutma).

Önce 9. haftanın programını bir kez çalıştırmış olmalısın (servis.db oluşsun).
Çalıştırmak için (kod klasöründen):  python hafta-10/sorgular.py
"""
import csv
import sqlite3
from pathlib import Path

KOD = Path(__file__).parent.parent
VERITABANI = KOD / "hafta-09" / "servis.db"
MUSTERILER = KOD / "veri" / "musteriler.csv"

if not VERITABANI.exists():
    raise SystemExit("Önce 'python hafta-09/veritabani.py' çalıştır.")

baglanti = sqlite3.connect(VERITABANI)
baglanti.row_factory = sqlite3.Row

baglanti.execute(
    """CREATE TABLE IF NOT EXISTS musteriler (
           musteri_kodu TEXT PRIMARY KEY,
           musteri_turu TEXT NOT NULL,
           ilce         TEXT NOT NULL
       )"""
)
if baglanti.execute("SELECT COUNT(*) FROM musteriler").fetchone()[0] == 0:
    with open(MUSTERILER, encoding="utf-8") as dosya:
        for s in csv.DictReader(dosya):
            baglanti.execute("INSERT INTO musteriler VALUES (?, ?, ?)",
                             (s["musteri_kodu"], s["musteri_turu"], s["ilce"]))
    baglanti.commit()


def yazdir(baslik, sorgu, parametreler=()):
    print(f"\n== {baslik}")
    satirlar = baglanti.execute(sorgu, parametreler).fetchall()
    if not satirlar:
        print("(sonuç yok)")
        return
    print(" | ".join(satirlar[0].keys()))
    for s in satirlar:
        print(" | ".join(str(d) for d in s))


# 1) GROUP BY: kategoriye göre kayıt sayısı ve ciro
yazdir("Kategoriye göre", """
    SELECT kategori, COUNT(*) AS kayit, SUM(ucret) AS ciro
    FROM kayitlar
    GROUP BY kategori
    ORDER BY ciro DESC
""")

# 2) JOIN: her kaydın yanına müşterinin türünü ve ilçesini getir
yazdir("Son 5 kayıt ve müşteri bilgisi", """
    SELECT k.kayit_no, k.tarih, k.cihaz, m.musteri_turu, m.ilce
    FROM kayitlar AS k
    JOIN musteriler AS m ON m.musteri_kodu = k.musteri_kodu
    ORDER BY k.tarih DESC
    LIMIT 5
""")

# 3) JOIN + GROUP BY: müşteri türüne göre ortalama ücret
yazdir("Müşteri türüne göre", """
    SELECT m.musteri_turu, COUNT(*) AS kayit, ROUND(AVG(k.ucret)) AS ortalama_ucret
    FROM kayitlar AS k
    JOIN musteriler AS m ON m.musteri_kodu = k.musteri_kodu
    GROUP BY m.musteri_turu
""")

# GÖREV 1: İlçeye göre kayıt sayısını bulan sorguyu yaz. Hangi ilçeden en çok iş geliyor?
# GÖREV 2: Birden fazla kez gelen müşterileri bul (GROUP BY musteri_kodu HAVING COUNT(*) > 1).
# GÖREV 3: Aylara göre ciro: strftime('%Y-%m', tarih) ile grupla.
# GÖREV 4: 9. haftanın programında eklediğin yeni bir kayıt, musteriler tablosunda olmayan bir
#          müşteri koduyla girilmişse JOIN sonucunda görünür mü? Dene, sonra LEFT JOIN ile tekrar dene.
#          Farkı deftere yaz.
baglanti.close()
