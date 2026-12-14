# 14. Hafta: Soru-Cevap Asistanını Web Uygulamasına Eklemek

**Amaç:** 13. haftadaki RAG asistanını Flask uygulamasında bir sayfa yapmak ve ölçmek.
**Başlangıç:** Flask uygulaman + `kod/hafta-13/soru_cevap.py` + kendi `bilgi/` klasörün.

## Hazırlık
1. `soru_cevap.py` dosyasını ve `bilgi/` klasörünü projenin ana klasörüne (app.py'nin yanına) kopyala.
2. `requirements.txt` dosyasına `requests` ekle.

## 1. gün: Route ve sayfa
**`app.py`: import'lara ekle:**
```python
import requests
import soru_cevap
```
**Yeni route:**
```python
@app.route("/asistan", methods=["GET", "POST"])
def asistan():
    soru = cevap = None
    kaynaklar = []
    if request.method == "POST":
        soru = request.form.get("soru", "").strip()[:300]   # çok uzun soruları kes
        if soru:
            try:
                cevap, bulunanlar = soru_cevap.cevapla(soru)
                kaynaklar = [parca["kaynak"] for _, parca in bulunanlar]
            except requests.RequestException:
                cevap = "Asistan şu anda çalışmıyor. Lütfen daha sonra tekrar deneyin."
    return render_template("asistan.html", isletme=ISLETME_ADI,
                           soru=soru, cevap=cevap, kaynaklar=kaynaklar)
```
**`templates/asistan.html`:**
```html
{% extends "base.html" %}

{% block icerik %}
  <h2>Sorularınızı yanıtlayan asistan</h2>
  <p class="uyari">🤖 Bu cevaplar yapay zekâ tarafından üretilir ve hatalı olabilir.
     Önemli konularda lütfen bizi arayın.</p>

  <form method="post" class="form">
    <textarea name="soru" rows="2" maxlength="300"
              placeholder="Örn: Cumartesi açık mısınız?" required>{{ soru or '' }}</textarea>
    <button type="submit">Sor</button>
  </form>

  {% if cevap %}
    <div class="cevap">
      <p><strong>Soru:</strong> {{ soru }}</p>
      <p><strong>Cevap:</strong> {{ cevap }}</p>
      {% if kaynaklar %}<p class="kaynak">Kaynak: {{ kaynaklar|join(', ') }}</p>{% endif %}
    </div>
  {% endif %}
{% endblock %}
```
**`style.css`:**
```css
.uyari { background: #fff3cd; padding: 0.6rem; border-radius: 4px; }
.cevap { background: white; padding: 1rem; margin-top: 1rem; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,.1); }
.kaynak { color: #777; font-size: 0.85rem; }
```
Menüye `Asistan` bağlantısını ekle.

## 2. gün: Ölçme
1. 13. haftadaki 10 soruyu **web sayfasından** sor, tabloyu güncelle.
2. Usta öğreticine 5 soru sordur (sen soruları önceden görme). Kaçı doğru cevaplandı?
3. **Görev:** Her soru ve cevabı tarih ile birlikte `asistan_kayitlari.csv` dosyasına yazan kodu ekle. Hangi sorularda zorlandığını görmek için. Bu dosya GitHub'a gönderilmez (`.gitignore`). Neden?

## 3. gün: İyileştirme
Ölçme sonuçlarına göre:
- Yanlış ya da eksik cevaplanan sorular için `bilgi/` dosyalarına paragraf ekle.
- Gerekirse `KAC_PARCA` değerini değiştir.
- Tekrar ölç: doğru cevap oranı arttı mı?

## Kontrol listesi
- [ ] Asistan sayfası çalışıyor, Ollama kapalıyken de çökmüyor
- [ ] "Yapay zekâ ürettiği" uyarısı görünüyor
- [ ] Öncesi ve sonrası ölçüm yapıldı

## Deftere
Sayfa ekran görüntüsü, ölçüm tabloları (öncesi ve sonrası), yaptığın iyileştirmeler, YZ uyarısının neden gerekli olduğu.

## Kendini sına
1. `except requests.RequestException` olmasaydı Ollama kapalıyken kullanıcı ne görürdü?
2. Müşterilerin sorduğu soruları kaydetmek KVKK açısından neye dikkat etmeyi gerektirir?
