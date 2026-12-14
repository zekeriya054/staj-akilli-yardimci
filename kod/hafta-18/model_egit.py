"""Akıllı Yardımcı - 18. hafta: İlk makine öğrenmesi modeli.

Servis şikâyetini okuyup kategorisini (donanim / yazilim / ag) tahmin eden
bir model eğitir.

Çalıştırmak için:   python model_egit.py
"""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

KLASOR = Path(__file__).parent
VERI_DOSYASI = KLASOR / "veri" / "egitim_verisi.csv"
MODEL_DOSYASI = KLASOR / "model" / "siniflandirici.joblib"

# ---------------------------------------------------------------
# ADIM 1: Veriyi oku
# ---------------------------------------------------------------
veri = pd.read_csv(VERI_DOSYASI)
print(f"Toplam örnek: {len(veri)}")
print("Kategorilere göre örnek sayısı:")
print(veri["kategori"].value_counts().to_string())
print()

X = veri["sikayet"]    # Özellik (girdi): şikâyet metni
y = veri["kategori"]   # Etiket (doğru cevap): kategori

# ---------------------------------------------------------------
# ADIM 2: Veriyi eğitim ve test olarak ikiye ayır
#   Model eğitim verisinden öğrenir. Test verisini hiç görmez;
#   sınavdaki "yeni sorular" gibidir.
#   stratify=y   -> her kategoriden iki tarafa da eşit oranda örnek düşer
#   random_state -> her çalıştırmada aynı bölme (sonuçlar karşılaştırılabilsin)
# ---------------------------------------------------------------
X_egitim, X_test, y_egitim, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
print(f"Eğitim: {len(X_egitim)} örnek, Test: {len(X_test)} örnek\n")

# ---------------------------------------------------------------
# ADIM 3: Modeli kur
#   Bilgisayar metni doğrudan anlamaz, önce sayılara çevirmek gerekir.
#   TfidfVectorizer: metni sayı dizisine (vektöre) çevirir.
#     analyzer="char_wb", ngram_range=(2, 4): metni 2-4 harflik parçalara böler.
#     Böylece "ekran", "ekranı", "ekrana" birbirine benzer görünür.
#     Türkçe gibi eklerle çekimlenen dillerde bu işe yarar.
#   LogisticRegression: sayılardan kategori tahmin eden sınıflandırıcı.
# ---------------------------------------------------------------
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), lowercase=True),
    LogisticRegression(max_iter=1000),
)

# ---------------------------------------------------------------
# ADIM 4: Eğit
# ---------------------------------------------------------------
model.fit(X_egitim, y_egitim)

# ---------------------------------------------------------------
# ADIM 5: Test et
# ---------------------------------------------------------------
tahminler = model.predict(X_test)
dogruluk = accuracy_score(y_test, tahminler)
print(f"Test doğruluğu: %{dogruluk * 100:.0f}")

# Eğitim verisindeki başarı. Bu, test başarısından çok yüksekse
# model ezberlemiş olabilir (aşırı öğrenme / overfitting).
egitim_dogrulugu = accuracy_score(y_egitim, model.predict(X_egitim))
print(f"Eğitim doğruluğu: %{egitim_dogrulugu * 100:.0f}\n")

# Karışıklık tablosu: satırlar gerçek kategori, sütunlar modelin tahmini.
# Köşegen dışındaki sayılar hatalardır.
print("Karışıklık tablosu (satır = gerçek, sütun = tahmin):")
print(pd.crosstab(y_test, tahminler, rownames=["gerçek"], colnames=["tahmin"]).to_string())
print()

# Modelin yanıldığı örnekler: defterine bunları yaz ve nedenini yorumla.
print("Yanlış tahminler:")
yanlis_sayisi = 0
for metin, gercek, tahmin in zip(X_test, y_test, tahminler):
    if gercek != tahmin:
        yanlis_sayisi += 1
        print(f"  - '{metin}'  gerçek: {gercek}, tahmin: {tahmin}")
if yanlis_sayisi == 0:
    print("  (yok) Test verisi küçük olduğu için bu şans eseri de olabilir!")
print()

# ---------------------------------------------------------------
# ADIM 6: Modeli dosyaya kaydet (20. haftada Flask uygulaması kullanacak)
# ---------------------------------------------------------------
MODEL_DOSYASI.parent.mkdir(exist_ok=True)
joblib.dump(model, MODEL_DOSYASI)
print(f"Model kaydedildi: {MODEL_DOSYASI}")

# ===============================================================
# GÖREVLER (yönergedeki sırayla yap, her birinin sonucunu deftere yaz)
# ===============================================================
# GÖREV 1: Programı çalıştır. Test ve eğitim doğruluğunu deftere yaz.
#
# GÖREV 2: 17. haftada işletmenden topladığın etiketli örnekleri egitim_verisi.csv'ye
#          ekle (kişisel bilgi olmadan). Doğruluk değişti mi?
#
# GÖREV 3: Yeni bir kategori ekle (ör. "veri_kurtarma" veya "yazici").
#          Bu kategoriye önce yalnızca 3 örnek yaz, sonra 15'e çıkar.
#          İki durumda modelin bu kategoriyi bilme oranını karşılaştır.
#
# GÖREV 4: analyzer="char_wb" yerine analyzer="word" dene (ngram_range=(1, 2)).
#          Hangisi daha iyi? Sence neden?
#
# GÖREV 5: LogisticRegression yerine şunu dene:
#          from sklearn.naive_bayes import MultinomialNB  ->  MultinomialNB()
#          Sonuçları bir tabloda karşılaştır.
