#!/usr/bin/env python3
"""THE WORLD TODAY - one-image summary of Sunday 6 December 2026.

A newspaper front page drawn entirely in code (Pillow, no external
assets, no network). The program is deterministic: the same run twice
writes byte-identical PNGs to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Layout (1024 x 1024, newsprint cream):
  masthead -> lead story (Hormuz) with a large drawn scene ->
  two rows of three illustrated stories -> a strip of short headlines
  -> footer with the date and sources.
"""

import os
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- palette
PAPER = (247, 242, 231)
INK = (24, 24, 22)
RED = (178, 34, 28)
BLUE = (31, 68, 120)
SKY = (178, 210, 232)
SEA = (46, 105, 150)
SAND = (226, 205, 158)
GREY = (110, 110, 104)
LIGHT = (235, 228, 214)
GOLD = (201, 152, 52)
GREEN = (52, 110, 72)

W, H = 1024, 1024
MARGIN = 26

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None, align="l"):
    """Draw wrapped text; returns the y just below the block."""
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        if align == "c":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, weight=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def tag(draw, x, y, w, h, text):
    """Dark caption band at the bottom of a scene, white text on it."""
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(24, 24, 22))
    draw.text((x + 8, y + h - 19), text, font=font(SANS_B, 12),
              fill=(255, 255, 255))


def headline(draw, x, y, text, size, width, fill=INK, fnt=None):
    fnt = fnt or font(SERIF_B, size)
    return text_block(draw, x, y, text, fnt, width, fill=fill,
                      leading=int(size * 1.08))


def kicker(draw, x, y, text, width):
    fnt = font(SANS_B, 13)
    return text_block(draw, x, y, text.upper(), fnt, width, fill=RED,
                      leading=16)


def panel(draw, x, y, w, h, title=None):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    if title:
        draw.rectangle([x, y, x + w, y + 22], fill=INK)
        draw.text((x + 8, y + 4), title.upper(), font=font(SANS_B, 12),
                  fill=PAPER)
    return x, y + (26 if title else 0), w, h - (26 if title else 0)


