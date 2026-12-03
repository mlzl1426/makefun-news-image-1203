#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

All layout and text are programmatic so every word stays crisp and
readable at thumbnail size. Run: python3 make_image.py
Writes entry.png next to this file.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 246, 238)
INK = (20, 24, 31)
NAVY = (16, 34, 64)
RED = (178, 34, 52)
CARD = (255, 255, 255)
LINE = (216, 208, 192)
MUTED = (92, 96, 104)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_skyline(d, x, y, s, color):
    """Simple city skyline with a burst above it."""
    base = y + s
    widths = [0.16, 0.12, 0.2, 0.13, 0.17, 0.12]
    heights = [0.55, 0.8, 0.45, 0.95, 0.6, 0.75]
    cx = x
    for wd, ht in zip(widths, heights):
        d.rectangle([cx, base - s * ht, cx + s * wd, base], fill=color)
        cx += s * wd + s * 0.02
    bx, by, r = x + s * 0.78, y + s * 0.18, s * 0.13
    for dx, dy in [(0, -1), (0.7, -0.7), (1, 0), (0.7, 0.7), (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7)]:
        d.line([bx, by, bx + dx * r, by + dy * r], fill=RED, width=max(2, int(s * 0.03)))
    d.ellipse([bx - r * 0.35, by - r * 0.35, bx + r * 0.35, by + r * 0.35], fill=RED)


def draw_flags(d, x, y, s, color):
    for i, c in enumerate([(178, 34, 52), (36, 84, 160)]):
        fx = x + i * s * 0.52
        d.line([fx, y, fx, y + s], fill=color, width=max(2, int(s * 0.04)))
        d.rectangle([fx, y, fx + s * 0.42, y + s * 0.3], fill=c)


def draw_chart(d, x, y, s, color):
    pts = [(x, y + s * 0.85), (x + s * 0.3, y + s * 0.6), (x + s * 0.55, y + s * 0.72),
           (x + s * 0.8, y + s * 0.35), (x + s, y + s * 0.12)]
    d.line(pts, fill=color, width=max(3, int(s * 0.06)))
    d.polygon([(x + s, y), (x + s * 0.82, y + s * 0.05), (x + s * 0.95, y + s * 0.22)], fill=color)
    d.line([x, y + s, x + s, y + s], fill=color, width=max(2, int(s * 0.03)))


def draw_chip(d, x, y, s, color):
    m = s * 0.22
    d.rounded_rectangle([x + m, y + m, x + s - m, y + s - m], radius=s * 0.06, outline=color, width=max(3, int(s * 0.05)))
    d.rectangle([x + s * 0.4, y + s * 0.4, x + s * 0.6, y + s * 0.6], fill=color)
    for t in (0.3, 0.5, 0.7):
        d.line([x + s * t, y, x + s * t, y + m], fill=color, width=max(2, int(s * 0.04)))
        d.line([x + s * t, y + s - m, x + s * t, y + s], fill=color, width=max(2, int(s * 0.04)))
        d.line([x, y + s * t, x + m, y + s * t], fill=color, width=max(2, int(s * 0.04)))
        d.line([x + s - m, y + s * t, x + s, y + s * t], fill=color, width=max(2, int(s * 0.04)))


def draw_columns(d, x, y, s, color):
    d.polygon([(x, y + s * 0.22), (x + s * 0.5, y), (x + s, y + s * 0.22)], fill=color)
    for i in range(4):
        cx = x + s * (0.1 + i * 0.24)
        d.rectangle([cx, y + s * 0.3, cx + s * 0.12, y + s * 0.82], fill=color)
    d.rectangle([x, y + s * 0.88, x + s, y + s], fill=color)


def draw_ball(d, x, y, s, color):
    d.ellipse([x, y, x + s, y + s], outline=color, width=max(3, int(s * 0.05)))
    d.arc([x - s * 0.25, y + s * 0.1, x + s * 0.45, y + s * 0.9], start=300, end=60, fill=RED, width=max(2, int(s * 0.04)))
    d.arc([x + s * 0.55, y + s * 0.1, x + s * 1.25, y + s * 0.9], start=120, end=240, fill=RED, width=max(2, int(s * 0.04)))


def draw_drop(d, x, y, s, color):
    d.polygon([(x + s * 0.5, y), (x + s * 0.82, y + s * 0.55), (x + s * 0.18, y + s * 0.55)], fill=color)
    d.ellipse([x + s * 0.16, y + s * 0.42, x + s * 0.84, y + s], fill=color)


ICONS = {
    "skyline": draw_skyline,
    "flags": draw_flags,
    "chart": draw_chart,
    "chip": draw_chip,
    "columns": draw_columns,
    "drop": draw_drop,
    "ball": draw_ball,
}

