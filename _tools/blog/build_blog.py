#!/usr/bin/env python3
"""DEC Crane blogunu üretir: /tr/blog/, /en/blog/ ve her yazı için iki dilde sayfa.
Çalıştırma (depo kökünden, TR sayfaları üretildikten SONRA):
    python3 _tools/i18n/build_tr.py . && python3 _tools/blog/build_blog.py .
Yeni yazı eklemek için posts.py'ye bir kayıt ekleyip betiği tekrar çalıştırın."""
import html, json, math, os, re, sys, importlib.util

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://deccrane.com/"
sys.path.insert(0, HERE)
from posts import POSTS  # noqa: E402

spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "..", "i18n", "build_tr.py"))
sys.argv, _argv = [sys.argv[0], REPO], sys.argv
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
sys.argv = _argv
MAP = b.MAP

TR_MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
T = {
 "tr": dict(blog="Blog", home="Ana Sayfa", intro_h="Güverte ekipmanları üzerine teknik rehberler",
            intro="Vinç ve kreyn seçimi, bakım, can kurtarma sistemleri ve sevk sistemleri hakkında DEC Crane mühendislerinin hazırladığı sade ve uygulamaya dönük yazılar.",
            all="Tümü", read="dk okuma", short="Kısa cevap", toc="Bu yazıda", faq="Sık sorulan sorular",
            related="Benzer yazılar", author="DEC Crane Teknik Ekibi",
            author_bio="55 yılı aşkın tecrübesiyle deniz kreynleri, güverte vinçleri, ırgatlar ve gemi ekipmanları tasarlayıp üreten DEC Crane'in mühendislik ekibi.",
            about="Hakkımızda", cta_h="Projeniz için doğru ekipmanı birlikte seçelim",
            cta="Gemi verilerinizi paylaşın, teknik ekibimiz size uygun çözümü ve teklifi hazırlasın.",
            cta_btn="İletişime Geçin", contact="iletişim", updated="Güncellendi", posts="yazı",
            title_suffix="DEC Crane Blog", list_title="Blog – Güverte Kreynleri ve Vinçleri Üzerine Teknik Rehberler | DEC Crane",
            list_desc="DEC Crane blog: güverte vinci ve kreyn seçimi, aktif dalga sönümleme, can kurtarma mataforası bakımı ve tünel itici seçimi üzerine teknik rehberler.",
            locale="tr_TR"),
 "en": dict(blog="Blog", home="Home", intro_h="Technical guides on deck equipment",
            intro="Clear, practical articles by DEC Crane engineers on choosing winches and cranes, maintenance, life-saving systems and propulsion.",
            all="All", read="min read", short="Short answer", toc="In this article", faq="Frequently asked questions",
            related="Related articles", author="DEC Crane Technical Team",
            author_bio="The engineering team of DEC Crane, designing and manufacturing marine cranes, deck winches, windlasses and ship equipment for over 55 years.",
            about="About us", cta_h="Let's choose the right equipment for your project",
            cta="Share your vessel data and our technical team will prepare the right solution and a quotation.",
            cta_btn="Contact Us", contact="contact page", updated="Updated", posts="articles",
            title_suffix="DEC Crane Blog", list_title="Blog – Technical Guides on Marine Cranes and Winches | DEC Crane",
            list_desc="DEC Crane blog: technical guides on choosing marine winches and cranes, active heave compensation, lifeboat davit maintenance and tunnel thrusters.",
            locale="en_GB"),
}
ARR = '<svg class="arr" viewBox="0 0 19 19"><line x1="1" y1="18" x2="17.8" y2="1.2"/><line x1="1.2" y1="1" x2="18" y2="1"/><line x1="18" y1="17.8" x2="18" y2="1"/></svg>'

def fmt_date(d, lang):
    y, m, dd = map(int, d.split("-"))
    return "%d %s %d" % (dd, (TR_MONTHS if lang == "tr" else EN_MONTHS)[m - 1], y)

def words(h):
    return len(re.sub(r"<[^>]+>", " ", h).split())

def read_min(p):
    return max(1, math.ceil((words(p["short"]) + words(p["body"]) + sum(words(q + a) for q, a in p["faq"])) / 200))

def product_url(lang, key):
    return ("tr/" + MAP[key] + "/") if lang == "tr" else ("en/" + key + "/")

def tr_title_case(s):
    # Türkçe büyük harf -> başlık biçimi (İ/I doğru)
    out = []
    for w in s.split(" "):
        if not w: out.append(w); continue
        low = w.replace("I", "ı").replace("İ", "i").lower()
        out.append(low[0].replace("i", "İ").replace("ı", "I").upper() + low[1:])
    return " ".join(out)

