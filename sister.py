"""Builds the two sister guides in subfolders and adds the visitor links to every page."""
import glob, re
import core, pages, images
from core import *

ROOT = "https://voyagechahid-cmd.github.io"
TOURS = {"desert": ("/merzouga-desert-tours", "See private Merzouga tours"), "fes": ("/desert-tours-from-fes", "See desert tours from Fes"),
         "sahara": ("/sahara-desert-tours-from-marrakech", "See Sahara tours from Marrakech"), "driver": ("/morocco-private-driver", "Travel with a private driver"),
         "day": ("/day-trips-from-marrakech", "See day trips from Marrakech"), "all": ("/morocco-private-tours", "See all private tours"),
         "quote": ("/contact", "Ask for a free itinerary")}
CTA = {"khettara-desert-water-channels": "fes", "erfoud-fossils-buying-guide": "sahara", "desert-words-morocco": "sahara", "how-far-to-drive-in-a-day-morocco": "sahara",
       "flash-floods-sand-heat-morocco-roads": "driver", "tizi-n-tichka-pass-drive": "sahara", "moroccan-leather-babouches-buying": "all", "zellige-tile-guide-morocco": "all"}


def cta(kind):
    b = "".join('<a href="%s%s" title="%s" rel="nofollow">%s</a>' % (M, TOURS[k][0], TOURS[k][1], TOURS[k][1]) for k in (kind, "quote"))
    return '<div class="cta"><div><h2>Rather have it arranged?</h2><p>Chahid Voyages Maroc, the agency behind this guide, plans private trips from Marrakech.</p></div><div class="btns">' + b + "</div></div>"


CSS = """.cta{background:var(--night);color:#fff;border-radius:16px;padding:36px;margin:8px 0 56px;display:grid;grid-template-columns:1fr auto;gap:28px;align-items:center}
.cta h2{margin-bottom:.3em}.cta p{margin:0;max-width:32em}.btns{display:grid;gap:12px}.btns a{background:var(--sand);color:var(--night);text-decoration:none;font-weight:500;padding:12px 20px;border-radius:8px;text-align:center}.btns a:hover{background:#fff}
.checker select{font:inherit;width:100%;padding:12px;border-radius:8px;border:0;margin-bottom:14px;color:var(--ink);background:#fff}@media(max-width:760px){.cta{grid-template-columns:1fr;padding:28px 22px}}"""


def finish(folder, prefix, kind, theme="", swap=()):
    for f in glob.glob(folder + "/**/index.html", recursive=True):
        rel = f[len(folder):].strip("/")
        if not prefix and rel.startswith(("morocco-road-notes", "morocco-market-guide")):
            continue
        t = open(f, encoding="utf-8").read()
        slug = rel.split("/")[0]
        if prefix:
            t = re.sub(r"""(href|src)=(["'])/(?!style\.css|app\.js)""", lambda m: m[1] + "=" + m[2] + prefix + "/", t)
        for a, b in swap:
            t = t.replace(a, b)
        t = t.replace("</head>", "<style>" + CSS + theme + "</style></head>")
        if slug != "index.html":
            box = cta(CTA.get(slug, kind))
            t = t.replace("<section class='next'>", box + "<section class='next'>") if "class='next'" in t else t.replace("</article></div></main>", "</article>" + box + "</div></main>")
        open(f, "w", encoding="utf-8").write(t)


def site(slug, name, arts, title, desc, kw, hero, band, checks):
    base = ROOT + "/" + slug
    for m in (core, pages, images):
        for k, v in dict(SITE=base, NAME=name, ARTICLES=arts, OUT="dist/" + slug).items():
            setattr(m, k, v)
    os.makedirs("dist/" + slug + "/img")
    for i, a in enumerate(arts):
        pages.article(a, i)
    pages.about()
    cards = "".join(pages.card(a) for a in arts)
    body = hero + '<section class="wrap" id="guides"><h2>The guides</h2><div class="grid">' + cards + '</div></section><section class="wrap band">' + band.replace("{M}", M) + "</section>"
    graph = [ORG, {"@type": "WebSite", "@id": base + "/#website", "url": base + "/", "name": name, "publisher": {"@id": ORG["@id"]}, "inLanguage": "en"},
             {"@type": "CollectionPage", "@id": base + "/#page", "url": base + "/", "name": title, "isPartOf": {"@id": base + "/#website"},
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": base + "/" + a["slug"] + "/", "name": a["title"]} for i, a in enumerate(arts)]}}]
    core.page("/", title, desc, kw, body, graph)
    images.svg("icon.svg", "<rect width='64' height='64' rx='14' fill='%s'/><circle cx='32' cy='32' r='15' fill='%s'/>" % checks[1:], "0 0 64 64")
    return [("Merzouga Field Guide", name), ("Free desert notes", "Free travel notes"), ("Sun and moon data are calculated from standard astronomical formulas and are accurate to within a few minutes. Facts about history and geology come", checks[0] + " Other facts come")]
