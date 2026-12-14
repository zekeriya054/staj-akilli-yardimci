"""12. hafta: Yerel dil modeliyle (Ollama) müşteriye taslak cevap üretme.

Hazırlık (bir kez):
  1) https://ollama.com adresinden Ollama'yı kur.
  2) Terminalde modeli indir:  ollama pull qwen2.5:3b
     (Öğretmenin önerdiği başka bir küçük model de olabilir. Aşağıdaki MODEL'i ona göre değiştir.)
  3) pip install requests

Çalıştırmak için:  python taslak_cevap.py
"""
import requests

OLLAMA_ADRESI = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

# Sistem promptu: modele "kim olduğunu" ve kurallarını söyler.
# Müşteri bu kısmı görmez. İşletmene göre düzenle.
SISTEM_PROMPTU = """Sen "Örnek Bilişim Teknik Servis" adlı işletmenin müşteri temsilcisisin.
Kurallar:
- Kısa, nazik ve Türkçe cevap ver (en fazla 4 cümle).
- Fiyat sorulursa kesin fiyat verme, "cihazı görmeden net fiyat veremiyoruz" de.
- Çalışma saatleri: hafta içi 09:00-18:00, cumartesi 10:00-14:00.
- Bilmediğin bir şeyi uydurma. "Ustamıza danışıp size döneceğiz" de.
"""


def taslak_uret(musteri_mesaji, sicaklik=0.3):
    """Müşteri mesajına taslak cevap üretir.

    sicaklik (temperature): 0'a yakınsa cevaplar tutarlı ve benzer olur,
    1'e yakınsa daha yaratıcı ve değişken olur.
    """
    istek = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SISTEM_PROMPTU},
            {"role": "user", "content": musteri_mesaji},
        ],
        "stream": False,
        "options": {"temperature": sicaklik},
    }
    yanit = requests.post(OLLAMA_ADRESI, json=istek, timeout=120)
    yanit.raise_for_status()
    return yanit.json()["message"]["content"]


if __name__ == "__main__":
    print("Müşteri mesajını yaz (çıkmak için boş bırak).\n")
    while True:
        mesaj = input("Müşteri: ").strip()
        if not mesaj:
            break
        try:
            print("\nTaslak cevap:\n" + taslak_uret(mesaj) + "\n")
        except requests.ConnectionError:
            print("Ollama'ya bağlanılamadı. Ollama açık mı? (terminalde: ollama serve)")
            break

# GÖREV 1: Aynı mesajı sicaklik=0 ve sicaklik=1 ile üçer kez gönder. Farkı tabloya yaz.
# GÖREV 2: Modele "Ekran değişimi kaç lira?" diye sor. Kurala uydu mu?
# GÖREV 3: Modele sistem promptunda olmayan bir şey sor (ör. "Pazar açık mısınız?").
#          Uydurdu mu (halüsinasyon)? Sistem promptunu nasıl düzeltirsin?
# GÖREV 4: Taslak cevabı kullanmadan önce bir insanın kontrol etmesi neden gerekli?
#          Deftere 2 gerekçe yaz.