def link_name(lang, key):
    if lang == "tr":
        return tr_title_case(b.TITLE[key])
    f = os.path.join(REPO, "en", key, "index.html")
    h1 = re.search(r'<section class="title-bar"><div class="container"><h1>([^<]+)</h1>', open(f, encoding="utf-8").read()).group(1)
    return html.unescape(h1).title().replace("And ", "and ").replace("For ", "for ")

ACRO = {"Ahc": "AHC", "A-Frame(Lars)": "A-Frame (LARS)", "Service&Provision": "Service & Provision"}
def fix_acro(x):
    return " ".join(ACRO.get(w, w) for w in x.split(" "))

def resolve_links(h, lang, prefix):
    h = re.sub(r"\{L:([^}]+)\}", lambda m: '<a href="%s%s">%s</a>' % (prefix, product_url(lang, m.group(1)), html.escape(fix_acro(link_name(lang, m.group(1))))), h)
    c = T[lang]["contact"]
    return h.replace("{C}", '<a href="%s%s/contact/">%s</a>' % (prefix, lang, c))

def slugify_id(s):
    s = re.sub(r"<[^>]+>", "", s).lower()
    for a, c in (("ı", "i"), ("ğ", "g"), ("ü", "u"), ("ş", "s"), ("ö", "o"), ("ç", "c"), ("İ".lower(), "i")):
        s = s.replace(a, c)
    s = re.sub(r"^\d+\.\s*", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]

def add_ids(body):
    toc = []
    def rep(m):
        txt = m.group(1); i = slugify_id(txt); toc.append((i, re.sub(r"<[^>]+>", "", txt)))
        return '<h2 id="%s">%s</h2>' % (i, txt)
    return re.sub(r"<h2>(.*?)</h2>", rep, body), toc

# ---------------- şablon ----------------
def load_shell(lang, depth):
    if lang == "en":
        f = "en/about-dec/about/index.html" if depth == 3 else "en/about-dec/index.html"
    else:
        f = "tr/hakkimizda/hakkimizda/index.html" if depth == 3 else "tr/hakkimizda/index.html"
    return open(os.path.join(REPO, f), encoding="utf-8").read()

def set_head(s, title, desc, url, alts, img=None, og_type="website", jsonld=None):
    e = lambda x: html.escape(x, quote=True)
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % e(title), s, count=1, flags=re.S)
    s = re.sub(r'(<meta[^>]*name="description"[^>]*>)', '<meta name="description" content="%s">' % e(desc), s, count=1)
    s = re.sub(r'(<meta[^>]*property="og:title"[^>]*>)', '<meta property="og:title" content="%s">' % e(title.split(" | ")[0]), s, count=1)
    s = re.sub(r'(<meta[^>]*property="og:description"[^>]*>)', '<meta property="og:description" content="%s">' % e(desc), s, count=1)
    s = re.sub(r'(<meta[^>]*property="og:url"[^>]*>)', '<meta property="og:url" content="%s">' % url, s, count=1)
    s = re.sub(r'(<meta[^>]*property="og:type"[^>]*>)', '<meta property="og:type" content="%s">' % og_type, s, count=1)
    s = re.sub(r'\s*<meta[^>]*(property="og:image"|name="twitter:card")[^>]*>', "", s)
    if img:
        s = re.sub(r'(<meta[^>]*property="og:url"[^>]*>)', lambda m: m.group(1) + '\n  <meta property="og:image" content="%s">\n  <meta name="twitter:card" content="summary_large_image">' % (SITE + img), s, count=1)
    s = re.sub(r'(<link[^>]*rel="canonical"[^>]*>)', '<link rel="canonical" href="%s">' % url, s, count=1)
    s = re.sub(r'\s*<link[^>]*hreflang="[^"]+"[^>]*>', "", s)
    s = re.sub(r'\s*<link[^>]*rel="alternate"[^>]*>', "", s)
    alt = "".join('\n  <link rel="alternate" hreflang="%s" href="%s">' % (l, u) for l, u in (("en", alts["en"]), ("tr", alts["tr"]), ("x-default", alts["en"])))
    s = s.replace('<link rel="canonical" href="%s">' % url, '<link rel="canonical" href="%s">' % url + alt, 1)
    s = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", s, flags=re.S)
    if jsonld:
        s = s.replace("</head>", '  <script type="application/ld+json">%s</script>\n</head>' % json.dumps(jsonld, ensure_ascii=False), 1)
    return s

