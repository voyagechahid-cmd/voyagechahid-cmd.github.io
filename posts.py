"""Daily publisher. Reads posts/*.json and adds every article whose date has arrived.

Each article must pass the checks below, or the build stops and the live site stays as it is.
Run "python3 posts.py ping" after a deploy to tell Bing (IndexNow) about today's articles.
"""
import glob, html, json, re, sys, urllib.request
from datetime import date, datetime, timezone

import core, pages, sister, road1, market1
import road2, market2, images

HOST = "voyagechahid-cmd.github.io"
KEY = "8f3b1c6e9d2a47508b6e1f4c7a93d205"
FOLDER = {"merzouga": "", "road": "/morocco-road-notes", "market": "/morocco-market-guide"}
LISTS = {"merzouga": core.ARTICLES, "road": road1.ROAD, "market": market1.MARKET}
TODAY = datetime.now(timezone.utc).date().isoformat()


def check(a, seen):
    text = re.sub("<[^>]+>", " ", " ".join(s[2] for s in a["sections"]))
    body = " ".join(s[2] for s in a["sections"])
    problems = []
    if a["site"] not in FOLDER: problems.append("unknown site")
    if a["slug"] in seen or not re.fullmatch("[a-z0-9-]+", a["slug"]): problems.append("slug is repeated or not valid")
    if not 25 <= len(a["title"]) <= 65: problems.append("title should have 25 to 65 characters")
    if not 80 <= len(a["desc"]) <= 160: problems.append("description should have 80 to 160 characters")
    if len(a["sections"]) < 3 or len(a["faq"]) < 2: problems.append("needs 3 sections and 2 questions")
    if len(text.split()) < 170: problems.append("text is too short to be useful")
    if body.count("href='{M}/") != 1: problems.append("needs exactly 1 link in the text (the page adds 2 buttons)")
    if a["cta"] not in sister.TOURS: problems.append("unknown button")
    if problems:
        sys.exit("STOPPED at %s: %s" % (a["slug"], "; ".join(problems)))


def load():
    everything = [a for f in sorted(glob.glob("posts/*.json")) for a in json.load(open(f, encoding="utf-8"))]
    seen = {a["slug"] for group in (core.ARTICLES, road1.ROAD, road2.ROAD, market1.MARKET, market2.MARKET) for a in group if "date" not in a}
    for a in everything:
        check(a, seen)
        seen.add(a["slug"])
    return sorted((a for a in everything if a["date"] <= TODAY), key=lambda a: a["date"])


def picture(a):
    d = a["drawing"]
    size = min(170, int(1500 / max(len(d["big"]), 1)))
    line = "<text x='600' y='%d' font-size='%d' fill='%s' text-anchor='middle' font-weight='600'>%s</text>"
    images.svg(a["slug"] + ".svg", "<rect width='1200' height='800' fill='%s'/><path d='M0 640 Q300 520 620 620 T1200 580 V800 H0Z' fill='%s'/>" % (d["color"], d["accent"])
               + line % (370, size, "#fff", html.escape(d["big"])) + line % (470, 46, "#fff", html.escape(d["small"])))


plain_article = pages.article


def article(a, i):
    pages.DAY = a.get("date", core.DAY)
    if "drawing" in a:
        picture(a)
    plain_article(a, i)
    if "date" in a:
        f = pages.OUT + "/" + a["slug"] + "/index.html"
        d = date.fromisoformat(a["date"])
        t = open(f, encoding="utf-8").read().replace("28 December 2026", "%d %s" % (d.day, d.strftime("%B %Y")))
        open(f, "w", encoding="utf-8").write(t)
    pages.DAY = core.DAY


def ping():
    urls = ["https://" + HOST + FOLDER[a["site"]] + "/" + a["slug"] + "/" for a in load() if a["date"] == TODAY]
    if not urls:
        return print("Nothing new today")
    data = json.dumps({"host": HOST, "key": KEY, "urlList": urls}).encode()
    r = urllib.request.Request("https://api.indexnow.org/indexnow", data, {"Content-Type": "application/json; charset=utf-8"})
    print("IndexNow answered", urllib.request.urlopen(r, timeout=30).status, urls)


if __name__ == "__main__":
    ping()
else:
    pages.article = article
    for post in load():
        post.update(keywords=post["keywords"], img="/img/" + post["slug"] + ".svg", w=1200, h=800, imgtitle=post["alt"])
        sister.CTA[post["slug"]] = post["cta"]
        LISTS[post["site"]].insert(0, post)
