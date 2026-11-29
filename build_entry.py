#!/usr/bin/env python3
"""Build entry image for make.fun news-image-20261128.

Coded newspaper front-page infographic (PIL, no network, deterministic),
following the proven top-3 pattern (39-40 stories, 11-12 regions):
masthead + date, big-number strip, 3 heroes, 5 medium cards, dotted
world map + region bars + red DATE CHECK box, 32 numbered briefs,
footer with the one-day assertion + sources.

40 stories total: 3 heroes + 5 medium + 32 briefs.
Careful wording per research (see ../makefun-news-image-20261128-research.md):
Hormuz is "IRGC claims / US disputes", never stated as fact; the Spain
story is the eve of Sunday's vote; oil prices and Friday market closes are
not used; Wed/Thu/Fri stories live only in DATE CHECK, never as Saturday
heroes. Output: assets/entry.png (1024x1024, palettised PNG < 1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "entry.png")
W, H = 1024, 1024

INK = (17, 24, 39)
PAPER = (250, 246, 238)
RED = (178, 34, 34)
BLUE = (30, 64, 175)
GOLD = (180, 130, 20)

def F(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

c = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(c)

# ---- Masthead (0-88) ----
d.rectangle([0, 0, W, 88], fill=INK)
d.text((24, 8), "THE WORLD IN ONE DAY", font=F(46), fill=(255, 255, 255))
d.text((24, 58), "Saturday 28 November 2026", font=F(22), fill=(253, 203, 88))
d.text((W - 24, 14), "40 STORIES", font=F(24), fill=(255, 255, 255), anchor="ra")
d.text((W - 24, 46), "9 REGIONS  ·  5 CONTINENTS", font=F(16), fill=(200, 210, 230), anchor="ra")

# ---- Big-number strip (96-152) ----
nums = [("1,246", "drones Russia says it downed"),
        ("173", "votes decide Yunlin, Taiwan"),
        ("114.81", "Malinin's world-record score"),
        ("M5.0", "LA quake — biggest in 12 years")]
d.rectangle([0, 94, W, 154], fill=(255, 255, 255))
d.line([0, 94, W, 94], fill=INK, width=3)
d.line([0, 154, W, 154], fill=INK, width=3)
for i, (n, lab) in enumerate(nums):
    x = 24 + i * 256
    d.text((x, 100), n, font=F(34), fill=RED if i == 0 else INK)
    d.text((x, 134), lab, font=F(13), bold=False, fill=(55, 65, 81))

# ---- Heroes (160-430), 3 cards ----
def hero(x, y, w, h, bg, kicker, title, fact, art):
    d.rectangle([x, y, x + w, y + h], fill=bg, outline=INK, width=2)
    art(x, y, w, h)
    d.rectangle([x, y + h - 108, x + w, y + h], fill=(255, 255, 255))
    d.text((x + 10, y + h - 104), kicker, font=F(13), fill=RED)
    for j, line in enumerate(wrap(d, title, F(19), w - 20)):
        d.text((x + 10, y + h - 84 + j * 22), line, font=F(19), fill=INK)
    for j, line in enumerate(wrap(d, fact, F(13, False), w - 20)):
        d.text((x + 10, y + h - 40 + j * 16), line, font=F(13), bold=False, fill=(55, 65, 81))

def art_taiwan(x, y, w, h):
    # ballot box + vote tally bars (KMT blue, DPP green)
    d.rectangle([x, y, x + w, y + 162], fill=(30, 64, 175))
    d.rectangle([x + 18, y + 88, x + 128, y + 162], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 18, y + 78, x + 128, y + 92], fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + 34, y + 112), "VOTE", font=F(22), fill=RED)
    d.rectangle([x + 150, y + 30, x + 150 + 132, y + 52], fill=(255, 255, 255))
    d.text((x + 156, y + 34), "KMT 11", font=F(16), fill=INK)
    d.rectangle([x + 150, y + 62, x + 150 + 120, y + 84], fill=(22, 163, 74))
    d.text((x + 156, y + 66), "DPP 10", font=F(16), fill=(255, 255, 255))
    d.text((x + 150, y + 96), "NUCLEAR: YES 62%", font=F(15), fill=(253, 203, 88))
    d.text((x + 150, y + 122), "YUNLIN: 173 VOTES", font=F(15), fill=(255, 255, 255))

def art_victoria(x, y, w, h):
    # Australian night sky: stars + big 64
    d.rectangle([x, y, x + w, y + 162], fill=(0, 40, 85))
    for (sx, sy, r) in [(40, 24, 5), (90, 48, 4), (150, 20, 5), (210, 40, 4),
                        (270, 22, 5), (300, 60, 4), (60, 70, 3), (180, 70, 3)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(255, 255, 255))
    d.text((x + 18, y + 82), "COALITION", font=F(24), fill=(255, 255, 255))
    d.text((x + 18, y + 112), "64 SEATS", font=F(30), fill=(253, 203, 88))
    d.text((x + 210, y + 118), "LABOR OUT", font=F(16), fill=(255, 255, 255))

def art_afghan(x, y, w, h):
    # schoolhouse silhouette, sombre dusk sky
    d.rectangle([x, y, x + w, y + 162], fill=(64, 48, 64))
    d.rectangle([x + 60, y + 70, x + 260, y + 162], fill=(17, 24, 39))
    d.polygon([(x + 40, y + 74), (x + 160, y + 30), (x + 280, y + 74)], fill=(17, 24, 39))
    for k in range(3):
        d.rectangle([x + 82 + k * 62, y + 100, x + 118 + k * 62, y + 132], fill=(253, 203, 88))
    d.text((x + 14, y + 8), "ASADABAD, KUNAR", font=F(15), fill=(255, 255, 255))
    d.text((x + w - 14, y + 8), "10 KILLED", font=F(15), fill=(255, 120, 120), anchor="ra")

hero(16, 162, 320, 268, (255, 255, 255), "1  TAIWAN VOTES",
     "KMT 11, DPP 10 — nuclear vote passes",
     "DPP flips six counties incl. Taichung. Nuclear yes 62%.", art_taiwan)
hero(352, 162, 320, 268, (255, 255, 255), "2  VICTORIA FLIPS",
     "Coalition landslide ends 12 years of Labor",
     "Jess Wilson to be premier. Premier Carroll loses his own seat. One Nation 20.1%.", art_victoria)
hero(688, 162, 320, 268, (255, 255, 255), "3  AFGHAN SCHOOL BLAST",
     "10 students killed, ~110 wounded",
     "Blast beside a school in Asadabad, Kunar. Mostly children. Taliban blames a depot.", art_afghan)

# ---- Medium row (438-588), 5 cards ----
def medium(x, y, w, h, num, color, title, fact):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 34], fill=color)
    d.text((x + 8, y + 7), num, font=F(16), fill=(255, 255, 255))
    for j, line in enumerate(wrap(d, title, F(15), w - 14)):
        d.text((x + 7, y + 40 + j * 18), line, font=F(15), fill=INK)
    for j, line in enumerate(wrap(d, fact, F(12, False), w - 14)):
        d.text((x + 7, y + 96 + j * 15), line, font=F(12), bold=False, fill=(55, 65, 81))

medium(16, 438, 192, 150, "4  DRONES", (178, 34, 34), "Russia claims 1,246 drones downed",
       "Near-record night. 9 killed across Ukraine, 7 in Nizhyn.")
medium(216, 438, 192, 150, "5  LA QUAKE", (8, 145, 178), "M5.0 shakes Los Angeles coast",
       "40+ aftershocks; Delta jet aborts landing.")
medium(416, 438, 192, 150, "6  SPAIN", (30, 64, 175), "Spain votes Sunday — right leads",
       "Right leads polls; court bars thousands of new citizens.")
medium(616, 438, 192, 150, "7  HOUTHI–SAUDI", (178, 34, 34), "Missiles at Riyadh intercepted",
       "Houthis claim airport, refinery. 86 air strikes.")
medium(816, 438, 192, 150, "8  HORMUZ", (178, 34, 34), "IRGC claims two tankers mined",
       "CENTCOM calls it a fabrication.")

# ---- Map band (596-780) ----
d.rectangle([16, 596, 560, 780], fill=(219, 234, 254), outline=INK, width=2)
d.text((28, 602), "WHERE IT HAPPENED", font=F(16), fill=INK)
for (cx, cy, rx, ry) in [(120, 680, 70, 38), (150, 745, 38, 28), (300, 665, 30, 30),
                          (320, 720, 42, 34), (440, 680, 95, 42), (500, 750, 30, 20)]:
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 255, 255), outline=(30, 64, 175))
pins = [(500, 668, "1"), (520, 748, "2"), (400, 690, "3"), (330, 652, "4"),
        (110, 690, "5"), (280, 690, "6"), (360, 712, "7"), (378, 700, "8")]
for (px, py, n) in pins:
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
    d.text((px, py), n, font=F(11), fill=(255, 255, 255), anchor="mm")
d.text((28, 758), "Pins 1–8: the hero and medium stories above.", font=F(11), bold=False, fill=(55, 65, 81))

# region bars + DATE CHECK (right column)
d.text((576, 600), "STORIES BY REGION", font=F(15), fill=INK)
regions = [("Europe", 8), ("Middle East", 6), ("Latin America", 5),
           ("East Asia", 3), ("North America", 3), ("Africa", 3),
           ("South Asia", 2), ("Oceania", 2), ("SE Asia", 1),
           ("World & science", 7)]
for i, (name, n) in enumerate(regions):
    y = 618 + i * 11
    d.text((576, y), f"{name} {n}", font=F(10), bold=False, fill=INK)
    d.rectangle([700, y + 1, 700 + n * 11, y + 9], fill=BLUE)
# DATE CHECK red box
d.rectangle([576, 730, 1008, 780], outline=RED, width=3)
d.text((584, 732), "DATE CHECK — NOT SATURDAY", font=F(11), fill=RED)
d.text((584, 744), "Ebola trial Fri 27 Nov · Argentina print ban Thu 26 Nov ·", font=F(10), bold=False, fill=INK)
d.text((584, 755), "UN hunger warning Fri 27 Nov · US GDP +4.3% Wed 25 Nov ·", font=F(10), bold=False, fill=INK)
d.text((584, 766), "Spain votes Sun 29 Nov · Kuwait blast Thu 26 Nov.", font=F(10), bold=False, fill=INK)

# ---- Numbered briefs (788-962), 2 columns x 16 ----
d.text((16, 786), "ALSO ON SATURDAY 28 NOVEMBER", font=F(16), fill=INK)
briefs = [
    "9  Myanmar wedding airstrike kills ~20, Shan State",
    "10  Gaza: Israeli strike kills two MSF clinic guards",
    "11  US disables Pacific Archer; Iran rial record low",
    "12  Netanyahu offers rotating premiership to Eisenkot",
    "13  Zelensky: Trump–Putin friendship is \u201cstrange\u201d",
    "14  EU fails to agree 2028–2034 budget; Ukraine loan stuck",
    "15  ITLOS rejects Argentina's Falklands drilling bid 18–3",
    "16  Germany approves biggest defence spend since Cold War",
    "17  Tirana student protests turn violent; 30 injured",
    "18  Canada court upholds Quebec religious symbols ban",
    "19  UK net migration falls to 77,000, lowest in ~30 years",
    "20  Storms flood Australia's east coast",
    "21  N. Korea hackers launder $6.3bn crypto haul",
    "22  Iraq moves to control Kurdish oil and borders",
    "23  El Niño floods hit Peru and Ecuador; 34 dead",
    "24  Peru military helicopter crash kills eight",
    "25  Kenya: cult leader Mackenzie guilty of 123 more deaths",
    "26  Migrant boats: 8 bodies off Canary Islands; 2 die off Greece",
    "27  Venezuela to repeal law barring opposition from office",
    "28  Turkey detains nine journalists in Halk TV probe",
    "29  India revives bill on seats and women's quota",
    "30  Uganda to pull troops from Lubero in DR Congo",
    "31  Mexico files complaint over DEA tip lines",
    "32  Lula picks banker Trabuco as finance minister",
    "33  WHO: measles progress stalled; deaths at historic low",
    "34  Denisovan remains + unknown lineage found in China",
    "35  Event Horizon Telescope images black hole jet in detail",
    "36  NASA Escapade probes photograph Earth en route to Mars",
    "37  OpenAI countersues Apple over trade secrets",
    "38  Malinin sets world record 114.81 at NHK Trophy Tokyo",
    "39  Palmeiras wins fourth Copa Libertadores title, 1–0",
    "40  Macy's 100th parade held two days late in New York",
]
for i, b in enumerate(briefs):
    x = 16 + (i // 16) * 500
    y = 806 + (i % 16) * 10
    d.text((x, y), b, font=F(10), bold=False, fill=INK)

# ---- Footer (968-1024) ----
d.rectangle([0, 968, W, H], fill=INK)
d.text((24, 976), "Every story here happened, or was first reported, on Saturday 28 November 2026.",
       font=F(14), fill=(255, 255, 255))
d.text((24, 996), "Sources: Reuters · AP · AFP · BBC · oneturn.news · The Guardian · Al Jazeera",
       font=F(12), bold=False, fill=(200, 210, 230))

c.convert("P", palette=Image.ADAPTIVE, colors=256).save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT), "bytes,", c.size)
