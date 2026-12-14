"""24. hafta: İşletme bilgilerinden soru-cevap (RAG).

RAG = Retrieval-Augmented Generation (bilgi getirerek cevap üretme)
  1) Bilgi dosyalarını küçük parçalara böl.
  2) Soruya en çok benzeyen parçaları bul (getirme / retrieval).
  3) Bu parçaları soruyla birlikte dil modeline ver. Model YALNIZCA
     bu bilgilere dayanarak cevaplasın (üretme / generation).

İki benzerlik yöntemi var (YONTEM değişkeniyle seçilir):
  "tfidf"     -> harf parçalarının örtüşmesine bakar. Ek model gerekmez.
  "embedding" -> anlam benzerliğine bakar. Ollama'da embedding modeli gerekir:
                 ollama pull embeddinggemma

Hazırlık:  ollama pull gemma3:4b   ve   pip install requests scikit-learn
Çalıştırmak için:  python soru_cevap.py
"""
from pathlib import Path

import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BILGI_KLASORU = Path(__file__).parent / "bilgi"
OLLAMA = "http://localhost:11434"
SOHBET_MODELI = "gemma3:4b"
EMBEDDING_MODELI = "embeddinggemma"
YONTEM = "tfidf"          # GÖREV 3'te "embedding" yapıp karşılaştıracaksın
KAC_PARCA = 2             # Modele kaç bilgi parçası verilecek


# ---------------------------------------------------------------
# 1) Bilgileri parçalara böl: her boş satırla ayrılmış paragraf bir parça
# ---------------------------------------------------------------
def parcalari_oku():
    parcalar = []
    for dosya in sorted(BILGI_KLASORU.glob("*.txt")):
        metin = dosya.read_text(encoding="utf-8")
        for paragraf in metin.split("\n\n"):
            if paragraf.strip():
                parcalar.append({"kaynak": dosya.name, "metin": paragraf.strip()})
    return parcalar


PARCALAR = parcalari_oku()


# ---------------------------------------------------------------
# 2) Soruya en benzer parçaları bul
# ---------------------------------------------------------------
def embedding_al(metinler):
    """Metinleri anlam vektörlerine (embedding) çevirir."""
    yanit = requests.post(f"{OLLAMA}/api/embed",
                          json={"model": EMBEDDING_MODELI, "input": metinler}, timeout=120)
    yanit.raise_for_status()
    return yanit.json()["embeddings"]


def benzer_parcalari_bul(soru, adet=KAC_PARCA):
    metinler = [p["metin"] for p in PARCALAR]
    if YONTEM == "embedding":
        vektorler = embedding_al(metinler + [soru])
    else:
        vektorler = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)) \
            .fit_transform(metinler + [soru])
    soru_vektoru, parca_vektorleri = vektorler[-1:], vektorler[:-1]
    # Kosinüs benzerliği: iki vektör aynı yöne bakıyorsa 1'e yakın, ilgisizse 0'a yakın
    puanlar = cosine_similarity(soru_vektoru, parca_vektorleri)[0]
    sirali = sorted(zip(puanlar, PARCALAR), key=lambda x: -x[0])
    return sirali[:adet]


# ---------------------------------------------------------------
# 3) Bulunan bilgilerle dil modeline sor
# ---------------------------------------------------------------
def cevapla(soru):
    bulunanlar = benzer_parcalari_bul(soru)
    baglam = "\n\n".join(p["metin"] for _, p in bulunanlar)
    sistem = (
        "Bir bilişim servisinin müşteri asistanısın. Soruyu YALNIZCA aşağıdaki "
        "BİLGİLER'e dayanarak, kısa ve Türkçe cevapla. Cevap bilgilerde yoksa "
        "'Bu konuda bilgim yok, lütfen bizi arayın.' de. Asla bilgi uydurma.\n\n"
        f"BİLGİLER:\n{baglam}"
    )
    yanit = requests.post(f"{OLLAMA}/api/chat", json={
        "model": SOHBET_MODELI,
        "messages": [{"role": "system", "content": sistem},
                     {"role": "user", "content": soru}],
        "stream": False,
        "options": {"temperature": 0},
    }, timeout=120)
    yanit.raise_for_status()
    return yanit.json()["message"]["content"], bulunanlar


if __name__ == "__main__":
    print(f"{len(PARCALAR)} bilgi parçası yüklendi. Yöntem: {YONTEM}\n")
    while True:
        soru = input("Soru (çıkmak için boş): ").strip()
        if not soru:
            break
        print("\nBulunan parçalar:")
        for puan, parca in benzer_parcalari_bul(soru):
            print(f"  [{puan:.2f}] ({parca['kaynak']}) {parca['metin'][:70]}...")
        try:
            cevap, _ = cevapla(soru)
            print(f"\nCevap: {cevap}\n")
        except requests.ConnectionError:
            print("\nOllama'ya bağlanılamadı. Yukarıdaki parçalar yine de getirme adımını gösteriyor.\n")

# GÖREV 1: bilgi/ klasöründeki dosyaları kendi işletmenin bilgileriyle değiştir
#          (en az 8 paragraf). Kişisel bilgi yazma.
# GÖREV 2: 10 soruluk bir test listesi hazırla (2 tanesinin cevabı bilgilerde OLMASIN).
#          Her soru için: doğru parça bulundu mu? Cevap doğru mu? Tabloya yaz.
# GÖREV 3: YONTEM = "embedding" yap, aynı 10 soruyu tekrar sor. Hangi yöntem
#          "Pazar açık mısınız?" ile "Hafta sonu çalışıyor musunuz?" sorularında daha iyi?
# GÖREV 4: cevapla() içinde baglam'ı boş bırakıp (RAG'sız) aynı soruları sor.
#          Model neler uydurdu? Bu deney RAG'ın neden gerekli olduğunu gösterir.
