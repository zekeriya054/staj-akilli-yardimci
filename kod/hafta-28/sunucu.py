"""28. hafta: Uygulamayı gerçek bir sunucu programıyla (waitress) çalıştırır.

Bu dosyayı app.py'nin yanına koy.
Hazırlık:  pip install waitress
Çalıştırmak için:  python sunucu.py
"""
import os

from waitress import serve

from app import app

if not os.environ.get("GIZLI_ANAHTAR"):
    print("UYARI: GIZLI_ANAHTAR ortam değişkeni ayarlanmamış. İşletmede çalıştırmadan önce ayarla.")

app.debug = False
PORT = 8080
print(f"Uygulama çalışıyor: http://localhost:{PORT}  (aynı ağdaki cihazlardan: http://BU_BILGISAYARIN_IP:{PORT})")
serve(app, host="0.0.0.0", port=PORT)
