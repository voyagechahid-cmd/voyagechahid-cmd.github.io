import posts
import enrich
import shutil
from images import images
from pages import *

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + "/img")
for f in ("style.css", "app.js"):
    shutil.copy(f, OUT)
images()
home()
about()
for i, a in enumerate(ARTICLES):
    article(a, i)
urls = ["/"] + ["/" + a["slug"] + "/" for a in ARTICLES] + ["/about/"]
open(OUT + "/sitemap.xml", "w").write("<?xml version='1.0' encoding='UTF-8'?><urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>" + "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (SITE + u, DAY) for u in urls) + "</urlset>")
open(OUT + "/robots.txt", "w").write("User-agent: *\nAllow: /\nSitemap: " + SITE + "/sitemap.xml\n")
shutil.copytree("static", OUT, dirs_exist_ok=True)


import more
