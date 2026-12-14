# Akıllı Yardımcı: İşletmede Beceri Eğitimi Yıllık Projesi

**12. sınıf Bilişim Teknolojileri · Eylül–Haziran · 32 konu haftası + esnek haftalar · haftada 3 gün**

Staj yaptığın işletme için küçük bir yazılım geliştireceksin: kayıt takibi yapan, verileri özetleyen, yapay zekâyla kategori öneren ve işletmenin bilgileriyle soruları yanıtlayan bir web uygulaması. Bütün proje **Python** ile yapılır. Web sayfaları için HTML/CSS kullanılır.

> **Önce işletme:** Staj süresince işletmenin sana verdiği işler önceliklidir. Proje, usta öğreticinle planlanan zamanlarda yapılır. İşletmede bilgisayar yoksa evde ya da okulda devam edilir. İşletmede yaptığın diğer işleri de deftere yazmayı unutma.

## Takvim
Eylül'ün 2. haftasından Haziran'ın 2. haftasına kadar, ara tatiller ve yarıyıl tatili düşülünce yılda yaklaşık **35 açık hafta** vardır. Plan **32 konu haftası + 2-4 [esnek hafta](haftalar/esnek-hafta.md)** olarak kuruludur. Esnek haftalar bayram ve kısa haftalara, işletmenin yoğun olduğu dönemlere ya da telafiye ayrılır; öğretmen her yıl MEB çalışma takvimine göre yerlerini belirler.

| Dönem | Konu haftası | Ürün |
|---|---|---|
| 1. dönem: Temeller | 1-16 | Kayıt takip uygulaması (`v1.0`): kayıt, rapor, giriş, testler |
| 2. dönem: Yapay zekâ | 17-32 | Akıllı yardımcı (`v2.0`): sınıflandırma, tahmin, taslak cevap, soru-cevap asistanı |

## 1. dönem: Temeller ve kayıt uygulaması

| Hafta | Konu | YZ kavramı | Başlangıç kodu |
|---|---|---|---|
| [1](haftalar/01-isletmeyi-tanima.md) | İşletmeyi tanıma, envanter | YZ, ML, derin öğrenme | – |
| [2](haftalar/02-ihtiyac-analizi.md) | İhtiyaç analizi, kâğıt ekran taslağı | Kullanıcı hikâyesi | – |
| [3](haftalar/03-github.md) | GitHub ve Markdown | – | – |
| [4](haftalar/04-prompt-yazma.md) | Dil modelleriyle çalışmak, prompt | LLM, token, halüsinasyon | – |
| [5](haftalar/05-python-csv.md) | Python ile CSV okuma | YZ'ye kod açıklatma | `kod/hafta-05` |
| [6](haftalar/06-python-hata-dosya.md) | Hata yakalama, doğrulama, dosyaya yazma | YZ ile hata avı | – |
| [7](haftalar/07-veri-analizi.md) | pandas, grafik, anonimleştirme | Veri kalitesi, KVKK | `kod/hafta-07` |
| [8](haftalar/08-excel-rapor.md) | İşletmeye Excel raporu | YZ yorumunu doğrulamak | `kod/hafta-08` |
| [9](haftalar/09-sqlite.md) | SQLite kayıt takibi | YZ tasarımını eleştirme | `kod/hafta-09` |
| [10](haftalar/10-sql-raporlar.md) | SQL raporlar, JOIN | YZ'nin SQL'ini doğrulamak | `kod/hafta-10` |
| [11](haftalar/11-flask-giris.md) | **Flask'a giriş** | YZ ile hata ayıklama | `kod/hafta-11` ★ |
| [12](haftalar/12-flask-formlar.md) | Formlar: ekle, güncelle, sil | Bağlamın önemi | yönergede |
| [13](haftalar/13-kullanici-girisi.md) | Kullanıcı girişi, şifre güvenliği | Hash, oturum | yönergede |
| [14](haftalar/14-otomatik-test.md) | Otomatik test (pytest) | YZ'nin yazdığı testi değerlendirmek | `kod/hafta-14` |
| [15](haftalar/15-kullanici-testi.md) | Kullanıcı testi, tasarım | – | – |
| [16](haftalar/16-donem-sonu.md) | **Dönem sonu: ara ürün (v1.0)** | Kavram tekrarı | – |

## 2. dönem: Yapay zekâ ile akıllı yardımcı

