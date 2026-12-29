import math
import images


def draw(name, bg, inner):
    images.svg(name, "<rect width='1200' height='800' fill='%s'/>" % bg + inner)


def text(x, y, s, size, fill="#fff", anchor="middle"):
    return "<text x='%s' y='%s' font-size='%s' fill='%s' text-anchor='%s' font-weight='600'>%s</text>" % (x, y, size, fill, anchor, s)


def road_images():
    for f, col, big, small in (("day", "#1d5b8f", "5 hours", "at the wheel, home before dark"), ("fuel", "#1f6b45", "&#189; tank", "is the time to fill up"),
                               ("flood", "#9c2f23", "Wait", "if you cannot see the road, do not cross"), ("bends", "#8a5a00", "90 min", "then stop and stretch")):
        draw(f + ".svg", "#d9dcd6", "<path d='M560 560h80v240h-80z' fill='#7b8084'/><rect x='110' y='170' width='980' height='420' rx='36' fill='%s'/><rect x='132' y='192' width='936' height='376' rx='22' fill='none' stroke='#fff' stroke-width='10'/>" % col
             + text(600, 400, big, 170) + text(600, 505, small, 46))
    draw("limits.svg", "#d9dcd6", "".join("<circle cx='%d' cy='370' r='150' fill='#fff' stroke='#c2271d' stroke-width='38'/>" % x + text(x, 412, n, 118, "#23272b") + text(x, 640, l, 46, "#23272b")
                                          for x, n, l in ((220, 60, "Towns"), (600, 100, "Open road"), (980, 120, "Motorway"))))
    p = [(0, 466), (38, 690), (70, 1350), (105, 2260), (125, 1850), (150, 1650), (183, 1300), (205, 1160)]
    q = ["%.0f %.0f" % (80 + k * 5.07, 700 - h * .22) for k, h in p]
    draw("pass.svg", "#23272b", "<path d='M80 700 L" + " L".join(q) + " L1120 700Z' fill='#f2c230'/>" + text(612, 170, "Tizi n&#39;Tichka, 2,260 m", 48) + text(80, 760, "Marrakech", 40, anchor="start") + text(1120, 760, "Ouarzazate", 40, anchor="end"))


def market_images():
    rows = [("Citrus", "11,12,1,2,3", "#e08a1e"), ("Strawberries", "2,3,4", "#c23a4b"), ("Cherries", "5,6", "#8e1f3f"), ("Figs", "6,7,8,9", "#6b4a86"), ("Dates", "9,10,11", "#8a5a2b"), ("Saffron", "10,11", "#d2452a")]
    s = "".join(text(385 + 66 * i, 130, m, 34, "#1f3d2f") for i, m in enumerate("JFMAMJJASOND"))
    for r, (n, ms, c) in enumerate(rows):
        y = 180 + r * 92
        s += text(60, y + 45, n, 40, "#1f3d2f", "start")
        s += "".join("<rect x='%d' y='%d' width='58' height='64' rx='8' fill='%s'/>" % (356 + 66 * i, y, c if str(i + 1) in ms.split(",") else "#dfe8df") for i in range(12))
    draw("season.svg", "#f3f7f2", s)
    draw("tea.svg", "#1f3d2f", "".join("<path d='M%d 250 h200 l-28 340 h-144z' fill='#e9f1ea' opacity='.35'/><path d='M%d 330 h186 l-22 245 h-142z' fill='%s'/><ellipse cx='%d' cy='330' rx='93' ry='16' fill='#f3e3b0'/>" % (x - 100, x - 93, c, x) + text(x, 690, l, 44)
                                       for x, c, l in ((240, "#d9b64a", "First"), (600, "#c2932f", "Second"), (960, "#9c6a1e", "Third"))))
    draw("argan.svg", "#f3e9dc", "".join("<path d='M%d 150 h80 v90 q70 40 70 120 v250 h-220 v-250 q0 -80 70 -120z' fill='%s'/><rect x='%d' y='400' width='220' height='110' fill='#fff'/>" % (x - 40, c, x - 110) + text(x, 470, a, 40, "#3a2a1a") + text(x, 700, b, 40, "#3a2a1a")
                                         for x, c, a, b in ((340, "#a8651c", "Culinary", "Roasted, amber, nutty"), (860, "#ecd48a", "Cosmetic", "Raw, pale, no scent"))))
    s = ""
    for i in range(7):
        for j in range(5):
            x, y = i * 200, j * 200
            pts = " ".join("%.0f,%.0f" % (x + (96 if k % 2 == 0 else 73.5) * math.cos(k * math.pi / 8), y + (96 if k % 2 == 0 else 73.5) * math.sin(k * math.pi / 8)) for k in range(16))
            s += "<polygon points='%s' fill='%s'/><circle cx='%d' cy='%d' r='34' fill='#f6f3e8'/><rect x='%d' y='%d' width='60' height='60' transform='rotate(45 %d %d)' fill='#c9962c'/>" % (pts, "#1f6b52" if (i + j) % 2 else "#1d4f8f", x, y, x + 70, y + 70, x + 100, y + 100)
    draw("zellige.svg", "#f6f3e8", s)
