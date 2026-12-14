"""14. hafta: Flask uygulaması için otomatik testler (pytest).

Bu dosyayı projenin ana klasörüne (app.py ile aynı yere) kopyala, sonra:
    pip install pytest
    pytest -v
"""
import pytest

import app as uygulama
import db


@pytest.fixture
def istemci(tmp_path, monkeypatch):
    """Her test için ayrı, geçici bir veritabanı kullanır.
    Böylece testler gerçek kayıtlarını bozmaz."""
    monkeypatch.setattr(db, "VERITABANI", tmp_path / "test.db")
    db.veritabani_hazirla()
    uygulama.app.config["TESTING"] = True
    return uygulama.app.test_client()


def test_ana_sayfa_acilir(istemci):
    yanit = istemci.get("/")
    assert yanit.status_code == 200
    assert "toplam kayıt" in yanit.get_data(as_text=True)


def test_kayitlar_listelenir(istemci):
    sayfa = istemci.get("/kayitlar").get_data(as_text=True)
    assert "Ekran kırık" in sayfa


def test_olmayan_sayfa_404_verir(istemci):
    assert istemci.get("/boyle-bir-sayfa-yok").status_code == 404


def test_ozet_sayilari_dogru(istemci):
    ozet = db.ozet()
    assert ozet["toplam"] == 30
    assert ozet["acik"] == 5


# 13. HAFTADA GİRİŞ EKLEDİYSEN: korunan sayfalar artık /giris'e yönlendirir (302).
# Testlerde önce giriş yap. istemci fixture'ının içine, return'den önce ekle:
#     db.kullanici_ekle("test", "test-sifresi-123")
#     istemci = uygulama.app.test_client()
#     istemci.post("/giris", data={"kullanici_adi": "test", "sifre": "test-sifresi-123"})
#     return istemci
# Ayrıca şu testi yaz: giriş yapmamış biri /kayitlar'a gidince /giris'e yönlendirilmeli.

# GÖREV 1: 12. haftada yazdığın "yeni kayıt" formu için test yaz:
#   istemci.post("/yeni", data={...}) gönder, sonra /kayitlar sayfasında yeni şikâyet görünüyor mu?
#
# GÖREV 2: Boş şikâyetle kayıt eklenemediğini test et.
#
# GÖREV 3: Bir YZ aracına "bu fonksiyon için pytest testleri yaz" de. Üretilen testleri
#   çalıştır. Hangileri gerçekten işe yarıyor, hangisi gereksiz ya da yanlış? Deftere yaz.
