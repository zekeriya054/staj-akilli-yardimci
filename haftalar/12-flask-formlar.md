# 12. Hafta: Formlarla Kayıt Ekleme, Güncelleme, Silme

**Amaç:** Web formundan gelen veriyi doğrulayıp veritabanına yazmak.
**Başlangıç:** 11. haftadaki uygulaman. Aşağıdaki kodları ekleyeceksin.

## 1. gün: Yeni kayıt formu
**1) `db.py` dosyasının sonuna ekle:**
```python
def kayit_ekle(tarih, musteri_kodu, cihaz, sikayet, kategori, ucret):
    with baglan() as baglanti:
        baglanti.execute(
            """INSERT INTO kayitlar (tarih, musteri_kodu, cihaz, sikayet, kategori, ucret, durum)
               VALUES (?, ?, ?, ?, ?, ?, 'bekliyor')""",
            (tarih, musteri_kodu, cihaz, sikayet, kategori, ucret),
        )
```

**2) `app.py`: üstteki import satırlarını değiştir ve yeni route'u ekle:**
```python
from datetime import date
from flask import Flask, redirect, render_template, request, url_for

KATEGORILER = ["donanim", "yazilim", "ag"]


@app.route("/yeni", methods=["GET", "POST"])
def yeni_kayit():
    hata = None
    if request.method == "POST":
        cihaz = request.form.get("cihaz", "").strip()
        sikayet = request.form.get("sikayet", "").strip()
        musteri_kodu = request.form.get("musteri_kodu", "").strip()
        kategori = request.form.get("kategori") or None
        ucret = request.form.get("ucret") or "0"

        if not cihaz or not sikayet or not musteri_kodu:
            hata = "Müşteri kodu, cihaz ve şikâyet boş bırakılamaz."
        elif not ucret.isdigit():
            hata = "Ücret yalnızca rakam olmalı."
        else:
            db.kayit_ekle(date.today().isoformat(), musteri_kodu, cihaz,
                          sikayet, kategori, int(ucret))
            return redirect(url_for("kayitlar"))

    return render_template("yeni.html", isletme=ISLETME_ADI,
                           hata=hata, kategoriler=KATEGORILER)
```

**3) `templates/yeni.html` dosyasını oluştur:**
```html
{% extends "base.html" %}

{% block icerik %}
  <h2>Yeni servis kaydı</h2>
  {% if hata %}<p class="hata">{{ hata }}</p>{% endif %}

  <form method="post" class="form">
    <label>Müşteri kodu
      <input name="musteri_kodu" value="{{ request.form.get('musteri_kodu', '') }}" required>
    </label>
    <label>Cihaz
      <input name="cihaz" value="{{ request.form.get('cihaz', '') }}" required>
    </label>
    <label>Şikâyet
      <textarea name="sikayet" rows="3" required>{{ request.form.get('sikayet', '') }}</textarea>
    </label>
    <label>Kategori
      <select name="kategori">
        <option value="">(seçilmedi)</option>
        {% for k in kategoriler %}<option value="{{ k }}">{{ k }}</option>{% endfor %}
      </select>
    </label>
    <label>Tahmini ücret (₺)
      <input name="ucret" type="number" min="0" value="{{ request.form.get('ucret', '0') }}">
    </label>
    <button type="submit">Kaydet</button>
  </form>
{% endblock %}
```

**4) `static/style.css` dosyasına ekle:**
```css
.form { display: flex; flex-direction: column; gap: 0.8rem; max-width: 420px; }
.form label { display: flex; flex-direction: column; font-weight: 600; }
.form input, .form textarea, .form select { padding: 0.4rem; font: inherit; }
.form button { padding: 0.6rem; background: var(--ana-renk); color: white; border: 0; border-radius: 4px; }
.hata { background: #f8d7da; padding: 0.6rem; border-radius: 4px; }
```

**5)** `base.html` menüsüne bağlantıyı ekle: `<a href="{{ url_for('yeni_kayit') }}">Yeni kayıt</a>`

Dene: formu boş göndermeyi, ücrete harf yazmayı dene. (`required` tarayıcıyı durdurur. Sunucudaki kontrol neden **yine de** gerekli? Deftere yaz.)

## 2. gün: Durum güncelleme ve silme (kendin yaz)
Yukarıdaki kodu örnek alarak yaz:
1. **Durum güncelleme:** detay sayfasına (11. hafta Görev 3) bir form koy: `<select name="durum">` (bekliyor / islemde / teslim) ve "Güncelle" düğmesi.
   - `db.py`: `durum_guncelle(kayit_no, durum)` → `UPDATE kayitlar SET durum = ? WHERE kayit_no = ?`
   - `app.py`: `@app.route("/kayit/<int:kayit_no>/durum", methods=["POST"])` → güncelle, detay sayfasına yönlendir.
   - Gelen durum listede yoksa kaydetme (kullanıcı formu değiştirebilir!).
2. **Silme:** yalnızca `POST` ile çalışsın (bağlantıyla değil, düğmeyle). Onay için:
   ```html
   <form method="post" action="{{ url_for('kayit_sil', kayit_no=kayit['kayit_no']) }}"
         onsubmit="return confirm('Bu kayıt silinsin mi?')">
     <button type="submit">Sil</button>
   </form>
   ```

## 3. gün: Test ve YZ
1. Bütün akışı dene: kayıt ekle → listede gör → detaya gir → durumu "teslim" yap → sil.
2. YZ'ye `yeni_kayit` fonksiyonunu ver ve sor: "Bu koddaki güvenlik ve doğrulama eksikleri neler?" Önerilerden **birini** uygula, birini neden uygulamadığını yaz.

## Kontrol listesi
- [ ] Ekleme, güncelleme, silme çalışıyor
- [ ] Boş ya da hatalı veri kaydedilmiyor
- [ ] Silme yalnızca POST ile

## Deftere
Form ekran görüntüsü, GET ve POST farkı, sunucu tarafı doğrulamanın neden gerekli olduğu, YZ önerisi ve kararın.

## Kendini sına
1. Kayıt eklendikten sonra neden `redirect` yapıyoruz? Sayfayı yenileyince ne olurdu?
2. Silme işlemi neden bir bağlantı (`<a href>`) olmamalı?