# ------------------------------------------------------------------- scenes
def scene_hormuz(draw, x, y, w, h):
    """Strait of Hormuz: dusk sky, sea, burning tanker, jet overhead."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 78, y + 12, x + w - 18, y + 72], fill=(240, 190, 90))
    # distant shore
    draw.polygon([(x, y + h * 0.52), (x + w * 0.3, y + h * 0.44),
                  (x + w * 0.55, y + h * 0.52), (x + w, y + h * 0.47),
                  (x + w, y + h * 0.62), (x, y + h * 0.62)], fill=(150, 140, 110))
    # sea
    draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=SEA)
    for i, wy in enumerate((0.66, 0.74, 0.83, 0.92)):
        draw.arc([x + 8 + i * 7, y + h * wy, x + 90 + i * 7, y + h * wy + 14],
                 200, 340, fill=(140, 190, 220), width=2)
    # tanker hull and deck
    hx, hy = x + w * 0.08, y + h * 0.62
    hw, hh = w * 0.62, h * 0.16
    draw.polygon([(hx, hy), (hx + hw, hy), (hx + hw - 14, hy + hh),
                  (hx + 6, hy + hh)], fill=(90, 32, 28))
    draw.rectangle([hx + hw * 0.12, hy - h * 0.13, hx + hw * 0.3, hy],
                   fill=(200, 200, 195))
    draw.rectangle([hx + hw * 0.36, hy - h * 0.09, hx + hw * 0.52, hy],
                   fill=(150, 60, 40))
    draw.rectangle([hx + hw * 0.58, hy - h * 0.16, hx + hw * 0.72, hy],
                   fill=(210, 210, 205))
    # flames on the tanker (heights scale with the scene)
    fx = hx + hw * 0.42
    for dx, fh, col in ((-26, 0.42, (255, 120, 20)), (-6, 0.55, (255, 170, 30)),
                        (16, 0.46, (230, 80, 15)), (34, 0.34, (255, 200, 60))):
        draw.polygon([(fx + dx, hy - h * 0.09),
                      (fx + dx + 16, hy - h * fh),
                      (fx + dx + 32, hy - h * 0.09)], fill=col)
    # smoke drifting up from the flames, kept inside the scene
    for dx, fy, r in ((4, 0.2, 0.07), (22, 0.13, 0.09),
                      (44, 0.07, 0.1), (70, 0.12, 0.08)):
        cx, cy = fx + dx, y + h * fy
        draw.ellipse([cx - h * r, cy - h * r, cx + h * r, cy + h * r],
                     fill=(70, 70, 68))
    # fighter jet silhouette top right: dart fuselage, swept wing, tail fin
    jx, jy = x + w * 0.62, y + h * 0.14
    draw.polygon([(jx, jy + 6), (jx + 92, jy), (jx + 100, jy + 6),
                  (jx + 92, jy + 12), (jx, jy + 12)], fill=(40, 40, 42))
    draw.polygon([(jx + 34, jy + 10), (jx + 58, jy + 36), (jx + 66, jy + 10)],
                 fill=(40, 40, 42))
    draw.polygon([(jx + 6, jy + 6), (jx + 14, jy - 16), (jx + 22, jy + 6)],
                 fill=(40, 40, 42))
    draw.line([(jx + 100, jy + 6), (jx + 150, jy + 12)],
              fill=(200, 200, 195), width=2)
    tag(draw, x, y, w, h, "STRAIT OF HORMUZ  •  5 TANKERS HIT")


def scene_execution(draw, x, y, w, h):
    """Fort Hood: flag at half-mast over a fort silhouette, dawn sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    draw.ellipse([x + w - 70, y + 10, x + w - 20, y + 60], fill=(240, 200, 120))
    # fort block
    draw.rectangle([x + 14, y + h * 0.55, x + w - 14, y + h], fill=(120, 100, 80))
    draw.rectangle([x + w * 0.36, y + h * 0.38, x + w * 0.64, y + h * 0.55],
                   fill=(120, 100, 80))
    for i in range(5):
        bx = x + 30 + i * (w - 60) / 5
        draw.rectangle([bx, y + h * 0.62, bx + 14, y + h * 0.78],
                       fill=(60, 55, 45))
    # flagpole and flag at half-mast
    px = x + w * 0.5
    draw.line([(px, y + 14), (px, y + h * 0.38)], fill=INK, width=3)
    draw.rectangle([px, y + 18, px + 74, y + 46], fill=RED)
    draw.rectangle([px, y + 18, px + 74, y + 46], outline=INK)
    for sy in (26, 34, 42):
        draw.line([(px, y + sy), (px + 74, y + sy)], fill=(255, 255, 255),
                  width=2)
    draw.rectangle([px, y + 18, px + 30, y + 34], fill=BLUE)
    tag(draw, x, y, w, h, "FORT HOOD, TEXAS")


def scene_tunnel(draw, x, y, w, h):
    """Expressway tunnel mouth with fire and smoke, night."""
    draw.rectangle([x, y, x + w, y + h], fill=(40, 44, 52))
    # hills
    draw.polygon([(x, y + h * 0.5), (x + w * 0.4, y + h * 0.2),
                  (x + w, y + h * 0.55), (x + w, y + h), (x, y + h)],
                 fill=(30, 60, 40))
    # tunnel mouth (arch)
    tx, tw = x + w * 0.22, w * 0.56
    draw.pieslice([tx, y + h * 0.34, tx + tw, y + h * 0.98], 180, 360,
                  fill=(12, 12, 14))
    draw.rectangle([tx, y + h * 0.62, tx + tw, y + h * 0.98], fill=(12, 12, 14))
    draw.arc([tx - 6, y + h * 0.3, tx + tw + 6, y + h], 180, 360,
             fill=(180, 180, 170), width=6)
    # road
    draw.polygon([(tx + 10, y + h), (tx + tw - 10, y + h),
                  (tx + tw * 0.62, y + h * 0.72), (tx + tw * 0.38, y + h * 0.72)],
                 fill=(90, 90, 88))
    # flames inside the mouth (heights scale with the scene)
    cx = tx + tw / 2
    for dx, fh, col in ((-40, 0.42, (255, 120, 20)), (-14, 0.6, (255, 170, 30)),
                        (14, 0.48, (230, 80, 15)), (38, 0.32, (255, 200, 60))):
        draw.polygon([(cx + dx, y + h * 0.92),
                      (cx + dx + 18, y + h * 0.92 - h * fh),
                      (cx + dx + 36, y + h * 0.92)], fill=col)
    # smoke rising
    for sx, sy, r in ((cx - 30, y + h * 0.22, 15), (cx + 6, y + h * 0.12, 19),
                      (cx + 40, y + h * 0.05, 14)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(80, 80, 78))
    tag(draw, x, y, w, h, "EASTERN CHINA  •  26 DEAD")


