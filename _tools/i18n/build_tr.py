#!/usr/bin/env python3
"""EN sayfalarından /tr/ altında Türkçe sayfalar üretir, dil seçici + hreflang ekler.

Çalıştırma (depo kökünden):  python3 _tools/i18n/build_tr.py .
Gerekenler: Python 3, beautifulsoup4
- TR içerik metinleri entries.json'da (orijinal deccrane.com TR sayfalarından alındı; görseller
  EN sayfadaki görsellerle sırayla eşlenir).
- Bir EN sayfayı değiştirdiğinizde betiği tekrar çalıştırın; /tr/ sayfaları yeniden üretilir.
- TR metni düzeltmek için entries.json'u (içerik) veya TITLE/COMMON/HOME sözlüklerini (başlık, menü,
  sabit metinler) düzenleyin.
"""
import json, os, re, sys, html
from bs4 import BeautifulSoup, NavigableString

REPO = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://deccrane.com/"

# EN anahtar -> TR adres (orijinal sitenin dil değiştirme servisinden alındı)
MAP = {
 "about-dec": "hakkimizda", "about-dec/about": "hakkimizda/hakkimizda", "contact": "contact",
 "life-saving-systems": "can-kurtarma-sistemleri",
 "life-saving-systems/freefall-davits": "can-kurtarma-sistemleri/serbest-dusme-mataforasi",
 "life-saving-systems/life-raft-rescue-boat-slewing-davits": "can-kurtarma-sistemleri/can-sali-ve-kurtarma-botu-mataforalari",
 "lifting-and-handling-equipments": "kaldirma-ve-tasima-ekipmanlari",
 "lifting-and-handling-equipments/a-frame": "kaldirma-ve-tasima-ekipmanlari/a-framelars",
 "lifting-and-handling-equipments/stern-roller": "kaldirma-ve-tasima-ekipmanlari/stern-rollerlar",
 "marine-cranes": "guverte-kreynleri",
 "marine-cranes/ahc-knuckle-boom-crane": "guverte-kreynleri/ahc-katlanir-bomlu-kreynler",
 "marine-cranes/hatch-cover-gantry-crane": "guverte-kreynleri/ambar-kapagi-kreynleri",
 "marine-cranes/hose-handling-crane": "guverte-kreynleri/hortum-kreynleri",
 "marine-cranes/knuckle-boom-crane": "guverte-kreynleri/katlanir-bomlu-kreynler",
 "marine-cranes/monorail-crane": "guverte-kreynleri/monoray-kreynler",
 "marine-cranes/serviceprovision-crane": "guverte-kreynleri/serviskumanya-kreynleri",
 "marine-cranes/stiff-boom-crane": "guverte-kreynleri/sabit-bomlu-kreynler",
 "marine-cranes/telescopic-boom-crane": "guverte-kreynleri/teleskopik-bomlu-kreynler",
 "marine-cranes/tender-crane-for-yachts": "guverte-kreynleri/tender-kreynler-yatlar-icin",
 "marine-winches": "guverte-vincleri",
 "marine-winches/ahc-winches": "guverte-vincleri/ahc-vinc",
 "marine-winches/anchor-windlass": "guverte-vincleri/zincir-irgati",
 "marine-winches/mooring-capstans": "guverte-vincleri/dikey-manevra-irgatlari",
 "marine-winches/mooring-winches": "guverte-vincleri/manevra-irgati",
 "marine-winches/shiplift-systems": "guverte-vincleri/shiplift-sistemi",
 "marine-winches/towing-winches": "guverte-vincleri/ceki-vinci",
 "marine-winches/tugger-winches": "guverte-vincleri/tugger-vincleri",
 "marine-winches/umbilical-winches": "guverte-vincleri/umbilical-vinc",
 "thrusters": "sevk-sistemleri", "thrusters/tunnel-thrusters-1": "sevk-sistemleri/tunnel-thrusters",
 "yacht-products": "yat-kreyn-ve-mataforalari",
 "yacht-products/tender-cranes": "yat-kreyn-ve-mataforalari/tender-bot-kreynleri",
 "yacht-products/tender-davits": "yat-kreyn-ve-mataforalari/tender-bot-mataforoalari",
}
# Not: "tender-bot-mataforoalari" yazımı orijinal sitedeki adresle birebir aynı tutuldu (SEO / eski linkler).

