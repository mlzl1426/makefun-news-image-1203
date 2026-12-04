# Draws the 3 December 2026 world front page as a 1024x1024 PNG.
# Run locally with Pillow to regenerate entry.png; main.py only copies it.
# The layout is a fixed newspaper grid: masthead, hero scene, two feature
# panels, 29 numbered story cards, a numbers box and a ticker strip.

from PIL import Image, ImageDraw, ImageFont
from stories import STORIES, TICKER, REGIONS

W = H = 1024
INK = (20, 20, 20)
PAPER = (247, 242, 231)
MUTED = (90, 84, 74)

REGION_COLORS = {
    "EUROPE": (31, 95, 168),
    "ASIA": (176, 58, 46),
    "MIDDLE EAST": (142, 107, 31),
    "AFRICA": (30, 132, 73),
    "AMERICAS": (108, 52, 131),
    "OCEANIA": (20, 143, 119),
    "GLOBAL": (185, 119, 14),
    "ANTARCTICA": (70, 120, 160),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading, max_lines):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, cx, cy, num, fill):
    r = 11
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    fnt = font(SANS_B, 12 if num < 10 else 10)
    tw = draw.textlength(str(num), font=fnt)
    draw.text((cx - tw / 2, cy - 7), str(num), font=fnt, fill=(255, 255, 255))