HERO = {
    "kicker": "WAR IN UKRAINE",
    "color": RED,
    "icon": "skyline",
    "headline": "Russian strikes kill 17 across Ukraine",
    "summary": "Drones and missiles hit Kyiv and a Kharkiv bus station; a drone exploded outside Germany's embassy as Moscow intensifies its attacks on cities.",
}

CARDS = [
    {"kicker": "ASIA DIPLOMACY", "color": (36, 84, 160), "icon": "flags",
     "headline": "Xi and Kim pledge closer ties",
     "summary": "Kim's first state visit to China in 44 years ends with a pledge to deepen ties."},
    {"kicker": "FINANCE", "color": (20, 110, 70), "icon": "chart",
     "headline": "World mourns Warren Buffett, 96",
     "summary": "Tributes pour in for the 'Oracle of Omaha', who built Berkshire into a $1.2tn giant."},
    {"kicker": "TECHNOLOGY", "color": (110, 60, 170), "icon": "chip",
     "headline": "Nvidia chief grilled on Capitol Hill",
     "summary": "Jensen Huang ends a 12-hour interview; lawmakers say the China-chip probe is widening."},
    {"kicker": "UNITED STATES", "color": NAVY, "icon": "columns",
     "headline": "Senate sends Epstein-files bill to Trump",
     "summary": "Lawmakers vote to let states and victims sue to force out more Epstein records."},
    {"kicker": "ENERGY", "color": (196, 110, 20), "icon": "drop",
     "headline": "Oil holds near $96 on Hormuz attacks",
     "summary": "Brent stays elevated as attacks and mines near the Strait of Hormuz renew supply fears."},
    {"kicker": "SPORT", "color": (178, 34, 52), "icon": "ball",
     "headline": "Baseball locked out over salary cap",
     "summary": "Owners shut the doors as players vow to fight a cap; the 2027 season is in doubt."},
]

ALSO = ("ALSO ON 3 DECEMBER:  Trump clears Syria for US military aid  ·  "
        "Eisenkot nears an Israeli government  ·  Supreme Court hears assault-weapons case  ·  "
        "November's 'crazy' record heat")


def card(d, x, y, w, h, item, headline_size=26, summary_size=18, icon_size=54):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y + 10, x + 7, y + h - 10], fill=item["color"])
    pad = 20
    kf = font(SANS_BLACK, 15)
    d.text((x + pad, y + 12), item["kicker"], font=kf, fill=item["color"])
    ICONS[item["icon"]](d, x + w - pad - icon_size, y + 10, icon_size, item["color"])
    hf = font(SERIF_BOLD, headline_size)
    lines = wrap(d, item["headline"], hf, w - pad * 2 - icon_size - 8)
    ly = y + 36
    for ln in lines[:2]:
        d.text((x + pad, ly), ln, font=hf, fill=INK)
        ly += headline_size + 5
    sf = font(SANS, summary_size)
    for ln in wrap(d, item["summary"], sf, w - pad * 2 - icon_size - 8)[:3]:
        d.text((x + pad, ly + 4), ln, font=sf, fill=MUTED)
        ly += summary_size + 5


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Top band + masthead
    d.rectangle([0, 0, W, 44], fill=NAVY)
    d.text((W / 2, 22), "THE WORLD IN ONE PAGE  ·  WORLD NEWS OF THE DAY",
           font=font(SANS_BLACK, 17), fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, 96), "Thursday, 3 December 2026", font=font(SERIF_BLACK, 54), fill=INK, anchor="mm")
    d.rectangle([40, 128, W - 40, 133], fill=RED)
    d.text((W / 2, 152), "The day's biggest stories, as reported around the world on 3 December",
           font=font(SANS_BOLD, 20), fill=MUTED, anchor="mm")

    # Hero card
    card(d, 40, 176, W - 80, 164, HERO, headline_size=36, summary_size=21, icon_size=86)

    # Grid 2 x 3
    gx, gy, gw, gh, gap = 40, 356, (W - 80 - 16) / 2, 172, 16
    for i, item in enumerate(CARDS):
        cx = gx + (i % 2) * (gw + gap)
        cy = gy + (i // 2) * (gh + gap)
        card(d, cx, cy, gw, gh, item)

    # Also-today strip
    sy = gy + 3 * (gh + gap) + 2
    d.rounded_rectangle([40, sy, W - 40, sy + 60], radius=10, fill=NAVY)
    af = font(SANS_BOLD, 17)
    lines = wrap(d, ALSO, af, W - 120)
    ly = sy + (60 - len(lines) * 23) / 2
    for ln in lines:
        d.text((W / 2, ly + 11), ln, font=af, fill=(255, 255, 255), anchor="mm")
        ly += 23

    # Footer
    d.text((W / 2, H - 22), "3 December 2026  ·  Reported by AP, Reuters and WSJ  ·  One page, one day",
           font=font(SANS_BOLD, 15), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
