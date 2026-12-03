#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Run locally with Pillow to regenerate entry.png. The submitted program
(main.ts) simply copies the finished entry.png to /output, exactly as
the kit starter does. Everything is deterministic: fixed layout, fixed
fonts, no clock, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
MUTED = (92, 86, 76)
RED = (176, 42, 30)
NAVY = (29, 53, 87)
GOLD = (150, 104, 8)
TEAL = (14, 107, 102)
PLUM = (104, 44, 96)
GREEN = (46, 105, 44)
RULE = (196, 186, 166)
CARD_BG = (255, 252, 245)
DARK = (24, 28, 38)
BODY_INK = (52, 48, 42)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


def fit_font(draw, text, path, size, max_w):
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def chip(draw, x, y, label, color):
    f = font(SANS_B, 14)
    w = int(draw.textlength(label, font=f)) + 14
    draw.rounded_rectangle([x, y, x + w, y + 22], radius=4, fill=color)
    draw.text((x + 7, y + 4), label, font=f, fill=(255, 255, 255))
    return x + w


def globe(draw, cx, cy, r, color):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=color, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=color, width=2)
    draw.line([cx, cy - r, cx, cy + r], fill=color, width=2)
    for k in (-0.55, 0.55):
        yy = cy + int(r * k)
        half = int(r * (1 - k * k) ** 0.5)
        draw.line([cx - half, yy, cx + half, yy], fill=color, width=2)


CARDS = [
    ("USA · POLITICS", NAVY, "Epstein files bill clears Senate",
     "Passed unanimously after a 419-4 House vote; it now goes to President Trump.",
     "Reuters · AP"),
    ("TECH · CHINA", TEAL, "Nvidia's Huang grilled in Senate hearing",
     "First public hearing: senators press the CEO on how advanced AI chips reached China.",
     "Reuters"),
    ("MIDDLE EAST", RED, "Houthi missile debris hits Riyadh tower",
     "Saudi defences downed the cruise missile early Thursday; falling debris hurt four people.",
     "Reuters · AFP"),
    ("SPACE · ASIA", PLUM, "Pentagon: China tested weapon in orbit",
     "October's satellite-striking test fuels fears of an arms race above Earth.",
     "BBC · Reuters"),
    ("PACIFIC", TEAL, "PNG rejects Bougainville independence",
     "An 81-25 vote defies the 2019 referendum, in which 97.7% backed secession.",
     "ABC · Guardian"),
    ("AFRICA", GOLD, "UN famine warning for Sudan & neighbours",
     "Over 19 million face acute hunger in Sudan; the UAE quits the US-led peace Quad.",
     "UN · AP"),
    ("USA · LAW", NAVY, "Supreme Court split on AR-15 bans",
     "Justices clash over state assault-rifle bans; a ruling is due by June.",
     "AP · BBC"),
    ("SPORT", GREEN, "Baseball shuts down in lockout",
     "Owners freeze the sport in a salary-cap fight; Opening Day is in doubt.",
     "USA Today · AP"),
    ("CULTURE", PLUM, "Bad Bunny tops Spotify Wrapped again",
     "The most-streamed artist of 2026 - a record fifth time at No. 1.",
     "Spotify"),
]

LEAD_HEAD = "25 dead as Russian strikes hit Kyiv embassy and opera"
LEAD_COL1 = ("Russian drones and missiles killed at least 25 people across Ukraine and damaged "
             "Germany's embassy and the National Opera in Kyiv. Six people died when a missile "
             "hit a bus station in Kharkiv.")
LEAD_COL2 = ("Kyiv answered overnight with a mass drone wave - Moscow says 918 were shot down. "
             "NATO ministers split over intercepting missiles over Ukraine as Washington "
             "warned the war risks spreading.")

