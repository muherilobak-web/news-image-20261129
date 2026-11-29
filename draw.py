#!/usr/bin/env python3
"""Draw THE WORLD front page for Sunday 29 November 2026.

Pure PIL, no network, no randomness, no system time, no external files.
Writes a deterministic 1024x1024 PNG. Usage:
    python3 draw.py [output_path]
Default output is entry.png next to this file.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

# ---- palette (from the brief) ----
PAPER = (247, 242, 231)      # #F7F2E7 warm newsprint
INK = (17, 17, 17)           # #111111
RED = (166, 25, 46)          # #A6192E newspaper red
SPAIN_RED = (140, 29, 24)    # #8C1D18 warm Spanish red
SPAIN_GOLD = (241, 191, 0)   # #F1BF00
TAIWAN_GREEN = (31, 92, 77)  # #1F5C4D dark emerald
AFGHAN_GREY = (58, 58, 58)   # #3A3A3A sombre grey
AFGHAN_ORANGE = (224, 120, 64)  # #E07840 soft orange
BONE = (255, 253, 245)       # #FFFDF5 bottom-row panels
STRIP_BG = (239, 232, 214)   # #EFE8D6 brief strip
WHITE = (255, 255, 255)
GREY_LINE = (120, 115, 100)
LIGHT_GREY = (200, 194, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, leading, fill):
    """Draw wrapped text; returns y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=font(SANS_B, 16), fill=color)
    return y + 20