# Sayfa başlıkları (h1 / menü / kart) — orijinal TR siteden, bariz yazım hataları düzeltildi
TITLE = {
 "about-dec": "HAKKIMIZDA", "about-dec/about": "Hakkımızda", "contact": "İletişim",
 "life-saving-systems": "CAN KURTARMA SİSTEMLERİ",
 "life-saving-systems/freefall-davits": "SERBEST DÜŞME MATAFORASI",
 "life-saving-systems/life-raft-rescue-boat-slewing-davits": "CAN SALI VE KURTARMA BOTU MATAFORALARI",
 "lifting-and-handling-equipments": "KALDIRMA VE TAŞIMA EKİPMANLARI",
 "lifting-and-handling-equipments/a-frame": "A-FRAME(LARS)",
 "lifting-and-handling-equipments/stern-roller": "STERN ROLLERLAR",
 "marine-cranes": "GÜVERTE KREYNLERİ",
 "marine-cranes/ahc-knuckle-boom-crane": "AHC KATLANIR BOMLU KREYNLER",
 "marine-cranes/hatch-cover-gantry-crane": "AMBAR KAPAĞI KREYNLERİ",
 "marine-cranes/hose-handling-crane": "HORTUM KREYNLERİ",
 "marine-cranes/knuckle-boom-crane": "KATLANIR BOMLU KREYNLER",
 "marine-cranes/monorail-crane": "MONORAY KREYNLER",
 "marine-cranes/serviceprovision-crane": "SERVİS(KUMANYA) KREYNLERİ",
 "marine-cranes/stiff-boom-crane": "SABİT BOMLU KREYNLER",
 "marine-cranes/telescopic-boom-crane": "TELESKOPİK BOMLU KREYNLER",
 "marine-cranes/tender-crane-for-yachts": "TENDER KREYNLER-YATLAR İÇİN",
 "marine-winches": "GÜVERTE VİNÇLERİ",
 "marine-winches/ahc-winches": "AHC VİNÇ",
 "marine-winches/anchor-windlass": "ZİNCİR IRGATI",
 "marine-winches/mooring-capstans": "DİKEY MANEVRA IRGATLARI",
 "marine-winches/mooring-winches": "MANEVRA IRGATI",
 "marine-winches/shiplift-systems": "SHIPLIFT SİSTEMİ",
 "marine-winches/towing-winches": "ÇEKİ VİNCİ",
 "marine-winches/tugger-winches": "TUGGER VİNÇLERİ",
 "marine-winches/umbilical-winches": "UMBILICAL VİNÇ",
 "thrusters": "SEVK SİSTEMLERİ",
 "thrusters/tunnel-thrusters-1": "TUNNEL THRUSTERS",
 "yacht-products": "YAT ÜRÜNLERİ",
 "yacht-products/tender-cranes": "TENDER BOT KREYNLERİ",
 "yacht-products/tender-davits": "TENDER BOT MATAFORALARI",
}
# Google başlık / açıklama istisnaları (kısa, uzun veya tekrar eden olanlar için)
TITLE_TAG = {"thrusters/tunnel-thrusters-1": "TUNNEL THRUSTERS – Baş ve Kıç Pervaneler"}
DESC = {
 "about-dec": "DEC Crane hakkında: 55 yılı aşkın tecrübeyle deniz kreynleri, güverte vinçleri, ırgatlar ve gemi ekipmanları üreten DEC CRANE'i tanıyın.",
 "marine-cranes": "DEC Crane güverte kreynleri: AHC katlanır bomlu, sabit bomlu, teleskopik, hortum, ambar kapağı, monoray, servis ve yat tender kreynleri.",
 "thrusters": "DEC Crane sevk sistemleri: gemi, römorkör ve mega yatlar için 22–500 kW elektrik veya hidrolik tahrikli tünel itici, baş ve kıç pervaneler.",
 "marine-cranes/tender-crane-for-yachts": "Yatlar için DEC tender kreynleri: sabit, katlanır ve teleskopik bomlu, 454–10.000 kg kapasiteli, kompakt ve sessiz çalışan kreyn çözümleri.",
 "marine-winches/shiplift-systems": "DEC Crane SHIPLIFT SİSTEMİ – 55 yılı aşkın tecrübesiyle DEC CRANE, deniz kreynleri, vinçler, ırgatlar ve gemi ekipmanları üreticisidir.",
}