def set_lang(s, prefix, tr_path, en_path, cur):
    def box(_):
        a_tr = '<a href="%s%s" hreflang="tr" lang="tr"%s>TR</a>' % (prefix, tr_path, ' class="active" aria-current="true"' if cur == "tr" else "")
        a_en = '<a href="%s%s" hreflang="en" lang="en"%s>ENG</a>' % (prefix, en_path, ' class="active" aria-current="true"' if cur == "en" else "")
        return '<div class="lang">%s%s</div>' % (a_tr, a_en)
    return re.sub(r'<div class="lang">.*?</div>', box, s, flags=re.S)

def set_main(s, main_html):
    return re.sub(r"<main>.*?</main>", lambda _: "<main>\n" + main_html + "\n</main>", s, count=1, flags=re.S)

def card(p, lang, prefix, h="h3"):
    L = p[lang]; t = T[lang]
    url = "%s%s/blog/%s/" % (prefix, lang, L["slug"])
    return ('<article class="post-card" data-cat="%s"><a class="thumb" href="%s"><img src="%s%s" alt="%s" loading="lazy" decoding="async"></a>'
            '<div class="post-card-body"><span class="post-cat">%s</span><%s><a href="%s">%s</a></%s><p>%s</p>'
            '<div class="post-meta"><time datetime="%s">%s</time> · %d %s</div></div></article>') % (
        html.escape(L["cat"]), url, prefix, p["img"], html.escape(L["title"]), html.escape(L["cat"]), h, url, html.escape(L["title"]), h,
        html.escape(L["excerpt"]), p["date"], fmt_date(p["date"], lang), read_min(L), t["read"])

def cta(lang, prefix):
    t = T[lang]
    return ('<section class="post-cta"><div class="container"><h2>%s</h2><p>%s</p>'
            '<a class="btn btn-yellow" href="%s%s/contact/">%s %s</a></div></section>') % (t["cta_h"], t["cta"], prefix, lang, t["cta_btn"], ARR)