def centre(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


# ---- canvas ----
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

MX = 16            # side margin
RX = W - MX        # right edge of content (1008)
CW = RX - MX       # content width (992)


def panel(x0, y0, x1, y1, fill=BONE, outline=INK, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


# ================= MASTHEAD (y 0..102) =================
d.text((MX, 12), "WORLD NEWS", font=font(SANS_B, 15), fill=INK)
right_tag = "PRICE: FREE"
d.text((RX - d.textlength(right_tag, font=font(SANS_B, 15)), 12),
       right_tag, font=font(SANS_B, 15), fill=INK)

centre(d, W // 2, 6, "THE WORLD", font(SERIF_B, 62), INK)
# double rule under masthead
d.line([(MX, 80), (RX, 80)], fill=INK, width=3)
d.line([(MX, 85), (RX, 85)], fill=INK, width=1)
# dateline, flanked by thin rules
dateline = "Sunday 29 November 2026"
dl_w = d.textlength(dateline, font=font(SERIF, 19))
dl_x = (W - dl_w) / 2
d.line([(MX, 97), (dl_x - 14, 97)], fill=GREY_LINE, width=1)
d.line([(dl_x + dl_w + 14, 97), (RX, 97)], fill=GREY_LINE, width=1)
d.text((dl_x, 88), dateline, font=font(SERIF, 19), fill=INK)

# ================= HERO: SPAIN (x 16..508, y 110..650) =================
HX0, HY0, HX1, HY1 = MX, 110, 508, 650
panel(HX0, HY0, HX1, HY1, fill=BONE)
# --- hero illustration: Spanish red field, gold band, ballot box ---
IX0, IY0, IX1, IY1 = HX0 + 1, HY0 + 1, HX1 - 1, 272
d.rectangle([IX0, IY0, IX1, IY1], fill=SPAIN_RED)
# gold band across the top of the illustration
d.rectangle([IX0, IY0, IX1, IY0 + 26], fill=SPAIN_GOLD)
d.rectangle([IX0, IY0 + 26, IX1, IY0 + 30], fill=WHITE)
# small striped flags (red-gold-red) on a white backing, left and right
for fx in (IX0 + 16, IX1 - 60):
    d.rectangle([fx, IY0 + 40, fx + 46, IY0 + 74], fill=WHITE)
    d.rectangle([fx + 2, IY0 + 42, fx + 44, IY0 + 52], fill=SPAIN_RED)
    d.rectangle([fx + 2, IY0 + 52, fx + 44, IY0 + 62], fill=SPAIN_GOLD)
    d.rectangle([fx + 2, IY0 + 62, fx + 44, IY0 + 72], fill=SPAIN_RED)
    d.line([(fx + 2, IY0 + 74), (fx + 2, IY0 + 100)], fill=WHITE, width=2)
# big "176" with its label, in the clear space at lower left
centre(d, IX0 + 78, IY0 + 82, "176", font(SERIF_B, 44), WHITE)
centre(d, IX0 + 78, IY1 - 26, "SEATS FOR A", font(SANS_B, 11), SPAIN_GOLD)
centre(d, IX0 + 78, IY1 - 13, "MAJORITY", font(SANS_B, 11), SPAIN_GOLD)
# parliament silhouette (square + dome) on the right
px0, py0 = IX1 - 132, IY1 - 70
d.rectangle([px0, py0 + 34, px0 + 118, IY1 - 6], fill=(94, 16, 13))
d.rectangle([px0 + 8, py0 + 18, px0 + 110, py0 + 34], fill=(94, 16, 13))
d.pieslice([px0 + 38, py0 - 6, px0 + 80, py0 + 30], 180, 360,
           fill=(94, 16, 13))
for cx in range(px0 + 16, px0 + 112, 18):
    d.rectangle([cx, py0 + 44, cx + 8, IY1 - 14], fill=SPAIN_GOLD)
# ballot box centre
bx0, by0 = IX0 + 168, IY0 + 80
d.rectangle([bx0, by0, bx0 + 140, by0 + 74], fill=WHITE)
d.rectangle([bx0, by0, bx0 + 140, by0 + 16], fill=(230, 222, 205))
d.rectangle([bx0 + 50, by0 + 6, bx0 + 90, by0 + 11], fill=INK)
# ballot paper going in
d.polygon([(bx0 + 56, by0 - 32), (bx0 + 90, by0 - 32),
           (bx0 + 86, by0 + 6), (bx0 + 60, by0 + 6)], fill=WHITE)
d.line([(bx0 + 62, by0 - 22), (bx0 + 84, by0 - 22)], fill=RED, width=2)
d.line([(bx0 + 62, by0 - 13), (bx0 + 84, by0 - 13)], fill=RED, width=2)
d.line([(bx0 + 62, by0 - 4), (bx0 + 78, by0 - 4)], fill=RED, width=2)

# --- hero text ---
ty = 282
ty = kicker(d, HX0 + 14, ty, "SPAIN")
d.text((HX0 + 14, ty), "SPAIN DECIDES", font=font(SERIF_B, 46), fill=INK)
ty += 54
ty = draw_wrapped(d, "Snap election could end eight years of Socialist rule",
                  font(SERIF, 23), HX0 + 14, ty, HX1 - HX0 - 28, 28, INK)
ty += 4
hero_body = (
    "More than 38.6 million Spaniards vote today in a snap general "
    "election. Final polls put the conservative People's Party near 31%, "
    "the Socialists near 29% and Vox near 18%. A majority needs 176 of "
    "350 seats; the People's Party and Vox are projected near 190. Polls "
    "close at 8 p.m.; first results follow about an hour later."
)
ty = draw_wrapped(d, hero_body, font(SERIF, 20), HX0 + 14, ty,
                  HX1 - HX0 - 28, 25, INK)

# ================= RIGHT COLUMN (x 520..1008) =================
RX0, RX1 = 520, RX
# ---- Taiwan (y 110..375) ----
TX0, TY0, TX1, TY1 = RX0, 110, RX1, 375
panel(TX0, TY0, TX1, TY1, fill=BONE)
# illustration band: emerald sea, green island oval, atom symbol, planes
d.rectangle([TX0 + 1, TY0 + 1, TX1 - 1, TY0 + 36], fill=TAIWAN_GREEN)
d.ellipse([TX0 + 30, TY0 + 6, TX0 + 150, TY0 + 32], fill=(46, 140, 110))
d.ellipse([TX0 + 60, TY0 + 10, TX0 + 120, TY0 + 28], fill=(120, 200, 160))
# atom symbol (three crossed ellipses) for the nuclear referendum
ax, ay = TX1 - 90, TY0 + 19


def rotated_ellipse(cx, cy, rx, ry, deg, outline, width=2):
    pts = []
    th = math.radians(deg)
    for k in range(49):
        a = 2 * math.pi * k / 48
        x = rx * math.cos(a)
        y = ry * math.sin(a)
        pts.append((cx + x * math.cos(th) - y * math.sin(th),
                    cy + x * math.sin(th) + y * math.cos(th)))
    d.line(pts + [pts[0]], fill=outline, width=width)


for ang in (0, 60, 120):
    rotated_ellipse(ax, ay, 16, 6, ang, WHITE)
d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=SPAIN_GOLD)
# small planes (triangle + wing) in the sky band
for pxx in (TX0 + 190, TX0 + 250):
    d.polygon([(pxx, TY0 + 10), (pxx + 16, TY0 + 16), (pxx, TY0 + 22)],
              fill=WHITE)
    d.line([(pxx + 2, TY0 + 16), (pxx + 18, TY0 + 16)], fill=WHITE, width=2)
ty = TY0 + 44
ty = kicker(d, TX0 + 12, ty, "TAIWAN")
d.text((TX0 + 12, ty), "TAIWAN SPLITS THE MAP",
       font=font(SERIF_B, 29), fill=INK)
ty += 36
ty = draw_wrapped(d, "Ruling party doubles its local seats; nuclear vote passes",
                  font(SERIF, 19), TX0 + 12, ty, TX1 - TX0 - 24, 22, INK)
ty += 2
taiwan_body = (
    "Final counts give the KMT 11 of 22 city and county posts, the DPP 10 "
    "and an independent 1. The DPP doubles from 5 in 2022, taking "
    "Taichung. Nuclear power wins, 7.4 million to "
    "4.6 million. China sent 33 warplanes and 8 warships."
)
ty = draw_wrapped(d, taiwan_body, font(SERIF, 18), TX0 + 12, ty,
                  TX1 - TX0 - 24, 22, INK)

# ---- Afghanistan (y 387..650) ----
AX0, AY0, AX1, AY1 = RX0, 387, RX1, 650
panel(AX0, AY0, AX1, AY1, fill=BONE)
# illustration band: dusky sky, flat school, thin smoke
d.rectangle([AX0 + 1, AY0 + 1, AX1 - 1, AY0 + 40], fill=AFGHAN_GREY)
d.rectangle([AX0 + 1, AY0 + 30, AX1 - 1, AY0 + 40], fill=(88, 80, 70))
d.ellipse([AX1 - 70, AY0 + 6, AX1 - 46, AY0 + 30], fill=AFGHAN_ORANGE)
# school block with small windows
d.rectangle([AX0 + 24, AY0 + 14, AX0 + 190, AY0 + 40], fill=(30, 30, 30))
for wx in range(AX0 + 34, AX0 + 186, 20):
    d.rectangle([wx, AY0 + 20, wx + 10, AY0 + 30], fill=SPAIN_GOLD)
# thin smoke rising in the distance
for i, (sx, sy, sr) in enumerate(((AX0 + 250, AY0 + 26, 4),
                                  (AX0 + 258, AY0 + 18, 5),
                                  (AX0 + 250, AY0 + 10, 6))):
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
              fill=(150, 145, 135))
ty = AY0 + 48
ty = kicker(d, AX0 + 12, ty, "AFGHANISTAN")
d.text((AX0 + 12, ty), "10 PUPILS KILLED IN BLAST",
       font=font(SERIF_B, 28), fill=INK)
ty += 36
ty = draw_wrapped(d, "Explosives depot explodes beside a middle school",
                  font(SERIF, 19), AX0 + 12, ty, AX1 - AX0 - 24, 22, INK)
ty += 2
afghan_body = (
    "Ten people die and 110 are injured, most of them children, at Shagai "
    "Middle School in Asadabad, Kunar, when a mining explosives depot "
    "beside the school explodes. Officials blame negligence."
)
ty = draw_wrapped(d, afghan_body, font(SERIF, 18), AX0 + 12, ty,
                  AX1 - AX0 - 24, 22, INK)

# ================= BOTTOM ROW (y 658..882, three panels) =================
BY0, BY1 = 656, 888
BW = (CW - 20) // 3  # 324
bottom_panels = [
    # (x0, kicker, headline_lines, body, illustration)
    (MX, "MYANMAR", ["WEDDING BOMBED,", "30 DEAD"],
     "Airstrikes kill at least 30 on Saturday \u2014 21 at a wedding in Moe "
     "Bye, including five children, and nine at a market in Mrauk-U. With "
     "29 killed at a school on Thursday, the toll passes 60 in three days.",
     "myanmar"),
    (MX + BW + 10, "ISRAEL", ["NETANYAHU OFFERS", "TO STEP ASIDE"],
     "Benjamin Netanyahu offers a unity government with rival Gadi "
     "Eisenkot as prime minister first, himself as alternate. They meet on "
     "Sunday; Eisenkot must form a government by 6 December after an "
     "inconclusive vote.",
     "israel"),
    (MX + 2 * (BW + 10), "LOS ANGELES", ["LA SHAKEN,", "NOT BROKEN"],
     "A magnitude 5.0 quake strikes off Manhattan Beach at 9:30 a.m., "
     "followed by more than 40 aftershocks, the strongest 4.6. No major "
     "damage or injuries; the largest quake in the LA area in 12 years.",
     "la"),
]
for bx0, kick, head_lines, body, kind in bottom_panels:
    bx1 = bx0 + BW
    panel(bx0, BY0, bx1, BY1, fill=BONE)
    # illustration strip (20 px) at the top of the panel
    iy0, iy1 = BY0 + 1, BY0 + 21
    if kind == "myanmar":
        d.rectangle([bx0 + 1, iy0, bx1 - 1, iy1], fill=(232, 150, 90))
        # tiered pagoda silhouette
        cx = bx0 + BW // 2
        d.rectangle([cx - 52, iy1 - 6, cx + 52, iy1], fill=(120, 60, 30))
        d.polygon([(cx - 40, iy1 - 6), (cx, iy1 - 16), (cx + 40, iy1 - 6)],
                  fill=(120, 60, 30))
        d.polygon([(cx - 26, iy1 - 16), (cx, iy1 - 20), (cx + 26, iy1 - 16)],
                  fill=(120, 60, 30))
        # distant plane
        d.polygon([(bx1 - 52, iy0 + 6), (bx1 - 38, iy0 + 11),
                   (bx1 - 52, iy0 + 16)], fill=(90, 50, 40))
    elif kind == "israel":
        d.rectangle([bx0 + 1, iy0, bx1 - 1, iy1], fill=(200, 220, 235))
        # two chairs side by side before a small parliament dome
        for chair_x in (bx0 + 60, bx0 + 130):
            d.rectangle([chair_x, iy1 - 12, chair_x + 34, iy1 - 4],
                        fill=(40, 70, 110))
            d.rectangle([chair_x, iy1 - 20, chair_x + 6, iy1 - 4],
                        fill=(40, 70, 110))
        d.rectangle([bx0 + 210, iy1 - 14, bx0 + 290, iy1], fill=(90, 110, 140))
        d.pieslice([bx0 + 232, iy1 - 20, bx0 + 268, iy1 - 6], 180, 360,
                   fill=(90, 110, 140))
    else:  # la
        d.rectangle([bx0 + 1, iy0, bx1 - 1, iy1], fill=(150, 200, 235))
        d.ellipse([bx1 - 52, iy0 + 3, bx1 - 32, iy0 + 23], fill=SPAIN_GOLD)
        # pier jutting into the sea + wavy sea lines
        d.rectangle([bx0 + 30, iy1 - 12, bx0 + 150, iy1 - 6], fill=(90, 70, 50))
        for wx in range(bx0 + 10, bx1 - 10, 26):
            d.line([(wx, iy1 - 3), (wx + 14, iy1 - 3)], fill=WHITE, width=2)
        # thin crack in the ground
        d.line([(bx0 + 200, iy1 - 2), (bx0 + 220, iy1 - 8),
                (bx0 + 240, iy1 - 3)], fill=INK, width=1)
    ty = BY0 + 24
    ty = kicker(d, bx0 + 12, ty, kick)
    for line in head_lines:
        d.text((bx0 + 12, ty), line, font=font(SERIF_B, 24), fill=INK)
        ty += 26
    ty += 1
    ty = draw_wrapped(d, body, font(SERIF, 17), bx0 + 12, ty,
                      BW - 24, 18, INK)

# ================= BRIEF STRIP (y 890..992) =================
d.rectangle([MX, 896, RX, 992], fill=STRIP_BG, outline=INK, width=1)
briefs = [
    "New Zealand: coalition talks go on; Luxon one seat short at 65 of 130",
    "Ukraine: Russia claims 1,246 drones downed; Kyiv offers a Black Sea ceasefire",
    "Gaza: Israeli strike kills two MSF staff; 17 MSF staff now dead in Gaza",
    "Iran: army chief says the Strait of Hormuz stays closed until terms are met",
    "Argentina: court rejects bid to stop UK oil drilling near the Falklands",
    "WHO: measles immunity gaps \u2014 South-East Asia holds 47% of global cases",
]
sy = 896
for item in briefs:
    d.text((MX + 10, sy), "\u2022  " + item, font=font(SANS, 15), fill=INK)
    sy += 16

# ================= FOOTER (y 996..1014; nothing at y >= 1018) =================
footer = "Sources: Reuters, AP, AFP, ANI, USGS, Taiwan CEC \u2014 29 Nov 2026"
centre(d, W // 2, 998, footer, font(SERIF, 14), INK)

# ================= SAVE =================
out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path, "PNG")
print("wrote", out_path, img.size)