# Menüdeki üst başlıklar (orijinaldeki kısaltmalarla)
NAV_TOP = {
 "MARINE WINCHES": "GÜVERTE VİNÇLERİ", "MARINE CRANES": "GÜVERTE KREYNLERİ",
 "LIFTING & HANDLING EQ.": "KALDIRMA VE TAŞIMA EK.", "LIFE SAVING SYSTEMS": "CAN KURTARMA SİS.",
 "THRUSTERS": "SEVK SİS.", "YACHT PRODUCTS": "YAT ÜRÜNLERİ", "ABOUT DEC": "HAKKIMIZDA",
}
# Ana sayfa
HOME = {
 "TUNNEL THRUSTERS": "BAŞ PERVANELER", "MARINE WINCHES": "GÜVERTE VİNÇLERİ", "MARINE CRANES": "GÜVERTE KREYNLERİ",
 "LIFTING AND HANDLING EQUIPMENTS": "KALDIRMA VE TAŞIMA EKİPMANLARI", "LIFE SAVING SYSTEMS": "CAN KURTARMA SİSTEMLERİ",
 "YACHT PRODUCTS": "YAT KREYN VE MATAFORALARI",
 "DEC RESCUE BOAT CRANES": "DEC KURTARMA BOTU KREYNLERİ", "DEC FREEFALL DAVITS": "DEC SERBEST DÜŞME MATAFORALARI",
 "DEC HATCH COVER GANTRY CRANES": "DEC AMBAR KAPAĞI KREYNLERİ", "DEC A-FRAMES": "DEC A-FRAME'LERİ",
 "DEC STIFF BOOM CRANES": "DEC SABİT BOMLU KREYNLERİ", "DEC UMBILICAL WINCHES": "DEC UMBILICAL VİNÇLERİ",
 "DEC TOWING WINCHES": "DEC ÇEKİ VİNÇLERİ", "DEC TUGGER WINCHES": "DEC TUGGER VİNÇLERİ",
 "DEC ANCHOR WINDLASSES": "DEC ZİNCİR IRGATLARI", "DEC MOORING WINCHES": "DEC MANEVRA IRGATLARI",
 "DEC MOORING CAPSTANS": "DEC DİKEY MANEVRA IRGATLARI", "DEC TUNNEL THRUSTERS": "DEC BAŞ/KIÇ İTİCİLERİ",
 "DEC YACHT TENDER CRANES": "DEC YAT TENDER KREYNLERİ", "DEC TENDER DAVITS": "DEC TENDER MATAFORALARI",
 "Our Products": "Ürünlerimiz", "References": "Referanslar",
 "DEC Crane – Marine Cranes, Marine Winches and Ship Equipment Manufacturer":
   "DEC Crane – Güverte Kreynleri, Güverte Vinçleri ve Gemi Ekipmanları Üreticisi",
}
COMMON = {
 "Contact Us": "İletişim", "Our Address": "Adresimiz", "Our Social": "Sosyal Medya Hesaplarımız",
 ", All Rights Reserved.": ", Tüm Hakları Saklıdır.", "Our Products": "Ürünlerimiz", "Read More": "Daha Fazla",
 "DEC HEADQUARTER AND FACTORY ADRESS: DEC KREYN VİNÇ SİSTEMLERİ SAN. TİC. A.Ş ORHANLI MAH. DOSTANE SK. NO:12 TUZLA-İSTANBUL / TURKEY":
   "DEC GENEL MERKEZİ VE FABRİKA ADRESİ: DEC KREYN VİNÇ SİSTEMLERİ SAN. TİC. A.Ş ORHANLI MAH. DOSTANE SK. NO:12 TUZLA-İSTANBUL / TURKEY",
 # iletişim sayfası
 "Mail us 24/7": "E-Posta", "Our Location": "Adres", "Call us 24/7": "Telefon", "Working Days": "Çalışma Saatlerimiz",
 "Mon to Friday – 08:30am To 06:30pm Saturday – 08.30 am To 01:00pm": "Pazartesi – Cuma: 08:30 – 18:30 · Cumartesi: 08:30 – 13:00",
 "Send Request": "Talep Formu", "Submit": "Gönder",
}
ATTR = {
 "Back to top": "Yukarı çık", "Close menu": "Menüyü kapat", "Main menu": "Ana menü", "Menu": "Menü",
 "Next": "Sonraki", "Previous": "Önceki", "Product groups": "Ürün grupları", "Submenu": "Alt menü",
 "DEC Crane reference": "DEC Crane referansı", "DEC Crane location": "DEC Crane konumu",
 "Your Name": "Ad Soyad", "Email Address": "E-posta", "Phone Number": "Telefon", "Subject": "Konu", "Comment": "Mesaj",
}
# EN etiket -> TR (menü, yan liste, kartlar, alt metinleri)
EN_LABEL = {}

