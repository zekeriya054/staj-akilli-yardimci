# 28. Hafta: Uygulamayı İşletmede Kalıcı Çalıştırmak

**Amaç:** Uygulamayı işletmedeki bir bilgisayarda, senin bilgisayarın kapalıyken de çalışır hâle getirmek; verileri yedeklemek.
**Başlangıç kodu:** `kod/hafta-28/`: `sunucu.py`, `yedekle.py`

## Geliştirme sunucusu ile gerçek sunucu
`python app.py` ile çalışan Flask sunucusu yalnızca **geliştirme** içindir: yavaştır, `debug=True` güvenlik açığıdır. İşletmede gerçek bir sunucu programı (**waitress**) kullanılır.

## 1. gün: Gerçek sunucu
1. Usta öğreticinle konuş: Uygulama hangi bilgisayarda çalışacak? O bilgisayar gün boyu açık mı? Kimler hangi cihazdan bağlanacak?
2. `pip install waitress`
3. `sunucu.py` dosyasını `app.py`'nin yanına kopyala, çalıştır:
   ```bash
   python sunucu.py
   ```
4. Aynı ağdaki bir telefondan `http://BILGISAYARIN_IP_ADRESI:8080` adresini aç. IP adresini `ipconfig` (Windows) ile bul.
5. Windows güvenlik duvarı sorarsa yalnızca **özel ağa** izin ver.
6. `GIZLI_ANAHTAR` ortam değişkenini ayarla (13. hafta). Uzun ve rastgele olsun:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

## 2. gün: Yedekleme
1. `yedekle.py` dosyasını kopyala ve çalıştır. `yedekler/` klasöründe tarihli bir kopya oluşur.
2. **Yedeği dene:** Yedeği başka bir klasöre kopyala, `servis.db` adını ver, uygulamayı onunla aç. Kayıtlar yerinde mi? Denenmemiş yedek, yedek değildir.
3. Yedeklemeyi otomatikleştir: Windows **Görev Zamanlayıcı** ile her gün 18:00'de `python yedekle.py` çalıştır.
4. Yedeklerin bir kopyası **başka bir cihazda** da olmalı (harici disk, işletmenin bulut depolaması). Bilgisayar bozulursa ne olur?

## 3. gün: Otomatik başlatma ve teslim
1. Bilgisayar açılınca sunucunun kendiliğinden başlaması için `baslat.bat` yaz:
   ```bat
   cd /d C:\akilli-yardimci
   call .venv\Scripts\activate
   set GIZLI_ANAHTAR=buraya-uretilen-anahtar
   python sunucu.py
   ```
   Kısayolunu `shell:startup` klasörüne koy.
2. Bilgisayarı yeniden başlat ve uygulamanın açıldığını dene.
3. Usta öğreticine **teslim notu** yaz: uygulamanın adresi, kullanıcıların nasıl ekleneceği, yedeklerin yeri, sorun olursa ne yapılacağı.

## Kavramlar
| Kavram | Açıklama |
|---|---|
| Geliştirme ve üretim ortamı | Yazarken kullandığın ortam ile gerçek kullanıcıların kullandığı ortam |
| Yerel ağ (LAN) | Aynı modeme bağlı cihazların ağı |
| Yedek ve geri yükleme | Verinin kopyasını almak ve gerektiğinde ondan geri dönmek |

## Kontrol listesi
- [ ] Uygulama waitress ile çalışıyor, telefondan açılıyor
- [ ] Yedek alındı ve **geri yükleme denendi**
- [ ] Bilgisayar yeniden başlayınca uygulama kendiliğinden açılıyor
- [ ] Teslim notu usta öğreticide

## Deftere
Kurulum adımların, ağ şeması (hangi cihaz nereden bağlanıyor), yedekleme planı, teslim notu.

## Kendini sına
1. İşletmede neden `debug=True` ile çalıştırmıyoruz?
2. Yedekler uygulamayla aynı diskte duruyorsa hangi durumda işe yaramaz?
3. Uygulamayı internete açmak (ağ dışından erişim) ile yerel ağda tutmak arasındaki risk farkı nedir?
