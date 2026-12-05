#!/usr/bin/env python3
"""Render the b849 amber-dark, map-bottom news edition (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (206, 150, 78)
PANEL = (250, 232, 196)
PANEL2 = (255, 242, 214)
INK = (42, 25, 8)
DARKAMBER = (146, 84, 10)
AMBER = (245, 176, 65)
AMBER2 = (255, 205, 110)
CREAM = (255, 240, 214)
MUTED = (214, 178, 128)
RED = (232, 84, 60)
TEAL = (84, 200, 190)
LINE = (120, 78, 30)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"]


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"] if bold else \
            ["DejaVuSans.ttf", "LiberationSans-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = d + n
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading, max_lines=99):
    x, y = xy
    for ln in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, num, fill=RED):
    draw.ellipse([x, y, x + 30, y + 30], fill=fill)
    f = font(17, True)
    t = str(num)
    draw.text((x + 15 - draw.textlength(t, font=f) / 2, y + 4), t, font=f, fill=(255, 255, 255))


def scene_strip(draw, box, kind):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 8, fill=(20, 12, 4), outline=LINE, width=1)
    gy = y1 - 10
    draw.line([x0 + 8, gy, x1 - 8, gy], fill=LINE, width=2)
    if kind == "mountain":
        draw.polygon([(x0 + 30, gy), (x0 + 95, y0 + 8), (x0 + 160, gy)], fill=(110, 70, 30))
        draw.polygon([(x0 + 120, gy), (x0 + 195, y0 + 16), (x0 + 270, gy)], fill=(140, 90, 38))
        draw.ellipse([x1 - 52, y0 + 8, x1 - 26, y0 + 34], fill=AMBER)
    elif kind == "chart":
        pts = [(x0 + 24, y0 + 14), (x0 + 90, y0 + 20), (x0 + 150, y0 + 30),
               (x0 + 215, y0 + 40), (x1 - 30, gy - 4)]
        draw.line(pts, fill=RED, width=4)
        for px, py in pts:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=AMBER2)
    elif kind == "ship":
        for i, sx in enumerate([x0 + 36, x0 + 140, x0 + 238]):
            draw.polygon([(sx, gy - 6), (sx + 74, gy - 6), (sx + 60, gy + 2), (sx + 12, gy + 2)], fill=(150, 96, 40))
            draw.rectangle([sx + 26, gy - 24, sx + 52, gy - 6], fill=AMBER)
            draw.polygon([(sx + 38, gy - 24), (sx + 30, y0 + 6), (sx + 48, y0 + 6)], fill=RED)
    draw.text((x0 + 10, y0 + 5), kind.upper(), font=font(10, True), fill=MUTED)


HEROES = [
    (1, "INDONESIA · PAPUA · OFFICIAL", "62 dead in Papua, 2 in Kendari",
     "Police said Friday 64 died in unrest mainly 1–2 Dec; 69 injured, 11,111 displaced. Wamena: 39 dead.",
     "Reuters · AP", "mountain"),
    (7, "UNITED STATES · JOBS · OFFICIAL", "US payrolls fall 6,000 in November",
     "Far below Reuters poll +90,000. Jobless 4.1% to 4.0% as workforce shrank; Oct revised +144,000.",
     "Reuters · BLS", "chart"),
    (5, "IRAN · HORMUZ · CLAIM", "IRGC claims 3 tankers hit mines",
     "Claim: 3 tankers burned, 2 north of Khasab, 1 near Musandam. Unverified; no names given.",
     "AP · Arab News — CLAIM", "ship"),
]

SCENES = [
    (2, "RUSSIA · NUCLEAR", "5 die at Sarov arms centre",
     "Thu-night blast revealed Fri; gunpowder self-detonated. Radiation normal.", "Reuters · AP"),
    (3, "UKRAINE · WAR", "Ukraine hits explosives plant",
     "Sverdlov plant, Dzerzhinsk, hit overnight; 2 industrial sites damaged.", "Reuters · UA General Staff"),
    (4, "GAZA · AID", "Camps called 'disaster zones'",
     "Winter committee Fri urged higher ground. 22,500 tents hit (Thu).", "Anadolu · ANTARA"),
    (6, "RUSSIA · UK/FRANCE", "Transcript row deepens",
     "Envoy Nigel Casey Fri: transcript fake. France summoned Russian official.", "Reuters · AP"),
    (8, "INDIA · RATES", "RBI hikes 50bp to 6.00%",
     "From 5.50% Fri, MPC 5-1. Oct inflation 6.09%, above 6% ceiling.", "RBI · Reuters"),
    (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "Near $51,100 Fri, lowest since Aug 2024. BTC ETFs lost $715.6m Thu.", "CoinDesk · Reuters"),
    (10, "TECH · OPENAI", "OpenAI revenue ~$50bn, flat",
     "WSJ: year to Nov flat 2 months, ~20% below Q4 target. Nvidia -4%.", "WSJ · Investopedia"),
    (11, "SOUTH KOREA · COURTS", "Yoon sentence cut to 23 years",
     "Seoul court Fri: 30 to 23 yrs, drone case. Kim 23 yrs, Yeo 10.", "Reuters · Yonhap"),
    (12, "NORTH KOREA · SUB", "Nuclear sub nears final stage",
     "S. Korean intel Fri: 8,700-ton exterior final stage; reactor unclear.", "Reuters · Yonhap"),
    (13, "SAUDI ARABIA · HOUTHI", "Houthi missile intercepted",
     "Toward Riyadh Fri, 2nd straight night. Four hurt was Thursday.", "Al Jazeera · SPA"),
]

ALSO = [
    "OECD lifts 2026 world growth to 3.2% - Reuters",
    "EU: China tyre duties 23.89-24.01% - Reuters",
    "Mercosur meets Montevideo, Milei-Lula row - Reuters",
    "Abby Choi ex-husband jailed for life - AP/BBC",
    "Ethiopia constitution effective 8 Dec - Abay Times",
    "Paris: ~40 nations, Russia shadow fleet - Reuters",
    "Estonia: could close Baltic to Russia - RND/DW",
    "Kyiv mourning; 700MW of 1,600MW - Reuters",
    "4 Syrian officers' bodies in Damascus - SANA",
    "Trump: Putin not expected at G20 - AP",
    "Bolton sentencing; 5y + $2.25m sought - Reuters",
    "Japan weighs 70tn yen ($439bn) defence - Reuters",
    "France backs Tesla EU approval - Reuters",
    "EU banks plan 500m+ euro defence funds - Reuters",
    "Tesla China assisted-driving upgrade - Reuters",
    "Kioxia US listing, 2.2tn yen buyback - Reuters",
    "AirAsia carbon fee RM2-RM15 - Reuters/AFP",
    "Sensex +429.57 to 83,796.94 - Hindu BL",
    "STOXX 600 -0.25% to 654.91 - Reuters",
]


CONTINENTS = [
    [(-165,68),(-140,70),(-120,72),(-100,70),(-85,69),(-80,62),(-65,50),(-70,42),(-75,38),(-80,32),(-81,26),(-85,20),(-90,15),(-83,9),(-92,15),(-97,17),(-105,20),(-110,24),(-117,33),(-123,40),(-124,48),(-132,56),(-152,60),(-165,62)],
    [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-67,-50),(-68,-55),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
    [(-17,15),(-10,5),(3,6),(9,4),(13,-12),(14,-26),(19,-34),(27,-33),(32,-28),(35,-20),(40,-10),(40,-2),(48,5),(51,10),(44,11),(40,15),(38,20),(35,24),(33,27),(32,31),(22,33),(11,34),(10,37),(0,36),(-6,35),(-10,31),(-17,21)],
    [(-9,37),(-9,43),(-2,44),(0,46),(-5,48),(0,50),(5,53),(8,55),(18,56),(21,60),(25,65),(30,70),(40,68),(45,60),(40,52),(30,46),(28,41),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(0,39),(-2,37)],
    [(30,46),(40,52),(45,60),(40,68),(60,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(162,60),(156,51),(142,50),(140,42),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(89,22),(86,20),(80,13),(77,8),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(43,12),(40,15),(38,21),(35,28),(36,36),(30,36),(28,41)],
    [(113,-22),(114,-28),(115,-34),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(149,-20),(146,-19),(143,-15),(142,-11),(141,-13),(140,-18),(136,-15),(132,-11),(126,-14),(122,-17),(118,-20)],
    [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(137,-7),(132,-4)],
    [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(1,52),(-1,51)],
    [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,42),(139,38),(136,35),(132,33)],
]

PINS = {1: (140, -4), 2: (47, 51), 3: (52, 59), 4: (31, 33), 5: (58, 26), 6: (30, 57),
        7: (-98, 39), 8: (78, 21), 9: (-38, 16), 10: (-122, 38), 11: (124, 34),
        12: (129, 41), 13: (45, 23)}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 10, fill=(18, 10, 3), outline=AMBER, width=2)
    draw.text((x0 + 14, y0 + 8), "WHERE IT HAPPENED — MAP PINS 1–13", font=font(15, True), fill=AMBER2)
    mx0, my0, mx1, my1 = x0 + 16, y0 + 34, x1 - 16, y1 - 12

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (72 - lat) / 128 * (my1 - my0))

    for cont in CONTINENTS:
        draw.polygon([proj(lon, lat) for lon, lat in cont], fill=(96, 60, 24), outline=(170, 116, 44))
    for num, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        draw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=(255, 255, 255), width=2)
        f = font(12, True)
        t = str(num)
        draw.text((px - draw.textlength(t, font=f) / 2, py - 7), t, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 88], fill=(58, 34, 8))
    d.text((18, 10), "FRIDAY 4 DECEMBER 2026", font=font(40, True), fill=AMBER2)
    d.text((20, 58), "32 stories · 13 mapped scenes · every number sourced", font=font(16, True), fill=CREAM)
    d.text((W - 238, 16), "WORLD IN", font=font(26, True), fill=CREAM)
    d.text((W - 238, 46), "ONE PAGE", font=font(26, True), fill=AMBER)

    for i, (num, kick, head, body, src, kind) in enumerate(HEROES):
        x = 14 + i * 336
        d.rounded_rectangle([x, 98, x + 324, 306], 10, fill=PANEL2, outline=AMBER, width=2)
        badge(d, x + 12, 110, num)
        d.text((x + 50, 114), kick, font=font(13, True), fill=DARKAMBER)
        y = text_block(d, (x + 14, 146), head, font(25, True), INK, 296, 29, 2)
        text_block(d, (x + 14, 200), body, font(13.5), INK, 296, 17, 3)
        scene_strip(d, [x + 14, 254, x + 310, 286], kind)
        d.text((x + 14, 290), src, font=font(11, True), fill=DARKAMBER)

    for i, (num, kick, head, body, src) in enumerate(SCENES):
        col, row = i % 5, i // 5
        x, y = 14 + col * 202, 316 + row * 158
        d.rounded_rectangle([x, y, x + 194, y + 148], 9, fill=PANEL, outline=LINE, width=1)
        badge(d, x + 8, y + 8, num, fill=(176, 96, 20) if num % 2 else RED)
        d.text((x + 44, y + 13), kick, font=font(10, True), fill=DARKAMBER)
        yy = text_block(d, (x + 10, y + 44), head, font(16, True), INK, 176, 19, 2)
        text_block(d, (x + 10, y + 82), body, font(11), INK, 176, 13.5, 3)
        d.text((x + 10, y + 128), src, font=font(9.5, True), fill=DARKAMBER)

    d.rounded_rectangle([14, 638, 1010, 744], 10, fill=(36, 21, 8), outline=LINE, width=1)
    d.text((26, 644), "ALSO FRIDAY — 19 MORE STORIES (14–32)", font=font(15, True), fill=AMBER2)
    for i, item in enumerate(ALSO):
        col, row = i % 3, i // 3
        x, y = 26 + col * 332, 666 + row * 11.5
        d.text((x, y), f"{14 + i}. {item}", font=font(10.5), fill=CREAM)

    draw_map(d, [14, 750, 1010, 946])

    d.rounded_rectangle([14, 954, 1010, 1012], 8, fill=(58, 34, 8), outline=AMBER, width=1)
    d.text((24, 960), "DATE CHECK — Thu 3 Dec, NOT Friday news: González back in Venezuela · Carney: Canada to miss 2030 target · Kyiv mall attack killed 4",
           font=font(12, True), fill=AMBER2)
    d.text((24, 978), "Also Thu 3 Dec: 1-tanker Hormuz claim · Riyadh debris hurt 4 · Gaza 22,500-tent figure · UBS 3,302 billionaires, $19.7tn · Europa Clipper flyby",
           font=font(12), fill=CREAM)
    d.text((24, 995), "TICKER Fri snapshot: Brent ~$93 · Gold ~$3,735/oz · BTC ~$51,100 · Sensex 83,796.94 · STOXX 600 654.91 · Hormuz = CLAIM, unverified",
           font=font(12, True), fill=TEAL)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