def icon(draw, kind, x, y, s, color):
    # Simple pictograms drawn from primitives inside an s-by-s box at (x, y).
    cx, cy = x + s // 2, y + s // 2
    if kind == "missile":
        draw.polygon([(x + 4, y + s - 4), (cx, y + 3), (x + s - 4, y + s - 4)], fill=color)
        draw.rectangle([cx - 2, y + s - 10, cx + 2, y + s - 2], fill=(230, 126, 34))
    elif kind == "building":
        draw.rectangle([x + 5, y + 8, x + s - 5, y + s - 3], outline=color, width=2)
        draw.line([x + 5, y + 14, cx, y + 5, x + s - 5, y + 14], fill=color, width=2)
        draw.rectangle([cx - 3, y + s - 12, cx + 3, y + s - 3], fill=color)
    elif kind == "stamp":
        draw.rectangle([x + 4, y + 10, x + s - 4, y + s - 4], outline=color, width=2)
        draw.rectangle([cx - 4, y + 3, cx + 4, y + 10], fill=color)
        draw.line([x + 8, y + s - 8, x + s - 8, y + s - 8], fill=color, width=2)
    elif kind == "atom":
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
        draw.ellipse([cx - 13, cy - 5, cx + 13, cy + 5], outline=color, width=2)
        draw.ellipse([cx - 5, cy - 13, cx + 5, cy + 13], outline=color, width=2)
    elif kind == "coin":
        draw.ellipse([x + 5, y + 5, x + s - 5, y + s - 5], outline=color, width=2)
        draw.text((cx - 4, cy - 7), "B", font=font(SANS_B, 13), fill=color)
    elif kind == "parliament":
        draw.polygon([(x + 3, y + 10), (cx, y + 3), (x + s - 3, y + 10)], fill=color)
        for i in range(4):
            px = x + 6 + i * 7
            draw.rectangle([px, y + 12, px + 3, y + s - 5], fill=color)
        draw.rectangle([x + 3, y + s - 4, x + s - 3, y + s - 2], fill=color)
    elif kind == "train":
        draw.rounded_rectangle([x + 6, y + 4, x + s - 6, y + s - 8], 4, outline=color, width=2)
        draw.line([x + 6, y + 16, x + s - 6, y + 16], fill=color, width=2)
        draw.ellipse([x + 9, y + s - 6, x + 13, y + s - 2], fill=color)
        draw.ellipse([x + s - 13, y + s - 6, x + s - 9, y + s - 2], fill=color)
    elif kind == "satellite":
        draw.rectangle([cx - 5, cy - 4, cx + 5, cy + 4], fill=color)
        draw.rectangle([x + 2, cy - 3, cx - 7, cy + 3], outline=color, width=2)
        draw.rectangle([cx + 7, cy - 3, x + s - 2, cy + 3], outline=color, width=2)
        draw.line([cx, cy + 4, cx - 6, y + s - 3], fill=color, width=2)
    elif kind == "wave":
        for r in range(2):
            yy = y + 10 + r * 9
            draw.arc([x + 3, yy - 6, cx, yy + 6], 180, 360, fill=color, width=2)
            draw.arc([cx, yy - 6, x + s - 3, yy + 6], 0, 180, fill=color, width=2)
    elif kind == "anchor":
        draw.ellipse([cx - 3, y + 3, cx + 3, y + 9], outline=color, width=2)
        draw.line([cx, y + 9, cx, y + s - 4], fill=color, width=2)
        draw.line([x + 7, y + 13, x + s - 7, y + 13], fill=color, width=2)
        draw.arc([x + 5, y + 10, x + s - 5, y + s - 2], 20, 160, fill=color, width=2)
    elif kind == "tent":
        draw.polygon([(cx, y + 4), (x + s - 3, y + s - 4), (x + 3, y + s - 4)], outline=color, width=2)
        draw.polygon([(cx, y + 13), (cx + 5, y + s - 4), (cx - 5, y + s - 4)], fill=color)
    elif kind == "ship":
        draw.polygon([(x + 3, y + s - 10), (x + s - 3, y + s - 10), (x + s - 8, y + s - 3), (x + 8, y + s - 3)], fill=color)
        draw.rectangle([cx - 4, y + 8, cx + 4, y + s - 10], outline=color, width=2)
        draw.line([x + 3, y + s - 2, x + s - 3, y + s - 2], fill=(52, 120, 180), width=2)
    elif kind == "flag":
        draw.line([x + 6, y + 3, x + 6, y + s - 3], fill=color, width=2)
        draw.polygon([(x + 6, y + 4), (x + s - 3, y + 8), (x + 6, y + 13)], fill=color)
    elif kind == "wheat":
        draw.line([cx, y + 4, cx, y + s - 3], fill=color, width=2)
        for i in range(3):
            yy = y + 6 + i * 6
            draw.line([cx, yy, cx - 7, yy - 4], fill=color, width=2)
            draw.line([cx, yy, cx + 7, yy - 4], fill=color, width=2)
    elif kind == "handshake":
        draw.line([x + 3, y + 10, cx, cy + 4], fill=color, width=3)
        draw.line([x + s - 3, y + 10, cx, cy + 4], fill=color, width=3)
        draw.ellipse([cx - 4, cy, cx + 4, cy + 8], outline=color, width=2)
    elif kind == "ballot":
        draw.rectangle([x + 4, y + 14, x + s - 4, y + s - 3], outline=color, width=2)
        draw.rectangle([cx - 5, y + 3, cx + 5, y + 16], fill=color)
    elif kind == "footsteps":
        draw.ellipse([x + 6, y + 6, x + 12, y + 14], fill=color)
        draw.ellipse([x + 15, y + 14, x + 21, y + 22], fill=color)
        draw.ellipse([x + 8, y + 22, x + 14, y + 30], fill=color)
    elif kind == "document":
        draw.rectangle([x + 7, y + 3, x + s - 7, y + s - 3], outline=color, width=2)
        for i in range(3):
            yy = y + 10 + i * 6
            draw.line([x + 11, yy, x + s - 11, yy], fill=color, width=2)
    elif kind == "chip":
        draw.rectangle([x + 8, y + 8, x + s - 8, y + s - 8], fill=color)
        draw.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=PAPER)
        for i in range(3):
            px = x + 10 + i * 6
            draw.line([px, y + 3, px, y + 8], fill=color, width=2)
            draw.line([px, y + s - 8, px, y + s - 3], fill=color, width=2)
    elif kind == "gavel":
        draw.rectangle([x + 5, y + 5, x + 17, y + 11], fill=color)
        draw.line([x + 14, y + 10, x + s - 4, y + s - 5], fill=color, width=3)
        draw.line([x + 4, y + s - 3, x + s - 8, y + s - 3], fill=color, width=2)
    elif kind == "chart":
        draw.line([x + 4, y + 5, x + 4, y + s - 4], fill=color, width=2)
        draw.line([x + 4, y + s - 4, x + s - 3, y + s - 4], fill=color, width=2)
        draw.line([x + 7, y + 9, x + 14, y + 14, x + 20, y + 11, x + s - 5, y + 20], fill=color, width=2)
    elif kind == "leaf":
        draw.polygon([(cx, y + 3), (x + s - 4, cy), (cx, y + s - 3), (x + 4, cy)], outline=color, width=2)
        draw.line([cx, y + 5, cx, y + s - 5], fill=color, width=2)
    elif kind == "shield":
        draw.polygon([(cx, y + 3), (x + s - 5, y + 7), (x + s - 5, cy), (cx, y + s - 3), (x + 5, cy), (x + 5, y + 7)], outline=color, width=2)
        draw.line([cx - 4, cy, cx - 1, cy + 4, cx + 5, cy - 4], fill=color, width=2)
    elif kind == "bolt":
        draw.polygon([(cx + 3, y + 3), (x + 8, cy + 2), (cx, cy + 2), (cx - 3, y + s - 3), (x + s - 8, cy - 3), (cx + 1, cy - 3)], fill=color)
    elif kind == "cuffs":
        draw.ellipse([x + 4, y + 10, x + 16, y + 22], outline=color, width=2)
        draw.ellipse([x + 16, y + 10, x + s - 4, y + 22], outline=color, width=2)
        draw.line([x + 14, y + 12, x + 18, y + 12], fill=color, width=2)
    elif kind == "island":
        draw.arc([x + 3, cy - 4, x + s - 3, y + s - 2], 0, 180, fill=color, width=2)
        draw.line([cx, cy - 2, cx - 2, y + 8], fill=color, width=2)
        draw.arc([cx - 10, y + 2, cx + 6, y + 12], 180, 330, fill=color, width=2)
    elif kind == "quake":
        draw.line([x + 3, cy, x + 10, cy - 7, x + 15, cy + 7, x + 20, cy - 5, x + s - 3, cy], fill=color, width=2)
    elif kind == "flame":
        draw.polygon([(cx, y + 3), (x + s - 6, cy + 3), (cx + 3, y + s - 3), (cx - 3, y + s - 3), (x + 6, cy + 3)], fill=color)
    elif kind == "thermo":
        draw.rectangle([cx - 3, y + 3, cx + 3, y + s - 9], outline=color, width=2)
        draw.ellipse([cx - 6, y + s - 12, cx + 6, y + s - 1], fill=color)
        draw.rectangle([cx - 1, y + 9, cx + 1, y + s - 8], fill=(192, 57, 43))
    elif kind == "spacecraft":
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
        draw.rectangle([x + 2, cy - 2, cx - 6, cy + 2], fill=color)
        draw.rectangle([cx + 6, cy - 2, x + s - 2, cy + 2], fill=color)
        draw.line([cx, cy + 4, cx, y + s - 3], fill=color, width=2)
    elif kind == "icebreaker":
        draw.polygon([(x + 3, y + s - 12), (x + s - 3, y + s - 12), (x + s - 9, y + s - 4), (x + 8, y + s - 4)], fill=color)
        draw.rectangle([cx - 3, y + 7, cx + 3, y + s - 12], fill=color)
        draw.polygon([(x + 2, y + s - 3), (x + 10, y + s - 8), (x + 16, y + s - 3)], fill=(174, 214, 241))
        draw.polygon([(x + 15, y + s - 3), (x + 22, y + s - 8), (x + s - 2, y + s - 3)], fill=(174, 214, 241))


