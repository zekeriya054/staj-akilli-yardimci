# 31. Hafta: Dokümantasyon

**Amaç:** Projeyi başkasının kurabileceği, kullanabileceği ve anlayabileceği hâle getirmek.

## 1. gün: README
README'yi şu başlıklarla genişlet:
```markdown
# Akıllı Yardımcı
Kısa tanım (2 cümle) + ana ekran görüntüsü

## Özellikler
- Servis kayıtlarını ekleme, arama, durum takibi
- YZ ile kategori önerisi (scikit-learn, doğruluk: %..)
- İşletme bilgilerinden soru-cevap asistanı (RAG, Ollama)

## Kurulum
(adım adım komutlar: venv, pip install, ollama pull, python app.py)

## Kullanılan teknolojiler

## Yapay zekâ kullanımı ve sınırlamaları
- Model hangi veriyle eğitildi, doğruluğu ne kadar?
- Asistan hangi durumlarda hata yapabilir?
- Kişisel veri nasıl korunuyor?

## Geliştirici
```

## 2. gün: Kullanım kılavuzu
İşletme çalışanı için **1-2 sayfalık, teknik olmayan** bir kılavuz yaz (`KULLANIM.md` ya da PDF):
- Uygulama nasıl açılır?
- Yeni kayıt nasıl girilir, durum nasıl değiştirilir?
- Asistan neye cevap verir, neye vermez?
- Sorun olursa ne yapılır?

Kılavuzu **bir çalışana okut ve uygulat**. Takıldığı yerleri düzelt.

## 3. gün: Tanıtım videosu
2-3 dakikalık ekran kaydı (OBS Studio ya da Windows'ta Win+G):
1. Problem (15 sn)
2. Uygulamanın gösterimi (90 sn)
3. YZ kısmı: kategori önerisi ve asistan (45 sn)
4. Ne öğrendim (30 sn)

> Videoda gerçek müşteri verisi görünmemeli.

## Deftere
README'nin son hâli (ekran görüntüsü), kılavuzu okuyan çalışanın geri bildirimi, video bağlantısı.

## Kendini sına
1. README ile kullanım kılavuzunun okuru kimdir? İkisi neden farklı yazılır?
2. "Yapay zekâ kullanımı ve sınırlamaları" bölümünü yazmak neden gerekli?
3. Kılavuzu okuyan çalışan nerede takıldı? Bu sana yazdığın metin hakkında ne öğretti?
