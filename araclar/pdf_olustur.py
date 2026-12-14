"""Öğrencilere dağıtılacak yazdırılabilir PDF'i üretir.

Her hafta için bir sayfa: amaç, günlerin başlıkları, kontrol listesi,
deftere yazılacaklar ve "Kendini sına" soruları (cevap satırlarıyla).
Ayrıntılı yönerge ve kodlar GitHub deposunda; PDF bağlantı ve QR kod verir.

Kullanım:
    pip install qrcode            (isteğe bağlı, QR kod için)
    python araclar/pdf_olustur.py https://github.com/KULLANICI/staj-akilli-yardimci

Çıktılar (Google Chrome ya da Chromium gerekir):
    staj-akilli-yardimci.pdf  kitapçık: kapak, defter şablonu, esnek hafta, 32 hafta
    staj-tanitim.pdf          tek sayfalık tanıtım: amaç, yapılacaklar, haftalar, kurallar
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
HAFTALAR = sorted((KOK / "haftalar").glob("[0-9]*.md"))
ESNEK = KOK / "haftalar" / "esnek-hafta.md"
CIKTI = KOK / "staj-akilli-yardimci.pdf"
TANITIM = KOK / "staj-tanitim.pdf"
DEPO = (sys.argv[1] if len(sys.argv) > 1 else "https://github.com/KULLANICI/staj-akilli-yardimci").rstrip("/")


def satir_ici(metin):
    """Markdown satır içi biçimleri (kod, kalın, bağlantı) HTML'e çevirir."""
    metin = html.escape(metin, quote=False)
    metin = re.sub(r"`([^`]+)`", r"<code>\1</code>", metin)
    metin = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", metin)
    metin = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", metin)
    metin = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", metin)
    return metin


def bolumler(md):
    """'## Başlık' bölümlerini {başlık: metin} sözlüğüne ayırır."""
    sonuc, baslik, satirlar = {}, None, []
    for satir in md.splitlines():
        if satir.startswith("## "):
            if baslik:
                sonuc[baslik] = "\n".join(satirlar).strip()
            baslik, satirlar = satir[3:].strip(), []
        elif baslik:
            satirlar.append(satir)
    if baslik:
        sonuc[baslik] = "\n".join(satirlar).strip()
    return sonuc


def liste_maddeleri(metin):
    """'- ', '- [ ] ', '1. ' ile başlayan üst düzey maddeleri döndürür."""
    maddeler = []
    for satir in metin.splitlines():
        m = re.match(r"^(?:- \[ \] |- |\d+\. )(.*)", satir)
        if m:
            maddeler.append(m.group(1))
    return maddeler


def qr_svg(adres):
    try:
        import qrcode
        import qrcode.image.svg
    except ImportError:
        return ""
    gorsel = qrcode.make(adres, image_factory=qrcode.image.svg.SvgPathImage, box_size=6, border=1)
    return gorsel.to_string(encoding="unicode")


def hafta_sayfasi(dosya):
    md = dosya.read_text(encoding="utf-8")
    baslik = md.splitlines()[0].lstrip("# ").strip()
    amac = re.search(r"^\*\*Amaç:\*\*\s*(.+)$", md, re.M)
    b = bolumler(md)
    gunler = [k for k in b if re.match(r"\d\. gün", k)]
    kontrol = liste_maddeleri(b.get("Kontrol listesi", ""))
    deftere = b.get("Deftere", "")
    sorular = liste_maddeleri(b.get("Kendini sına", ""))
    adres = f"{DEPO}/blob/main/haftalar/{dosya.name}"

    p = [f'<section class="sayfa"><div class="ust"><h2>{satir_ici(baslik)}</h2>'
         f'<div class="qr">{qr_svg(adres)}</div></div>']
    if amac:
        p.append(f'<p class="amac"><b>Amaç:</b> {satir_ici(amac.group(1))}</p>')
    if gunler:
        p.append('<h3>Bu hafta</h3><ul class="gunler">')
        p += [f"<li>{satir_ici(g)}</li>" for g in gunler]
        p.append("</ul>")
    yapilacak = liste_maddeleri(b.get("Bu hafta ne yaparsın?", ""))
    if yapilacak:
        p.append('<h3>Bu hafta ne yaparsın?</h3><ol>')
        p += [f"<li>{satir_ici(k)}</li>" for k in yapilacak]
        p.append("</ol>")
    if kontrol:
        p.append('<h3>Kontrol listesi</h3><ul class="kutu">')
        p += [f"<li>{satir_ici(k)}</li>" for k in kontrol]
        p.append("</ul>")
    if deftere:
        p.append(f'<h3>Deftere yaz</h3><p>{satir_ici(" ".join(deftere.split()))}</p>')
    if sorular:
        p.append('<h3>Kendini sına</h3><ol class="sorular">')
        p += [f'<li><p>{satir_ici(s)}</p><div class="cevap">{'<div></div>' * 4}</div></li>' for s in sorular]
        p.append("</ol>")
    p.append(f'<p class="bag">Ayrıntılı yönerge ve başlangıç kodu: {html.escape(adres)}</p></section>')
    return "\n".join(p)


