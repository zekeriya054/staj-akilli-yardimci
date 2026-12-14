"""5. hafta: CSV dosyasını Python ile okuma (kütüphanesiz, yalnız csv modülü).

Çalıştırmak için (kod klasöründen):  python hafta-05/oku.py
"""
import csv
from pathlib import Path

VERI = Path(__file__).parent.parent / "veri" / "servis_kayitlari.csv"


def kayitlari_oku(dosya_yolu):
    """CSV dosyasını okur, her satırı bir sözlük olarak listeye koyar."""
    with open(dosya_yolu, encoding="utf-8") as dosya:
        return list(csv.DictReader(dosya))


def toplam_ucret(kayitlar):
    """Bütün kayıtların ücretlerini toplar."""
    toplam = 0
    for kayit in kayitlar:
        toplam += int(kayit["ucret"])
    return toplam


kayitlar = kayitlari_oku(VERI)
print(f"{len(kayitlar)} kayıt okundu.")
print("İlk kayıt:", kayitlar[0])
print(f"Toplam ücret: {toplam_ucret(kayitlar)} ₺")

# GÖREV 1: Durumu "teslim" olmayan kayıtları sayan acik_isler(kayitlar) fonksiyonunu yaz.
# GÖREV 2: Kategoriye göre kayıt sayısını sözlük olarak döndüren
#          kategori_say(kayitlar) fonksiyonunu yaz. Örnek: {"donanim": 12, ...}
# GÖREV 3: En pahalı işi bulan en_pahali(kayitlar) fonksiyonunu yaz.
# GÖREV 4: Kullanıcıdan bir cihaz adı iste (input), o cihaza ait kayıtları yazdır.
#          "dizüstü" ile "Dizüstü" aynı sayılsın.
