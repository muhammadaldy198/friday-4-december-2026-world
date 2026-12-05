#!/usr/bin/env python3
"""Draw the Friday 4 December 2026 world broadsheet (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (246, 238, 220)
PAPER = (255, 253, 246)
INK = (20, 28, 45)
MUTED = (92, 86, 72)
RULE = (216, 205, 180)
RED = (180, 35, 24)
TEAL = (14, 124, 123)
BLUE = (36, 86, 166)
AMBER = (166, 106, 18)
GREEN = (46, 125, 50)
PLUM = (123, 63, 97)

NOTO = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(NOTO + name, size)

F_KICKER = font("NotoSans-Bold.ttf", 14)
F_TITLE = font("NotoSans-ExtraBold.ttf", 57)
F_SUB = font("NotoSans-Regular.ttf", 19)
F_STRIP = font("NotoSans-Bold.ttf", 17)
F_LABEL = font("NotoSans-Bold.ttf", 11.5)
F_HEAD = font("NotoSans-CondensedBold.ttf", 18)
F_DETAIL = font("NotoSans-Condensed.ttf", 13.5)
F_HERO_LABEL = font("NotoSans-Bold.ttf", 13)
F_HERO_HEAD = font("NotoSans-CondensedBold.ttf", 27)
F_HERO_DETAIL = font("NotoSans-Regular.ttf", 14.5)
F_FOOT = font("NotoSans-Bold.ttf", 14)
F_NUM = font("NotoSans-Bold.ttf", 11)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textlength(s, font=f)

def wrap(s, f, max_w, max_lines):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    assert len(lines) <= max_lines, f"too many lines ({len(lines)}): {s!r} -> {lines}"
    for line in lines:
        assert text_w(line, f) <= max_w, f"line too wide: {line!r} {text_w(line, f):.0f} > {max_w}"
    return lines

def draw_lines(x, y, lines, f, fill, leading):
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y

# ---------- header ----------
M = 22
RIGHT = W - M
d.rectangle([M, 16, RIGHT, 20], fill=INK)
d.text((M, 27), "WORLD BROADSHEET", font=F_KICKER, fill=RED)
right_kicker = "SIX CONTINENTS  ·  ONE DAY"
d.text((RIGHT - text_w(right_kicker, F_KICKER), 27), right_kicker, font=F_KICKER, fill=MUTED)
title = "FRIDAY 4 DECEMBER 2026"
assert text_w(title, F_TITLE) <= RIGHT - M
d.text((M - 2, 44), title, font=F_TITLE, fill=INK)
sub = "The world in one day — 28 dated stories, six continents"
d.text((M, 112), sub, font=F_SUB, fill=(52, 58, 74))
d.line([M, 140, RIGHT, 140], fill=RULE, width=1)

# date-check strip
strip_y = 148
d.rectangle([M, strip_y, RIGHT, strip_y + 34], fill=RED)
strip = "DATE CHECK — every story happened or was first reported Fri 4 Dec 2026"
assert text_w(strip, F_STRIP) <= RIGHT - M - 90, text_w(strip, F_STRIP)
d.ellipse([M + 12, strip_y + 7, M + 32, strip_y + 27], fill=(255, 255, 255))
d.line([(M + 16, strip_y + 17), (M + 21, strip_y + 22), (M + 29, strip_y + 11)], fill=RED, width=3)
d.text((M + 42, strip_y + 7), strip, font=F_STRIP, fill=(255, 255, 255))
tag = "28 / 28"
d.text((RIGHT - 14 - text_w(tag, F_STRIP), strip_y + 7), tag, font=F_STRIP, fill=(255, 214, 200))

# ---------- hero scenes (clean geometric) ----------
def scene_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 52, 78))
    for i in range(6):  # sea lines
        yy = y + h - 8 - i * 4
        d.line([x + 8 + (i % 3) * 26, yy, x + 58 + (i % 3) * 26, yy], fill=(90, 150, 180), width=2)
        d.line([x + w - 70 - (i % 2) * 20, yy, x + w - 14 - (i % 2) * 20, yy], fill=(90, 150, 180), width=2)
    hull_y = y + h - 26
    d.polygon([(x + 34, hull_y), (x + w - 34, hull_y), (x + w - 58, hull_y + 16), (x + 58, hull_y + 16)], fill=(28, 28, 34))
    d.rectangle([x + 52, hull_y - 14, x + 118, hull_y], fill=(196, 84, 40))
    d.rectangle([x + 122, hull_y - 14, x + 188, hull_y], fill=(214, 144, 44))
    d.rectangle([x + w - 92, hull_y - 26, x + w - 56, hull_y], fill=(232, 228, 216))
    for sx, sy, sr in [(158, 14, 9), (176, 8, 12), (196, 14, 8)]:  # smoke
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2], fill=(96, 104, 116))
    for fx, fh, col in [(148, 30, (200, 60, 26)), (166, 42, (232, 110, 30)), (184, 26, (245, 160, 40))]:
        d.polygon([(x + fx - 10, hull_y - 12), (x + fx + 10, hull_y - 12),
                   (x + fx + 3, hull_y - 12 - fh // 2), (x + fx - 2, hull_y - 12 - fh)], fill=col)
    for mx in (46, w - 46):  # mines in the water
        cx, cy = x + mx, y + h - 14
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(12, 12, 16))
        for dx, dy in [(-8, -4), (8, -4), (-8, 4), (8, 4), (0, -9)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=(12, 12, 16), width=3)

def scene_papua(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 64, 52))
    # island landmass with a mountain spine
    d.polygon([(x + 14, y + h - 12), (x + 52, y + 26), (x + 118, y + 14),
               (x + 196, y + 20), (x + w - 24, y + 34), (x + w - 40, y + h - 14),
               (x + 90, y + h - 6)], fill=(34, 104, 74))
    for mx, mh in [(86, 30), (138, 40), (192, 32), (240, 24)]:
        d.polygon([(x + mx - 26, y + h - 16), (x + mx + 26, y + h - 16),
                   (x + mx, y + h - 16 - mh)], fill=(22, 78, 56))
    dots = [(58, 34), (112, 26), (166, 30), (222, 26), (262, 40), (84, 50), (206, 52)]
    for dx, dy in dots:  # settlements
        d.ellipse([x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4], fill=(245, 176, 65))

def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 64))
    d.ellipse([x + w - 52, y + 8, x + w - 28, y + 32], fill=(240, 230, 200))
    buildings = [(24, 34, 52), (84, 20, 62), (154, 40, 48), (210, 26, 58)]
    for bx, top, bw in buildings:
        d.rectangle([x + bx, y + top, x + bx + bw, y + h], fill=(38, 50, 86))
        for r in range(3):
            for c in range(3):
                wx, wy = x + bx + 8 + c * 15, y + top + 8 + r * 15
                lit = (r * 3 + c + bx) % 3 != 0
                d.rectangle([wx, wy, wx + 8, wy + 9],
                            fill=(250, 205, 110) if lit else (70, 84, 120))
    # mourning ribbon on a pale disc
    d.ellipse([x + 12, y + 8, x + 44, y + 40], fill=(240, 230, 200))
    rx, ry = x + 20, y + 13
    d.polygon([(rx, ry), (rx + 8, ry + 12), (rx + 2, ry + 14), (rx - 3, ry + 3)], fill=(10, 10, 14))
    d.polygon([(rx + 16, ry), (rx + 8, ry + 12), (rx + 14, ry + 14), (rx + 19, ry + 3)], fill=(10, 10, 14))

HEROES = [
    (RED, "MIDEAST · HORMUZ", "3 tankers hit mines, fires in strait",
     "IRGC says crews fought blazes in the shipping lane on Friday.", scene_hormuz),
    (TEAL, "ASIA · PAPUA", "Riots in Papua leave 62 dead",
     "Police toll: 11,111 displaced as unrest spread across Papua.", scene_papua),
    (BLUE, "EUROPE · KYIV", "Day of mourning for 13 killed",
     "Friday tribute after Dec 2–3 strikes; Obolon mall was hit.", scene_kyiv),
]

hero_y, hero_h, gap = 190, 220, 8
hero_w = (RIGHT - M - 2 * gap) // 3
for i, (color, label, head, detail, scene) in enumerate(HEROES):
    x = M + i * (hero_w + gap)
    d.rectangle([x, hero_y, x + hero_w, hero_y + hero_h], fill=PAPER, outline=RULE, width=1)
    d.rectangle([x, hero_y, x + hero_w, hero_y + 5], fill=color)
    d.text((x + 12, hero_y + 12), label, font=F_HERO_LABEL, fill=color)
    num = f"{i + 1:02d}"
    d.text((x + hero_w - 12 - text_w(num, F_NUM), hero_y + 13), num, font=F_NUM, fill=MUTED)
    scene(x + 12, hero_y + 36, hero_w - 24, 68)
    lines = wrap(head, F_HERO_HEAD, hero_w - 24, 2)
    y = draw_lines(x + 12, hero_y + 110, lines, F_HERO_HEAD, INK, 30)
    dlines = wrap(detail, F_HERO_DETAIL, hero_w - 24, 2)
    draw_lines(x + 12, hero_y + 174, dlines, F_HERO_DETAIL, (52, 58, 74), 19)

# ---------- small cards: 25 stories, 5 x 5 ----------
# (color, label, headline, one-line detail)
CARDS = [
    (BLUE,  "EUROPE · RUSSIA",    "Sarov nuclear centre blast",        "5 dead, no leak · reported Fri"),
    (GREEN, "AFRICA · SENEGAL",   "Migrant boat: hundreds missing",    "Bargny departure feared lost"),
    (RED,   "MIDEAST · GAZA",     "Floods drown boy",                  "Thousands displaced by water"),
    (RED,   "MIDEAST · SAUDI",    "Syria navy chief killed",           "Houthi hit base · reported Fri"),
    (AMBER, "AMERICAS · VENEZUELA", "González returns from exile",     "Opposition chief in Caracas"),
    (RED,   "MIDEAST · LEBANON",  "Hezbollah protests block roads",    "Beirut routes shut by crowds"),
    (TEAL,  "ASIA · IRAN",        "Eurasian summit under sanctions",   "Blackouts shadow Tehran talks"),
    (BLUE,  "EUROPE · RUSSIA",    "UK, France envoys summoned",        "Fake transcript sparks row"),
    (AMBER, "AMERICAS · USA",     "Payrolls fall 6,000 in Nov",        "Forecast had been +90,000"),
    (PLUM,  "MARKETS · GLOBAL",   "Bitcoin slips below $50,000",       "Encryption fears hit crypto"),
    (AMBER, "AMERICAS · USA",     "Bolton jailed for 6 months",        "$2.25m also imposed"),
    (AMBER, "AMERICAS · USA",     "Huang grilled on chip smuggling",   "Trump defends Nvidia chief"),
    (AMBER, "AMERICAS · CUBA",    "Leaflet planes over Havana",        "Calls for free elections"),
    (AMBER, "AMERICAS · USA",     "63 pardons, commutations",          "Trump signs the orders"),
    (TEAL,  "ASIA · TSMC",        "TSMC expands Arizona plant",        "US chip investment rises"),
    (BLUE,  "EUROPE · PARIS",     "~40 nations target shadow fleet",   "Paris vow: tighter clampdown"),
    (RED,   "MIDEAST · GAZA",     "Gaza force: 500 in 60 days",        "Rafah first under plan"),
    (PLUM,  "OCEANIA · SYDNEY",   "Heatwave tops 40°C",                "Sydney swelters on Friday"),
    (TEAL,  "ASIA · N KOREA",     "Kim Jong Un returns home",          "Back from China visit"),
    (BLUE,  "EUROPE · FRANCE",    "Poverty hits 20-year high",         "5.6m people affected"),
    (TEAL,  "ASIA · NEPAL",       "August flood missing declared dead", "Nepal closes grim search"),
    (AMBER, "AMERICAS · HAITI",   "Salvadoran troops secure base",     "Carrefour coast guard post"),
    (AMBER, "AMERICAS · CANADA",  "Carney unveils clean-energy plan",  "Alberta–Pacific pipeline too"),
    (TEAL,  "ASIA · THAILAND",    "Mall shooting kills pregnant woman", "Friday attack at mall"),
    (GREEN, "AFRICA · S AFRICA",  "'Human zoo' remains head home",     "Returned after 134 years"),
]
assert len(CARDS) == 25

grid_y = hero_y + hero_h + 8
cols, rows = 5, 5
card_w = (RIGHT - M - (cols - 1) * gap) // cols
card_h = 103
for i, (color, label, head, detail) in enumerate(CARDS):
    cx = M + (i % cols) * (card_w + gap)
    cy = grid_y + (i // cols) * (card_h + gap)
    d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=PAPER, outline=RULE, width=1)
    d.rectangle([cx, cy, cx + card_w, cy + 4], fill=color)
    assert text_w(label, F_LABEL) <= card_w - 34, label
    d.text((cx + 9, cy + 10), label, font=F_LABEL, fill=color)
    num = f"{i + 4:02d}"
    d.text((cx + card_w - 9 - text_w(num, F_NUM), cy + 10), num, font=F_NUM, fill=MUTED)
    lines = wrap(head, F_HEAD, card_w - 18, 2)
    y = draw_lines(cx + 9, cy + 30, lines, F_HEAD, INK, 20)
    assert text_w(detail, F_DETAIL) <= card_w - 18, f"detail too wide: {detail!r} {text_w(detail, F_DETAIL):.0f}"
    d.text((cx + 9, cy + card_h - 24), detail, font=F_DETAIL, fill=(52, 58, 74))

# ---------- footer ----------
foot_y = grid_y + rows * card_h + (rows - 1) * gap + 12
d.line([M, foot_y, RIGHT, foot_y], fill=INK, width=2)
foot = "Sources: AP  •  Reuters  •  BBC  •  AFP — 4 Dec 2026"
d.text((M, foot_y + 8), foot, font=F_FOOT, fill=INK)
foot_r = "28 stories · 6 continents"
d.text((RIGHT - text_w(foot_r, F_FOOT), foot_y + 8), foot_r, font=F_FOOT, fill=MUTED)
print("footer bottom:", foot_y + 8 + 18)

img.save("entry.png", optimize=True)
print("saved entry.png")