def scene_mine(draw, x, y, w, h):
    """Reko Diq mine camp: desert mountains, tents, watchtower."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 214, 170))
    draw.ellipse([x + 16, y + 12, x + 66, y + 62], fill=(240, 200, 120))
    # mountains
    draw.polygon([(x, y + h * 0.55), (x + w * 0.25, y + h * 0.18),
                  (x + w * 0.5, y + h * 0.55)], fill=(150, 110, 80))
    draw.polygon([(x + w * 0.35, y + h * 0.55), (x + w * 0.62, y + h * 0.1),
                  (x + w * 0.95, y + h * 0.55)], fill=(120, 88, 62))
    draw.polygon([(x + w * 0.58, y + h * 0.16), (x + w * 0.62, y + h * 0.1),
                  (x + w * 0.67, y + h * 0.17), (x + w * 0.62, y + h * 0.22)],
                 fill=(245, 240, 230))
    # ground
    draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=(205, 170, 120))
    # tents
    for tx in (0.12, 0.34, 0.56):
        bx = x + w * tx
        draw.polygon([(bx, y + h * 0.78), (bx + 34, y + h * 0.58),
                      (bx + 68, y + h * 0.78)], fill=(90, 80, 60))
        draw.line([(bx + 34, y + h * 0.58), (bx + 34, y + h * 0.78)],
                  fill=(60, 55, 45), width=2)
    # watchtower
    wx = x + w * 0.8
    draw.rectangle([wx, y + h * 0.42, wx + 8, y + h * 0.78], fill=(70, 60, 50))
    draw.rectangle([wx + 34, y + h * 0.42, wx + 42, y + h * 0.78],
                   fill=(70, 60, 50))
    draw.rectangle([wx - 8, y + h * 0.32, wx + 50, y + h * 0.44],
                   fill=(90, 75, 55))
    tag(draw, x, y, w, h, "REKO DIQ, PAKISTAN")


def scene_riyadh(draw, x, y, w, h):
    """Riyadh skyline at night, interceptor streak in the sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 34, 58))
    for sx, sy in ((30, 30), (90, 18), (150, 42), (210, 22), (260, 36)):
        draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                     fill=(255, 255, 220))
    # interceptor streak
    draw.line([(x + w * 0.2, y + h * 0.42), (x + w * 0.62, y + h * 0.08)],
              fill=(255, 220, 120), width=3)
    draw.ellipse([x + w * 0.6, y + h * 0.05, x + w * 0.66, y + h * 0.12],
                 fill=(255, 240, 160))
    draw.polygon([(x + w * 0.55, y + h * 0.12), (x + w * 0.62, y + h * 0.02),
                  (x + w * 0.68, y + h * 0.14)], fill=(255, 200, 80))
    # skyline
    base = y + h
    for bx, bw, bh in ((0.02, 0.14, 0.42), (0.2, 0.12, 0.55), (0.36, 0.16, 0.38),
                       (0.55, 0.12, 0.5), (0.7, 0.14, 0.62), (0.86, 0.12, 0.44)):
        draw.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                       fill=(52, 58, 84))
        for wy in range(3):
            for wx in range(2):
                draw.rectangle([x + w * bx + 8 + wx * 16,
                                base - h * bh + 10 + wy * 18,
                                x + w * bx + 16 + wx * 16,
                                base - h * bh + 20 + wy * 18],
                               fill=(255, 220, 120))
    # Kingdom Centre style tower with arch
    tx = x + w * 0.7
    draw.rectangle([tx, y + h * 0.18, tx + 34, base], fill=(70, 78, 110))
    draw.pieslice([tx - 2, y + h * 0.16, tx + 36, y + h * 0.3], 180, 360,
                  fill=(28, 34, 58))
    tag(draw, x, y, w, h, "RIYADH  •  MISSILE INTERCEPTED")


