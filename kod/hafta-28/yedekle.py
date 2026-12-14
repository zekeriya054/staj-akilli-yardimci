"""28. hafta: Veritabanının tarihli yedeğini alır, eski yedekleri temizler.

Bu dosyayı app.py'nin yanına koy.
Çalıştırmak için:  python yedekle.py
"""
import sqlite3
from datetime import datetime
from pathlib import Path

KLASOR = Path(__file__).parent
VERITABANI = KLASOR / "servis.db"
YEDEK_KLASORU = KLASOR / "yedekler"
SAKLANACAK_YEDEK = 30  # en yeni 30 yedek tutulur

YEDEK_KLASORU.mkdir(exist_ok=True)
hedef = YEDEK_KLASORU / f"servis_{datetime.now():%Y-%m-%d_%H%M}.db"

# Dosyayı kopyalamak yerine SQLite'ın yedekleme özelliğini kullanıyoruz:
# uygulama o sırada veritabanına yazıyor olsa bile tutarlı bir kopya alınır.
with sqlite3.connect(VERITABANI) as kaynak, sqlite3.connect(hedef) as yedek:
    kaynak.backup(yedek)

# Yedeğin açılabildiğini ve kayıt içerdiğini kontrol et
with sqlite3.connect(hedef) as yedek:
    sayi = yedek.execute("SELECT COUNT(*) FROM kayitlar").fetchone()[0]
print(f"Yedek alındı: {hedef.name} ({sayi} kayıt)")

# Eski yedekleri sil
yedekler = sorted(YEDEK_KLASORU.glob("servis_*.db"))
for eski in yedekler[:-SAKLANACAK_YEDEK]:
    eski.unlink()
    print(f"Eski yedek silindi: {eski.name}")

# GÖREV: Yedeğin bir kopyasını ikinci bir yere de (ör. harici disk: E:/yedekler) kopyala.
#        İpucu: import shutil; shutil.copy2(hedef, Path("E:/yedekler") / hedef.name)
#        Hedef klasör yoksa (disk takılı değilse) program çökmesin, uyarı versin.