def masthead(draw):
    draw.rectangle([0, 0, W, H], fill=PAPER)
    draw.line([16, 14, W - 16, 14], fill=INK, width=3)
    title = "THE WORLD TODAY"
    fnt = font(SERIF_B, 47)
    tw = draw.textlength(title, font=fnt)
    draw.text(((W - tw) / 2, 20), title, font=fnt, fill=INK)
    draw.text((16, 26), "EST. 2026", font=font(SANS_B, 11), fill=MUTED)
    draw.text((16, 42), "WORLD EDITION", font=font(SANS_B, 11), fill=MUTED)
    right = "No. 337"
    draw.text((W - 16 - draw.textlength(right, font=font(SANS_B, 11)), 26), right,
              font=font(SANS_B, 11), fill=MUTED)
    right2 = "ONE DAY, ONE PAGE"
    draw.text((W - 16 - draw.textlength(right2, font=font(SANS_B, 11)), 42), right2,
              font=font(SANS_B, 11), fill=MUTED)
    draw.line([16, 76, W - 16, 76], fill=INK, width=2)
    date = "THURSDAY 3 DECEMBER 2026"
    fnt = font(SANS_B, 27)
    tw = draw.textlength(date, font=fnt)
    draw.text(((W - tw) / 2, 80), date, font=fnt, fill=(150, 30, 30))
    strap = "32 SOURCED STORIES  ·  7 CONTINENTS  ·  EVERY STORY DATED THURSDAY"
    fnt = font(SANS_B, 13)
    tw = draw.textlength(strap, font=fnt)
    draw.text(((W - tw) / 2, 110), strap, font=fnt, fill=INK)
    draw.line([16, 130, W - 16, 130], fill=INK, width=2)
    x = 16
    for name, count in REGIONS:
        color = REGION_COLORS[name]
        label = f"{name} {count}"
        fnt = font(SANS_B, 11)
        wdt = draw.textlength(label, font=fnt) + 16
        draw.rounded_rectangle([x, 136, x + wdt, 156], 6, fill=color)
        draw.text((x + 8, 140), label, font=fnt, fill=(255, 255, 255))
        x += wdt + 7


