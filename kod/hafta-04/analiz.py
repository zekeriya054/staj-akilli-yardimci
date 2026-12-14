"""4. hafta: pandas ile veri analizi ve grafik.

Çalıştırmak için (kod klasöründen):  python hafta-04/analiz.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

VERI_KLASORU = Path(__file__).parent.parent / "veri"
CIKTI_KLASORU = Path(__file__).parent / "grafikler"
CIKTI_KLASORU.mkdir(exist_ok=True)

df = pd.read_csv(VERI_KLASORU / "servis_kayitlari.csv", parse_dates=["tarih"])

print("İlk 5 satır:")
print(df.head(), "\n")

print("Kategoriye göre kayıt sayısı:")
print(df["kategori"].value_counts(), "\n")

print("Cihaza göre ortalama ücret:")
print(df.groupby("cihaz")["ucret"].mean().round().sort_values(ascending=False), "\n")

# Grafik 1: kategori dağılımı (sütun grafiği)
df["kategori"].value_counts().plot(kind="bar", title="Kategoriye göre servis kaydı")
plt.ylabel("Kayıt sayısı")
plt.tight_layout()
plt.savefig(CIKTI_KLASORU / "kategori.png")
plt.close()
print(f"Grafik kaydedildi: {CIKTI_KLASORU / 'kategori.png'}")

# GÖREV 1: Haftalık toplam ücret grafiği çiz.
#   İpucu: df.set_index("tarih")["ucret"].resample("W").sum().plot(kind="line")
# GÖREV 2: En çok gelen 3 müşteri koduyla kaç kez geldiklerini yazdır.
# GÖREV 3: Grafiklerden çıkardığın 3 sonucu deftere yaz.
#          Örnek: "Donanım işleri azınlıkta ama ücreti en yüksek kategori."

# ---------------------------------------------------------------
# ANONİMLEŞTİRME
# musteri_ham.csv gerçek görünümlü (ama uydurma) kişisel veri içerir.
# Bir veri YZ aracına ya da başkasına gönderilmeden önce kişisel bilgiler
# çıkarılmalı ya da maskelenmelidir (KVKK).
# ---------------------------------------------------------------
ham = pd.read_csv(VERI_KLASORU / "musteri_ham.csv")


def telefonu_maskele(telefon):
    """'0532 111 22 33' -> '0532 *** ** 33'"""
    rakamlar = telefon.replace(" ", "")
    return f"{rakamlar[:4]} *** ** {rakamlar[-2:]}"


anonim = ham.copy()
anonim["telefon"] = anonim["telefon"].apply(telefonu_maskele)
# GÖREV 4: ad_soyad sütununu "A*** Y****" biçiminde maskeleyen fonksiyonu yaz.
# GÖREV 5: eposta sütununu tamamen sil (ipucu: anonim.drop(columns=[...])).
print("\nAnonimleştirilmiş müşteri tablosu:")
print(anonim)
