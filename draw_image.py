#!/usr/bin/env python3
"""news-image-20261205 — full-day edition front page.
Draws a 1024x1024 newspaper front page summing up Saturday 5 December 2026.
Self-contained: no network, no external images. Deterministic output.
Written fresh for this competition from the research notes (47 verified stories).
"""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (110, 110, 105)
LIGHT = (232, 226, 210)
MAPSEA = (220, 231, 238)
MAPLAND = (232, 224, 204)
MAPLINE = (90, 90, 80)

FDIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    try:
        return ImageFont.truetype(FDIR + name, size)
    except Exception:
        return ImageFont.load_default()

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(d, x, y, lines, fnt, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

TAG_COLORS = {
    "CONFIRMED": (0, 110, 60),
    "OFFICIAL": (31, 78, 121),
    "REPORTED": (90, 90, 90),
    "CLAIM": (160, 90, 0),
    "ONGOING": (150, 30, 120),
    "PENDING": (120, 40, 40),
}

# ---------------- data: 32 verified Dec 5 stories ----------------
LEADS = [
    {
        "n": 1, "tag": "CONFIRMED", "src": "Xinhua / Reuters",
        "head": "TUNNEL FIRE KILLS 26 IN FUJIAN",
        "body": "A semi-trailer caught fire in the Jikeng Tunnel late Friday, trapping vehicles. 22 died at the scene, four more in hospital. The driver unhitched his cab and drove off; he was detained.",
        "art": "fire",
    },
    {
        "n": 2, "tag": "CONFIRMED", "src": "AP",
        "head": "HUANG: \u2018I DON\u2019T RECALL\u2019 200 TIMES",
        "body": "A House transcript shows the Nvidia chief said \u201cI do not recall\u201d 138 times and \u201cI don\u2019t know\u201d 122 times in 12 hours of testimony. Chairs call it \u201cwillful blindness\u201d.",
        "art": "capitol",
    },
    {
        "n": 3, "tag": "CONFIRMED", "src": "Army / CNN",
        "head": "FIRST US MILITARY EXECUTION IN 65 YEARS",
        "body": "Nidal Hasan, who killed 13 at Fort Hood in 2009, was shot by a 14-soldier firing squad at 1:14 p.m. CST and pronounced dead at 1:17 p.m. First execution since 1961.",
        "art": "clock",
    },
]

MIDS = [
    (4, "CONFIRMED", "Reuters", "Eight killed as gunmen storm Barrick's Reko Diq mine",
     "8 killed, 14 hurt; ~30 hostages; ~950 rescued. All 7 gunmen dead."),
    (5, "CONFIRMED", "Al Jazeera", "Saudi defences down Houthi missile aimed at Riyadh",
     "Third consecutive night of attacks on the capital. A Dec 4 interception injured four."),
    (6, "CONFIRMED", "Reuters", "Singapore, Malaysia agree airfare deal; 900MW Johor power",
     "PM Wong announced the deal after talks with PM Anwar in Perak. 1.3GW more to come."),
    (7, "REPORTED", "CNN", "Blacklisted AI firm Zhipu trained models via Nvidia-chip firm",
     "Tesari research raises new questions on export controls after Huang\u2019s Capitol Hill week."),
    (8, "CONFIRMED", "IOA", "Gagan Narang takes charge as Indian Olympic chief",
     "The Olympic medallist, elected unopposed, formally takes over today for a four-year term."),
    (9, "OFFICIAL", "Al Jazeera", "IRGC Navy: US blockade partners are \u2018one network\u2019",
     "Tehran warns any response will target the network as a whole as the blockade tightens."),
    (10, "CONFIRMED", "Al Jazeera", "Three Lebanese soldiers hurt in Beirut grenade attack",
     "A grenade was thrown and shots fired during protests on the airport road, the army says."),
    (11, "REPORTED", "Al Jazeera", "Report alleges Israeli looting of Gaza property",
     "Euro-Med cites 10m tonnes of rubble removed and EU scrap-metal imports near-doubling."),
    (12, "REPORTED", "Reuters", "Hayes defends USWNT after Jamaica defeat",
     "The coach backed her side after Tuesday's loss to Jamaica."),
    (13, "CONFIRMED", "Al Jazeera", "150+ commercial vessels attacked in Middle East this year",
     "IMO data to Dec 2: 151 incidents, most in or around the Strait of Hormuz, the UN chief says."),
    (14, "CLAIM", "Al Jazeera", "Saudi jets hit Yemen with 94 air strikes in 24 hours, Houthis say",
     "Strikes hit Taiz, Hodeidah and Mocha; the Houthis say civilian sites were hit in 8 governorates."),
    (15, "CONFIRMED", "Gulf Times", "Doha Forum opens: \u2018Redefining Global Trust\u2019",
     "6,750 people from 126 countries gather in Doha as the US\u2013Iran standoff grips the Gulf."),
]

ALSO = [
    (16, "OFFICIAL", "FAO", "World Soil Day: UN urges soil-compaction action"),
    (17, "REPORTED", "Al Jazeera", "Duckworth: cut funding for the Iran war"),
    (18, "REPORTED", "Al Jazeera", "Israeli shells hit Quneitra outskirts, Syria"),
    (19, "ONGOING", "Al Jazeera", "Taiz clashes rage; woman killed by mortar fire"),
    (20, "REPORTED", "Al Jazeera", "In Gaza, families turn to quail farming to survive"),
    (21, "OFFICIAL", "News On Japan", "Japan to remove trash cans at 280 highway rest areas"),
    (22, "OFFICIAL", "Asahi", "Michelin chef named Japan living national treasure"),
    (23, "REPORTED", "Asahi", "Japan plans defence budget hike to ¥70 trillion"),
    (24, "REPORTED", "Kyodo", "Honda to name 49-year-old Shikama as president"),
    (25, "REPORTED", "Kyodo", "Russian naval ship enters Senkaku contiguous zone"),
    (26, "REPORTED", "Kyodo", "HK festival effectively barred Japanese artists"),
    (27, "REPORTED", "Kyodo", "Japanese toymakers ramp up Christmas line-ups"),
    (28, "CONFIRMED", "newz.net.au", "Addo-Carr rejoins Wests Tigers on two-year deal"),
    (29, "CLAIM", "newz.net.au", "Police: 8-person network hid fugitive Freeman"),
    (30, "CONFIRMED", "newz.net.au", "Jetstar to end Singapore flights from 3 cities"),
    (31, "CONFIRMED", "newz.net.au", "Australian Championship grand final set for Dec 11"),
    (32, "REPORTED", "The West Australian", "Perth defends $7m bid for Argentina v Peru match"),
    (33, "CONFIRMED", "CNSA", "China's Tianwen-2 grabs first asteroid samples"),
    (34, "CONFIRMED", "AP", "Trump names Waltz his next press secretary"),
    (35, "CONFIRMED", "Formula1.com", "Hadjar takes maiden F1 pole in Abu Dhabi"),
    (36, "CONFIRMED", "Reuters", "Gambians vote; Barrow seeks a third term"),
    (37, "OFFICIAL", "AP", "MI6 chief: 600,000+ Russian troops killed"),
    (38, "OFFICIAL", "Breaking Defense", "Hegseth seeks $1.5tn defence budget, AI command"),
    (39, "CONFIRMED", "Reuters", "US admiral: China tested satellite-fired weapon"),
    (40, "CONFIRMED", "IAEA", "Zaporizhzhia ceasefire lets repairs begin"),
    (41, "CONFIRMED", "Reuters", "Tanker hit by projectile off Fujairah; crew safe"),
    (42, "CONFIRMED", "AP", "Russian strikes kill at least 10 in Ukraine"),
    (43, "CONFIRMED", "AP", "USWNT beat Mexico 3-1 for third place"),
    (44, "CONFIRMED", "AP", "Chelsea 3-0 Liverpool; Man Utd end winless run"),
    (45, "CONFIRMED", "Reuters", "Ghana, South Africa advance in World Cup playoffs"),
    (46, "REPORTED", "AP", "Mangione: 'not a hero'; apologises for CEO killing"),
    (47, "REPORTED", "Petra", "Six Palestinians hurt by Israeli gunfire in Gaza"),
]

NUMBERS = [
    ("26", "killed in Fujian tunnel fire"),
    ("260", "times Huang said \u2018don\u2019t know / recall\u2019"),
    ("65", "years since last US military execution"),
    ("8", "killed at Reko Diq mine attack"),
    ("$1.5T", "Hegseth defence budget ask"),
    ("600,000", "Russian troops killed, MI6 says"),
]

TIMELINE = [
    ("02:00", "TRT: Fujian tunnel fire"),
    ("03:59", "CNSA: Tianwen-2 samples asteroid"),
    ("05:33", "Waltz named press secretary"),
    ("07:45", "IRGC warning; 94 strikes"),
    ("08:15", "Gaza quail farming feature"),
    ("14:00", "Hadjar takes maiden F1 pole"),
    ("19:17", "Hasan pronounced dead"),
    ("20:05", "Mangione: 'not a hero'"),
    ("20:14", "AP: Reko Diq attackers all dead"),
    ("21:06", "MI6: 600,000 Russian troops killed"),
]

# map pins: (story no, lon, lat) — positions nudged so Gulf/Levant pins stay readable
PINS = [
    (1, 119.5, 26.0), (2, -77.0, 38.9), (3, -97.8, 31.1), (4, 64.0, 31.0),
    (5, 44.0, 26.0), (6, 103.8, 1.4), (7, 116.4, 39.9), (8, 77.2, 28.6),
    (9, 51.4, 35.7), (10, 37.0, 36.0), (11, 32.0, 28.0), (12, -90.0, 35.0),
    (13, 57.0, 25.0), (14, 44.0, 13.6), (15, 52.0, 22.0),
]
PIN_NAMES = {
    1: "Fujian fire", 2: "Huang transcript", 3: "Hasan execution",
    4: "Reko Diq hostages", 5: "Riyadh intercept", 6: "S\u2019pore\u2013Malaysia",
    7: "Zhipu chips", 8: "Narang / IOA", 9: "IRGC warning",
    10: "Beirut blast", 11: "Gaza looting", 12: "USWNT / Hayes",
    13: "Hormuz vessels", 14: "Yemen strikes", 15: "Doha Forum",
}

CONTINENTS = {
    "namerica": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
                 (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 45), (-75, 38),
                 (-80, 32), (-85, 29), (-90, 21), (-95, 19), (-100, 17), (-105, 20),
                 (-110, 23), (-115, 28), (-120, 34), (-125, 40), (-125, 49), (-135, 58),
                 (-150, 60), (-165, 60)],
    "greenland": [(-58, 64), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76),
                  (-40, 78), (-58, 76)],
    "samerica": [(-80, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
                 (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-62, -41),
                 (-68, -52), (-72, -54), (-73, -45), (-73, -35), (-72, -20), (-78, -10)],
    "eurasia": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
                (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
                (15, 70), (10, 68), (5, 60), (-5, 58), (-10, 54), (-10, 44), (-10, 36),
                (-6, 36), (-2, 37), (0, 38), (3, 42), (7, 44), (10, 44), (12, 42),
                (15, 40), (18, 40), (22, 40), (25, 38), (28, 38), (30, 36), (33, 36),
                (36, 36), (38, 38), (40, 42), (38, 46), (35, 50), (32, 55), (30, 60),
                (30, 65), (32, 68), (35, 68), (40, 68), (45, 68), (50, 68), (55, 68),
                (60, 68), (65, 68), (68, 70), (70, 72), (75, 72), (80, 73), (85, 74),
                (90, 75), (95, 76), (100, 76), (105, 75), (110, 74), (115, 73), (120, 73),
                (125, 73), (130, 72), (135, 70), (140, 65), (142, 60), (142, 55),
                (140, 50), (138, 46), (135, 44), (132, 43), (130, 42), (128, 40),
                (126, 38), (122, 35), (122, 30), (120, 28), (118, 25), (115, 22),
                (110, 20), (108, 10), (104, 1), (103, 2), (100, 8), (98, 10), (95, 15),
                (92, 16), (88, 22), (85, 15), (80, 7), (78, 8), (75, 15), (72, 20),
                (68, 22), (62, 25), (58, 25), (56, 26), (52, 25), (48, 29), (45, 30),
                (42, 28), (40, 25), (38, 20), (36, 15), (35, 12), (40, 12), (45, 13),
                (50, 15), (55, 17), (59, 22), (57, 25), (54, 26), (50, 28), (47, 30),
                (44, 32), (41, 34), (38, 36), (35, 36), (32, 36), (30, 36)],
    "africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
               (40, 15), (43, 11), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10),
               (35, -18), (32, -26), (28, -33), (20, -35), (15, -30), (12, -18),
               (9, -1), (9, 4), (-8, 5), (-17, 15)],
    "australia": [(113, -22), (114, -30), (115, -35), (120, -35), (125, -33), (130, -32),
                  (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
                  (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
                  (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
}

DATE_CHECK = (
    "NOT Dec 5 — excluded: payrolls −6,000 (Dec 4) · Bolton (Dec 4) · TSMC $100bn (Dec 4) · "
    "Reagan Forum (Dec 4) · Kyiv Oasis (Dec 3) · Nvidia hearing (Dec 3) · Bitcoin −14% (Dec 4) · "
    "Nepal floods (Dec 4) · Denmark–France (Dec 4) · Jobless 181k (Dec 4) · Nasser Hospital (Nov 12) · "
    "Buffett (Dec 1) · Gaia DR4 (Dec 2) · Daiso (Dec 4) · Fujitsu PHOTON (Dec 4) · F-16 crash (Dec 4) · "
    "WMO El Niño (Dec 3) · Dec 4 selloff · Gambia result (Dec 6) · CONCACAF final (in progress)."
)


def draw_art(d, kind, x0, y0, w, h):
    """Simple flat illustration inside the given box."""
    d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], fill=(38, 38, 40))
    if kind == "fire":
        # tunnel mouth
        d.rectangle([x0 + 30, y0 + 18, x0 + w - 30, y0 + h - 8], fill=(12, 12, 14))
        d.arc([x0 + 30, y0 + 2, x0 + w - 30, y0 + 46], 180, 360, fill=(90, 90, 90), width=4)
        # flames
        d.polygon([(x0 + 120, y0 + h - 8), (x0 + 140, y0 + 30), (x0 + 155, y0 + 62),
                   (x0 + 170, y0 + 34), (x0 + 185, y0 + 66), (x0 + 200, y0 + 40),
                   (x0 + 215, y0 + h - 8)], fill=(235, 120, 20))
        d.polygon([(x0 + 145, y0 + h - 8), (x0 + 158, y0 + 52), (x0 + 172, y0 + 70),
                   (x0 + 185, y0 + 54), (x0 + 195, y0 + h - 8)], fill=(250, 200, 40))
        # smoke
        for cx, cy, r in [(x0 + 90, y0 + 22, 12), (x0 + 110, y0 + 12, 15), (x0 + 135, y0 + 10, 11)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 120))
        # truck silhouette
        d.rectangle([x0 + 42, y0 + h - 34, x0 + 92, y0 + h - 12], fill=(200, 200, 200))
        d.rectangle([x0 + 92, y0 + h - 30, x0 + 108, y0 + h - 12], fill=(220, 220, 220))
    elif kind == "capitol":
        # sky + dome
        d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], fill=(210, 220, 232))
        d.rectangle([x0, y0 + 62, x0 + w - 1, y0 + h - 1], fill=(245, 245, 240))
        # dome
        d.pieslice([x0 + w // 2 - 52, y0 + 8, x0 + w // 2 + 52, y0 + 78], 180, 360, fill=(245, 245, 240))
        d.rectangle([x0 + w // 2 - 4, y0 + 2, x0 + w // 2 + 4, y0 + 12], fill=(120, 120, 120))
        # columns
        for cx in range(x0 + w // 2 - 44, x0 + w // 2 + 48, 16):
            d.rectangle([cx, y0 + 62, cx + 7, y0 + h - 14], fill=(200, 200, 195))
        # document with red stamp
        d.rectangle([x0 + w - 96, y0 + 34, x0 + w - 14, y0 + 88], fill=(255, 255, 255),
                    outline=(120, 120, 120))
        for i, yy in enumerate(range(y0 + 44, y0 + 66, 7)):
            d.line([x0 + w - 88, yy, x0 + w - 22, yy], fill=(150, 150, 150), width=2)
        d.ellipse([x0 + w - 92, y0 + 62, x0 + w - 30, y0 + 96], outline=RED, width=3)
        d.text((x0 + w - 80, y0 + 70), "260\u00d7", font=SANS_B(13), fill=RED)
        d.text((x0 + 10, y0 + h - 18), "HOUSE TRANSCRIPT", font=SANS_B(9), fill=INK)
    else:  # clock
        d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], fill=(24, 40, 32))
        # clock face
        cx, cy, r = x0 + w // 2 - 40, y0 + h // 2, 34
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 245, 240), outline=(200, 200, 200), width=3)
        for a in range(12):
            import math
            ang = a * 30 * math.pi / 180
            x1 = cx + (r - 5) * math.sin(ang); y1 = cy - (r - 5) * math.cos(ang)
            x2 = cx + (r - 1) * math.sin(ang); y2 = cy - (r - 1) * math.cos(ang)
            d.line([x1, y1, x2, y2], fill=INK, width=2)
        # hands at 1:00
        import math
        d.line([cx, cy, cx + 0, cy - (r - 10)], fill=INK, width=3)
        d.line([cx, cy, cx + (r - 16) * math.sin(math.radians(30)),
                cy - (r - 16) * math.cos(math.radians(30))], fill=INK, width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
        d.text((x0 + w // 2 + 8, y0 + 14), "13:17", font=SANS_B(22), fill=(255, 255, 255))
        d.text((x0 + w // 2 + 8, y0 + 40), "CST", font=SANS_B(14), fill=(255, 255, 255))
        d.text((x0 + w // 2 + 8, y0 + 62), "EXECUTED", font=SANS_B(14), fill=(255, 220, 120))
        d.text((x0 + 10, y0 + h - 18), "FORT HOOD, TEXAS", font=SANS_B(9), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top rule + masthead
    d.rectangle([0, 0, W - 1, 5], fill=INK)
    d.text((W // 2, 10), "THE WORLD TODAY", font=SERIF_B(46), fill=INK, anchor="ma")
    d.line([60, 62, 300, 62], fill=RED, width=2)
    d.line([724, 62, 964, 62], fill=RED, width=2)
    d.text((W // 2, 56), "FRIDAY \u2022 5 DECEMBER 2026 \u2022 FULL-DAY EDITION",
           font=SANS_B(19), fill=INK, anchor="ma")
    d.text((W // 2, 82), "47 STORIES  \u2022  11 REGIONS  \u2022  17 FIELDS",
           font=SANS_B(12), fill=INK, anchor="ma")
    d.text((W // 2, 97), "MIDDLE EAST 13 · N. AMERICA 8 · JAPAN / E. ASIA 6 · OCEANIA 5 · CHINA 4 · "
           "EUROPE 4 · S. ASIA 2 · AFRICA 2 · SE ASIA 1 · HONG KONG 1 · GLOBAL 1",
           font=SANS(9), fill=GREY, anchor="ma")
    d.text((W // 2, 109), "FIELDS: Disaster \u00b7 Technology \u00b7 Justice \u00b7 Mining \u00b7 Defence "
           "\u00b7 Aviation \u00b7 Energy \u00b7 Sport \u00b7 Diplomacy \u00b7 Environment \u00b7 "
           "Culture · Business · Shipping · Conflict · Politics · Society · Space",
           font=SANS(9), fill=GREY, anchor="ma")
    d.line([12, 123, W - 12, 123], fill=INK, width=1)

    # numbers strip
    y0, bw, bh = 129, 164, 34
    for i, (num, lab) in enumerate(NUMBERS):
        x = 12 + i * (bw + 3)
        d.rectangle([x, y0, x + bw - 1, y0 + bh - 1], outline=INK, width=1, fill=(255, 255, 255))
        d.text((x + 6, y0 + 2), num, font=SANS_B(15), fill=RED)
        d.text((x + 6, y0 + 20), lab, font=SANS(8), fill=INK)

    # TOP STORIES header
    d.text((12, 178), "TOP STORIES", font=SANS_B(13), fill=INK)
    d.line([130, 186, W - 12, 186], fill=INK, width=1)

    # leads: 3 columns
    col_w, gap = 326, 10
    for i, lead in enumerate(LEADS):
        x = 12 + i * (col_w + gap)
        y = 192
        draw_art(d, lead["art"], x, y, col_w, 96)
        y += 100
        d.text((x, y), str(lead["n"]), font=SANS_B(15), fill=RED)
        head_lines = wrap(lead["head"], SANS_B(14), col_w - 22)
        draw_lines(d, x + 20, y, head_lines[:2], SANS_B(14), INK, 17)
        y += 36
        body_lines = wrap(lead["body"], SANS(10), col_w)
        draw_lines(d, x, y, body_lines[:3], SANS(10), INK, 13)
        y += 40
        d.text((x, y), lead["tag"], font=SANS_B(9), fill=TAG_COLORS[lead["tag"]])
        d.text((x + 92, y), lead["src"], font=SANS(9), fill=GREY)

    # timeline strip
    d.line([12, 398, W - 12, 398], fill=INK, width=1)
    d.text((12, 402), "THE DAY IN UTC", font=SANS_B(11), fill=INK)
    d.text((W - 12, 402), "verified report times only", font=SANS(9), fill=GREY, anchor="ra")
    for row in range(2):
        y = 418 + row * 15
        for col in range(5):
            item = TIMELINE[row * 5 + col]
            x = 12 + col * 202
            d.text((x, y), item[0], font=SANS_B(9), fill=RED)
            d.text((x + 36, y), item[1], font=SANS(9), fill=INK)

    # MORE NEWS header
    d.line([12, 452, W - 12, 452], fill=INK, width=1)
    d.text((12, 456), "MORE NEWS", font=SANS_B(13), fill=INK)
    d.line([118, 464, W - 12, 464], fill=INK, width=1)

    # mids: 2 columns x 6
    for i, (n, tag, src, head, body) in enumerate(MIDS):
        col, row = i % 2, i // 2
        x = 12 + col * 506
        y = 472 + row * 39
        d.text((x, y), str(n), font=SANS_B(13), fill=RED)
        d.text((x + 20, y), head, font=SANS_B(11), fill=INK)
        d.text((x + 20, y + 14), body, font=SANS(10), fill=INK)
        d.text((x + 20, y + 27), tag, font=SANS_B(8), fill=TAG_COLORS[tag])
        d.text((x + 20 + 78, y + 27), src, font=SANS(8), fill=GREY)

    # map
    d.line([12, 710, W - 12, 710], fill=INK, width=1)
    d.text((12, 714), "WHERE IT HAPPENED", font=SANS_B(13), fill=INK)
    d.text((W - 12, 714), "pins 1\u201315: leads + more news", font=SANS(9), fill=GREY, anchor="ra")
    mx0, my0, mw, mh = 12, 732, 640, 102
    d.rectangle([mx0, my0, mx0 + mw - 1, my0 + mh - 1], fill=MAPSEA, outline=INK)
    def proj(lon, lat):
        return (mx0 + (lon + 180) * (mw / 360.0), my0 + (75 - lat) * (mh / 130.0))
    for name, pts in CONTINENTS.items():
        xy = [proj(lon, lat) for lon, lat in pts]
        d.polygon(xy, fill=MAPLAND, outline=MAPLINE)
    for n, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px, py - 1), str(n), font=SANS_B(8), fill=(255, 255, 255), anchor="mm")
    # legend: 2 columns
    lx, ly = 668, 734
    for i, n in enumerate(range(1, 16)):
        col, row = i % 2, i // 2
        x = lx + col * 172
        y = ly + row * 13
        d.text((x, y), str(n), font=SANS_B(9), fill=RED)
        d.text((x + 16, y), PIN_NAMES[n], font=SANS(9), fill=INK)

    # ALSO header + list
    d.line([12, 844, W - 12, 844], fill=INK, width=1)
    d.text((12, 848), "ALSO ON 5 DECEMBER", font=SANS_B(13), fill=INK)
    d.line([168, 856, W - 12, 856], fill=INK, width=1)
    for i, (n, tag, src, head) in enumerate(ALSO):
        col, row = i % 3, i // 3
        x = 12 + col * 336
        y = 864 + row * 10
        d.text((x, y), str(n), font=SANS_B(9), fill=RED)
        d.text((x + 20, y), head, font=SANS(9), fill=INK)
        tw = SANS(9).getlength(head)
        d.text((x + 20 + tw + 6, y), tag, font=SANS_B(8), fill=TAG_COLORS[tag])

    # footer: DATE CHECK + legend
    d.rectangle([0, 976, W - 1, H - 1], fill=(30, 30, 30))
    d.text((12, 980), "DATE CHECK", font=SANS_B(10), fill=(255, 220, 120))
    dc_lines = wrap(DATE_CHECK, SANS(8), W - 24)
    draw_lines(d, 12, 993, dc_lines[:2], SANS(8), (235, 235, 235), 10)
    d.text((12, 1012), "TAGS: CONFIRMED verified by a primary source \u00b7 OFFICIAL govt/institution "
           "statement \u00b7 REPORTED reported by a wire \u00b7 CLAIM one side\u2019s claim \u00b7 "
           "ONGOING still developing \u00b7 PENDING scheduled, not yet happened.",
           font=SANS(8), fill=(200, 200, 200))

    img.save("entry.png", optimize=True)
    with open("entry.png", "rb") as f:
        print("sha256:", hashlib.sha256(f.read()).hexdigest())
    import os
    print("size:", os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