def strip_tags(h):
    h = re.sub(r"</?(p|br|li|ul|ol|h\d|div|table|tr|td)\b[^>]*>", " ", h)
    t = html.unescape(re.sub(r"<[^>]+>", "", h)).replace("\u00a0", " ")
    return re.sub(r"\s+([,.;:])", r"\1", re.sub(r"\s+", " ", t)).strip()

def desc_from(h, fallback):
    t = strip_tags(h)
    if not t: return fallback
    return t[:155].rsplit(" ", 1)[0] if len(t) > 155 else t

def depth_prefix(rel_dir):   # "en/a/b" -> "../../../"
    return "../" * (rel_dir.count("/") + 1) if rel_dir else ""

ENTRIES = json.load(open(os.path.join(HERE, "entries.json")))
COMPANY_TR = ("55 yılı aşkın tecrübesiyle DEC CRANE, yüksek kaliteli deniz kreynleri, deniz vinçleri, "
              "ırgatlar ve gemi ekipmanları alanında önde gelen bir üreticidir.")
COMPANY_EN = ("With over 55 years of experience, DEC CRANE is a leading manufacturer of high-quality "
              "marine cranes, winches and ship equipments.")

def en_url(key):  return SITE + ("en/" + key + "/" if key else "")
def tr_url(key):  return SITE + "tr/" + (MAP[key] + "/" if key else "")

def add_hreflang(soup, key):
    head = soup.head
    for l in head.find_all("link", rel="alternate"): l.decompose()
    canon = head.find("link", rel="canonical")
    for lang, href in (("en", en_url(key)), ("tr", tr_url(key)), ("x-default", en_url(key))):
        tag = soup.new_tag("link", rel="alternate", hreflang=lang, href=href)
        canon.insert_after(tag); canon = tag

def set_lang_switch(soup, prefix, key, current):
    for box in soup.select(".lang"):
        box.clear()
        for code, label, href in (("tr", "TR", prefix + "tr/" + (MAP[key] + "/" if key else "")),
                                  ("en", "ENG", prefix + ("en/" + key + "/" if key else ""))):
            a = soup.new_tag("a", href=href or "./", hreflang=code, lang=code)
            a.string = label
            if code == current: a["class"] = "active"; a["aria-current"] = "true"
            box.append(a)

def fix_meta(soup, title, desc, url):
    soup.title.string = title
    soup.find("meta", attrs={"name": "description"})["content"] = desc
    soup.find("meta", property="og:title")["content"] = title.replace(" | DEC Crane", "")
    soup.find("meta", property="og:description")["content"] = desc
    soup.find("meta", property="og:url")["content"] = url
    soup.find("link", rel="canonical")["href"] = url

REL_ATTRS = ("href", "src", "action", "data-bg", "data-href")
def is_rel(u):
    return u and not re.match(r"^(https?:|mailto:|tel:|#|/|data:|javascript:)", u)

def relink_to_tr(soup, prefix):
    """en/<key>/ bağlantılarını tr/<map>/ yapar; ana sayfa bağlantılarını tr/ yapar."""
    for a in soup.find_all(href=True):
        h = a["href"]
        if a.find_parent(class_="lang") or a.name == "link": continue
        if not is_rel(h): continue
        rest = h[len(prefix):] if h.startswith(prefix) else h
        if h in (prefix, "./", prefix + "index.html") and a.name == "a":
            a["href"] = prefix + "tr/"; continue
        m = re.match(r"^en/(.+?)/?$", rest)
        if m and (m.group(1) == "blog" or m.group(1).startswith("blog/")):
            a["href"] = prefix + "tr/" + m.group(1) + "/"; continue
        if m and m.group(1) in MAP:
            a["href"] = prefix + "tr/" + MAP[m.group(1)] + "/"