def defter_sablonu():
    md = (KOK / "STAJ_DEFTERI_SABLONU.md").read_text(encoding="utf-8")
    alanlar = re.search(r"```\n(.*?)```", md, re.S).group(1)
    satirlar = []
    for satir in alanlar.splitlines():
        if ":" in satir and not satir.startswith(" "):
            ad, aciklama = satir.split(":", 1)
            satirlar.append([ad.strip(), aciklama.strip()])
        elif satirlar:
            satirlar[-1][1] += " " + satir.strip()
    yukseklik = {"Yapılış adımları": 5, "Karşılaşılan sorun": 3, "Öğrenilen kavramlar": 3, "YZ kullanım beyanı": 4}
    tablo = "".join(
        f'<tr><th>{html.escape(ad)}<small>{html.escape(ac)}</small></th>'
        f'<td style="height:{yukseklik.get(ad, 1.3) * 0.95}cm"></td></tr>'
        for ad, ac in satirlar)
    return f'<section class="sayfa"><h2>Staj defteri: günlük kayıt</h2><table class="defter">{tablo}</table>' \
           f'<p class="bag">Doldurulmuş örnek kayıt: {DEPO}/blob/main/STAJ_DEFTERI_SABLONU.md</p></section>'


def kapak():
    readme = (KOK / "README.md").read_text(encoding="utf-8")
    kurallar = liste_maddeleri(bolumler(readme).get("Yapay zekâ kullanım kuralları", ""))
    return f"""<section class="sayfa kapak">
<div class="ust"><div><h1>Akıllı Yardımcı</h1>
<p class="alt">İşletmede Beceri Eğitimi Yıllık Projesi<br>12. sınıf Bilişim Teknolojileri · Eylül–Haziran · haftada 3 gün</p></div>
<div class="qr buyuk">{qr_svg(DEPO)}</div></div>
<p>Bu kitapçıkta her haftanın amacı, kontrol listesi ve <b>Kendini sına</b> soruları var. Soruları
haftanın sonunda cevapla. Adım adım yönergeler ve başlangıç kodları GitHub deposunda:</p>
<p class="depo">{html.escape(DEPO)}</p>
<h3>Haftalar</h3>{hafta_listesi()}
<h3>Yapay zekâ kullanım kuralları</h3><ol>{''.join(f'<li>{satir_ici(k)}</li>' for k in kurallar)}</ol>
<p class="imza">Ad Soyad: ______________________ &nbsp; Sınıf/No: _______ &nbsp; İşletme: ______________________</p>
</section>"""


