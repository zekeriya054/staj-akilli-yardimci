# 20. Hafta: Modeli Web Uygulamasına Bağlama

**Amaç:** 18. haftada eğitilen modeli Flask uygulamasında kullanmak. Yeni kayıtta kategori boş bırakılırsa YZ önersin.
**Başlangıç:** 1. dönemde geliştirdiğin uygulama + 18. haftadaki model dosyası.

## Hazırlık
1. `model_calismasi/model/siniflandirici.joblib` dosyasını projenin ana klasöründe `model/` klasörüne kopyala.
2. `requirements.txt` dosyasına `scikit-learn` ekle, `pip install -r requirements.txt` çalıştır.

## 1. gün: Modeli yükle
**`app.py` dosyasının üst kısmına ekle:**
```python
from pathlib import Path

import joblib

MODEL_DOSYASI = Path(__file__).parent / "model" / "siniflandirici.joblib"
# Model yoksa uygulama yine çalışsın, sadece öneri yapılmasın
model = joblib.load(MODEL_DOSYASI) if MODEL_DOSYASI.exists() else None

# Modelin bu orandan emin olmadığı önerileri kullanma.
# 3 kategoride rastgele tahmin %33 eder. Eşiği kendi denemelerine göre ayarla.
ESIK = 0.45


def kategori_oner(sikayet):
    """(kategori, eminlik) döndürür. Model yoksa (None, 0)."""
    if model is None:
        return None, 0.0
    olasiliklar = model.predict_proba([sikayet])[0]
    en_iyi = olasiliklar.argmax()
    return model.classes_[en_iyi], float(olasiliklar[en_iyi])
```

## 2. gün: Forma bağla
**`yeni_kayit()` içinde, `db.kayit_ekle(...)` satırından hemen önce ekle:**
```python
            if kategori is None:
                oneri, eminlik = kategori_oner(sikayet)
                if eminlik >= ESIK:
                    kategori = oneri
```
**`yeni.html` içinde boş seçeneğin metnini değiştir:**
```html
<option value="">(boş bırak: YZ önersin)</option>
```

Dene: kategoriyi boş bırakıp "ekran kırıldı" yaz. Listede hangi kategoriyle göründü?

## 3. gün: Şeffaflık ve görevler
Kullanıcı, kategoriyi **YZ'nin seçtiğini bilmeli.**
1. **Görev 1:** Tabloya `kategori_kaynagi` sütunu ekle ("insan" / "yz"). SQLite'ta var olan tabloya sütun eklemek için:
   ```sql
   ALTER TABLE kayitlar ADD COLUMN kategori_kaynagi TEXT DEFAULT 'insan'
   ```
   Listede YZ'nin seçtiği kategorilerin yanında 🤖 işareti göster.
2. **Görev 2:** Detay sayfasında YZ'nin önerisini ve eminliğini göster: "YZ önerisi: donanim (%62)".
3. **Görev 3:** İnsan YZ'nin kategorisini düzeltirse (detay sayfasından), bu düzeltme yeni bir eğitim örneği olur. Düzeltilen kayıtları CSV'ye dışa aktaran bir route yaz (`/disa-aktar/egitim`). Bu, gerçek YZ sistemlerindeki **geri bildirim döngüsüdür**.
4. **Görev 4:** 20 yeni kayıt gir. YZ kaç tanesini doğru bildi? Gerçek kullanımdaki doğruluk test doğruluğuna yakın mı?

## Kontrol listesi
- [ ] Model yoksa da uygulama çalışıyor
- [ ] Eşik altındaki önerilerde kategori boş kalıyor
- [ ] YZ'nin seçtiği kategori ayırt ediliyor

## Deftere
Model, uygulama ve kullanıcı arasındaki akış şeması, eşik değerini nasıl seçtiğin, gerçek kullanım doğruluğu, "YZ kararlarında şeffaflık neden önemli?" paragrafı.

## Kendini sına
1. Model dosyası neden her istekte değil, uygulama açılırken bir kez yükleniyor?
2. Eşiği 0.9 yaparsak ne olur? 0.3 yaparsak?
