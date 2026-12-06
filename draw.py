#!/usr/bin/env python3
"""Draw entry.png: 'THE WORLD IN ONE PAGE — Sunday 6 December 2026'.

One-page front page summing up Sunday 6 December 2026 world news:
31 numbered illustrated panels, a world pin map, a markets strip.
Sources for every story: SOURCES.md.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 24, 29)
GREY = (92, 99, 108)
RULE = (20, 24, 29)
CARD = (255, 255, 255)
BORDER = (196, 190, 178)
RED = (178, 34, 34)
NAVY = (18, 32, 54)
MAPBG = (221, 231, 240)
LAND = (176, 199, 168)
LAND2 = (199, 213, 182)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text_w(txt, f):
    return d.textlength(txt, font=f)

def wrap(txt, f, max_w, max_lines=2):
    words = txt.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]

def centred(cx, y, txt, f, fill):
    d.text((cx - text_w(txt, f) / 2, y), txt, font=f, fill=fill)

# ---------------------------------------------------------------- masthead
M = 24
d.line([(M, 16), (W - M, 16)], fill=RULE, width=3)
centred(W / 2, 22, "THE WORLD IN ONE PAGE", font(SERIF_B, 46), INK)
centred(W / 2, 76, "Sunday 6 December 2026", font(SANS_B, 30), RED)
d.text((M, 84), "31 sourced stories", font=font(SANS_B, 13), fill=GREY)
d.text((M, 100), "one day, one page", font=font(SANS, 11), fill=GREY)
r = "make.fun news-image"
d.text((W - M - text_w(r, font(SANS_B, 13)), 84), r, font=font(SANS_B, 13), fill=GREY)
r2 = "built 6 Dec 2026"
d.text((W - M - text_w(r2, font(SANS, 11)), 100), r2, font=font(SANS, 11), fill=GREY)
d.line([(M, 118), (W - M, 118)], fill=RULE, width=3)
d.line([(M, 123), (W - M, 123)], fill=RULE, width=1)

# ---------------------------------------------------------------- pin map
MAP_Y0, MAP_Y1 = 132, 250
d.rounded_rectangle([M, MAP_Y0, W - M, MAP_Y1], radius=8, fill=MAPBG, outline=BORDER, width=1)
lbl = "PINS MATCH PANEL NUMBERS"
d.text((W - M - 10 - text_w(lbl, font(SANS_B, 11)), MAP_Y0 + 6), lbl,
       font=font(SANS_B, 11), fill=NAVY)

def land(points, fill=LAND):
    d.polygon(points, fill=fill)

# very simplified continents (x, y) inside the strip
land([(60,160),(120,146),(190,148),(235,160),(240,180),(215,196),(180,192),(165,205),(140,200),(110,190),(80,185),(60,175)])          # N America
land([(150,205),(185,200),(225,208),(235,222),(215,242),(195,246),(180,228),(160,218)])                                                    # S America
land([(455,150),(500,142),(545,146),(560,158),(540,170),(505,172),(480,168),(460,162)])                                                     # Europe
land([(450,180),(500,174),(555,180),(575,196),(560,222),(535,242),(505,244),(480,225),(462,202)])                                           # Africa
land([(555,150),(640,140),(730,144),(790,156),(800,176),(760,192),(720,200),(700,216),(665,208),(640,196),(600,190),(565,172)])          # Asia
land([(640,196),(672,198),(668,222),(652,230),(642,214)])                                                                                    # India triangle
land([(725,208),(770,206),(790,218),(775,232),(740,230),(726,220)])                                                                          # SE Asia / Indonesia
land([(795,212),(845,208),(870,220),(862,240),(820,244),(800,232)])                                                                          # Australia

PINS = {
    1:(594,192), 2:(578,182), 3:(556,158), 4:(540,176), 5:(548,146),
    6:(452,200), 7:(566,208), 8:(146,194), 9:(232,224), 10:(150,178),
    11:(182,188), 12:(172,152), 13:(664,190), 14:(640,198), 15:(666,204),
    16:(806,224), 17:(834,238), 18:(498,238), 19:(606,186), 20:(476,150),
    21:(486,160), 22:(192,170), 23:(158,162), 24:(648,182), 25:(612,202),
    26:(642,212), 27:(658,220), 28:(762,206), 29:(730,186), 30:(720,176),
    31:(742,228),
}
pf = font(SANS_B, 10)
for n, (x, y) in PINS.items():
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED, outline=(255, 255, 255), width=1)
    centred(x, y - 6, str(n), pf, (255, 255, 255))

# ---------------------------------------------------------------- panels
# (region, headline, sub, pill, icon, tint)
PILL = {
    "CONFIRMED": (29, 122, 58), "DEVELOPING": (192, 57, 43),
    "TODAY": (31, 95, 168), "RESULT": (108, 52, 131),
    "MARKET": (169, 102, 10), "FORECAST": (17, 122, 139),
    "DEADLINE": (146, 43, 33),
}
PANELS = [
    ("ISRAEL", "Eisenkot's midnight deadline", "48 of 120 seats; 61 needed", "DEADLINE", "clock", (250, 238, 220)),
    ("LEBANON", "Hezbollah protests: day six", "80+ security staff injured", "DEVELOPING", "mega", (252, 231, 226)),
    ("UKRAINE", "80,000 lose power in Luhansk", "Energy sites hit in 7 districts", "DEVELOPING", "bolt", (252, 231, 226)),
    ("GREECE", "Tax portal shut after hack", "Tax services taken offline", "CONFIRMED", "lock", (226, 240, 230)),
    ("FINLAND", "Finland marks Independence Day", "Reception honours Finnish nature", "TODAY", "flag", (224, 234, 248)),
    ("GUINEA-BISSAU", "Election day, but no vote", "Vote postponed to Nov 2028", "CONFIRMED", "ballot", (226, 240, 230)),
    ("SUDAN", "Sudan war spreads wider", "Kordofan, Blue Nile fighting", "DEVELOPING", "flame", (252, 231, 226)),
    ("MEXICO", "Marches in 45 Mexican cities", "Demand election chiefs resign", "TODAY", "crowd", (224, 234, 248)),
    ("BRAZIL", "Bolsonaro leaves hospital", "Home under house arrest", "CONFIRMED", "cross", (226, 240, 230)),
    ("USA", "Fort Hood shooter executed", "Nidal Hasan killed 14 in 2009", "CONFIRMED", "scales", (226, 240, 230)),
    ("USA · WEATHER", "Tornado and snow risks", "Nashville–Birmingham at risk", "FORECAST", "tornado", (220, 240, 244)),
    ("CANADA", "Strike vote in Canada", "Pratt & Whitney workers vote", "TODAY", "wrench", (224, 234, 248)),
    ("INDIA", "Modi closes police meet", "Police chiefs' meet ends, Tirupati", "TODAY", "badge", (224, 234, 248)),
    ("INDIA", "Odisha hooch toll: 37", "140 in hospital, Balasore", "DEVELOPING", "bottle", (252, 231, 226)),
    ("INDIA", "Tiger hunt shuts zoo", "Tiger T37 escaped; 25 teams hunt", "DEVELOPING", "paw", (252, 231, 226)),
    ("AUSTRALIA", "Woolworths breach: 14m", "14m customers' data breached", "DEVELOPING", "cart", (252, 231, 226)),
    ("AUSTRALIA", "Bondi 'We Are One' tonight", "Tribute concert, 7pm AEDT", "TODAY", "candle", (224, 234, 248)),
    ("MARKETS", "Bitcoin slips below $44k", "$43,168 at 00:10 UTC, −3.7%", "MARKET", "btc", (250, 240, 214)),
    ("F1 · ABU DHABI", "Hadjar on pole for finale", "Champion Antonelli starts 2nd", "TODAY", "car", (224, 234, 248)),
    ("EURO 2028", "Euro 2028 draw in Belfast", "54 teams, 12 groups, 17:00 GMT", "TODAY", "ball", (224, 234, 248)),
    ("ENGLAND", "Derby Sunday: Spurs–Arsenal", "Newcastle–Sunderland also today", "TODAY", "ball2", (224, 234, 248)),
    ("NFL · USA", "NFL Week 13: 12 games", "Patriots–Bills headline slate", "TODAY", "oval", (224, 234, 248)),
    ("USA · COLLEGE", "Playoff bracket revealed", "12-team field named noon ET", "TODAY", "trophy", (224, 234, 248)),
    ("CRICKET · INDIA", "Andhra chase first title", "Baroda final, Nagpur 16:30 IST", "TODAY", "bat", (224, 234, 248)),
    ("CRICKET · ILT20", "Giants win by 6 wickets", "Klaasen 59* seals chase", "RESULT", "bat2", (238, 228, 246)),
    ("CRICKET", "India A women sweep 3–0", "Beat England A by 8 wickets", "RESULT", "bat3", (238, 228, 246)),
    ("FOOTBALL · INDIA", "FC Goa beat Mumbai 2–0", "Two late goals in Margao", "RESULT", "ball3", (238, 228, 246)),
    ("PHILIPPINES", "Track Asia Cup finals", "Finals day in Tagaytay", "TODAY", "bike", (224, 234, 248)),
    ("ESPORTS · CHINA", "Overwatch world final", "T1 v Crazy Raccoon, Guangzhou", "TODAY", "pad", (224, 234, 248)),
    ("SWIMMING · CHINA", "Swimming worlds close", "10 finals; 27 records so far", "TODAY", "waves", (224, 234, 248)),
    ("INDONESIA", "Sumsel Babel Run today", "5K, 10K, half marathon", "TODAY", "shoe", (224, 234, 248)),
]

def icon(kind, x, y, s):
    """Simple vector icon in box (x, y, x+s, y+s)."""
    cx, cy = x + s / 2, y + s / 2
    u = s / 46.0
    ink, acc = (30, 36, 44), (178, 34, 34)
    if kind == "clock":
        d.ellipse([cx-15*u, cy-15*u, cx+15*u, cy+15*u], outline=ink, width=3)
        d.line([(cx, cy), (cx, cy-10*u)], fill=acc, width=3)
        d.line([(cx, cy), (cx+8*u, cy+4*u)], fill=ink, width=3)
    elif kind == "mega":
        d.polygon([(x+8*u, cy-5*u),(x+30*u, cy-14*u),(x+30*u, cy+14*u),(x+8*u, cy+5*u)], fill=acc)
        d.rectangle([x+6*u, cy-5*u, x+10*u, cy+10*u], fill=ink)
        for dy in (-12, 0, 12):
            d.arc([x+30*u, cy+dy*u-6*u, x+42*u, cy+dy*u+6*u], start=-60, end=60, fill=ink, width=2)
    elif kind == "bolt":
        d.polygon([(cx+3*u, y+5*u),(cx-9*u, cy+2*u),(cx-1*u, cy+2*u),(cx-4*u, y+41*u),(cx+10*u, cy-3*u),(cx+2*u, cy-3*u)], fill=(230, 160, 20), outline=ink)
    elif kind == "lock":
        d.rounded_rectangle([cx-11*u, cy-2*u, cx+11*u, cy+15*u], radius=3, fill=ink)
        d.arc([cx-8*u, cy-15*u, cx+8*u, cy+2*u], start=180, end=360, fill=ink, width=4)
        d.ellipse([cx-3*u, cy+3*u, cx+3*u, cy+9*u], fill=(255,255,255))
    elif kind == "flag":
        d.line([(x+12*u, y+6*u), (x+12*u, y+42*u)], fill=ink, width=3)
        d.rectangle([x+12*u, y+7*u, x+38*u, y+24*u], fill=(255,255,255), outline=ink, width=2)
        d.rectangle([x+19*u, y+7*u, x+24*u, y+24*u], fill=(31,95,168))
        d.rectangle([x+12*u, y+13*u, x+38*u, y+18*u], fill=(31,95,168))
    elif kind == "ballot":
        d.rectangle([cx-14*u, cy-2*u, cx+14*u, cy+16*u], fill=ink)
        d.rectangle([cx-10*u, cy-16*u, cx+10*u, cy-2*u], fill=(255,255,255), outline=ink, width=2)
        d.line([(cx-5*u, cy-9*u), (cx+5*u, cy-9*u)], fill=acc, width=3)
    elif kind == "flame":
        d.polygon([(cx, y+5*u),(cx+11*u, cy+4*u),(cx+7*u, y+38*u),(cx-7*u, y+38*u),(cx-11*u, cy+4*u)], fill=(230, 110, 20))
        d.polygon([(cx, cy+2*u),(cx+5*u, cy+10*u),(cx-5*u, cy+10*u)], fill=(250, 200, 60))
    elif kind == "crowd":
        for dx, dy in ((-12, 2), (0, -6), (12, 2)):
            d.ellipse([cx+dx*u-6*u, cy+dy*u-10*u, cx+dx*u+6*u, cy+dy*u+2*u], fill=ink)
            d.pieslice([cx+dx*u-8*u, cy+dy*u+2*u, cx+dx*u+8*u, cy+dy*u+18*u], start=180, end=360, fill=acc)
    elif kind == "cross":
        d.rectangle([cx-5*u, y+7*u, cx+5*u, y+39*u], fill=(29,122,58))
        d.rectangle([x+7*u, cy-5*u, x+39*u, cy+5*u], fill=(29,122,58))
    elif kind == "scales":
        d.line([(cx, y+8*u), (cx, y+34*u)], fill=ink, width=3)
        d.line([(x+8*u, y+13*u), (x+38*u, y+13*u)], fill=ink, width=3)
        for px in (x+10*u, x+36*u):
            d.line([(px, y+13*u), (px-7*u, y+24*u)], fill=ink, width=2)
            d.line([(px, y+13*u), (px+7*u, y+24*u)], fill=ink, width=2)
            d.pieslice([px-8*u, y+20*u, px+8*u, y+30*u], start=0, end=180, fill=acc)
        d.line([(cx-10*u, y+38*u), (cx+10*u, y+38*u)], fill=ink, width=3)
    elif kind == "tornado":
        for i, wdt in enumerate((34, 28, 21, 14, 8)):
            yy = y + (8 + i * 7) * u
            d.line([(cx - wdt*u/2, yy), (cx + wdt*u/2, yy)], fill=(17,122,139), width=3)
    elif kind == "wrench":
        d.ellipse([cx-4*u, y+6*u, cx+12*u, y+22*u], outline=ink, width=5)
        d.line([(cx+2*u, cy+2*u), (x+12*u, y+38*u)], fill=ink, width=6)
    elif kind == "badge":
        d.polygon([(cx, y+5*u),(cx+5*u, cy-2*u),(cx+14*u, cy-2*u),(cx+7*u, cy+4*u),(cx+10*u, y+38*u),(cx, cy+10*u),(cx-10*u, y+38*u),(cx-7*u, cy+4*u),(cx-14*u, cy-2*u),(cx-5*u, cy-2*u)], fill=(230,170,30), outline=ink)
    elif kind == "bottle":
        d.rectangle([cx-4*u, y+5*u, cx+4*u, y+14*u], fill=ink)
        d.polygon([(cx-4*u, y+14*u),(cx+4*u, y+14*u),(cx+10*u, y+22*u),(cx+10*u, y+40*u),(cx-10*u, y+40*u),(cx-10*u, y+22*u)], fill=(90,120,60))
        d.line([(cx-10*u, cy+8*u), (cx+10*u, cy+8*u)], fill=acc, width=3)
    elif kind == "paw":
        d.ellipse([cx-9*u, cy+2*u, cx+9*u, cy+16*u], fill=(220,130,30))
        for dx, dy in ((-13,-6), (-5,-11), (5,-11), (13,-6)):
            d.ellipse([cx+dx*u-4*u, cy+dy*u-4*u, cx+dx*u+4*u, cy+dy*u+4*u], fill=(220,130,30))
    elif kind == "cart":
        d.rectangle([x+10*u, y+12*u, x+38*u, y+30*u], outline=ink, width=3)
        d.line([(x+6*u, y+8*u), (x+11*u, y+12*u)], fill=ink, width=3)
        for px in (x+15*u, x+33*u):
            d.ellipse([px-4*u, y+33*u, px+4*u, y+41*u], fill=acc)
    elif kind == "candle":
        d.rectangle([cx-7*u, cy+2*u, cx+7*u, y+40*u], fill=(240,230,200), outline=ink, width=2)
        d.polygon([(cx, y+6*u),(cx+5*u, cy-2*u),(cx-5*u, cy-2*u)], fill=(240,160,30))
    elif kind == "btc":
        d.ellipse([cx-15*u, cy-15*u, cx+15*u, cy+15*u], fill=(240,160,30), outline=ink, width=2)
        centred(cx, cy-10*u, "B", font(SANS_B, int(20*u)), (255,255,255))
    elif kind == "car":
        d.polygon([(x+6*u, cy+8*u),(x+14*u, cy-4*u),(x+28*u, cy-8*u),(x+36*u, cy+2*u),(x+40*u, cy+8*u)], fill=acc)
        d.rectangle([x+4*u, cy+8*u, x+42*u, cy+14*u], fill=ink)
        for px in (x+13*u, x+33*u):
            d.ellipse([px-6*u, cy+10*u, px+6*u, cy+22*u], fill=ink)
            d.ellipse([px-2*u, cy+14*u, px+2*u, cy+18*u], fill=(255,255,255))
    elif kind in ("ball", "ball2", "ball3"):
        col = {"ball": (31,95,168), "ball2": (178,34,34), "ball3": (29,122,58)}[kind]
        d.ellipse([cx-14*u, cy-14*u, cx+14*u, cy+14*u], fill=(255,255,255), outline=ink, width=2)
        d.polygon([(cx, cy-6*u),(cx+6*u, cy-1*u),(cx+4*u, cy+6*u),(cx-4*u, cy+6*u),(cx-6*u, cy-1*u)], fill=col)
    elif kind == "oval":
        d.ellipse([x+5*u, cy-9*u, x+41*u, cy+9*u], fill=(140,80,40), outline=ink, width=2)
        d.line([(cx-6*u, cy), (cx+6*u, cy)], fill=(255,255,255), width=2)
    elif kind == "trophy":
        d.pieslice([cx-13*u, y+6*u, cx+13*u, y+30*u], start=0, end=180, fill=(230,170,30), outline=ink, width=2)
        d.rectangle([cx-3*u, y+24*u, cx+3*u, y+34*u], fill=(230,170,30))
        d.rectangle([cx-9*u, y+34*u, cx+9*u, y+39*u], fill=ink)
    elif kind in ("bat", "bat2", "bat3"):
        col = {"bat": (31,95,168), "bat2": (108,52,131), "bat3": (29,122,58)}[kind]
        d.polygon([(cx+2*u, y+6*u),(cx+9*u, y+10*u),(cx-2*u, y+32*u),(cx-8*u, y+28*u)], fill=(220,190,140), outline=ink)
        d.line([(cx+6*u, y+8*u), (cx+13*u, y+2*u)], fill=ink, width=3)
        d.ellipse([cx-14*u, cy+8*u, cx-4*u, cy+18*u], fill=col)
    elif kind == "bike":
        for px in (x+12*u, x+34*u):
            d.ellipse([px-8*u, cy+4*u, px+8*u, cy+20*u], outline=ink, width=3)
        d.line([(x+12*u, cy+12*u), (cx, cy-6*u)], fill=acc, width=3)
        d.line([(cx, cy-6*u), (x+34*u, cy+12*u)], fill=acc, width=3)
        d.line([(x+12*u, cy+12*u), (x+34*u, cy+12*u)], fill=acc, width=3)
    elif kind == "pad":
        d.rounded_rectangle([x+6*u, cy-9*u, x+40*u, cy+13*u], radius=8, fill=ink)
        d.ellipse([x+30*u, cy-4*u, x+35*u, cy+1*u], fill=(240,160,30))
        d.ellipse([x+34*u, cy+2*u, x+39*u, cy+7*u], fill=(31,95,168))
        # D-pad cross
        d.rectangle([x+13*u, cy-5*u, x+17*u, cy+7*u], fill=(255,255,255))
        d.rectangle([x+10*u, cy-1*u, x+20*u, cy+3*u], fill=(255,255,255))
    elif kind == "waves":
        for i in range(3):
            yy = y + (14 + i * 9) * u
            pts = [(x + (6 + j * 4) * u, yy + (3 if j % 2 else -3) * u) for j in range(9)]
            d.line(pts, fill=(31,95,168), width=3)
    elif kind == "shoe":
        d.polygon([(x+6*u, cy+10*u),(x+6*u, cy-2*u),(x+16*u, cy+2*u),(x+30*u, cy+6*u),(x+40*u, cy+10*u)], fill=acc)
        d.line([(x+5*u, cy+13*u), (x+41*u, cy+13*u)], fill=ink, width=3)

GRID_Y0 = 262
d.text((M, GRID_Y0), "TODAY'S STORIES", font=font(SANS_B, 15), fill=NAVY)
d.line([(M + 150, GRID_Y0 + 8), (W - M, GRID_Y0 + 8)], fill=BORDER, width=1)

GY = GRID_Y0 + 20
COLS, ROWS, GAP = 4, 8, 8
CW = (W - 2 * M - (COLS - 1) * GAP) / COLS
RH = (956 - GY - (ROWS - 1) * GAP) / ROWS
hf, sf, rf, pf2 = font(SANS_B, 14), font(SANS, 10), font(SANS_B, 9), font(SANS_B, 9)

for i, (region, head, sub, pill, ic, tint) in enumerate(PANELS):
    n = i + 1
    col, row = i % COLS, i // COLS
    x = M + col * (CW + GAP)
    y = GY + row * (RH + GAP)
    d.rounded_rectangle([x, y, x + CW, y + RH], radius=6, fill=CARD, outline=BORDER, width=1)
    # badge
    d.ellipse([x + 4, y + 4, x + 26, y + 26], fill=RED)
    centred(x + 15, y + 8, str(n), font(SANS_B, 12), (255, 255, 255))
    # region
    d.text((x + 31, y + 7), region, font=rf, fill=GREY)
    # pill
    pw = text_w(pill, pf2) + 10
    d.rounded_rectangle([x + CW - pw - 5, y + 5, x + CW - 5, y + 19], radius=7, fill=PILL[pill])
    centred(x + CW - pw / 2 - 5, y + 7, pill, pf2, (255, 255, 255))
    # icon
    d.rounded_rectangle([x + 6, y + 30, x + 52, y + RH - 6], radius=5, fill=tint)
    icon(ic, x + 6, y + 30 + (RH - 36 - 46) / 2, 46)
    # headline + sub (sub gets 2 lines only under a 1-line headline)
    tx, tw = x + 58, CW - 64
    lines = wrap(head, hf, tw, 2)
    for j, ln in enumerate(lines):
        d.text((tx, y + 28 + j * 16), ln, font=hf, fill=INK)
    sy = y + 28 + len(lines) * 16 + 2
    max_sub = 2 if len(lines) == 1 else 1
    for j, ln in enumerate(wrap(sub, sf, tw, max_sub)):
        d.text((tx, sy + j * 11), ln, font=sf, fill=GREY)

# 32nd cell: by the numbers
x = M + 3 * (CW + GAP)
y = GY + 7 * (RH + GAP)
d.rounded_rectangle([x, y, x + CW, y + RH], radius=6, fill=NAVY)
d.text((x + 10, y + 6), "6 DEC BY THE NUMBERS", font=font(SANS_B, 11), fill=(255, 255, 255))
nums = ["$43,168  Bitcoin, 00:10 UTC", "80,000  without power, Luhansk",
        "45  Mexican cities marching", "54  teams in Euro 2028 draw"]
for j, t in enumerate(nums):
    d.text((x + 10, y + 24 + j * 13), t, font=font(SANS, 10), fill=(220, 230, 245))

# ---------------------------------------------------------------- strips
SY = 960
d.rounded_rectangle([M, SY, W - M, SY + 26], radius=5, fill=INK)
strip = "MARKETS & TODAY:  BTC $43,168 −3.7%  ·  RBA warns on private credit, decision Tue  ·  Euro draw 17:00 GMT  ·  F1 finale, Abu Dhabi"
d.text((M + 12, SY + 6), strip, font=font(SANS_B, 12), fill=(255, 255, 255))

d.text((M, 996), "Date-check: every story sourced to 6 Dec 2026 reporting — sources in repo SOURCES.md",
       font=font(SANS, 11), fill=GREY)
fr = "make.fun news-image-20261206"
d.text((W - M - text_w(fr, font(SANS_B, 11)), 996), fr, font=font(SANS_B, 11), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
