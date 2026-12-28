import math

OUT = "dist"


def svg(name, inner, box="0 0 1200 800"):
    open(OUT + "/img/" + name, "w").write("<svg xmlns='http://www.w3.org/2000/svg' viewBox='" + box + "' font-family='Jost,Arial,sans-serif'>" + inner + "</svg>")


def lit(f, r, x, y):
    """Lit part of the moon. f is the phase from 0 to 1."""
    k = r * math.cos(2 * math.pi * f)
    outer = 1 if f <= .5 else 0
    inner = (0 if k > 0 else 1) if f <= .5 else (1 if k > 0 else 0)
    return "<path d='M%s %s A%s %s 0 0 %d %s %s A%.1f %s 0 0 %d %s %s'/>" % (x, y - r, r, r, outer, x, y + r, abs(k), r, inner, x, y - r)


def images():
    names = ["New", "Waxing crescent", "First quarter", "Waxing gibbous", "Full", "Waning gibbous", "Last quarter", "Waning crescent"]
    s = "<rect width='1200' height='800' fill='#0f2f3a'/>"
    for i, n in enumerate(names):
        x, y = 180 + 280 * (i % 4), 250 + 310 * (i // 4)
        s += "<circle cx='%d' cy='%d' r='88' fill='#24505e'/><g fill='#fbe3bd'>%s</g><text x='%d' y='%d' fill='#fff' font-size='30' text-anchor='middle'>%s</text>" % (x, y, lit(i / 8, 88, x, y), x, y + 138, n)
    svg("moon.svg", s + "<text x='600' y='100' fill='#fbe3bd' font-size='42' text-anchor='middle'>Darkest nights: around the new moon</text>")
    s = ("<rect width='1200' height='800' fill='#d5e6e8'/><path d='M0 170 L1000 590 H1200 V800 H0Z' fill='#d58a4e'/><path d='M0 440 Q420 570 1200 720 V800 H0Z' fill='#3f8296'/>"
         "<path d='M50 520 L1010 594' stroke='#0f2f3a' stroke-width='30'/><path d='M50 527 L1010 601' stroke='#8fd0de' stroke-width='12'/>")
    for x in (150, 310, 470, 630, 790):
        g, t = 170 + x * .42, 520 + (x - 50) * .077
        s += "<path d='M%d %.0f L%d %.0f Q%d %.0f %d %.0fZ' fill='#a85c2c'/><path d='M%d %.0f V%.0f' stroke='#0f2f3a' stroke-width='16'/>" % (x - 50, g - 21, x + 50, g + 21, x, g - 75, x - 50, g - 21, x, g - 36, t)
    s += "".join("<path d='M%d 592 v-130' stroke='#7c4a2b' stroke-width='12'/><path d='M%d 462 q-45 -35 -70 12 m70 -12 q45 -35 70 12 m-70 -12 q-15 -55 -50 -55 m50 55 q15 -55 50 -55' stroke='#2f6b45' stroke-width='13' fill='none'/>" % (x, x) for x in (1035, 1120))
    svg("khettara.svg", s + "<g fill='#0f2f3a' font-size='36'><text x='420' y='150'>Shafts for air and cleaning</text><text x='960' y='375'>Oasis fields</text></g><g fill='#fff' font-size='36'><text x='60' y='690'>Groundwater</text><text x='440' y='690'>Tunnel slopes gently down</text></g>")
    s = "<rect width='1200' height='800' fill='#26292c'/><g fill='#e9dfcf' stroke='#26292c' stroke-width='6'><path d='M210 180 L280 600 Q210 640 140 600Z'/>"
    s += "".join("<path d='M%.0f %d Q210 %d %.0f %d' fill='none'/>" % (210 - (y - 180) / 6, y, y + 24, 210 + (y - 180) / 6, y) for y in range(260, 600, 48)) + "</g>"
    pts = [(600 + (22 * 1.165 ** (t / 4)) * math.cos(t / 4), 410 + (22 * 1.165 ** (t / 4)) * math.sin(t / 4)) for t in range(0, 59)]
    s += "<circle cx='600' cy='410' r='172' fill='#e9dfcf'/><polyline points='%s' fill='none' stroke='#26292c' stroke-width='9'/>" % " ".join("%.0f,%.0f" % p for p in pts)
    s += "<g fill='#e9dfcf' stroke='#26292c' stroke-width='6'><path d='M850 330 Q990 120 1130 330 Q990 380 850 330Z'/><circle cx='930' cy='285' r='17'/><circle cx='1050' cy='285' r='17'/>"
    s += "".join("<path d='M%d %d Q990 %d %d %d L%d %d Q990 %d %d %dZ'/>" % (870 + i * 7, 352 + i * 27, 392 + i * 27, 1110 - i * 7, 352 + i * 27, 1106 - i * 7, 377 + i * 27, 417 + i * 27, 874 + i * 7, 377 + i * 27) for i in range(7))
    s += "<path d='M922 545 Q990 580 1058 545 Q1040 640 990 645 Q940 640 922 545Z'/><path d='M966 345 L974 610 H1006 L1014 345Z'/></g>"
    svg("fossils.svg", s + "<g fill='#fff' font-size='40' text-anchor='middle'><text x='210' y='720'>Orthoceras</text><text x='600' y='720'>Ammonite</text><text x='990' y='720'>Trilobite</text></g>")
    svg("icon.svg", "<rect width='64' height='64' rx='14' fill='#0f2f3a'/><circle cx='42' cy='24' r='10' fill='#fbe3bd'/><path d='M4 52 Q24 24 40 40 T60 52Z' fill='#e07a3a'/>", "0 0 64 64")
