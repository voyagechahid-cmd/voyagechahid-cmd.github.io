"""Adds real photographs (with author credit), key points, extra sections and questions from extra/*.json."""
import glob, html, json, os, re, shutil, sys, time, urllib.parse, urllib.request

import market1, market2, pages, posts, road1, road2

API = "https://commons.wikimedia.org/w/api.php?format=json&action=query&prop=imageinfo&iiprop=url|size|extmetadata&iiextmetadatafilter=LicenseShortName|Artist"
AGENT = {"User-Agent": "ChahidVoyagesGuides/1.0 (https://voyagechahid-cmd.github.io/about/)"}
CSS = """<style>.key{background:var(--sky);border-radius:12px;padding:22px 26px;margin:0 0 40px}.key h2{font-size:1.2rem;margin:0 0 10px}.key ul{margin:0;padding-left:1.2em}.key li{margin:6px 0}
.text figure{margin:0 0 44px}.text figure img{max-height:440px}figure img{object-position:50% 35%}figcaption a{color:inherit}</style></head>"""
os.makedirs("photos", exist_ok=True)


def get(url):
    for wait in (0, 5, 20):
        time.sleep(wait)
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60).read()
        except Exception as e:
            error = e
    sys.exit("STOPPED: could not download %s (%s)" % (url, error))


def photo(title, name):
    """Downloads a Wikimedia Commons photo once, in two sizes, and returns its details."""
    info = "photos/" + name + ".json"
    if not os.path.exists(info):
        out = {}
        for size, end in ((1280, ""), (500, "-s")):
            data = json.loads(get(API + "&iiurlwidth=%d&titles=%s" % (size, urllib.parse.quote("File:" + title))))
            i = list(data["query"]["pages"].values())[0]["imageinfo"][0]
            open("photos/" + name + end + ".jpg", "wb").write(get(i["thumburl"]))
            if not end:
                who = " ".join(html.unescape(re.sub("<[^>]+>", " ", i["extmetadata"].get("Artist", {}).get("value", "Unknown"))).split())
                out = {"w": i["thumbwidth"], "h": i["thumbheight"], "who": who[:60], "page": i["descriptionurl"], "license": i["extmetadata"]["LicenseShortName"]["value"]}
            time.sleep(1)
        json.dump(out, open(info, "w"))
    return json.load(open(info))


def credit(p):
    return " Photo: <a href='%s' rel='nofollow'>%s</a>, %s, via Wikimedia Commons." % (html.escape(p["page"], True), html.escape(p["who"]), p["license"])


EXTRA = {}
for f in sorted(glob.glob("extra/*.json")):
    EXTRA.update(json.load(open(f, encoding="utf-8")))

for a in pages.ARTICLES + road1.ROAD + road2.ROAD + market1.MARKET + market2.MARKET:
    x = EXTRA.get(a["slug"])
    if not x:
        sys.exit("STOPPED at %s: no photo and extra text in extra/" % a["slug"])
    a["extra"], a["old"] = x, a["img"]
    a.pop("drawing", None)
    if "p" in x:
        i = photo(x["p"][0], a["slug"])
        a.update(img="/img/" + a["slug"] + ".jpg", w=i["w"], h=i["h"], alt=x["p"][1], imgtitle=x["p"][1], credit=credit(i))
    a["sections"] = [tuple(s) for s in a["sections"]] + [tuple(s) for s in x["add"]]
    a["faq"] = [tuple(q) for q in a["faq"]] + [tuple(q) for q in x["faq"]]
    words = len(re.sub("<[^>]+>", " ", " ".join(s[2] for s in a["sections"]) + " ".join(q[1] for q in a["faq"]) + " ".join(x["key"])).split())
    if len(a["faq"]) < 6 or words < 350 or not a["img"].endswith(".jpg"):
        sys.exit("STOPPED at %s: %d questions, %d words, image %s" % (a["slug"], len(a["faq"]), words, a["img"]))

plain_article, plain_card = pages.article, pages.card


def figure(src, alt, w, h, note):
    return "<figure><img src=\"%s\" alt=\"%s\" title=\"%s\" width=\"%s\" height=\"%s\" loading=\"lazy\"><figcaption>%s.%s</figcaption></figure>" % (src, html.escape(alt), html.escape(alt), w, h, html.escape(alt), note)


def article(a, i):
    x, slug, out = a["extra"], a["slug"], pages.OUT + "/img/"
    plain_article(a, i)
    f = pages.OUT + "/" + slug + "/index.html"
    t = open(f, encoding="utf-8").read().replace("</head>", CSS, 1)
    if "credit" in a:
        for end in ("", "-s"):
            shutil.copy("photos/" + slug + end + ".jpg", out)
        t = t.replace("</figcaption>", "." + a["credit"] + "</figcaption>", 1)
    t = t.replace('<div class="text">', '<div class="text"><div class="key"><h2>In short</h2><ul>' + "".join("<li>%s</li>" % k for k in x["key"]) + "</ul></div>", 1)
    if "p2" in x:
        p = photo(x["p2"][0], slug + "-2")
        shutil.copy("photos/" + slug + "-2.jpg", out)
        t = t.replace("<section id='%s'>" % a["sections"][2][0], figure("/img/" + slug + "-2.jpg", x["p2"][1], p["w"], p["h"], credit(p)) + "<section id='%s'>" % a["sections"][2][0], 1)
    if x.get("diagram"):
        t = t.replace("<section id='%s'>" % a["sections"][1][0], figure(a["old"], x["diagram"], 1200, 800, "") + "<section id='%s'>" % a["sections"][1][0], 1)
    open(f, "w", encoding="utf-8").write(t)


def card(a):
    return plain_card(a).replace('src="/img/%s.jpg"' % a["slug"], 'src="/img/%s-s.jpg"' % a["slug"])


pages.article, pages.card = article, card
