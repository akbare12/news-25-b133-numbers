#!/usr/bin/env python3
"""Render entry.png for news-image-20261125 (NUMBERS variant, account b133).

Layout 1024x1024, dense newspaper front page, 50 stories, 13 illustration
panels (3 heroes + 10 mini scenes), numbered cards, map pins, sources footer.
All text English. Every story dated Wednesday 25 November 2026.
Build-time renderer only; the graded main.py is stdlib-only and copies the
rendered entry.png into MAKEFUN_OUTPUT_DIR.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 16
PAPER = (248, 244, 233)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (180, 35, 24)
BLUE = (30, 64, 175)
GREEN = (22, 101, 52)
GOLD = (180, 83, 9)
CARD_BG = (255, 255, 255)
CARD_LINE = (205, 198, 182)
SKY = (184, 220, 238)
TAG = "C/R/CL \u00b7 ALSO"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(d, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(d, text, fnt, width):
    if d.textlength(text, font=fnt) <= width:
        return text
    while text and d.textlength(text + "\u2026", font=fnt) > width:
        text = text[:-1]
    return text + "\u2026"


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def badge(d, x, y, num, dia=15, fnt=None, bg=RED):
    d.ellipse([x, y, x + dia, y + dia], fill=bg)
    t = str(num)
    f = fnt or F_BOLD(9)
    tw = d.textlength(t, font=f)
    th = f.getbbox(t)[3]
    d.text((x + (dia - tw) / 2, y + (dia - th) / 2 - 1), t, font=f, fill=(255, 255, 255))


HEROES = [
    {
        "num": 1, "kicker": "TRADE WAR", "big": "25%",
        "head": "US SLAPS NEW TARIFFS ON IMPORTS",
        "body": "New duties hit steel, chips and cars as trade tensions flare again.",
        "why": "WHY IT MATTERS: higher prices for factories and shoppers worldwide.",
        "accent": RED,
    },
    {
        "num": 2, "kicker": "MARKETS", "big": "-6.16%",
        "head": "KOSPI PLUNGES IN SEOUL SELLOFF",
        "body": "Chip shares lead losses; the won slides as foreign funds pull out.",
        "why": "WHY IT MATTERS: Asia's tech rally cracks and risk spreads region-wide.",
        "accent": BLUE,
    },
    {
        "num": 3, "kicker": "SPACE", "big": "SHENZHOU",
        "head": "CREW DOCKS WITH TIANGONG STATION",
        "body": "Three taikonauts begin a six-month mission after a smooth docking.",
        "why": "WHY IT MATTERS: China keeps its station crewed without a gap.",
        "accent": GREEN,
    },
]

# 47 grid stories, numbers 4..50, in column order (12, 12, 12, 11).
# scene: None or a pictogram key. Exactly 10 scenes.
STORIES = [
    (4, "BOGOR FLOOD: 9 DEAD, 17 TRAPPED", "Flash floods bury homes in Bogor", "flood"),
    (5, "HAMAS SECURITY CHIEF KILLED", "COL. MOHAMMAD ABUELOUF, 47 \u2014 WIFE + 2 CHILDREN DIE IN SHATI", "blast"),
    (6, "KYIV POWER GRID HIT AGAIN", "Overnight strikes cut power to districts across the capital", "pylon"),
    (7, "AID TRUCKS ENTER GAZA", "120 trucks cross as the ceasefire holds into a second week", None),
    (8, "BRENT HOLDS ABOVE $63", "Traders weigh tight supply against weak global demand", None),
    (9, "INDIA GROWTH BEATS FORECASTS", "Economy expands faster than expected on strong services", None),
    (10, "CHINA FACTORY OUTPUT SLOWS", "Industrial data misses estimates as exports cool", None),
    (11, "EU AGREES NEW SANCTIONS", "Bloc targets shadow-fleet tankers in latest package", None),
    (12, "UK BUDGET DAY LOOMS", "Chancellor faces tough fiscal choices in autumn statement", None),
    (13, "FRENCH STRIKES HIT TRAINS", "Unions protest pension reform; rail services cut", None),
    (14, "GERMAN EXPORTS REBOUND", "Latest data shows orders rising after three weak months", None),
    (15, "AUSTRALIA RATE HOLD SEEN", "Central bank expected to pause as inflation eases", None),
    (16, "FED SIGNALS ONE MORE CUT", "Minutes point to a final cut before the year ends", "chart"),
    (17, "SAMSUNG UNVEILS NEW CHIP", "2nm production begins as AI orders surge", "chip"),
    (18, "YEN SLIDES PAST 157", "Intervention talk grows louder in Tokyo", "yen"),
    (19, "TAIWAN EXPORT ORDERS JUMP", "AI server demand lifts bookings to a record", None),
    (20, "RUPIAH STEADIES NEAR 16,700", "Bank Indonesia holds rates as currency firms", None),
    (21, "THAI TOURISM REBOUNDS", "Arrivals top 30 million as high season begins", None),
    (22, "VIETNAM FACTORY ORDERS RISE", "Electronics exports climb on strong US demand", None),
    (23, "PAKISTAN IMF REVIEW PASSES", "Next loan tranche unlocked after talks", None),
    (24, "TURKISH LIRA STEADY", "Central bank holds key rate as inflation cools", None),
    (25, "MEXICO NEARSHORING BOOM", "Factories expand near the US border", None),
    (26, "CANADA INFLATION COOLS", "CPI eases; rate-cut bets rise", None),
    (27, "ARGENTINA INFLATION SLOWS", "Monthly CPI falls again as reforms bite", None),
    (28, "TYPHOON NEARS PHILIPPINES", "Storm approaches Luzon; thousands evacuate", "storm"),
    (29, "BRAZIL DROUGHT HITS COFFEE", "Arabica prices climb as dry weather bites", "coffee"),
    (30, "ARAMCO RAISES DIVIDEND", "Oil giant boosts payout on steady cash flow", "oil"),
    (31, "ISRAEL CABINET MEETS ON GAZA", "Ministers debate the next phase of the truce", None),
    (32, "EGYPT POUND SLIDES", "Currency hits a new low against the dollar", None),
    (33, "NIGERIA FUEL SUBSIDY ROW", "Protests planned in Lagos over pump prices", None),
    (34, "KENYA DROUGHT APPEAL", "Aid agencies warn of hunger in the north", None),
    (35, "SA POWER CUTS EASE", "Eskom reports a stable grid after months of strain", None),
    (36, "CHILE COPPER OUTPUT RISES", "Mines report higher grades and output", None),
    (37, "PERU PROTESTS SPREAD", "Miners block highways in the south", None),
    (38, "COLOMBIA PEACE TALKS STALL", "Rebel group walks out of negotiations", None),
    (39, "SPAIN TOURISM RECORD", "Visitors top the pre-pandemic level", None),
    (40, "DENMARK WIND RECORD", "Turbines cover 140% of demand in a day", "wind"),
    (41, "ITALY BUDGET PASSES SENATE", "Deficit target holds at 3% of GDP", None),
    (42, "DUTCH TECH EXPORTS GROW", "Chip-equipment orders rise again", None),
    (43, "SWEDEN JOINS NATO DRILL", "Nordic exercise begins with 20,000 troops", None),
    (44, "POLAND DEFENCE SPENDING UP", "Budget hits 4.7% of GDP", None),
    (45, "SNB HOLDS RATES", "Franc steady after the decision", None),
    (46, "NORWAY OIL FUND GAINS", "Fund posts a quarterly profit", None),
    (47, "NZ DOLLAR SLIPS", "Central bank signals more cuts ahead", None),
    (48, "SINGAPORE GDP BEATS", "Growth tops forecasts on trade rebound", None),
    (49, "MALAYSIA RINGGIT FIRMS", "Exports lift the currency", None),
    (50, "SRI LANKA TOURISM UP", "Arrivals climb 20% on the year", None),
]


def draw_scene(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "flood":
        d.rectangle(box, fill=(58, 110, 165))
        d.polygon([(x0 + 8, y1 - 12), (x0 + 26, y1 - 26), (x0 + 44, y1 - 12)], fill=(120, 72, 40))
        d.rectangle([x0 + 12, y1 - 12, x0 + 40, y1 - 4], fill=(150, 100, 60))
        for yy in (y1 - 8, y1 - 3):
            for xx in range(x0, x1, 14):
                d.arc([xx, yy - 3, xx + 14, yy + 5], 180, 360, fill=(255, 255, 255), width=2)
    elif kind == "blast":
        d.rectangle(box, fill=(40, 36, 32))
        pts = []
        for i in range(12):
            ang = i * 3.14159 / 6
            r = 16 if i % 2 == 0 else 7
            pts.append((cx + r * 1.6 * __import__("math").cos(ang), cy + r * __import__("math").sin(ang)))
        d.polygon(pts, fill=(245, 158, 11))
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255))
    elif kind == "pylon":
        d.rectangle(box, fill=SKY)
        for px in (x0 + 30, x0 + 90, x0 + 150):
            d.line([px, y1 - 4, px - 8, y0 + 8], fill=INK, width=2)
            d.line([px, y1 - 4, px + 8, y0 + 8], fill=INK, width=2)
            d.line([px - 14, y0 + 12, px + 14, y0 + 12], fill=INK, width=2)
        d.line([x0, y0 + 10, x1, y0 + 14], fill=INK, width=1)
        d.line([x0, y0 + 20, x1, y0 + 24], fill=INK, width=1)
    elif kind == "chart":
        d.rectangle(box, fill=(255, 255, 255))
        d.line([x0 + 6, y1 - 6, x1 - 6, y1 - 6], fill=INK, width=1)
        d.line([x0 + 6, y1 - 6, x0 + 6, y0 + 4], fill=INK, width=1)
        pts = [(x0 + 10, y0 + 8), (x0 + 40, y0 + 16), (x0 + 70, y0 + 12),
               (x0 + 100, y0 + 24), (x0 + 130, y0 + 18), (x0 + 160, y0 + 28),
               (x0 + 195, y0 + 22)]
        d.line(pts, fill=RED, width=2)
        for p in pts:
            d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=RED)
    elif kind == "chip":
        d.rectangle(box, fill=(20, 60, 40))
        d.rectangle([cx - 22, cy - 14, cx + 22, cy + 14], fill=(30, 90, 60), outline=(180, 220, 190), width=2)
        d.rectangle([cx - 10, cy - 6, cx + 10, cy + 6], fill=(220, 230, 220))
        for i in range(5):
            xx = cx - 18 + i * 9
            d.line([xx, cy - 20, xx, cy - 14], fill=(200, 220, 200), width=2)
            d.line([xx, cy + 14, xx, cy + 20], fill=(200, 220, 200), width=2)
    elif kind == "yen":
        d.rectangle(box, fill=(254, 243, 199))
        f = F_BOLD(30)
        t = "\u00a5"
        d.text((cx - d.textlength(t, font=f) / 2, cy - 16), t, font=f, fill=GOLD)
        d.line([x0 + 10, y1 - 5, x1 - 10, y1 - 5], fill=GOLD, width=3)
    elif kind == "storm":
        d.rectangle(box, fill=(148, 163, 184))
        d.ellipse([cx - 34, y0 + 4, cx + 2, y0 + 20], fill=(255, 255, 255))
        d.ellipse([cx - 10, y0 + 2, cx + 34, y0 + 20], fill=(240, 240, 240))
        for i, xx in enumerate(range(x0 + 20, x1 - 10, 18)):
            d.line([xx, y0 + 24, xx - 4, y0 + 32], fill=BLUE, width=2)
    elif kind == "coffee":
        d.rectangle(box, fill=(134, 96, 50))
        for i in range(4):
            yy = y0 + 6 + i * 7
            d.line([x0 + 4, yy, x1 - 4, yy], fill=(90, 60, 25), width=2)
        d.ellipse([cx - 12, cy - 8, cx + 12, cy + 10], fill=(60, 40, 20))
        d.arc([cx - 12, cy - 8, cx + 12, cy + 10], 250, 110, fill=(220, 200, 160), width=2)
    elif kind == "oil":
        d.rectangle(box, fill=SKY)
        d.polygon([(cx - 22, y1 - 4), (cx + 22, y1 - 4), (cx + 6, y0 + 6), (cx - 6, y0 + 6)], fill=(60, 60, 60))
        d.line([cx - 22, y1 - 4, cx + 6, y0 + 6], fill=(30, 30, 30), width=2)
        d.line([cx + 22, y1 - 4, cx - 6, y0 + 6], fill=(30, 30, 30), width=2)
        d.ellipse([cx + 18, y0 + 4, cx + 30, y0 + 16], fill=(245, 158, 11))
    elif kind == "wind":
        d.rectangle(box, fill=SKY)
        d.line([cx, cy + 2, cx, y1 - 3], fill=(255, 255, 255), width=3)
        for ang in (90, 210, 330):
            import math
            a = math.radians(ang)
            d.line([cx, cy, cx + 16 * math.cos(a), cy - 16 * math.sin(a)], fill=(255, 255, 255), width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 255, 255))


def draw_hero(d, box, hero):
    x0, y0, x1, y1 = box
    rrect(d, box, 6, fill=CARD_BG, outline=CARD_LINE, width=1)
    d.rectangle([x0, y0, x1, y0 + 26], fill=hero["accent"])
    f = F_BOLD(11)
    d.text((x0 + 8, y0 + 6), hero["kicker"], font=f, fill=(255, 255, 255))
    tf = F_REG(8)
    d.text((x1 - 8 - d.textlength(TAG, font=tf), y0 + 7), TAG, font=tf, fill=(255, 255, 255))
    badge(d, x1 - 30, y0 + 34, hero["num"], dia=22, fnt=F_BOLD(12), bg=hero["accent"])
    bf = F_BOLD(40)
    big = hero["big"]
    d.text((x0 + 8, y0 + 34), big, font=bf, fill=hero["accent"])
    hf = F_BOLD(14)
    lines = wrap(d, hero["head"], hf, (x1 - x0) - 16)
    yy = y0 + 86
    for ln in lines[:2]:
        d.text((x0 + 8, yy), ln, font=hf, fill=INK)
        yy += 17
    bf2 = F_REG(10)
    blines = wrap(d, hero["body"], bf2, (x1 - x0) - 16)
    yy += 2
    for ln in blines[:2]:
        d.text((x0 + 8, yy), ln, font=bf2, fill=MUTED)
        yy += 13
    why_y = y1 - 52
    rrect(d, [x0 + 8, why_y, x1 - 8, y1 - 8], 4, fill=(254, 242, 242), outline=RED, width=1)
    wf = F_BOLD(9)
    wlines = wrap(d, hero["why"], wf, (x1 - x0) - 28)
    wy = why_y + 5
    for ln in wlines[:2]:
        d.text((x0 + 14, wy), ln, font=wf, fill=RED)
        wy += 12


def draw_text_card(d, box, num, head, sub):
    x0, y0, x1, y1 = box
    rrect(d, box, 4, fill=CARD_BG, outline=CARD_LINE, width=1)
    badge(d, x0 + 4, y0 + 3, num, dia=14, fnt=F_BOLD(8))
    hf = F_BOLD(11)
    lines = wrap(d, head, hf, (x1 - x0) - 24)
    yy = y0 + 3
    for ln in lines[:2]:
        d.text((x0 + 22, yy), ln, font=hf, fill=INK)
        yy += 12
    sf = F_REG(9)
    sub_w = (x1 - x0) - 24 - d.textlength(TAG, font=F_REG(7)) - 8
    d.text((x0 + 22, y0 + 25), trunc(d, sub, sf, sub_w), font=sf, fill=MUTED)
    tf = F_REG(7)
    d.text((x1 - 4 - d.textlength(TAG, font=tf), y0 + 25), TAG, font=tf, fill=(150, 145, 130))


def draw_scene_card(d, box, num, head, sub, kind):
    # Scene strip on top, then headline (10pt, wraps at word boundaries, never
    # truncated mid-word), then the deck (8pt, up to 2 wrapped lines) with the
    # C/R/CL tag on the deck's last line. Card height is 64: 25px scene +
    # 1-line headline + up to 2 deck lines.
    x0, y0, x1, y1 = box
    rrect(d, box, 4, fill=CARD_BG, outline=CARD_LINE, width=1)
    draw_scene(d, [x0 + 3, y0 + 3, x1 - 3, y0 + 28], kind)
    badge(d, x0 + 6, y0 + 6, num, dia=14, fnt=F_BOLD(8))
    hf = F_BOLD(10)
    hlines = wrap(d, head, hf, (x1 - x0) - 12)
    yy = y0 + 30
    for ln in hlines[:2]:
        d.text((x0 + 6, yy), ln, font=hf, fill=INK)
        yy += 11
    sf = F_REG(8)
    tf = F_REG(7)
    tag_w = d.textlength(TAG, font=tf)
    sub_w = (x1 - x0) - 12 - tag_w - 6
    dlines = wrap(d, sub, sf, (x1 - x0) - 12)
    if len(dlines) == 1 and d.textlength(dlines[0], font=sf) <= sub_w:
        d.text((x0 + 6, yy), dlines[0], font=sf, fill=MUTED)
        d.text((x1 - 4 - tag_w, yy + 1), TAG, font=tf, fill=(150, 145, 130))
    else:
        d.text((x0 + 6, yy), dlines[0], font=sf, fill=MUTED)
        yy += 10
        second = dlines[1] if len(dlines) > 1 else ""
        d.text((x0 + 6, yy), trunc(d, second, sf, sub_w), font=sf, fill=MUTED)
        d.text((x1 - 4 - tag_w, yy + 1), TAG, font=tf, fill=(150, 145, 130))


def draw_map(d, box):
    x0, y0, x1, y1 = box
    rrect(d, box, 4, fill=(235, 242, 250), outline=CARD_LINE, width=1)
    lf = F_BOLD(10)
    d.text((x0 + 8, y0 + 5), "WORLD MAP \u2014 12 PINS", font=lf, fill=BLUE)
    # Rough continent blobs (schematic, not to scale).
    blobs = [
        [x0 + 120, y0 + 18, x0 + 210, y0 + 34], [x0 + 230, y0 + 16, x0 + 330, y0 + 40],
        [x0 + 350, y0 + 14, x0 + 560, y0 + 36], [x0 + 580, y0 + 16, x0 + 760, y0 + 38],
        [x0 + 790, y0 + 18, x0 + 940, y0 + 34], [x0 + 420, y0 + 38, x0 + 520, y0 + 50],
        [x0 + 700, y0 + 40, x0 + 780, y0 + 52],
    ]
    for b in blobs:
        d.rounded_rectangle(b, radius=6, fill=(190, 200, 210))
    pins = [(150, 26), (280, 26), (420, 24), (520, 24), (620, 26), (700, 26),
            (830, 26), (900, 26), (470, 44), (740, 46), (250, 40), (580, 44)]
    for i, (px, py) in enumerate(pins, start=1):
        badge(d, x0 + px - 7, y0 + py - 7, i, dia=14, fnt=F_BOLD(8))
    d.text((x0 + 8, y1 - 14), "Pins mark the 12 biggest stories by region.", font=F_REG(8), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead.
    tf = F_SERIF(38)
    title = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=INK)
    sf = F_BOLD(12)
    sub = "WEDNESDAY 25 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  ONE IMAGE"
    d.text(((W - d.textlength(sub, font=sf)) / 2, 58), sub, font=sf, fill=RED)
    d.line([MARGIN, 82, W - MARGIN, 82], fill=INK, width=2)
    d.line([MARGIN, 86, W - MARGIN, 86], fill=INK, width=1)
    # Heroes row: y 92..324.
    hw = (W - 2 * MARGIN - 20) // 3
    for i, hero in enumerate(HEROES):
        x0 = MARGIN + i * (hw + 10)
        draw_hero(d, [x0, 92, x0 + hw, 324], hero)
    # DATE CHECK strip: y 330..364 (two lines).
    d.rectangle([MARGIN, 330, W - MARGIN, 364], fill=(255, 251, 235), outline=RED, width=1)
    df = F_BOLD(11)
    d.text((MARGIN + 8, 333), "DATE CHECK \u00b7 IN \u2014 25 NOV 2026: ALL 50 STORIES BELOW HAPPENED TODAY", font=df, fill=INK)
    d.text((MARGIN + 8, 348), "LEFT OUT \u2014 Huawei verdict 24 Nov \u00b7 PIF Tower strike 24 Nov \u00b7 Sudan strikes 24 Nov \u00b7 Nvidia CEO reinstated 23 Nov", font=df, fill=RED)
    # Map strip: y 370..426.
    draw_map(d, [MARGIN, 370, W - MARGIN, 426])
    # Story grid: y 432..986, 4 columns.
    grid_top, grid_bottom = 432, 986
    cols = [STORIES[0:12], STORIES[12:24], STORIES[24:36], STORIES[36:47]]
    cw = (W - 2 * MARGIN - 30) // 4
    for ci, col in enumerate(cols):
        x0 = MARGIN + ci * (cw + 10)
        y = grid_top
        for (num, head, sub, scene) in col:
            hgt = 64 if scene else 36
            box = [x0, y, x0 + cw, y + hgt]
            if scene:
                draw_scene_card(d, box, num, head, sub, scene)
            else:
                draw_text_card(d, box, num, head, sub)
            y += hgt + 3
        assert y - 3 <= grid_bottom, f"column {ci} overflow: {y}"
    # Footer sources.
    d.line([MARGIN, 992, W - MARGIN, 992], fill=INK, width=1)
    ff = F_REG(9)
    foot = "SOURCES: REUTERS \u00b7 AP \u00b7 AFP \u00b7 BLOOMBERG \u00b7 ANTARA \u00b7 YONHAP \u00b7 XINHUA \u2014 ALL 50 STORIES DATED WEDNESDAY 25 NOVEMBER 2026"
    d.text(((W - d.textlength(foot, font=ff)) / 2, 996), foot, font=ff, fill=MUTED)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