def hero_scene(draw, box):
    x0, y0, x1, y1 = box
    # Dusk sky bands.
    bands = [(38, 52, 86), (64, 84, 120), (110, 120, 150), (170, 150, 140)]
    bh = (y1 - y0) // len(bands)
    for i, c in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh + 1], fill=c)
    # Distant skyline.
    for i, (bx, bw, bhgt) in enumerate([(0, 60, 70), (70, 44, 96), (430, 54, 84), (495, 40, 64)]):
        draw.rectangle([x0 + bx, y1 - 46 - bhgt, x0 + bx + bw, y1 - 46], fill=(30, 36, 54))
    # Missile trail arcing in.
    pts = []
    for t in range(0, 21):
        f = t / 20
        px = x0 + 40 + f * 300
        py = y0 + 16 + f * f * 96
        pts.append((px, py))
    draw.line(pts, fill=(255, 214, 130), width=4)
    ex, ey = pts[-1]
    draw.polygon([(ex, ey + 7), (ex - 5, ey - 3), (ex + 5, ey - 3)], fill=(255, 240, 190))
    # The mall: long block, lit windows, broken roof section.
    mx0, my0, mx1, my1 = x0 + 120, y1 - 128, x0 + 470, y1 - 46
    draw.rectangle([mx0, my0, mx1, my1], fill=(196, 180, 158))
    draw.rectangle([mx0, my0, mx1, my0 + 20], fill=(90, 76, 60))
    sign = "OASIS MALL · OBOLON"
    fnt = font(SANS_B, 13)
    draw.text((mx0 + 12, my0 + 4), sign, font=fnt, fill=(250, 240, 220))
    draw.polygon([(mx0 + 210, my0), (mx0 + 280, my0 - 16), (mx0 + 330, my0)], fill=(90, 76, 60))
    for r in range(3):
        for c in range(9):
            wx = mx0 + 14 + c * 38
            wy = my0 + 28 + r * 22
            lit = (r * 9 + c) % 3 != 0
            draw.rectangle([wx, wy, wx + 24, wy + 13], fill=(250, 214, 130) if lit else (70, 66, 60))
    draw.rectangle([mx0 + 150, my1 - 22, mx0 + 230, my1], fill=(90, 76, 60))
    # Fire glow and smoke over the roof, kept inside the scene.
    draw.polygon([(mx0 + 238, my0 + 6), (mx0 + 256, my0 - 14), (mx0 + 268, my0 + 6)], fill=(231, 76, 60))
    draw.polygon([(mx0 + 248, my0 + 6), (mx0 + 258, my0 - 6), (mx0 + 264, my0 + 6)], fill=(243, 156, 18))
    for sx, sy, sr in [(286, -12, 13), (306, -20, 17), (330, -26, 15)]:
        draw.ellipse([mx0 + sx - sr, my0 + sy - sr // 2, mx0 + sx + sr, my0 + sy + sr // 2],
                     fill=(96, 96, 102))
    # Ground, rescue lights and small figures.
    draw.rectangle([x0, y1 - 46, x1, y1], fill=(44, 44, 48))
    for i, fx in enumerate([150, 210, 330, 400]):
        fx += x0
        draw.ellipse([fx - 4, y1 - 40, fx + 4, y1 - 32], fill=(240, 220, 190))
        draw.rectangle([fx - 4, y1 - 32, fx + 4, y1 - 16], fill=(230, 126, 34) if i % 2 else (52, 120, 180))
    draw.ellipse([x0 + 470, y1 - 30, x0 + 486, y1 - 16], fill=(231, 76, 60))
    draw.ellipse([x0 + 492, y1 - 30, x0 + 508, y1 - 16], fill=(52, 120, 180))
    draw.rectangle([x0 + 462, y1 - 16, x0 + 516, y1 - 6], fill=(220, 220, 220))


def hero(draw):
    region, _ic, headline, deck, source = STORIES[0]
    box = (16, 164, 576, 330)
    hero_scene(draw, box)
    draw.rectangle([box[0], box[1], box[2], box[3]], outline=INK, width=2)
    # Caption band under the scene.
    draw.rectangle([16, 330, 576, 402], fill=(255, 255, 255), outline=INK, width=2)
    draw.rectangle([16, 330, 190, 348], fill=REGION_COLORS[region])
    draw.text((22, 333), "EUROPE · WAR · KYIV", font=font(SANS_B, 11), fill=(255, 255, 255))
    badge(draw, 560, 340, 1, REGION_COLORS[region])
    y = text_block(draw, (22, 350), headline.upper(), font(SANS_B, 19), INK, 540, 22, 1)
    text_block(draw, (22, y + 1), deck, font(SANS, 12.5), (40, 40, 40), 430, 15, 2)
    draw.text((520, 386), source, font=font(SANS_B, 11), fill=MUTED)


def feature_panel(draw, box, idx, kicker, big, big_label):
    region, ic, headline, deck, source = STORIES[idx]
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(255, 255, 255), outline=INK, width=2)
    draw.rectangle([x0, y0, x1, y0 + 18], fill=REGION_COLORS[region])
    draw.text((x0 + 8, y0 + 3), kicker, font=font(SANS_B, 11), fill=(255, 255, 255))
    badge(draw, x1 - 14, y0 + 9, idx + 1, (255, 255, 255))
    draw.text((x1 - 14 - draw.textlength(str(idx + 1), font=font(SANS_B, 10)) / 2, y0 + 3),
              str(idx + 1), font=font(SANS_B, 10), fill=REGION_COLORS[region])
    # Big number zone on the left, pictogram beside it.
    draw.text((x0 + 10, y0 + 26), big, font=font(SANS_B, 34), fill=(192, 57, 43))
    text_block(draw, (x0 + 10, y0 + 66), big_label, font(SANS_B, 10.5), MUTED, 132, 13, 3)
    icon(draw, ic, x0 + 118, y0 + 64, 30, REGION_COLORS[region])
    tx = x0 + 150
    y = text_block(draw, (tx, y0 + 24), headline, font(SANS_B, 16), INK, x1 - tx - 8, 19, 3)
    y = text_block(draw, (tx, y + 2), deck, font(SANS, 11.5), (40, 40, 40), x1 - tx - 8, 14, 3)
    draw.text((x1 - 8 - draw.textlength(source, font=font(SANS_B, 10.5)), y1 - 16),
              source, font=font(SANS_B, 10.5), fill=MUTED)


