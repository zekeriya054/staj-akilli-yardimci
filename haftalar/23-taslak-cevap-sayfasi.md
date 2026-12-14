# 23. Hafta: Taslak Cevap Sayfası (İnsan Onaylı YZ)

**Amaç:** 22. haftadaki taslak cevap üreticisini web uygulamasına eklemek. YZ taslağı yazar, **çalışan düzeltip onaylar**. Hangi taslakların düzeltildiğini kaydederek YZ'nin ne kadar işe yaradığını ölçmek.
**Başlangıç:** Uygulaman + `kod/hafta-22/taslak_cevap.py` (kendi sistem promptunla)

## Neden "insan onaylı"?
Model kurallara her zaman uymaz ve uydurabilir (22. haftada gördün). Müşteriye giden her mesajın sorumluluğu işletmededir. Bu yüzden YZ **yazar**, insan **karar verir**. Buna *human-in-the-loop* (döngüde insan) denir.

## 1. gün: Sayfa
**1)** `taslak_cevap.py` dosyasını `app.py`'nin yanına kopyala.

**2) `db.py`: tablo ve kayıt fonksiyonu** (tablo oluşturmayı `veritabani_hazirla()` içine ekle):
```python
def cevap_tablosu_hazirla():
    with baglan() as baglanti:
        baglanti.execute("""CREATE TABLE IF NOT EXISTS cevaplar (
                                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                                tarih      TEXT NOT NULL,
                                mesaj      TEXT NOT NULL,
                                taslak     TEXT NOT NULL,
                                gonderilen TEXT NOT NULL,
                                duzeltildi INTEGER NOT NULL)""")


def cevap_kaydet(tarih, mesaj, taslak, gonderilen):
    with baglan() as baglanti:
        baglanti.execute(
            "INSERT INTO cevaplar (tarih, mesaj, taslak, gonderilen, duzeltildi) VALUES (?, ?, ?, ?, ?)",
            (tarih, mesaj, taslak, gonderilen, int(taslak.strip() != gonderilen.strip())),
        )
```

**3) `app.py`:**
```python
import requests
import taslak_cevap


@app.route("/taslak", methods=["GET", "POST"])
@giris_gerekli
def taslak():
    mesaj = request.form.get("mesaj", "").strip()[:1000]
    taslak_metni, hata = "", None
    if request.method == "POST" and mesaj:
        try:
            taslak_metni = taslak_cevap.taslak_uret(mesaj)
        except requests.RequestException:
            hata = "Dil modeline ulaşılamadı. Ollama açık mı?"
    return render_template("taslak.html", isletme=ISLETME_ADI,
                           mesaj=mesaj, taslak=taslak_metni, hata=hata)


@app.route("/taslak/onayla", methods=["POST"])
@giris_gerekli
def taslak_onayla():
    db.cevap_kaydet(date.today().isoformat(), request.form["mesaj"],
                    request.form["taslak"], request.form["gonderilen"])
    return redirect(url_for("taslak"))
```

**4) `templates/taslak.html`:**
```html
{% extends "base.html" %}

{% block icerik %}
  <h2>Müşteri mesajına taslak cevap</h2>
  {% if hata %}<p class="hata">{{ hata }}</p>{% endif %}

  <form method="post" class="form">
    <label>Müşterinin mesajı (ad, telefon gibi kişisel bilgileri silerek yapıştır)
      <textarea name="mesaj" rows="3" required>{{ mesaj }}</textarea>
    </label>
    <button type="submit">Taslak üret</button>
  </form>

  {% if taslak %}
    <form method="post" action="{{ url_for('taslak_onayla') }}" class="form">
      <p class="uyari">🤖 Bu metni yapay zekâ yazdı. Okuyun, gerekirse düzeltin, sonra onaylayın.</p>
      <input type="hidden" name="mesaj" value="{{ mesaj }}">
      <input type="hidden" name="taslak" value="{{ taslak }}">
      <textarea name="gonderilen" rows="6">{{ taslak }}</textarea>
      <button type="submit">Onayla ve kaydet</button>
    </form>
  {% endif %}
{% endblock %}
```
Menüye `Taslak cevap` bağlantısını ekle.

## 2. gün: Gerçek kullanım
1. Usta öğreticinden işletmeye gelen gerçek müşteri mesajlarından 10 tanesini iste (WhatsApp, e-posta). **Ad, telefon ve adres silinerek.**
2. Her biri için taslak üret, gerekiyorsa düzelt, onayla.
3. Düzelttiğin taslaklarda **neyi** düzelttin? Tabloya yaz: yanlış bilgi, uygunsuz üslup, eksik bilgi, gereksiz uzun…

## 3. gün: Ölç ve iyileştir
1. Düzeltilme oranını hesaplayan bir sorgu yaz:
   ```sql
   SELECT COUNT(*) AS toplam, SUM(duzeltildi) AS duzeltilen FROM cevaplar
   ```
2. En sık düzeltme nedenine göre sistem promptunu iyileştir. 10 mesajı tekrar dene. Oran düştü mü?
3. *İsteğe bağlı:* Bu oranı ana sayfada bir kart olarak göster.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Döngüde insan (human-in-the-loop) | YZ'nin önerisini bir insanın kontrol edip onayladığı düzen |
| Düzeltilme oranı | YZ taslaklarının yüzde kaçının insan tarafından değiştirildiği |
| Prompt iyileştirme | Hatalara bakarak sistem promptunu adım adım düzeltmek |

## Kontrol listesi
- [ ] Taslak sayfası çalışıyor, Ollama kapalıyken çökmüyor
- [ ] 10 gerçek (anonim) mesaj denendi
- [ ] Düzeltilme oranı prompt iyileştirmesinden önce ve sonra ölçüldü

## Deftere
Sayfanın ekran görüntüsü, düzeltme nedenleri tablosu, düzeltilme oranı (öncesi ve sonrası), sistem promptunda yaptığın değişiklik.

## Kendini sına
1. Taslak doğrudan müşteriye gitseydi hangi riskler olurdu?
2. Düzeltilme oranı %0 çıksa bu her zaman iyi bir haber midir?
3. Müşteri mesajındaki kişisel bilgileri neden silerek yapıştırıyoruz?
