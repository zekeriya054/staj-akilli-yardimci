"""Kaydedilmiş modeli yükleyip yeni şikâyetler için tahmin yapar.

Önce:  python model_egit.py
Sonra: python tahmin_dene.py
"""
from pathlib import Path

import joblib

MODEL_DOSYASI = Path(__file__).parent / "model" / "siniflandirici.joblib"

if not MODEL_DOSYASI.exists():
    raise SystemExit("Model dosyası yok. Önce 'python model_egit.py' çalıştır.")

model = joblib.load(MODEL_DOSYASI)
print("Şikâyet yaz, model kategorisini tahmin etsin. Çıkmak için boş bırakıp Enter'a bas.\n")

while True:
    metin = input("Şikâyet: ").strip()
    if not metin:
        break

    kategori = model.predict([metin])[0]

    # predict_proba: modelin her kategori için "ne kadar emin" olduğu (0-1 arası)
    olasiliklar = model.predict_proba([metin])[0]
    eminlik = max(olasiliklar)

    print(f"  Tahmin: {kategori}  (eminlik: %{eminlik * 100:.0f})")
    for ad, olasilik in sorted(zip(model.classes_, olasiliklar), key=lambda x: -x[1]):
        print(f"     {ad:<10} {'#' * int(olasilik * 30)} %{olasilik * 100:.0f}")

    # GÖREV 6: Eminlik %50'nin altındaysa "Emin değilim, lütfen kategoriyi
    #          elle seçin" yazdır. 20. haftada bu kural uygulamaya taşınacak.
    print()