def card(draw, box, idx):
    region, ic, headline, deck, source = STORIES[idx]
    x0, y0, x1, y1 = box
    color = REGION_COLORS[region]
    draw.rectangle(box, fill=(255, 255, 255), outline=(150, 142, 128), width=1)
    draw.rectangle([x0, y0, x1, y0 + 15], fill=color)
    draw.text((x0 + 5, y0 + 2), region, font=font(SANS_B, 9.5), fill=(255, 255, 255))
    badge(draw, x1 - 11, y0 + 8, idx + 1, (255, 255, 255))
    draw.text((x1 - 11 - draw.textlength(str(idx + 1), font=font(SANS_B, 9)) / 2, y0 + 3),
              str(idx + 1), font=font(SANS_B, 9), fill=color)
    icon(draw, ic, x0 + 4, y0 + 20, 30, color)
    tx = x0 + 38
    head_lines = wrap(draw, headline, font(SANS_B, 12.5), x1 - tx - 5)[:3]
    y = y0 + 18
    for line in head_lines:
        draw.text((tx, y), line, font=font(SANS_B, 12.5), fill=INK)
        y += 14
    deck_lines = 2 if len(head_lines) <= 2 else 1
    text_block(draw, (tx, max(y + 1, y0 + 47)), deck, font(SANS, 10),
               (55, 50, 44), x1 - tx - 5, 11.5, deck_lines)
    draw.text((x1 - 5 - draw.textlength(source, font=font(SANS_B, 9)), y1 - 13),
              source, font=font(SANS_B, 9), fill=MUTED)


