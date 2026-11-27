#!/usr/bin/env python3
"""Draw the entry image: a one-page newspaper front page summing up the
world news of Friday 27 November 2026.

Everything is drawn with PIL primitives and set in DejaVu; no photos, no
network, no fetched assets. Re-running this file reproduces entry.png
byte-for-byte. Output: entry.png, 1024x1024, under 1 MiB."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 239)
INK = (22, 22, 22)
NAVY = (18, 44, 88)
CRIMSON = (176, 32, 32)
GOLD = (182, 136, 42)
GREEN = (12, 100, 36)
TEAL = (13, 94, 90)
GREY = (98, 98, 98)
CARD = (255, 255, 255)
CREAM = (239, 232, 217)
SKY = (64, 128, 180)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def serif_b(size):
    return ImageFont.truetype(FDIR + "DejaVuSerif-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FDIR + "DejaVuSerif.ttf", size)


def sans_b(size):
    return ImageFont.truetype(FDIR + "DejaVuSans-Bold.ttf", size)


def sans(size):
    return ImageFont.truetype(FDIR + "DejaVuSans.ttf", size)


def wrap_lines(d, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    out, cur = [], ""
    for word in text.split():
        cand = word if not cur else cur + " " + word
        if d.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, font, max_w, fill=INK, gap=None):
    """Draw wrapped text; return the y just past the last line."""
    step = gap if gap is not None else int(font.size * 1.3)
    for line in wrap_lines(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=fill)
        y += step
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead: paper-white band, black serif nameplate, red dateline -----
d.rectangle([0, 0, W, 108], fill=CARD)
d.rectangle([0, 108, W, 112], fill=INK)
d.text((512, 6), "THE WORLD TODAY", font=serif_b(52), fill=INK, anchor="ma")
d.text((512, 66), "FRIDAY  ·  27 NOVEMBER 2026", font=sans_b(25),
       fill=CRIMSON, anchor="ma")

# ---- hero: Zelenskyy warns of a massive strike on the power grid ---------
hx, hy, hw, hh = 24, 124, W - 48, 272
d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=3, fill=CARD)
d.rectangle([hx, hy, hx + hw, hy + 8], fill=NAVY)
# lightning bolt over a grain ship, left
sx0, sy0 = 140, 252
# ship hull + containers
d.polygon([(sx0 - 62, sy0 + 8), (sx0 + 62, sy0 + 8), (sx0 + 48, sy0 + 34),
           (sx0 - 48, sy0 + 34)], fill=NAVY, outline=INK)
for i, cx in enumerate([sx0 - 40, sx0 - 12, sx0 + 16]):
    d.rectangle([cx, sy0 - 16, cx + 24, sy0 + 6], fill=CRIMSON if i == 1
                else SKY, outline=INK)
d.rectangle([sx0 + 40, sy0 - 26, sx0 + 48, sy0 + 6], fill=CARD, outline=INK)
# lightning bolt above the ship
bolt = [(sx0 + 6, sy0 - 84), (sx0 - 14, sy0 - 34), (sx0 + 2, sy0 - 34),
        (sx0 - 10, sy0 + 2), (sx0 + 18, sy0 - 46), (sx0 + 2, sy0 - 46),
        (sx0 + 22, sy0 - 84)]
d.polygon(bolt, fill=(255, 190, 40), outline=INK)
# hero copy
tx = 300
d.text((tx, hy + 20), "WAR  •  UKRAINE", font=sans_b(20), fill=NAVY)
d.text((tx, hy + 50), "Zelenskyy warns of a", font=serif_b(40), fill=INK)
d.text((tx, hy + 98), "massive strike on the grid", font=serif_b(40),
       fill=INK)
para(d, tx, hy + 158,
     "Russia hits two grain ships near Odesa; the IAEA seeks a "
     "ceasefire to repair Zaporizhzhia's power link.",
     serif(23), hw - (tx - hx) - 24, gap=30)
d.text((tx, hy + 240), "100,000 tons of grain hit; Trump presses Putin to pull back.",
       font=sans_b(19), fill=CRIMSON)

# ---- story cards ----------------------------------------------------------
gx, gy = 24, 410
pw, ph, gap = 304, 238, 14


def card(col, row, strip, kicker, head, summ, draw_icon, tag):
    x = gx + col * (pw + gap)
    y = gy + row * (ph + gap)
    d.rectangle([x, y, x + pw, y + ph], outline=INK, width=2, fill=CARD)
    d.rectangle([x, y, x + pw, y + 8], fill=strip)
    d.text((x + 14, y + 18), kicker, font=sans_b(15), fill=strip)
    draw_icon(x, y)
    d.text((x + 116, y + 54), tag, font=serif_b(20), fill=INK)
    end = para(d, x + 14, y + 98, head, serif_b(20), pw - 28, gap=25)
    para(d, x + 14, end + 6, summ, sans(15), pw - 28, gap=19)


def icon_globe(x, y):
    cx, cy = x + 56, y + 64
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=SKY, outline=INK,
              width=2)
    d.line([(cx - 30, cy), (cx + 30, cy)], fill=INK, width=2)
    d.ellipse([cx - 13, cy - 30, cx + 13, cy + 30], outline=INK, width=2)
    d.text((cx + 30, cy - 9), "%", font=serif_b(24), fill=CRIMSON)


def icon_eu(x, y):
    cx, cy = x + 56, y + 64
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=NAVY, outline=INK,
              width=2)
    for i in range(12):
        ang = i * math.pi / 6 - math.pi / 2
        px = cx + 20 * math.cos(ang)
        py = cy + 20 * math.sin(ang)
        d.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5],
                  fill=(255, 210, 60))


def icon_mine(x, y):
    cx, cy = x + 56, y + 64
    for i in range(8):
        ang = i * math.pi / 4
        x1 = cx + 20 * math.cos(ang)
        y1 = cy + 20 * math.sin(ang)
        x2 = cx + 32 * math.cos(ang)
        y2 = cy + 32 * math.sin(ang)
        d.line([(x1, y1), (x2, y2)], fill=INK, width=4)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=INK, outline=INK)
    d.ellipse([cx - 10, cy - 13, cx - 2, cy - 5], fill=CARD)


def icon_flame(x, y):
    cx, cy = x + 56, y + 64
    d.polygon([(cx, cy - 32), (cx + 22, cy - 4), (cx + 15, cy + 22),
               (cx - 15, cy + 22), (cx - 22, cy - 4)],
              fill=(230, 90, 20), outline=INK)
    d.polygon([(cx, cy - 6), (cx + 11, cy + 10), (cx - 11, cy + 10)],
              fill=(255, 190, 40))


def icon_storm(x, y):
    cx, cy = x + 56, y + 58
    d.ellipse([cx - 28, cy - 14, cx - 2, cy + 10], fill=GREY, outline=INK)
    d.ellipse([cx - 10, cy - 20, cx + 18, cy + 6], fill=GREY, outline=INK)
    d.ellipse([cx + 4, cy - 11, cx + 30, cy + 10], fill=GREY, outline=INK)
    d.rectangle([cx - 28, cy + 2, cx + 30, cy + 12], fill=GREY)
    for rx in [cx - 22, cx - 5, cx + 12]:
        d.line([(rx, cy + 17), (rx - 3, cy + 28)], fill=SKY, width=3)
    d.polygon([(cx + 24, cy + 14), (cx + 16, cy + 32), (cx + 24, cy + 32),
               (cx + 18, cy + 44), (cx + 34, cy + 24), (cx + 26, cy + 24),
               (cx + 36, cy + 14)], fill=(255, 190, 40), outline=INK)


card(0, 0, CRIMSON, "TRADE  •  WASHINGTON",
     "Tariff salvo stands: China 20%, EU capped at 15%",
     "New duties on 14 nations will not stack on July's tariffs; Vietnam "
     "races to close a US deal as 35% looms.",
     icon_globe, "No stacking")
card(1, 0, NAVY, "EUROPE  •  BRUSSELS",
     "EU leaders split on €45bn Ukraine loan",
     "A bloc-backed loan is on the table as leaders haggle over a €1.7 "
     "trillion seven-year budget.",
     icon_eu, "€45bn")
card(2, 0, (90, 40, 40), "ENERGY  •  GULF",
     "Mines hit two tankers near Oman",
     "Iran is blamed as two oil tankers strike mines off Khasab; Brent "
     "holds near $94.61; Israel warns of a chemical weapons programme.",
     icon_mine, "$94.61")
card(0, 1, (120, 84, 20), "DISASTER  •  EGYPT",
     "31 killed in Cairo tanker fire",
     "A fuel tanker overturns on the Ring Road in Giza, engulfing 27 "
     "vehicles; 21 people are injured.",
     icon_flame, "31 dead")
card(1, 1, TEAL, "USA  •  NEW YORK",
     "Storm grounds Thanksgiving travel",
     "Macy's 100th parade is postponed for the first time ever, to "
     "Saturday; 56-mph gusts at LaGuardia; Black Friday opens today.",
     icon_storm, "Parade delayed")

# ---- also today -----------------------------------------------------------
ax = gx + 2 * (pw + gap)
ay = gy + 1 * (ph + gap)
d.rectangle([ax, ay, ax + pw, ay + ph], outline=INK, width=2, fill=CREAM)
d.rectangle([ax, ay, ax + pw, ay + 8], fill=GOLD)
d.text((ax + 14, ay + 18), "ALSO TODAY", font=sans_b(15), fill=(120, 84, 20))
extra = [
    "Kim Jong Un orders tactical nuclear weapons spread wider.",
    "London Tube drivers begin eight straight days of winter strikes.",
    "Steelers release Aaron Rodgers after ten starts this season.",
    "BBC appeals in Trump's Florida defamation case.",
]
yy = ay + 46
for item in extra:
    yy = para(d, ax + 28, yy, "\u2022  " + item, sans(15), pw - 42, gap=18)
    yy += 6

# ---- footer ---------------------------------------------------------------
d.rectangle([24, 914, W - 24, 916], fill=GREY)
d.text((512, 926), "Six stories, one day  •  As reported 27 Nov 2026  •  "
       "Reuters / AP", font=sans(16), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