def hafta_listesi():
    """README'deki tablolardan kısa konu adlarını alır; iki dönemi yan yana iki sütunda gösterir."""
    readme = (KOK / "README.md").read_text(encoding="utf-8")
    konular = {int(no): konu.replace("**", "").strip()
               for no, konu in re.findall(r"^\| \[(\d+)\]\([^)]*\) \| ([^|]+)\|", readme, re.M)}

    def sutun(baslik, ilk, son):
        satir = "".join(f"<tr><td>{n}</td><td>{satir_ici(konular.get(n, ''))}</td></tr>"
                        for n in range(ilk, son + 1))
        return f'<table class="haftalar"><tr><th colspan="2">{baslik}</th></tr>{satir}</table>'

    return (f'<div class="iki-sutun">{sutun("1. dönem: Temeller", 1, 16)}'
            f'{sutun("2. dönem: Yapay zekâ", 17, 32)}</div>'
            '<p class="not">Yılda yaklaşık 35 açık hafta var: 32 konu haftası ve 2-4 <b>esnek hafta</b> '
            '(bayram, kısa hafta, telafi). Esnek haftaları öğretmenin takvime göre belirler.</p>')


def tanitim_sayfasi():
    """Tek sayfalık tanıtım: öğrencinin amacı ve ne yapması gerektiği."""
    readme = (KOK / "README.md").read_text(encoding="utf-8")
    kurallar = liste_maddeleri(bolumler(readme).get("Yapay zekâ kullanım kuralları", ""))
    return f"""<section class="sayfa tanitim">
<div class="ust"><div><h1>Akıllı Yardımcı</h1>
<p class="alt">İşletmede Beceri Eğitimi Yıllık Projesi<br>12. sınıf Bilişim Teknolojileri · Eylül–Haziran · haftada 3 gün</p></div>
<div class="qr buyuk">{qr_svg(DEPO)}</div></div>

<h3>Bu yılın amacı</h3>
<p>Staj yaptığın işletmede elle yapılan bir işi kolaylaştıran küçük bir web uygulaması geliştireceksin.
Uygulama kayıtları tutacak, verileri özetleyecek, yapay zekâyla kategori önerecek ve işletmenin
bilgileriyle müşteri sorularını yanıtlayacak.</p>
<p>Bu süreçte okulda öğrendiğin Python, web ve veritabanı bilgisini gerçek bir işte kullanacaksın.
Yapay zekânın nasıl çalıştığını, nerede işe yaradığını ve nerede yanılabileceğini deneyerek öğreneceksin.
Yıl sonunda elinde çalışan bir uygulama, düzenli bir staj defteri ve özgeçmişine ekleyebileceğin
bir GitHub portfolyosu olacak.</p>

<h3>Ne yapman gerekiyor?</h3>
<ol>
<li><b>İşletmenin işi önce gelir.</b> Usta öğreticinin verdiği işleri yap. Projeyi onunla planladığın zamanlarda yürüt.</li>
<li><b>Her hafta yönergeyi izle.</b> QR kodu okut, o haftanın yönergesini aç ve adımları sırayla uygula.
1. gün öğren ve çalıştır, 2. gün görevleri yap, 3. gün dene ve deftere yaz.</li>
<li><b>Her staj günü defterine kayıt yaz.</b> Ne yaptığını, nasıl yaptığını, hangi sorunu nasıl çözdüğünü ve
öğrendiğin kavramları kendi cümlelerinle yaz.</li>
<li><b>Her gün GitHub'a gönder.</b> Gün sonunda en az bir <code>commit</code> yap. Commit geçmişin çalışmanın kanıtıdır.</li>
<li><b>Haftanın sonunda soruları cevapla.</b> Kitapçıktaki <b>Kendini sına</b> sorularını cevapla. Öğretmenin bu soruları sözlü olarak da sorabilir.</li>
<li><b>16. haftada 1. dönemin ürününü, 32. haftada bütün yılın ürününü sunacaksın.</b> Esnek haftalarda eksiklerini tamamla.</li>
</ol>

<h3>Haftalar</h3>
{hafta_listesi()}

<h3>Yapay zekâ kullanım kuralları</h3>
<ol class="sik">{''.join(f'<li>{satir_ici(k)}</li>' for k in kurallar)}</ol>

<h3>Değerlendirme</h3>
<p class="puan">Staj defteri ve YZ beyanı <b>30</b> · Çalışan uygulama ve commit geçmişi <b>30</b> ·
Kavramları açıklayabilme <b>20</b> · Sunum ve dokümantasyon <b>20</b></p>
<p class="bag">Yönergeler ve başlangıç kodları: {html.escape(DEPO)}</p>
</section>"""