| Hafta | Konu | YZ kavramı | Başlangıç kodu |
|---|---|---|---|
| [17](haftalar/17-veri-hazirlama.md) | Veri toplama ve etiketleme | Etiket, uyuşma oranı | – |
| [18](haftalar/18-ilk-model.md) | **İlk makine öğrenmesi modeli** | Eğitim/test, doğruluk, aşırı öğrenme | `kod/hafta-18` ★ |
| [19](haftalar/19-tahmin-regresyon.md) | Sayısal tahmin (regresyon) | Kıyas, ortalama hata | `kod/hafta-19` |
| [20](haftalar/20-modeli-baglama.md) | Modeli uygulamaya bağlama | Eşik, şeffaflık, geri bildirim döngüsü | yönergede |
| [21](haftalar/21-goruntu-siniflandirma.md) | Teachable Machine | Sinir ağı, veri dengesi, önyargı | – |
| [22](haftalar/22-dil-modeli.md) | Ollama ile dil modeli | Sistem promptu, temperature | `kod/hafta-22` |
| [23](haftalar/23-taslak-cevap-sayfasi.md) | Taslak cevap sayfası | Döngüde insan | yönergede |
| [24](haftalar/24-rag.md) | Soru-cevap (RAG) | Embedding, RAG | `kod/hafta-24` |
| [25](haftalar/25-asistan-sayfasi.md) | Asistanı web'e ekleme | YZ çıktısını ölçme | yönergede |
| [26](haftalar/26-yz-olcme.md) | Değerlendirme seti | Eval, tek değişken kuralı | yönergede |
| [27](haftalar/27-guvenlik-etik.md) | Prompt injection, YZ testleri, etik | Güvenlik, telif, sorumluluk | yönergede |
| [28](haftalar/28-yayina-alma.md) | İşletmede kalıcı çalıştırma, yedek | Üretim ortamı | `kod/hafta-28` |
| [29](haftalar/29-isletmede-deneme.md) | İşletmede deneme, v2.0 | Kullanıcıyla geliştirme | – |
| [30](haftalar/30-genisletme.md) | Genişletme haftası (C#, Android…) | Seçmeli | – |
| [31](haftalar/31-dokumantasyon.md) | README, kılavuz, video | YZ sınırlamalarını yazmak | – |
| [32](haftalar/32-sunum.md) | Final sunumu, portfolyo | Kavram tekrarı | – |

★ Tam ve çalışır başlangıç projesi. İçinde öğrencinin tamamlayacağı `GÖREV` yorumları var.

Her yönerge aynı düzende: **Amaç → 1., 2., 3. gün adımları → Kontrol listesi → Deftere → Kendini sına.**
Haftalık ritim: **1. gün** öğren ve çalıştır · **2. gün** görevleri yap · **3. gün** dene, tartış, deftere yaz, commit et.

## Yazdırılabilir kitapçık (PDF)
- `staj-akilli-yardimci.pdf`: her haftanın amacı, kontrol listesi ve **Kendini sına** soruları (cevap satırlarıyla), defter şablonu ve esnek hafta sayfası. İlk sayfası tanıtım sayfasıyla aynı. 35 sayfa, A4. Her sayfadaki QR kod o haftanın yönergesini açar.
- `staj-tanitim.pdf`: tek sayfalık tanıtım. Öğrencinin amacı, ne yapması gerektiği, haftalar, YZ kuralları ve değerlendirme.

```bash
pip install qrcode
python araclar/pdf_olustur.py https://github.com/zekeriya054/staj-akilli-yardimci
```

## Klasörler
```
haftalar/            32 haftalık yönerge + esnek hafta
araclar/             PDF kitapçık üretici
kod/veri/            örnek veriler (uydurma, kişisel veri yok)
kod/hafta-XX/        haftaların başlangıç kodları
STAJ_DEFTERI_SABLONU.md
```

## Kurulum (öğrenci bilgisayarı)
1. Python 3.11+ ("Add Python to PATH" işaretli), VS Code (+ Python eklentisi), Git
2. Haftalara göre: `pip install pandas matplotlib openpyxl flask scikit-learn requests pytest waitress`
3. 22. haftadan itibaren: [Ollama](https://ollama.com) + `ollama pull gemma3:4b` (24. hafta için `ollama pull embeddinggemma`)

## Yapay zekâ kullanım kuralları
1. **YZ kullanmak serbest, gizlemek yasak.** Her kullanımı defterdeki "YZ kullanım beyanı"na yaz.
2. **Anlamadığın kodu projene koyma.** YZ'nin verdiği her satırı açıklayabilmelisin. Öğretmenin rastgele bir satır sorabilir.
3. Takıldığında önce **ipucu** iste, çözümü değil.
4. YZ araçlarına **kişisel veri, şifre, müşteri bilgisi** yapıştırma.
5. **Staj defterini YZ'ye yazdırma.** Defter senin ne öğrendiğinin kanıtı.

## Değerlendirme

| Ölçüt | Puan |
|---|---|
| Staj defteri: düzen, adımlar, YZ beyanı | 30 |
| Çalışan uygulama ve düzenli GitHub commit geçmişi | 30 |
| Kavramları açıklayabilme (haftalık "Kendini sına" soruları) | 20 |
| Sunum ve dokümantasyon | 20 |

## Öğretmen için notlar
- **11. ve 18. hafta** en kritik geçişler. Bu haftalarda öğrencilerle bir kez okulda birlikte çalıştırmak takılmaları azaltır.
- **Esnek hafta örneği (2026-27):** 1. dönemde 14 Eylül – 22 Ocak arası 18 açık hafta var: 16 konu + 2 esnek. 2. dönemde 8 Şubat – 11 Haziran arası 17 hafta var: 16 konu + 1 esnek. Esnek hafta olarak Kurban Bayramı haftası (17-21 Mayıs) seçilebilir.
- Ollama modelleri (`gemma3:4b` ~3,4 GB + `embeddinggemma` ~0,6 GB) okul ağında önceden indirilip USB ile dağıtılabilir.
- Bulut YZ araçlarının bazıları 18 yaş sınırı ya da veli izni ister. Yerel Ollama ve Teachable Machine hesapsız çalışır.
- İşletmesi bilişim dışında olan öğrenci aynı yapıyı kendi işine uyarlar: stok, randevu, sipariş… Değişen yalnızca tablo sütunları ve kategoriler.
