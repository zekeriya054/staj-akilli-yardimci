# Akıllı Yardımcı: İşletmede Beceri Eğitimi Dönem Projesi

**12. sınıf Bilişim Teknolojileri · 18 hafta · haftada 3 gün**

Staj yaptığın işletme için küçük bir yazılım geliştireceksin: kayıt takibi yapan, verileri özetleyen, yapay zekâyla kategori öneren ve işletmenin bilgileriyle soruları yanıtlayan bir web uygulaması. Bütün proje **Python** ile yapılır. Web sayfaları için HTML/CSS kullanılır.

> **Önce işletme:** Staj süresince işletmenin sana verdiği işler önceliklidir. Proje, usta öğreticinle planlanan zamanlarda yapılır. İşletmede bilgisayar yoksa evde ya da okulda devam edilir. İşletmede yaptığın diğer işleri de deftere yazmayı unutma.

## Haftalık plan

| Hafta | Konu | YZ kavramı | Başlangıç kodu |
|---|---|---|---|
| [1](haftalar/01-isletmeyi-tanima.md) | İşletmeyi tanıma, envanter, ihtiyaç | YZ, ML, derin öğrenme | – |
| [2](haftalar/02-github-ve-prompt.md) | GitHub, prompt deneyi | LLM, token, halüsinasyon | – |
| [3](haftalar/03-python-csv.md) | Python ile CSV okuma | YZ'ye kod açıklatma | `kod/hafta-03` |
| [4](haftalar/04-veri-analizi.md) | pandas, grafik, anonimleştirme | Veri kalitesi, KVKK | `kod/hafta-04` |
| [5](haftalar/05-sqlite.md) | SQLite kayıt takibi | YZ tasarımını eleştirme | `kod/hafta-05` |
| [6](haftalar/06-flask-giris.md) | **Flask'a giriş** | YZ ile hata ayıklama | `kod/hafta-06` ★ |
| [7](haftalar/07-flask-formlar.md) | Formlar: ekle, güncelle, sil | Bağlamın önemi | yönergede |
| [8](haftalar/08-ara-degerlendirme.md) | Tasarım, **ara değerlendirme** | Tekrar | – |
| [9](haftalar/09-ilk-model.md) | **İlk makine öğrenmesi modeli** | Eğitim/test, doğruluk, aşırı öğrenme | `kod/hafta-09` ★ |
| [10](haftalar/10-modeli-baglama.md) | Modeli uygulamaya bağlama | Eşik, şeffaflık, geri bildirim döngüsü | yönergede |
| [11](haftalar/11-goruntu-siniflandirma.md) | Teachable Machine | Sinir ağı, veri dengesi, önyargı | – |
| [12](haftalar/12-dil-modeli.md) | Ollama ile dil modeli | Sistem promptu, temperature | `kod/hafta-12` |
| [13](haftalar/13-rag.md) | Soru-cevap (RAG) | Embedding, RAG | `kod/hafta-13` |
| [14](haftalar/14-asistan-sayfasi.md) | Asistanı web'e ekleme | YZ çıktısını ölçme | yönergede |
| [15](haftalar/15-guvenlik-test.md) | Prompt injection, pytest, etik | Güvenlik, telif, sorumluluk | `kod/hafta-15` |
| [16](haftalar/16-iyilestirme.md) | İşletme geri bildirimi | Kullanıcıyla geliştirme | – |
| [17](haftalar/17-dokumantasyon.md) | README, kılavuz, video | YZ sınırlamalarını yazmak | – |
| [18](haftalar/18-sunum.md) | Sunum, portfolyo, öz değerlendirme | Kavram tekrarı | – |

★ Tam ve çalışır başlangıç projesi. İçinde öğrencinin tamamlayacağı `GÖREV` yorumları var.

Her yönerge aynı düzende: **Amaç → 1., 2., 3. gün adımları → Kontrol listesi → Deftere → Kendini sına.**
Haftalık ritim: **1. gün** öğren ve çalıştır · **2. gün** görevleri yap · **3. gün** dene, tartış, deftere yaz, commit et.

## Yazdırılabilir kitapçık (PDF)
- `staj-akilli-yardimci.pdf`: her haftanın amacı, kontrol listesi ve **Kendini sına** soruları (cevap satırlarıyla), kapak ve defter şablonu. 20 sayfa, A4. Her sayfadaki QR kod o haftanın yönergesini açar.
- `staj-tanitim.pdf`: tek sayfalık tanıtım. Öğrencinin amacı, ne yapması gerektiği, haftalar, YZ kuralları ve değerlendirme.

```bash
pip install qrcode
python araclar/pdf_olustur.py https://github.com/zekeriya054/staj-akilli-yardimci
```

## Klasörler
```
haftalar/            18 haftalık yönerge
araclar/             PDF kitapçık üretici
kod/veri/            örnek veriler (uydurma, kişisel veri yok)
kod/hafta-XX/        haftaların başlangıç kodları
STAJ_DEFTERI_SABLONU.md
```

## Kurulum (öğrenci bilgisayarı)
1. Python 3.11+ ("Add Python to PATH" işaretli), VS Code (+ Python eklentisi), Git
2. Haftalara göre: `pip install pandas matplotlib flask scikit-learn requests pytest`
3. 12. haftadan itibaren: [Ollama](https://ollama.com) + `ollama pull qwen2.5:3b` (13. hafta için `ollama pull bge-m3`)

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
- **6. ve 9. hafta** en kritik geçişler. Bu haftalarda öğrencilerle bir kez okulda birlikte çalıştırmak takılmaları azaltır.
- Ollama modelleri (~2 GB + ~1.2 GB) okul ağında önceden indirilip USB ile dağıtılabilir.
- Bulut YZ araçlarının bazıları 18 yaş sınırı ya da veli izni ister. Yerel Ollama ve Teachable Machine hesapsız çalışır.
- İşletmesi bilişim dışında olan öğrenci aynı yapıyı kendi işine uyarlar: stok, randevu, sipariş… Değişen yalnızca tablo sütunları ve kategoriler.
