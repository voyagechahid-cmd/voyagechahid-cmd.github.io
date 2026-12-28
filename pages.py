from core import *


def card(a):
    return f"""<article class="card"><a href="/{a['slug']}/" title="{E(a['title'])}"><img src="{a['img']}" alt="{E(a['alt'])}" title="{E(a['imgtitle'])}" width="{a['w']}" height="{a['h']}" loading="lazy">
<div><p class="tag">{a['tag']}</p><h3>{E(a['card'])}</h3><p>{E(a['desc'])}</p><span class="more">Read the guide</span></div></a></article>"""


def article(a, i):
    url = SITE + "/" + a["slug"] + "/"
    secs = [(s, h, t.replace("{M}", M).replace("[[SUNTABLE]]", suntable())) for s, h, t in a["sections"]]
    toc = "".join("<li><a href='#%s'>%s</a></li>" % (s, E(h)) for s, h, _ in secs) + "<li><a href='#faq'>Questions</a></li>"
    body = f"""<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/#guides">Guides</a> / {E(a['card'])}</nav>
<article class="post"><h1>{E(a['title'])}</h1><p class="lead">{E(a['intro'])}</p>
<p class="meta">By <a href="/about/">Chahid Voyages Maroc</a>, <time datetime="{DAY}">28 December 2026</time></p>
<figure><img src="{a['img']}" alt="{E(a['alt'])}" title="{E(a['imgtitle'])}" width="{a['w']}" height="{a['h']}"><figcaption>{E(a['imgtitle'])}</figcaption></figure>
<div class="cols2"><aside><h2>In this guide</h2><ul>{toc}</ul></aside><div class="text">"""
    body += "".join(f"<section id='{s}'><h2>{E(h)}</h2>{t}</section>" for s, h, t in secs)
    body += "<section id='faq'><h2>Questions</h2>" + "".join(f"<details><summary>{E(q)}</summary><p>{E(r)}</p></details>" for q, r in a["faq"]) + "</section>"
    nxt = [ARTICLES[(i + 1) % len(ARTICLES)], ARTICLES[(i + 2) % len(ARTICLES)], ARTICLES[(i + 3) % len(ARTICLES)]]
    body += "</div></div></article><section class='next'><h2>Keep reading</h2><div class='grid'>" + "".join(card(n) for n in nxt) + "</div></section></div>"
    img = {"@type": "ImageObject", "url": absu(a["img"]), "width": a["w"], "height": a["h"], "caption": a["alt"], "name": a["imgtitle"]}
    graph = [ORG, {"@type": "BlogPosting", "@id": url + "#article", "headline": a["title"], "description": a["desc"], "keywords": a["keywords"],
             "image": img, "datePublished": DAY, "dateModified": DAY, "inLanguage": "en", "mainEntityOfPage": url, "author": {"@id": ORG["@id"]},
             "publisher": {"@id": ORG["@id"]}, "articleSection": [h for _, h, _ in secs],
             "hasPart": [{"@type": "WebPageElement", "@id": url + "#" + s, "url": url + "#" + s, "name": h, "cssSelector": "#" + s} for s, h, _ in secs]},
             {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]},
             crumbs([("Home", "/"), (a["title"], "/" + a["slug"] + "/")])]
    page("/" + a["slug"] + "/", a["title"], a["desc"], a["keywords"], body, graph, absu(a["img"]) if a["img"].endswith("jpg") else SHARE, "article")


def home():
    a, b = sun(date(2026, 12, 28))
    body = f"""<section class="hero"><img src="{SHARE}" alt="Travellers watching the sunset from a dune crest near Merzouga" title="Sunset over Erg Chebbi" width="1600" height="1200" fetchpriority="high">
<div class="wrap herogrid"><div><h1>Know the desert before you reach it</h1><p>Six short guides to Merzouga and the Tafilalet, written by a Marrakech agency that travels there. Start with the light on your date.</p></div>
<form id="checker" class="checker"><h2>Sun and moon at Merzouga</h2><label for="d">Your date</label><input id="d" type="date" value="2026-12-28" required>
<dl><div><dt>Sunrise</dt><dd id="rise">{hm(a)}</dd></div><div><dt>Sunset</dt><dd id="set">{hm(b)}</dd></div></dl>
<div class="moonrow"><svg id="moon" viewBox="-50 -50 100 100" width="56" height="56" aria-hidden="true"><circle r="46" fill="#24505e"/><path id="lit" fill="#fbe3bd" d=""/></svg><p id="phase" aria-live="polite">Choose a date to see the moon.</p></div>
<p class="small">Morocco time (GMT), flat horizon.</p></form></div></section>
<section class="wrap" id="guides"><h2>The guides</h2><div class="grid">{"".join(card(x) for x in ARTICLES)}</div></section>
<section class="wrap band"><div><h2>Want someone to drive?</h2><p>This guide is free and complete on its own. If you would rather have the trip arranged, <a href="{M}/" title="Chahid Voyages Maroc">Chahid Voyages Maroc</a> runs private trips with its own drivers. You can compare its <a href="{M}/merzouga-desert-tours" title="Merzouga desert tours">Merzouga desert tours</a> or see the <a href="{M}/desert-tours-from-fes" title="Desert tours from Fes">routes that start in Fes</a>.</p></div></section>"""
    graph = [ORG, {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "publisher": {"@id": ORG["@id"]}, "inLanguage": "en"},
             {"@type": "CollectionPage", "@id": SITE + "/#page", "url": SITE + "/", "name": NAME, "isPartOf": {"@id": SITE + "/#website"},
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + "/" + x["slug"] + "/", "name": x["title"]} for i, x in enumerate(ARTICLES)]}}]
    page("/", "Merzouga Field Guide: Light, Stars, Dunes and Fossils", "Free guides to Merzouga and Erg Chebbi, with a sunrise, sunset and moon checker for your travel date in Morocco time.",
         "merzouga guide, erg chebbi, merzouga sunset, sahara stargazing, erfoud fossils", body, graph)


def about():
    body = f"""<div class="wrap"><article class="post"><h1>About this guide</h1><p class="lead">The Merzouga Field Guide is published by Chahid Voyages Maroc, a travel agency based in Marrakech.</p>
<div class="text"><section><h2>Who is behind it</h2><p>We arrange private trips across Morocco, so we have a commercial interest and prefer to say so. The guides are free, and you do not need to book anything to use them. You can read more <a href="{M}/about" title="About Chahid Voyages Maroc">about the agency</a> on its main website.</p></section>
<section><h2>How we check things</h2><p>Sun and moon data are calculated from standard astronomical formulas and are accurate to within a few minutes. Facts about history and geology come from published sources, and we say so where sources disagree.</p></section>
<section><h2>Privacy</h2><p>This site sets no cookies and has no forms that send data. Fonts load from Google, and some photographs load from our main website. The site is hosted on GitHub Pages, which keeps its own server logs.</p></section>
<section><h2>Corrections</h2><p>If something is wrong or out of date, call or message <a href="tel:+212713467147">+212 713-467147</a>.</p></section></div></article></div>"""
    page("/about/", "About the Merzouga Field Guide", "Who publishes the Merzouga Field Guide, how the information is checked, and how to send a correction.", "about, merzouga field guide, chahid voyages maroc", body,
         [ORG, {"@type": "AboutPage", "url": SITE + "/about/", "name": "About the Merzouga Field Guide", "publisher": {"@id": ORG["@id"]}}, crumbs([("Home", "/"), ("About", "/about/")])])
