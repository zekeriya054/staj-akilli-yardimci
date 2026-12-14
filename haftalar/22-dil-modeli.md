# 22. Hafta: Dil Modelini Koddan Kullanmak (Ollama)

**Amaç:** Bir büyük dil modelini (LLM) Python'dan çağırmak; sistem promptu ve temperature'ın etkisini görmek.
**Başlangıç kodu:** `kod/hafta-22/taslak_cevap.py`

## Neden yerel model (Ollama)?
- Hesap açmak, kart bilgisi girmek ve yaş sınırı gerekmez.
- Veri bilgisayardan **çıkmaz**. Müşteri mesajı başka bir şirkete gitmez (KVKK).
- İnternetsiz çalışır.
- Dezavantajı: küçük modeller büyük bulut modellerinden daha zayıftır. Bu bile öğreticidir.

## Hazırlık (öğretmenle birlikte, bir kez)
1. [ollama.com](https://ollama.com) adresinden Ollama'yı kur.
2. Terminalde: `ollama pull gemma3:4b` (yaklaşık 3,4 GB; okulda önceden indirilebilir)
3. Dene: `ollama run gemma3:4b "Merhaba, kendini tanıt"`
4. `pip install requests`

> Bilgisayar zayıfsa (8 GB RAM'den az ya da cevaplar çok yavaşsa) `gemma3:1b` (~0,8 GB) kullan. Daha hızlıdır ama Türkçe cevapları daha zayıftır. `taslak_cevap.py` içinde `MODEL` değişkenini değiştir.

## 1. gün: Çalıştır ve oku
1. `python taslak_cevap.py` → bir müşteri mesajı yaz: "Laptopum açılmıyor, bugün bakabilir misiniz?"
2. Kodu oku. `messages` listesindeki `system` ve `user` rollerinin farkını deftere yaz.
3. `SISTEM_PROMPTU`'nu kendi işletmenin bilgileriyle güncelle.

## 2. gün: Deneyler
Kodun sonundaki GÖREV 1-3'ü yap ve tabloya yaz:

| Deney | Mesaj | Sonuç |
|---|---|---|
| temperature 0, 3 kez | | Cevaplar aynı mı? |
| temperature 1, 3 kez | | |
| Fiyat sorusu | Ekran değişimi kaç lira? | Kurala uydu mu? |
| Bilgi dışı soru | Pazar açık mısınız? | Uydurdu mu? |

## 3. gün: Sorumlu kullanım
1. GÖREV 4: İnsan kontrolü neden gerekli?
2. Aynı mesajı bir bulut modeline (ChatGPT, Gemini…) **müşteri adı olmadan** sor. Yerel modelle karşılaştır: kalite, hız, gizlilik.
3. **API anahtarı kuralı** (ileride bulut API kullanırsan): anahtar koda yazılmaz, GitHub'a gönderilmez. `.env` dosyasında tutulur ve `.env` `.gitignore`'a eklenir.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| API | Bir programın başka bir programla konuşma kapısı (burada `localhost:11434`) |
| Sistem promptu | Modelin rolünü ve kurallarını belirleyen, kullanıcının görmediği talimat |
| Temperature | Cevabın rastgeleliği: 0 tutarlı, 1 yaratıcı |
| Yerel ve bulut model | Kendi bilgisayarında mı, şirketin sunucusunda mı çalışıyor? |

## Deftere
Deney tablosu, kendi sistem promptun, yerel ve bulut karşılaştırması, insan kontrolü gerekçeleri.

## Kendini sına
1. Müşteri mesajına cevap veren bir botta temperature kaç olmalı? Neden?
2. Sistem promptunda kural olsa bile model neden bazen kurala uymaz?