def translate_text(soup, table, upper_readmore=True):
    for t in list(soup.find_all(string=True)):
        if isinstance(t, NavigableString) and t.parent.name not in ("script", "style"):
            s = t.strip()
            if not s: continue
            new = None
            if s in table: new = table[s]
            else:
                m = re.match(r"^(READ MORE|Read More)\s+(.+)$", s)
                if m:
                    inner = m.group(2)
                    tr_inner = table.get("DEC " + inner) or table.get(inner, "")
                    tr_inner = tr_inner[4:] if tr_inner.startswith("DEC ") else tr_inner
                    if tr_inner: new = ("DAHA FAZLA " if m.group(1).isupper() else "Daha Fazla ") + tr_inner
            if new is not None:
                t.replace_with(t.replace(s, new))
    for e in soup.find_all(True):
        for a in ("alt", "aria-label", "placeholder", "title"):
            if e.has_attr(a) and e[a] in ATTR: e[a] = ATTR[e[a]]
            elif e.has_attr(a) and e[a] in table and a == "alt": e[a] = table[e[a]]

def build_label_table():
    # Menüdeki her EN bağlantı metnini, gittiği sayfanın TR başlığına eşle
    s = BeautifulSoup(open(os.path.join(REPO, "index.html")).read(), "html.parser")
    for a in s.select(".sub-menu a"):
        m = re.match(r"^en/(.+?)/$", a["href"])
        if m: EN_LABEL[a.get_text(strip=True)] = TITLE[m.group(1)]
    for k in MAP:   # h1 metinleri
        f = os.path.join(REPO, "en", k, "index.html")
        h1 = BeautifulSoup(open(f).read(), "html.parser").select_one(".title-bar h1").get_text(strip=True)
        EN_LABEL.setdefault(h1, TITLE[k])
    EN_LABEL["LIFTING AND HANDLING EQUIPMENTS"] = TITLE["lifting-and-handling-equipments"]

def nav_top_tr(soup):
    for a in soup.select(".nav-list > li > a"):
        s = a.get_text(strip=True)
        if s in NAV_TOP: a.string = NAV_TOP[s]

