import market1, market2, road1, road2
from drawings import market_images, road_images
from sister import *
from tools import MARKET_TOOL, ROAD_TOOL

ROAD = road1.ROAD + road2.ROAD
MARKET = market1.MARKET + market2.MARKET

finish("dist", "", "desert")
sw = site("morocco-road-notes", "Morocco Road Notes", ROAD, "Morocco Road Notes: Driving from Marrakech to the Sahara",
          "Free driving notes for southern Morocco, with a planner that shows whether you will arrive before dark.", "driving in morocco, morocco road trip, marrakech to sahara drive", ROAD_TOOL,
          """<div><h2>Prefer the passenger seat?</h2><p><a href="{M}/" title="Chahid Voyages Maroc">Chahid Voyages Maroc</a> publishes these notes and also does the driving. You can <a href="{M}/morocco-private-driver" title="Private driver in Morocco">book a car with a private driver</a>, or join the road south on one of its <a href="{M}/sahara-desert-tours-from-marrakech" title="Sahara tours from Marrakech">Sahara tours from Marrakech</a>.</p></div>""",
          ("Distances and driving times are rounded estimates for normal conditions.", "#23272b", "#f2c230"))
road_images()
finish("dist/morocco-road-notes", "/morocco-road-notes", "driver", ":root{--night:#23272b;--dune:#8a5a00;--sand:#f2c230;--sky:#f1f2ef;--soft:#575e62}.hero:after{display:none}.hero{border-bottom:10px dashed #f2c230}.checker{background:#32383d}",
       sw + [("#checker'>Sun &amp; moon", "#planner'>Drive planner")])
sw = site("morocco-market-guide", "Morocco Market Guide", MARKET, "Morocco Market Guide: Food, Spices and Craft to Buy Well",
          "Free guides to Moroccan markets: seasonal fruit, mint tea, saffron, argan oil, zellige and leather, with a month-by-month picker.", "moroccan souk guide, what to buy in morocco, moroccan food and craft", MARKET_TOOL,
          """<div><h2>See where it is made</h2><p><a href="{M}/" title="Chahid Voyages Maroc">Chahid Voyages Maroc</a> publishes this guide and runs private trips. Its <a href="{M}/day-trips-from-marrakech" title="Day trips from Marrakech">day trips from Marrakech</a> are the easy way to start, and its <a href="{M}/morocco-private-tours" title="Private tours of Morocco">longer private tours</a> link the craft cities.</p></div>""",
          ("Seasons are typical months and shift with the weather.", "#1f3d2f", "#d9b64a"))
market_images()
finish("dist/morocco-market-guide", "/morocco-market-guide", "day", ":root{--night:#1f3d2f;--dune:#a02c55;--sand:#f3e3b0;--sky:#f3f7f2;--soft:#4f6157}.hero:after{background:linear-gradient(90deg,rgba(20,44,33,.9),rgba(20,44,33,.3))}.card,.checker,.cta,.band{border-radius:4px}",
       sw + [("#checker'>Sun &amp; moon", "#season'>In season")])
urls = [ROOT + f[4:-10] for f in sorted(glob.glob("dist/**/index.html", recursive=True))]
open("dist/sitemap.xml", "w").write("<?xml version='1.0' encoding='UTF-8'?><urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>" + "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (u, DAY) for u in urls) + "</urlset>")