def scene_reagan(draw, x, y, w, h):
    """Podium, microphone and library columns behind a speaker."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 198, 168))
    # columns
    for cx in (0.06, 0.3, 0.54, 0.78):
        bx = x + w * cx
        draw.rectangle([bx, y + 10, bx + 26, y + h * 0.72], fill=(240, 234, 220))
        draw.rectangle([bx - 4, y + 6, bx + 30, y + 14], fill=(220, 212, 196))
        draw.rectangle([bx - 4, y + h * 0.72, bx + 30, y + h * 0.78],
                       fill=(220, 212, 196))
    # speaker behind podium
    sx = x + w * 0.5
    draw.ellipse([sx - 26, y + h * 0.3, sx + 26, y + h * 0.52], fill=(210, 180, 150))
    draw.polygon([(sx - 44, y + h * 0.62), (sx - 26, y + h * 0.48),
                  (sx + 26, y + h * 0.48), (sx + 44, y + h * 0.62)],
                 fill=(40, 44, 58))
    draw.polygon([(sx - 8, y + h * 0.5), (sx, y + h * 0.62), (sx + 8, y + h * 0.5)],
                 fill=(178, 34, 28))
    # podium
    draw.polygon([(sx - 66, y + h * 0.62), (sx + 66, y + h * 0.62),
                  (sx + 54, y + h), (sx - 54, y + h)], fill=(96, 66, 40))
    draw.rectangle([sx - 66, y + h * 0.62, sx + 66, y + h * 0.7],
                   fill=(120, 84, 52))
    draw.ellipse([sx - 16, y + h * 0.74, sx + 16, y + h * 0.86], fill=GOLD)
    # microphone
    draw.line([(sx - 40, y + h * 0.62), (sx - 26, y + h * 0.42)], fill=INK, width=3)
    draw.ellipse([sx - 32, y + h * 0.38, sx - 18, y + h * 0.46], fill=INK)
    tag(draw, x, y, w, h, "REAGAN LIBRARY, CALIFORNIA")


def scene_ukraine(draw, x, y, w, h):
    """Map outline with a toll counter and a helmet."""
    draw.rectangle([x, y, x + w, y + h], fill=(206, 220, 232))
    # stylised map blob
    draw.polygon([(x + w * 0.12, y + h * 0.3), (x + w * 0.3, y + h * 0.14),
                  (x + w * 0.55, y + h * 0.2), (x + w * 0.78, y + h * 0.12),
                  (x + w * 0.9, y + h * 0.34), (x + w * 0.82, y + h * 0.6),
                  (x + w * 0.6, y + h * 0.72), (x + w * 0.34, y + h * 0.66),
                  (x + w * 0.16, y + h * 0.55)], fill=(250, 244, 230),
                 outline=BLUE, width=3)
    # front line dashes
    for i in range(5):
        lx = x + w * (0.3 + i * 0.11)
        draw.line([(lx, y + h * (0.4 + (i % 2) * 0.06)),
                   (lx + 18, y + h * (0.44 + (i % 2) * 0.06))],
                  fill=RED, width=3)
    # helmet
    hx, hy = x + w * 0.6, y + h * 0.55
    draw.pieslice([hx - 34, hy - 26, hx + 34, hy + 26], 180, 360,
                  fill=(70, 90, 60))
    draw.rectangle([hx - 34, hy - 4, hx + 34, hy + 4], fill=(70, 90, 60))
    tag(draw, x, y, w, h, "UKRAINE  •  UK SPY CHIEF'S TOLL")


# ------------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead
    y = 14
    d.text((x0, y), "THE WORLD TODAY", font=font(SERIF_B, 60), fill=INK)
    y += 70
    rule(d, x0, y, x1, 4)
    y += 6
    d.text((x0, y), "SUNDAY  •  6 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
    right = "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS"
    d.text((x1 - d.textlength(right, font=font(SANS_B, 14)), y + 1), right,
           font=font(SANS_B, 14), fill=GREY)
    y += 22
    rule(d, x0, y, x1, 2)
    y += 6

    # ---- lead story: Hormuz
    y = headline(d, x0, y, "FIVE TANKERS ABLAZE AT HORMUZ", 38, x1 - x0)
    y = headline(d, x0, y, "AS U.S. JET GOES DOWN", 38, x1 - x0, fill=RED)
    y += 2
    deck = ("Iran's Revolutionary Guard says five oil tankers exploded and caught "
            "fire east of the Strait of Hormuz, while a U.S. F-16 went down nearby "
            "— its pilot rescued as Washington and Tehran trade conflicting accounts.")
    y = text_block(d, x0, y, deck, font(SANS, 15), x1 - x0, leading=20)
    y += 3
    scene_hormuz(d, x0, y, x1 - x0, 147)
    y += 153
    rule(d, x0, y, x1, 2)
    y += 7

    # ---- two rows of three illustrated stories
    stories = [
        ("FORT HOOD GUNMAN EXECUTED",
         "Nidal Hasan, who killed 13 in the 2009 Fort Hood rampage, was executed "
         "by firing squad in Texas after the Supreme Court rejected his final "
         "appeal. Trump called it \"an act of justice\".",
         scene_execution),
        ("26 KILLED IN CHINA TUNNEL FIRE",
         "A blaze in an expressway tunnel in eastern China killed 26 people — "
         "the world's deadliest road tunnel fire. Smoke filled the tunnel as "
         "crews fought the flames.",
         scene_tunnel),
        ("8 HOSTAGES DEAD IN PAKISTAN MINE ATTACK",
         "Gunmen stormed the Reko Diq gold and copper mine camp in Pakistan. "
         "Eight hostages were killed, among them Australian and South African "
         "nationals.",
         scene_mine),
        ("MISSILE AIMED AT RIYADH SHOT DOWN",
         "A Saudi-led coalition intercepted a missile bound for Riyadh as "
         "Houthi forces threatened the Saudi capital. Riyadh accused the "
         "Houthis of a port attack.",
         scene_riyadh),
        ("TRUMP DEFENDS FOREIGN POLICY",
         "Speaking at the Reagan Library, President Trump defended his foreign "
         "policy after electoral setbacks — and named U.N. ambassador Mike "
         "Waltz as press secretary.",
         scene_reagan),
        ("600,000 RUSSIAN TROOPS KILLED, SAYS UK",
         "Britain's spy chief says over 600,000 Russian troops have been "
         "killed in Ukraine — the starkest Western toll yet.",
         scene_ukraine),
    ]
    col_w = (x1 - x0 - 2 * 14) // 3
    row_h = 230
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            title, body, scene = stories[idx]
            px = x0 + col * (col_w + 14)
            py = y + row * (row_h + 8)
            panel(d, px, py, col_w, row_h)
            inner_x, inner_y, inner_w = px + 8, py + 8, col_w - 16
            ty = headline(d, inner_x, inner_y, title, 20, inner_w)
            scene(d, inner_x, ty + 4, inner_w, 96)
            text_block(d, inner_x, ty + 108, body, font(SANS, 12), inner_w,
                       leading=15)
    y += 2 * row_h + 8
    rule(d, x0, y, x1, 2)
    y += 4

    # ---- short headlines strip: 3 columns x 2 rows
    y = kicker(d, x0, y, "Also today — in brief", x1 - x0)
    y += 0
    briefs = [
        ("WALTZ TO THE PODIUM", "Mike Waltz, the U.S. ambassador to the U.N., "
         "becomes White House press secretary from 1 January."),
        ("GAZA FLOODS", "Floods swamp tents in Gaza, raising disease fears; "
         "the U.N. condemns West Bank church attacks."),
        ("BONDI REMEMBERS", "15,000 gather in Sydney a year after the Bondi "
         "Beach attack that killed 15 at a Hanukkah celebration."),
        ("JAPAN'S $18.8BN LIFELINE", "Tokyo plans household support of up to "
         "$18.8 billion a year as living costs bite."),
        ("HENNA MAKES HERITAGE LIST", "UNESCO recognises henna as Intangible "
         "Cultural Heritage — India's 17th entry on the list."),
        ("CHESS: GUKESH DRAWS AGAIN", "World champion D. Gukesh draws game "
         "eight against Javokhir Sindarov."),
    ]
    bw = (x1 - x0 - 2 * 14) // 3
    for i, (bt, bb) in enumerate(briefs):
        bx = x0 + (i % 3) * (bw + 14)
        by = y + (i // 3) * 44
        d.text((bx, by), "▪ " + bt, font=font(SANS_B, 12), fill=INK)
        text_block(d, bx + 12, by + 16, bb, font(SANS, 11), bw - 12, leading=13)
    y += 2 * 44
    rule(d, x0, y, x1, 4)
    y += 4
    foot = ("Sources: AP, Reuters, AFP, CNN, UKMTO  •  All events reported on "
            "Sunday 6 December 2026  •  THE WORLD TODAY — one image, one day.")
    y = text_block(d, x0, y, foot, font(SANS, 11), x1 - x0, fill=GREY,
                   leading=13)
    if y > H - 4:
        print(f"WARNING: layout overflow: final y={y} (limit {H - 4})")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    size = os.path.getsize(path)
    print(f"wrote {path}: {img.size[0]}x{img.size[1]}, {size} bytes")
    if size > 1048576:
        print("WARNING: over the 1 MiB cap")
    if img.size[0] > 1024 or img.size[1] > 1024:
        print("WARNING: over the 1024x1024 cap")


if __name__ == "__main__":
    main()
