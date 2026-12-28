import html, json, math, os
from datetime import date
from guides1 import IMG, M, PART1
from guides2 import PART2

ARTICLES = PART1 + PART2

SITE = "https://voyagechahid-cmd.github.io"
NAME = "Merzouga Field Guide"
DAY = "2026-12-28"
LAT, LON = 31.10, -4.01
OUT = "dist"
LOGO = M + "/assets/images/uploads/logo-360.webp"
SHARE = IMG + "sahara-sunset-group-1.jpg"
E = html.escape
ORG = {"@type": "TravelAgency", "@id": M + "/#organization", "name": "Chahid Voyages Maroc", "url": M + "/", "logo": LOGO,
       "image": SHARE, "telephone": "+212713467147",
       "address": {"@type": "PostalAddress", "addressLocality": "Marrakech", "addressCountry": "MA"}}


def sun(d):
    """Sunrise and sunset in minutes GMT (Morocco legal time)."""
    n = d.timetuple().tm_yday
    g = 2 * math.pi / 365 * (n - 1 + 0.5)
    eq = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
           - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    la = math.radians(LAT)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dec)) - math.tan(la) * math.tan(dec)))
    noon = 720 - 4 * LON - eq
    return noon - 4 * ha, noon + 4 * ha


def hm(m):
    m = round(m)
    return "%02d:%02d" % (m // 60, m % 60)


def suntable():
    rows = ""
    for m in range(1, 13):
        d = date(2027, m, 15)
        a, b = sun(d)
        rows += "<tr><th scope='row'>%s</th><td>%s</td><td>%s</td><td>%d h %02d</td></tr>" % (d.strftime("%B"), hm(a), hm(b), (b - a) // 60, (b - a) % 60)
    return ("<div class='scroll'><table><thead><tr><th scope='col'>Month (15th)</th><th scope='col'>Sunrise</th><th scope='col'>Sunset</th>"
            "<th scope='col'>Daylight</th></tr></thead><tbody>" + rows + "</tbody></table></div>")


def absu(u):
    return u if u.startswith("http") else SITE + u


def page(path, title, desc, keywords, body, graph, image=SHARE, kind="website"):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join("<a href='%s'%s>%s</a>" % (h, " aria-current='page'" if h == path else "", t)
                  for h, t in [("/", "Home"), ("/#guides", "Guides"), ("/#checker", "Sun &amp; moon"), ("/about/", "About")])
    out = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="keywords" content="{E(keywords)}">
<link rel="canonical" href="{url}"><meta property="og:type" content="{kind}"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{image}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0f2f3a">
<!--VERIFY-->
<link rel="icon" href="/img/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&display=swap"><link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{ld}</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar"><a class="brand" href="/" title="{NAME} home"><img src="{LOGO}" alt="Chahid Voyages Maroc logo" width="64" height="64"><span>{NAME}</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap cols"><div><h2>{NAME}</h2><p>Free desert notes, published by Chahid Voyages Maroc, a travel agency in Marrakech.</p></div>
<div><h2>Guides</h2>{"".join("<a href='/%s/' title='%s'>%s</a>" % (a["slug"], E(a["title"], True), E(a["card"])) for a in ARTICLES)}</div>
<div><h2>Contact</h2><p>Marrakech, Morocco</p><a href="tel:+212713467147">+212 713-467147</a><a href="https://wa.me/212713467147" rel="nofollow">WhatsApp</a>
<a href="{M}/contact" rel="nofollow">Contact form</a><a href="https://instagram.com/chahidvoyagesmaroc/" rel="nofollow">Instagram</a></div></div>
<p class="wrap legal">&copy; 2026 Chahid Voyages Maroc</p></footer><script src="/app.js" defer></script></body></html>"""
    f = OUT + path + "index.html"
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(out)


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}