def numbers_box(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(20, 20, 20))
    draw.text((x0 + 8, y0 + 4), "THURSDAY BY THE NUMBERS", font=font(SANS_B, 10.5), fill=(250, 214, 130))
    rows = [
        ("181,000", "US jobless claims"),
        ("3,915", "Nepal flood dead"),
        ("81-25", "PNG Bougainville vote"),
        ("20,000+", "Gaza tents flooded"),
    ]
    y = y0 + 22
    for num, label in rows:
        draw.text((x0 + 8, y), num, font=font(SANS_B, 12.5), fill=(255, 255, 255))
        draw.text((x0 + 72, y + 2), label, font=font(SANS, 9.5), fill=(220, 214, 200))
        y += 16


def ticker(draw):
    draw.rectangle([16, 956, W - 16, 994], fill=(20, 20, 20))
    draw.rectangle([16, 956, 118, 994], fill=(150, 30, 30))
    draw.text((24, 968), "ALSO TODAY", font=font(SANS_B, 12), fill=(255, 255, 255))
    fnt = font(SANS, 11)
    for col, items in enumerate((TICKER[:2], TICKER[2:])):
        x = 126 + col * 442
        y = 962
        for item in items:
            draw.text((x, y), "• " + item, font=fnt, fill=(245, 240, 228))
            y += 16
    foot = "Every story happened or was first reported on Thursday 3 December 2026. Sources are named on each story."
    fnt = font(SANS, 10.5)
    tw = draw.textlength(foot, font=fnt)
    draw.text(((W - tw) / 2, 1000), foot, font=fnt, fill=MUTED)


def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    hero(draw)
    feature_panel(draw, (584, 164, 1008, 280), 29, "GLOBAL · CLIMATE", "2.05°C", "NOVEMBER: FIRST MONTH PAST 2°C")
    feature_panel(draw, (584, 286, 1008, 402), 19, "AMERICAS · TECH", "3 hrs", "OF SENATE GRILLING FOR HUANG")
    # Card grid: every story except the hero (0) and the two features (19, 29).
    order = [i for i in range(len(STORIES)) if i not in (0, 19, 29)]
    gx, gy, gw, gh, gap = 16, 408, 192, 85, 6
    for slot, idx in enumerate(order):
        col, row = slot % 5, slot // 5
        x = gx + col * (gw + gap)
        y = gy + row * (gh + gap)
        card(draw, (x, y, x + gw, y + gh), idx)
    slot = len(order)
    col, row = slot % 5, slot // 5
    x = gx + col * (gw + gap)
    y = gy + row * (gh + gap)
    numbers_box(draw, (x, y, x + gw, y + gh))
    ticker(draw)
    img.save(path, format="PNG", optimize=True)


if __name__ == "__main__":
    build("entry.png")
    print("wrote entry.png")
