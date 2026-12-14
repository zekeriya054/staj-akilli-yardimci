"""8. hafta: pandas ile işletmeye Excel raporu.

Hazırlık:  pip install pandas openpyxl
Çalıştırmak için (kod klasöründen):  python hafta-08/rapor.py
"""
from pathlib import Path

import pandas as pd

VERI = Path(__file__).parent.parent / "veri" / "servis_kayitlari.csv"
CIKTI_KLASORU = Path(__file__).parent / "raporlar"
CIKTI_KLASORU.mkdir(exist_ok=True)

df = pd.read_csv(VERI, parse_dates=["tarih"])

# Özet: tek sütunlu küçük tablo
ozet = pd.DataFrame({
    "Bilgi": ["Toplam kayıt", "Teslim edilen", "Bekleyen / işlemde", "Toplam ücret (₺)", "Ortalama ücret (₺)"],
    "Değer": [
        len(df),
        (df["durum"] == "teslim").sum(),
        (df["durum"] != "teslim").sum(),
        df["ucret"].sum(),
        round(df["ucret"].mean()),
    ],
})

# Kategoriye göre: kayıt sayısı ve toplam ücret
kategoriler = (
    df.groupby("kategori")
    .agg(kayit_sayisi=("kayit_no", "count"), toplam_ucret=("ucret", "sum"))
    .sort_values("kayit_sayisi", ascending=False)
    .reset_index()
)

dosya = CIKTI_KLASORU / "rapor.xlsx"
with pd.ExcelWriter(dosya, engine="openpyxl") as yazici:
    ozet.to_excel(yazici, sheet_name="Özet", index=False)
    kategoriler.to_excel(yazici, sheet_name="Kategoriler", index=False)
    df.to_excel(yazici, sheet_name="Tüm kayıtlar", index=False)

print(f"Rapor oluşturuldu: {dosya}")

# GÖREV 1: Yalnızca belirli bir ayın kayıtlarını rapora al.
#   İpucu: df = df[df["tarih"].dt.strftime("%Y-%m") == "2027-02"]
# GÖREV 2: "Bekleyen işler" sayfası ekle (durum != "teslim" olanlar, en eskisi en üstte).
# GÖREV 3: Sütun genişliklerini ayarla. ExcelWriter bloğunun içinde:
#   sayfa = yazici.sheets["Tüm kayıtlar"]
#   sayfa.column_dimensions["E"].width = 45     # şikâyet sütunu
# GÖREV 4: Dosya adına ayı ekle: rapor_2027-02.xlsx
