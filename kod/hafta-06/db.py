"""Veritabanı işlemleri.

Bu dosya SQLite veritabanına bağlanır. Veritabanı ilk kez açılıyorsa
tabloyu oluşturur ve örnek kayıtları CSV dosyasından içeri aktarır.
"""
import csv
import sqlite3
from pathlib import Path

KLASOR = Path(__file__).parent
VERITABANI = KLASOR / "servis.db"
ORNEK_VERI = KLASOR / "veri" / "servis_kayitlari.csv"


def baglan():
    """Veritabanına bağlanır. Satırlar sözlük gibi kullanılabilir: satir["cihaz"]."""
    baglanti = sqlite3.connect(VERITABANI)
    baglanti.row_factory = sqlite3.Row
    return baglanti


def veritabani_hazirla():
    """Tablo yoksa oluşturur; tablo boşsa CSV'deki örnek kayıtları ekler."""
    with baglan() as baglanti:
        baglanti.execute(
            """
            CREATE TABLE IF NOT EXISTS kayitlar (
                kayit_no     INTEGER PRIMARY KEY AUTOINCREMENT,
                tarih        TEXT NOT NULL,
                musteri_kodu TEXT NOT NULL,
                cihaz        TEXT NOT NULL,
                sikayet      TEXT NOT NULL,
                kategori     TEXT,
                ucret        INTEGER DEFAULT 0,
                durum        TEXT DEFAULT 'bekliyor'
            )
            """
        )
        kayit_sayisi = baglanti.execute("SELECT COUNT(*) FROM kayitlar").fetchone()[0]
        if kayit_sayisi == 0:
            with open(ORNEK_VERI, encoding="utf-8") as dosya:
                for satir in csv.DictReader(dosya):
                    baglanti.execute(
                        """INSERT INTO kayitlar
                           (tarih, musteri_kodu, cihaz, sikayet, kategori, ucret, durum)
                           VALUES (?, ?, ?, ?, ?, ?, ?)""",
                        (satir["tarih"], satir["musteri_kodu"], satir["cihaz"],
                         satir["sikayet"], satir["kategori"], int(satir["ucret"]),
                         satir["durum"]),
                    )


def tum_kayitlar():
    """Bütün kayıtları en yeniden en eskiye doğru döndürür."""
    with baglan() as baglanti:
        return baglanti.execute(
            "SELECT * FROM kayitlar ORDER BY tarih DESC, kayit_no DESC"
        ).fetchall()


def ozet():
    """Ana sayfadaki sayılar: toplam kayıt, bekleyen iş, toplam ciro."""
    with baglan() as baglanti:
        return baglanti.execute(
            """SELECT COUNT(*)                                      AS toplam,
                      SUM(CASE WHEN durum != 'teslim' THEN 1 ELSE 0 END) AS acik,
                      COALESCE(SUM(ucret), 0)                       AS ciro
               FROM kayitlar"""
        ).fetchone()


# GÖREV 3: Tek bir kaydı numarasıyla getiren fonksiyonu yaz.
# İpucu: tum_kayitlar() fonksiyonuna benzer, ama "WHERE kayit_no = ?" kullan
# ve fetchall() yerine fetchone() ile tek satır döndür.
#
# def kayit_getir(kayit_no):
#     ...