def make_tr_page(key):
    src = os.path.join(REPO, "en", key, "index.html")
    soup = BeautifulSoup(open(src, encoding="utf-8").read(), "html.parser")
    prefix = depth_prefix("en/" + key)
    soup.html["lang"] = "tr"
    nav_top_tr(soup)
    table = {**EN_LABEL, **COMMON}
    # içerik
    entry = soup.select_one(".entry")
    if entry is not None and key in ENTRIES:
        en_imgs = [i["src"] for i in entry.find_all("img")]
        tr_html = ENTRIES[key]
        for src_i in en_imgs:
            tr_html = tr_html.replace('src="IMG"', 'src="%s"' % src_i, 1)
        tr_html = re.sub(r'<img src="IMG"[^>]*>', "", tr_html)   # eşi olmayan görsel kalmasın
        new = BeautifulSoup('<div class="entry">%s</div>' % tr_html, "html.parser").select_one(".entry")
        for img in new.find_all("img"):
            img["alt"] = TITLE[key]; img["loading"] = "lazy"; img["decoding"] = "async"
        entry.replace_with(new)
    h1 = soup.select_one(".title-bar h1"); h1.string = TITLE[key]
    crumb = soup.select_one(".title-bar .crumb")
    if crumb: crumb.string = TITLE[key]
    translate_text(soup, table)
    for img in soup.select(".feature-img img, .gallery img"): img["alt"] = TITLE[key]
    relink_to_tr(soup, prefix)
    # açıklama
    if key == "contact":
        desc = "DEC Crane İletişim – " + COMMON[[k for k in COMMON if k.startswith("DEC HEADQUARTER")][0]]
    elif "/" in key or key not in ("about-dec", "life-saving-systems", "lifting-and-handling-equipments",
                                    "marine-cranes", "marine-winches", "thrusters", "yacht-products"):
        desc = desc_from(ENTRIES.get(key, ""), COMPANY_TR)
    else:
        kids = [TITLE[k] for k in MAP if k.startswith(key + "/")]
        desc = "DEC Crane %s: %s." % (TITLE[key], ", ".join(kids))
    desc = DESC.get(key, desc)
    fix_meta(soup, "%s | DEC Crane" % TITLE_TAG.get(key, TITLE[key]), desc, tr_url(key))
    add_hreflang(soup, key)
    set_lang_switch(soup, prefix, key, "tr")
    form = soup.select_one("#contactForm")
    if form is not None:
        hid = soup.new_tag("input", type="hidden", attrs={"name": "lang", "value": "tr"}); form.insert(0, hid)
        ifr = soup.select_one(".map iframe")
        if ifr: ifr["src"] = ifr["src"].replace("!1sen!2str", "!1str!2str")
    out = os.path.join(REPO, "tr", MAP[key], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(str(soup))

def prefix_rel_urls(soup, add):
    for e in soup.find_all(True):
        for a in REL_ATTRS:
            if e.has_attr(a) and is_rel(e[a]): e[a] = add + e[a]
        if e.has_attr("style"):
            e["style"] = re.sub(r"url\((['\"]?)(?!https?:|/|data:)", lambda m: "url(" + m.group(1) + add, e["style"])

def make_tr_home():
    soup = BeautifulSoup(open(os.path.join(REPO, "index.html"), encoding="utf-8").read(), "html.parser")
    soup.html["lang"] = "tr"
    nav_top_tr(soup)
    translate_text(soup.find("main"), {**EN_LABEL, **COMMON, **HOME})
    translate_text(soup, {**EN_LABEL, **COMMON})
    # slider butonları "Read More TUNNEL THRUSTERS" -> "Daha Fazla BAŞ PERVANELER"
    for a in soup.select(".slide .btn"):
        title = a.find_previous("h2").get_text(strip=True)
        svg = a.find("svg").extract(); a.clear(); a.append("Daha Fazla " + title + " "); a.append(svg)
    for img in soup.select(".product-card img"):
        if img.get("alt") in HOME: img["alt"] = HOME[img["alt"]]
    relink_to_tr(soup, "")
    for a in soup.find_all("a", href=True):
        if a["href"].startswith("en/"):
            k = a["href"][3:].rstrip("/")
            if k in MAP: a["href"] = "tr/" + MAP[k] + "/"
    fix_meta(soup, "DEC Crane | Güverte Kreynleri, Vinçler ve Gemi Ekipmanları", COMPANY_TR, SITE + "tr/")
    add_hreflang(soup, "")
    set_lang_switch(soup, "", "", "tr")
    prefix_rel_urls(soup, "../")
    for a in soup.find_all(href=".././"): a["href"] = "../"
    # ana sayfa logosu TR ana sayfaya
    for a in soup.select("a.logo"): a["href"] = "./"
    open(os.path.join(REPO, "tr", "index.html"), "w", encoding="utf-8").write(str(soup))

def update_en_pages():
    """EN sayfaları: metin düzeyinde minimum değişiklik (biçim korunur)."""
    pages = [("", os.path.join(REPO, "index.html"))] + [(k, os.path.join(REPO, "en", k, "index.html")) for k in MAP]
    for key, f in pages:
        s = open(f, encoding="utf-8").read()
        prefix = depth_prefix("en/" + key) if key else ""
        # hreflang
        s = re.sub(r'\n  <link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", s)
        alt = "".join('\n  <link rel="alternate" hreflang="%s" href="%s">' % (l, u) for l, u in
                      (("en", en_url(key)), ("tr", tr_url(key)), ("x-default", en_url(key))))
        s = re.sub(r'(<link rel="canonical" href="[^"]+">)', lambda m: m.group(1) + alt, s, count=1)
        # dil seçici
        tr_href = prefix + "tr/" + (MAP[key] + "/" if key else "")
        en_href = (prefix + "en/" + key + "/") if key else "./"
        lang = ('<div class="lang"><a href="%s" hreflang="tr" lang="tr">TR</a>'
                '<a href="%s" hreflang="en" lang="en" class="active" aria-current="true">ENG</a></div>' % (tr_href, en_href))
        s = re.sub(r'<div class="lang">.*?</div>', lang, s)
        # TR kalmış açıklamalar
        if '55 yılı aşkın' in s:
            h1 = re.search(r'<section class="title-bar"><div class="container"><h1>([^<]+)</h1>', s)
            en_desc = COMPANY_EN if not h1 else "DEC Crane %s – %s" % (html.unescape(h1.group(1)), COMPANY_EN)
            s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")55 yılı aşkın[^"]*(")',
                       lambda m: m.group(1) + html.escape(en_desc, quote=True) + m.group(2), s)
        open(f, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    build_label_table()
    for k in MAP: make_tr_page(k)
    make_tr_home()
    update_en_pages()
    print("ok", len(MAP) + 1, "TR sayfa")
