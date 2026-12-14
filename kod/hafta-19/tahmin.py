"""19. hafta: Sayısal tahmin (regresyon). Gelecek hafta kaç iş gelir?

18. haftadaki model bir KATEGORİ tahmin ediyordu (sınıflandırma).
Bu model bir SAYI tahmin ediyor (regresyon).

Veri: veri/haftalik_is_yuku.csv. Örnek bir servisin 2 yıllık haftalık kayıt
sayısı. Sütunlar: hafta_sirasi (1, 2, 3...), okul_acik (1/0), kampanya (1/0),
kayit_sayisi (tahmin edilecek).

Hazırlık:  pip install pandas scikit-learn matplotlib
Çalıştırmak için:  python tahmin.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

KLASOR = Path(__file__).parent
veri = pd.read_csv(KLASOR / "veri" / "haftalik_is_yuku.csv", parse_dates=["hafta_baslangic"])

OZELLIKLER = ["hafta_sirasi", "okul_acik", "kampanya"]
X, y = veri[OZELLIKLER], veri["kayit_sayisi"]

# ---------------------------------------------------------------
# Zamana göre bölme: ilk 78 hafta eğitim, son 26 hafta test.
# Rastgele bölmüyoruz! Gerçekte geleceği görmeden geçmişten öğreniriz.
# ---------------------------------------------------------------
SINIR = 78
X_egitim, X_test = X[:SINIR], X[SINIR:]
y_egitim, y_test = y[:SINIR], y[SINIR:]

# Kıyas (baseline): "Her hafta, geçmişin ortalaması kadar iş gelir" diyen en basit tahmin.
# Modelimiz bundan daha iyi değilse bir işe yaramıyor demektir.
ortalama = y_egitim.mean()
kiyas_hatasi = mean_absolute_error(y_test, [ortalama] * len(y_test))

model = LinearRegression()
model.fit(X_egitim, y_egitim)
tahminler = model.predict(X_test)
model_hatasi = mean_absolute_error(y_test, tahminler)

print(f"Kıyas (ortalama) ortalama hata: {kiyas_hatasi:.1f} iş/hafta")
print(f"Model ortalama hata:            {model_hatasi:.1f} iş/hafta\n")

# Doğrusal regresyon her özelliğe bir katsayı verir: tahmin = sabit + k1*x1 + k2*x2 + ...
print("Modelin öğrendiği katsayılar:")
print(f"  sabit        : {model.intercept_:.1f}")
for ad, katsayi in zip(OZELLIKLER, model.coef_):
    print(f"  {ad:<13}: {katsayi:+.2f}")
print("Örnek okuma: okul_acik katsayısı +9 ise, okullar açıkken haftada yaklaşık 9 iş fazla geliyor.\n")

# Grafik: gerçek ve tahmin
plt.figure(figsize=(9, 4))
plt.plot(veri["hafta_baslangic"], y, label="Gerçek", color="gray")
plt.plot(veri["hafta_baslangic"][SINIR:], tahminler, label="Model tahmini", color="tab:blue")
plt.axvline(veri["hafta_baslangic"][SINIR], linestyle="--", color="black")
plt.title("Haftalık iş sayısı: gerçek ve tahmin (kesikli çizginin sağı test)")
plt.legend()
plt.tight_layout()
plt.savefig(KLASOR / "tahmin.png")
print(f"Grafik kaydedildi: {KLASOR / 'tahmin.png'}")

# GÖREV 1: Model kıyastan kaç iş daha az hata yapıyor? Bu fark işletme için anlamlı mı?
# GÖREV 2: OZELLIKLER listesinden "okul_acik" sütununu çıkar, tekrar çalıştır. Hata ne oldu?
#          Bu, o özelliğin ne kadar önemli olduğunu gösterir.
# GÖREV 3: Gelecek hafta için tahmin yap. Hafta 105, okullar açık, kampanya yok:
#          model.predict(pd.DataFrame([[105, 1, 0]], columns=OZELLIKLER))
# GÖREV 4: SINIR = 78 yerine verileri rastgele karıştırarak böl (train_test_split, shuffle=True).
#          Hata düştü mü? Bu neden YANILTICI bir sonuçtur? (İpucu: geleceğe bakarak geçmişi tahmin etmek)
# GÖREV 5: Kendi işletmenin verisiyle dene: usta öğreticinden geçmiş haftaların iş sayılarını iste.