STATS = [
    ("25+", "killed in Ukraine"),
    ("90+", "wounded, officials say"),
    ("918", "drones downed over Russia"),
    ("NATO", "split on intercepts"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    inner_w = W - 2 * M

    # ---- masthead ----
    d.rectangle([0, 0, W, 10], fill=RED)
    globe(d, M + 30, 62, 26, NAVY)
    globe(d, W - M - 30, 62, 26, NAVY)
    centered(d, 18, "THE WORLD IN ONE DAY", font(SERIF_B, 52), INK)
    centered(d, 84, "THURSDAY 3 DECEMBER 2026", font(SANS_B, 29), RED)
    centered(d, 122, "The full day's news, every time zone  ·  One picture of 3 December 2026",
             font(SANS, 17), MUTED)
    d.line([M, 150, W - M, 150], fill=INK, width=3)
    d.line([M, 156, W - M, 156], fill=INK, width=1)

    # ---- market ticker ----
    ticker = ("MARKETS   DOW 51,257 +0.63%  ·  NASDAQ 24,689 -0.45%  ·  S&P 500 7,401 -0.04%"
              "  ·  OIL UP A 3RD DAY  ·  ADP JOBS +76K")
    centered(d, 166, ticker, fit_font(d, ticker, SANS_B, 17, inner_w), NAVY)
    d.line([M, 194, W - M, 194], fill=RULE, width=2)

    # ---- lead story ----
    chip(d, M, 206, "EUROPE · WAR — LEAD STORY", RED)
    d.text((W - M - d.textlength("BBC · Reuters", font=font(SANS_B, 15)), 210),
           "BBC · Reuters", font=font(SANS_B, 15), fill=MUTED)
    y = text_block(d, M, 236, LEAD_HEAD, font(SERIF_B, 40), INK, inner_w, 47)
    col_w = (inner_w - 28) // 2
    text_block(d, M, y + 4, LEAD_COL1, font(SANS, 17), BODY_INK, col_w, 23)
    text_block(d, M + col_w + 28, y + 4, LEAD_COL2, font(SANS, 17), BODY_INK, col_w, 23)

    # ---- stats band ----
    by0, by1 = 442, 500
    d.rounded_rectangle([M, by0, W - M, by1], radius=8, fill=DARK)
    d.text((M + 16, by0 + 5), "THE DAY IN NUMBERS", font=font(SANS_B, 13), fill=(240, 196, 90))
    slot = inner_w // 4
    for i, (big, small) in enumerate(STATS):
        sx = M + i * slot + 16
        d.text((sx, by0 + 24), big, font=font(SERIF_B, 26), fill=(255, 255, 255))
        bw = d.textlength(big, font=font(SERIF_B, 26))
        text_block(d, sx + bw + 8, by0 + 26, small, font(SANS, 13), (205, 210, 220),
                   slot - bw - 28, 16, max_lines=2)

    # ---- card grid 3 x 3 ----
    grid_top, grid_bot = 510, 956
    gap = 10
    cw = (inner_w - 2 * gap) // 3
    ch = (grid_bot - grid_top - 2 * gap) // 3
    for i, (tag, color, head, body, src) in enumerate(CARDS):
        cx = M + (i % 3) * (cw + gap)
        cy = grid_top + (i // 3) * (ch + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=8, fill=CARD_BG, outline=RULE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=color)
        chip(d, cx + 11, cy + 12, tag, color)
        sf = font(SANS_B, 12)
        d.text((cx + cw - 11 - d.textlength(src, font=sf), cy + 16), src, font=sf, fill=MUTED)
        hy = text_block(d, cx + 11, cy + 38, head, font(SERIF_B, 22), INK, cw - 22, 25, max_lines=2)
        text_block(d, cx + 11, hy + 3, body, font(SANS, 15), BODY_INK, cw - 22, 17, max_lines=3)

    # ---- footer ----
    d.line([M, 964, W - M, 964], fill=INK, width=2)
    centered(d, 974, "Thursday 3 December 2026 · Sources: BBC · Reuters · AP · AFP · UN · ABC · USA Today · Spotify",
             fit_font(d, "Thursday 3 December 2026 · Sources: BBC · Reuters · AP · AFP · UN · ABC · USA Today · Spotify",
                      SANS, 15, inner_w), MUTED)
    centered(d, 996, "War in Europe · US politics & law · chips & China · Middle East · Africa · Pacific · markets · sport · culture",
             fit_font(d, "War in Europe · US politics & law · chips & China · Middle East · Africa · Pacific · markets · sport · culture",
                      SANS_B, 14, inner_w), NAVY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