def build_index(lang):
    t = T[lang]; prefix = "../../"
    posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
    cats = []
    for p in posts:
        if p[lang]["cat"] not in cats: cats.append(p[lang]["cat"])
    chips = '<button class="chip active" data-filter="*">%s</button>' % t["all"] + "".join(
        '<button class="chip" data-filter="%s">%s</button>' % (html.escape(c), html.escape(c)) for c in cats)
    main = ('<section class="title-bar"><div class="container"><h1>%s</h1>'
            '<nav class="crumb" aria-label="breadcrumb"><a href="%s">%s</a> / %s</nav></div></section>\n'
            '<section class="blog-list"><div class="container">'
            '<div class="blog-intro"><h2>%s</h2><p>%s</p></div>'
            '<div class="blog-filters" role="group">%s</div>'
            '<div class="blog-grid">%s</div></div></section>\n%s') % (
        t["blog"], prefix + ("tr/" if lang == "tr" else ""), t["home"], t["blog"], t["intro_h"], t["intro"], chips,
        "".join(card(p, lang, prefix, "h2") for p in posts), cta(lang, prefix))
    url = SITE + "%s/blog/" % lang
    alts = {"en": SITE + "en/blog/", "tr": SITE + "tr/blog/"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Blog", "name": "DEC Crane Blog", "url": url, "inLanguage": lang,
         "blogPost": [{"@type": "BlogPosting", "headline": p[lang]["title"], "url": url + p[lang]["slug"] + "/", "datePublished": p["date"]} for p in posts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + ("tr/" if lang == "tr" else "")},
            {"@type": "ListItem", "position": 2, "name": t["blog"], "item": url}]}]}
    s = load_shell(lang, 2)
    s = set_head(s, t["list_title"], t["list_desc"], url, alts, img=posts[0]["img"], jsonld=ld)
    s = set_lang(s, prefix, "tr/blog/", "en/blog/", lang)
    s = set_main(s, main)
    s = s.replace("<body", '<body data-page="blog"', 1) if 'data-page="blog"' not in s else s
    out = os.path.join(REPO, lang, "blog", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(s)

def build_post(p, lang):
    t = T[lang]; L = p[lang]; prefix = "../../../"
    body, toc = add_ids(resolve_links(L["body"], lang, prefix))
    toc += [("sss" if lang == "tr" else "faq", t["faq"])]
    faq = "".join('<h3>%s</h3><p>%s</p>' % (html.escape(q), html.escape(a)) for q, a in L["faq"])
    others = [x for x in sorted(POSTS, key=lambda x: x["date"], reverse=True) if x is not p][:3]
    rm = read_min(L)
    main = (
     '<section class="title-bar post-title"><div class="container">'
     '<nav class="crumb" aria-label="breadcrumb"><a href="%(home)s">%(homet)s</a> / <a href="%(blogurl)s">%(blog)s</a></nav>'
     '<span class="post-cat">%(cat)s</span><h1>%(title)s</h1>'
     '<div class="post-meta"><span>%(author)s</span> · <time datetime="%(date)s">%(datef)s</time> · %(rm)d %(read)s</div></div></section>\n'
     '<section class="detail post"><div class="container post-wrap">'
     '<figure class="post-figure"><img src="%(prefix)s%(img)s" alt="%(title)s" width="1200" height="675" decoding="async"></figure>'
     '<div class="short-answer"><strong>%(short_t)s</strong><p>%(short)s</p></div>'
     '<nav class="toc" aria-label="%(toc_t)s"><strong>%(toc_t)s</strong><ol>%(toc)s</ol></nav>'
     '<div class="entry">%(body)s<h2 id="%(faqid)s">%(faq_t)s</h2><div class="faq">%(faq)s</div></div>'
     '<div class="author-box"><img src="%(prefix)suploads/content/default-slug_image_1_en_1745597362.webp" alt="DEC Crane" width="160" height="26" loading="lazy">'
     '<div><strong>%(author)s</strong><p>%(bio)s <a href="%(prefix)s%(about)s">%(about_t)s</a></p></div></div>'
     '<div class="related"><h2>%(rel_t)s</h2><div class="blog-grid">%(rel)s</div></div>'
     '</div></section>\n%(cta)s') % dict(
        home=prefix + ("tr/" if lang == "tr" else ""), homet=t["home"], blogurl="%s%s/blog/" % (prefix, lang), blog=t["blog"],
        cat=html.escape(L["cat"]), title=html.escape(L["title"]), author=t["author"], date=p["date"], datef=fmt_date(p["date"], lang),
        rm=rm, read=t["read"], prefix=prefix, img=p["img"], short_t=t["short"], short=L["short"], toc_t=t["toc"],
        toc="".join('<li><a href="#%s">%s</a></li>' % (i, html.escape(re.sub(r"^\d+\.\s*", "", x))) for i, x in toc),
        body=body, faqid="sss" if lang == "tr" else "faq", faq_t=t["faq"], faq=faq, bio=t["author_bio"],
        about=("tr/hakkimizda/hakkimizda/" if lang == "tr" else "en/about-dec/about/"), about_t=t["about"],
        rel_t=t["related"], rel="".join(card(x, lang, prefix) for x in others), cta=cta(lang, prefix))
    url = SITE + "%s/blog/%s/" % (lang, L["slug"])
    alts = {"en": SITE + "en/blog/%s/" % p["en"]["slug"], "tr": SITE + "tr/blog/%s/" % p["tr"]["slug"]}
    org = {"@type": "Organization", "name": "DEC Crane", "url": SITE, "logo": SITE + "uploads/content/default-slug_image_1_en_1745597362.webp"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": L["title"], "description": L["desc"], "image": SITE + p["img"],
         "datePublished": p["date"], "dateModified": p["date"], "inLanguage": lang, "mainEntityOfPage": url,
         "author": org, "publisher": org},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + ("tr/" if lang == "tr" else "")},
            {"@type": "ListItem", "position": 2, "name": t["blog"], "item": SITE + "%s/blog/" % lang},
            {"@type": "ListItem", "position": 3, "name": L["title"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}]}
    s = load_shell(lang, 3)
    s = set_head(s, "%s | DEC Crane" % L["title"], L["desc"], url, alts, img=p["img"], og_type="article", jsonld=ld)
    s = set_lang(s, prefix, "tr/blog/%s/" % p["tr"]["slug"], "en/blog/%s/" % p["en"]["slug"], lang)
    s = set_main(s, main)
    out = os.path.join(REPO, lang, "blog", L["slug"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(s)

def update_sitemap():
    f = os.path.join(REPO, "sitemap.xml"); s = open(f, encoding="utf-8").read()
    s = re.sub(r"\n  <url><loc>https://deccrane\.com/(en|tr)/blog/[^<]*</loc>(<lastmod>[^<]*</lastmod>)?</url>", "", s)
    add = ""
    for lang in ("en", "tr"):
        add += "\n  <url><loc>%s%s/blog/</loc></url>" % (SITE, lang)
        for p in sorted(POSTS, key=lambda p: p["date"], reverse=True):
            add += "\n  <url><loc>%s%s/blog/%s/</loc><lastmod>%s</lastmod></url>" % (SITE, lang, p[lang]["slug"], p["date"])
    s = s.replace("\n</urlset>", add + "\n</urlset>")
    open(f, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    for lang in ("tr", "en"):
        build_index(lang)
        for p in POSTS: build_post(p, lang)
    update_sitemap()
    print("ok blog:", 2 + 2 * len(POSTS), "sayfa")