STIL = """
@page { size: A4; margin: 14mm 16mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", "Noto Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.4; color: #111; margin: 0; }
.sayfa { page-break-after: always; }
.sayfa:last-child { page-break-after: auto; }
h1 { font-size: 28pt; margin: 0; color: #1f5f8b; }
h2 { font-size: 16pt; margin: 0; color: #1f5f8b; }
h3 { font-size: 11.5pt; margin: 10px 0 4px; border-bottom: 1px solid #bbb; }
.ust { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
.qr svg { width: 2.2cm; height: 2.2cm; } .qr.buyuk svg { width: 3.6cm; height: 3.6cm; }
.alt { font-size: 13pt; color: #444; }
.depo { font-family: monospace; font-size: 12pt; background: #eef3f7; padding: 6px 10px; }
.amac { background: #eef3f7; padding: 6px 10px; margin: 8px 0; }
ul, ol { margin: 2px 0; padding-left: 20px; } li { margin: 2px 0; }
ul.kutu { list-style: none; padding-left: 4px; } ul.kutu li::before { content: "☐  "; }
ol.sorular li p { margin: 0 0 2px; }
.cevap { margin-bottom: 8px; } .cevap div { height: 0.85cm; border-bottom: 1px solid #999; }
code { font-family: monospace; font-size: 9.5pt; background: #f1f1f1; padding: 0 2px; }
.bag { font-size: 8.5pt; color: #555; margin-top: 10px; word-break: break-all; }
table { border-collapse: collapse; width: 100%; }
.haftalar td { border-bottom: 1px solid #ddd; padding: 2px 6px; font-size: 10pt; }
.haftalar td:first-child { width: 1cm; text-align: right; font-weight: bold; }
.defter th, .defter td { border: 1px solid #555; padding: 4px 6px; vertical-align: top; }
.defter th { width: 5.2cm; text-align: left; background: #f3f3f3; font-size: 10pt; }
.defter small { display: block; font-weight: normal; color: #555; font-size: 8pt; }
.imza { margin-top: 18px; }
.haftalar th { text-align: left; background: #e8eef3; padding: 3px 6px; font-size: 10pt; }
.not { font-size: 9pt; color: #444; margin: 4px 0; }
.iki-sutun { display: flex; gap: 14px; } .iki-sutun table { flex: 1; }
.tanitim { font-size: 9pt; line-height: 1.27; } .tanitim h1 { font-size: 22pt; } .tanitim .alt { font-size: 11pt; margin: 4px 0; }
.tanitim h3 { margin: 6px 0 2px; font-size: 10.5pt; } .tanitim p { margin: 3px 0; } .tanitim ol li { margin: 2px 0; }
.tanitim .qr.buyuk svg { width: 2.6cm; height: 2.6cm; } .tanitim .haftalar td { font-size: 8.6pt; padding: 0 5px; } .tanitim .haftalar th { font-size: 9pt; padding: 1px 5px; }
.puan { background: #eef3f7; padding: 6px 10px; }
"""


def pdf_yaz(sayfalar, cikti):
    belge = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{STIL}</style></head>' \
            f'<body>{"".join(sayfalar)}</body></html>'
    tarayici = next((shutil.which(a) for a in ("google-chrome", "chromium", "chromium-browser", "chrome")
                     if shutil.which(a)), None)
    if not tarayici:
        raise SystemExit("Chrome/Chromium bulunamadı.")
    with tempfile.TemporaryDirectory() as gecici:
        kaynak = Path(gecici) / "kitapcik.html"
        kaynak.write_text(belge, encoding="utf-8")
        subprocess.run([tarayici, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={gecici}/profil", f"--print-to-pdf={cikti}", kaynak.as_uri()],
                       check=True, capture_output=True)
    print(f"PDF oluşturuldu: {cikti}")


def main():
    pdf_yaz([kapak(), defter_sablonu(), hafta_sayfasi(ESNEK)] + [hafta_sayfasi(d) for d in HAFTALAR], CIKTI)
    pdf_yaz([tanitim_sayfasi()], TANITIM)


if __name__ == "__main__":
    main()
