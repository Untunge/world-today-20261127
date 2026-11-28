#!/usr/bin/env python3
"""Draw the front page for 27 November 2026 world news.

Run: python3 draw.py
Writes entry.png (1024x1024) next to this file.

Everything on the page is drawn with Pillow from the facts in STORIES
below, which were gathered from wire reports published on Friday
27 November 2026. No network is used at draw time.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
BLUE = (0, 51, 102)
GOLD = (212, 175, 55)
GREY = (90, 90, 90)
LIGHT = (232, 227, 216)
TEAL = (0, 96, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def centre(draw, y, text, fnt, color=INK, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=color)
    return y + fnt.size


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_eu_stars(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE)
    for i in range(12):
        a = math.radians(-90 + i * 30)
        sx = cx + (r * 0.68) * math.cos(a)
        sy = cy + (r * 0.68) * math.sin(a)
        draw.polygon(star_points(sx, sy, 11, 4.5), fill=GOLD)


def draw_tanker(draw, x, y, w, h):
    # tanker drawn inside the box (x, y, w, h); design space 470x118
    s = min(w / 470.0, h / 118.0)
    ox, oy = x + (w - 470 * s) / 2, y + (h - 118 * s) / 2

    def r(x0, y0, x1, y1, **kw):
        draw.rectangle([ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s],
                       **kw)

    def poly(pts, **kw):
        draw.polygon([(ox + px * s, oy + py * s) for px, py in pts], **kw)

    # sky
    r(0, 0, 470, 118, fill=(198, 222, 235))
    # sun
    draw.ellipse([ox + 418 * s, oy + 10 * s, ox + 452 * s, oy + 44 * s],
                 fill=(240, 180, 60))
    # sea
    r(0, 92, 470, 118, fill=(38, 90, 130))
    for i in range(3):
        wx = 14 + i * 140
        draw.arc([ox + wx * s, oy + 98 * s, ox + (wx + 92) * s,
                  oy + 114 * s], 0, 180, fill=(255, 255, 255),
                 width=max(2, int(3 * s)))
    # hull
    poly([(18, 56), (454, 56), (430, 92), (34, 92)], fill=(150, 40, 32))
    r(18, 48, 454, 56, fill=(120, 30, 24))
    # containers
    r(40, 10, 120, 48, fill=(230, 120, 40))
    r(128, 10, 196, 48, fill=(40, 120, 90))
    r(204, 22, 252, 48, fill=(230, 200, 60))
    # funnel
    r(396, 2, 426, 48, fill=(40, 40, 40))
    r(396, 2, 426, 14, fill=(240, 200, 40))


def draw_drone(draw, x, y, w, h):
    # drone drawn inside the box (x, y, w, h); design space 340x96
    s = min(w / 340.0, h / 96.0)
    cx, cy = x + w / 2, y + h / 2

    def p(dx, dy):
        return (cx + dx * s, cy + dy * s)

    def ell(cx0, cy0, rx, ry, **kw):
        draw.ellipse([cx0 - rx * s, cy0 - ry * s, cx0 + rx * s, cy0 + ry * s],
                     **kw)

    ell(cx, cy, 152, 42, fill=(214, 228, 240))
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        x0, y0 = p(sx * 56, sy * 14)
        x1, y1 = p(sx * 148, sy * 32)
        draw.line([(x0, y0), (x1, y1)], fill=(60, 60, 60),
                  width=max(2, int(6 * s)))
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        rx, ry = p(sx * 152, sy * 36)
        ell(rx, ry, 30, 6, fill=(120, 120, 120))
        ell(rx, ry, 7, 6, fill=(60, 60, 60))
    x0, y0 = p(-56, -22)
    x1, y1 = p(56, 22)
    draw.rounded_rectangle([x0, y0, x1, y1], radius=int(16 * s),
                           fill=(30, 30, 40))
    ell(cx, cy + 2 * s, 14, 9, fill=(200, 30, 30))
    x0, y0 = p(0, 22)
    x1, y1 = p(26, 46)
    draw.line([(x0, y0), (x1, y1)], fill=(255, 60, 60),
              width=max(2, int(5 * s)))
    draw.polygon([p(26, 46), p(40, 46), p(33, 58)], fill=(255, 60, 60))


def draw_skyline_smoke(draw, x, y, w, h):
    # skyline drawn inside the box (x, y, w, h); design space 305x76
    s = min(w / 305.0, h / 76.0)
    ox, oy = x + (w - 305 * s) / 2, y + (h - 76 * s) / 2

    def r(x0, y0, x1, y1, **kw):
        draw.rectangle([ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s],
                       **kw)

    def ell(x0, y0, x1, y1, **kw):
        draw.ellipse([ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s],
                     **kw)

    r(0, 0, 305, 76, fill=(226, 214, 196))
    # buildings
    r(12, 24, 58, 76, fill=(80, 78, 74))
    r(66, 0, 108, 76, fill=(105, 100, 92))
    r(116, 32, 168, 76, fill=(80, 78, 74))
    r(176, 10, 214, 76, fill=(105, 100, 92))
    r(222, 26, 268, 76, fill=(80, 78, 74))
    # windows
    for bx in (12, 66, 116, 176, 222):
        for wy in range(32, 70, 14):
            r(bx + 8, wy, bx + 16, wy + 7, fill=(240, 220, 120))
    # smoke columns
    for sx, sw in ((84, 16), (190, 12)):
        ell(sx, 0, sx + sw + 18, 22, fill=(120, 118, 112))
        ell(sx + 4, 18, sx + sw + 10, 38, fill=(140, 138, 132))
        r(sx + 8, 36, sx + sw + 2, 58, fill=(150, 148, 142))


def draw_ballot(draw, x, y, w, h):
    # ballot box drawn inside the box (x, y, w, h); design space 160x130
    s = min(w / 160.0, h / 130.0)
    cx = x + w / 2
    cy = y + h / 2

    def p(dx, dy):
        return (cx + dx * s, cy + dy * s)

    x0, y0 = p(-62, -6)
    x1, y1 = p(62, 58)
    draw.rounded_rectangle([x0, y0, x1, y1], radius=int(8 * s),
                           fill=(52, 96, 140))
    x0, y0 = p(-62, -6)
    x1, y1 = p(62, 8)
    draw.rectangle([x0, y0, x1, y1], fill=(38, 74, 110))
    x0, y0 = p(-26, -2)
    x1, y1 = p(26, 4)
    draw.rectangle([x0, y0, x1, y1], fill=(20, 20, 20))
    # paper slip
    draw.polygon([p(-26, -2), p(-34, -52), p(6, -58), p(14, -8)],
                 fill=(255, 255, 255), outline=(120, 120, 120))
    # tick
    draw.line([p(-28, -36), p(-18, -24), p(-2, -48)], fill=RED,
              width=max(2, int(5 * s)))


def draw_virus(draw, cx, cy, r):
    for i in range(10):
        a = math.radians(i * 36)
        x0 = cx + r * 0.85 * math.cos(a)
        y0 = cy + r * 0.85 * math.sin(a)
        x1 = cx + r * 1.25 * math.cos(a)
        y1 = cy + r * 1.25 * math.sin(a)
        draw.line([(x0, y0), (x1, y1)], fill=(150, 30, 30), width=6)
        draw.ellipse([x1 - 7, y1 - 7, x1 + 7, y1 + 7], fill=(150, 30, 30))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 34, 34))
    draw.ellipse([cx - r * 0.45, cy - r * 0.55, cx - r * 0.1, cy - r * 0.2],
                 fill=(220, 90, 90))
    draw.ellipse([cx + r * 0.1, cy + r * 0.15, cx + r * 0.4, cy + r * 0.45],
                 fill=(220, 90, 90))


def kicker_headline_deck(draw, x, y, w, kicker, headline, deck,
                         head_size, deck_size, head_font=SERIF,
                         deck_leading=None):
    kf = font(SANS_BOLD, 19)
    draw.text((x, y), kicker, font=kf, fill=RED)
    y += 26
    hf = font(head_font, head_size)
    for line in wrap(draw, headline, hf, w):
        draw.text((x, y), line, font=hf, fill=INK)
        y += head_size + 6
    y += 4
    df = font(SANS, deck_size)
    lead = deck_leading or deck_size + 7
    y = para(draw, x, y, deck, df, w, lead, color=(40, 40, 40))
    return y


def block_height(draw, kicker, headline, deck, w, head_size, deck_size):
    """Height of a kicker + headline + deck block at width w."""
    hf = font(SERIF, head_size)
    df = font(SANS, deck_size)
    h = 26  # kicker
    h += len(wrap(draw, headline, hf, w)) * (head_size + 6)
    h += 4
    h += len(wrap(draw, deck, df, w)) * (deck_size + 7)
    return h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30  # margin

    # outer frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- masthead ----
    y = 22
    title = "THE WORLD TODAY"
    tf = font(SERIF, 60)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 64
    rule(d, M, y + 4, W - M, 3)
    y += 14
    y = centre(d, y, "FRIDAY 27 NOVEMBER 2026", font(SANS_BOLD, 24), INK)
    y += 4
    y = centre(d, y, "ONE DAY  ·  ONE PAGE  ·  THE WORLD'S NEWS",
               font(SANS, 16), GREY)
    rule(d, M, y + 6, W - M, 3)
    y += 18

    # ---- lead story: EU / Ukraine financing ----
    lead_top = y
    lx, lw = M, 560
    lead_deck = ("After 12+ hours of talks in Brussels, EU leaders left "
                 "with no deal on the 2028–2034 budget or a €45bn loan for "
                 "Ukraine. Talks resume 17–18 December.")
    lead_h = block_height(d, "", "EU fails to agree €45bn Ukraine loan",
                          lead_deck, lw, 38, 19)
    kicker_headline_deck(
        d, lx, lead_top, lw,
        "EUROPE  —  LEAD STORY",
        "EU fails to agree €45bn Ukraine loan",
        lead_deck, 38, 19)
    # illustration: EU stars + figures
    ix = M + lw + 24
    iw = W - M - ix
    draw_eu_stars(d, ix + iw // 2, lead_top + 58, 52)
    cy = lead_top + 124
    d.text((ix, cy), "24 of 27 back the loan",
           font=font(SANS_BOLD, 20), fill=INK)
    d.text((ix, cy + 26), "3 outside the consensus",
           font=font(SANS, 18), fill=GREY)
    y = lead_top + max(lead_h, 172)
    rule(d, M, y + 4, W - M, 2)
    y += 12

    # ---- row 2: two stories ----
    col_w = (W - 2 * M - 24) // 2
    row2_top = y
    hormuz_deck = ("Reports of incidents involving oil tankers in the strait "
                   "lifted Brent crude to about $97.71 a barrel.")
    drone_deck = ("Russia launched 155 drones at Ukraine overnight; air "
                  "defences downed 110. Kyiv says a laser downed a Russian "
                  "drone for the first time.")
    h_left = block_height(d, "", "Tanker tensions in the Strait of Hormuz "
                          "push oil near $98", hormuz_deck, col_w, 27, 19)
    h_right = block_height(d, "", "Russia fires 155 drones; Kyiv says laser "
                           "downed one", drone_deck, col_w, 27, 19)
    draw_tanker(d, M, row2_top, col_w, 64)
    draw_drone(d, M + col_w + 24, row2_top, col_w, 64)
    ty = row2_top + 72
    kicker_headline_deck(
        d, M, ty, col_w,
        "MIDDLE EAST  —  ENERGY",
        "Tanker tensions in the Strait of Hormuz push oil near $98",
        hormuz_deck, 27, 19)
    kicker_headline_deck(
        d, M + col_w + 24, ty, col_w,
        "UKRAINE  —  WAR",
        "Russia fires 155 drones; Kyiv says laser downed one",
        drone_deck, 27, 19)
    y = ty + max(h_left, h_right)
    rule(d, M, y + 4, W - M, 2)
    y += 12

    # ---- row 3: three stories ----
    col3 = (W - 2 * M - 48) // 3
    row3_top = y
    gaza_deck = ("Israeli strikes killed 10 in Gaza, including a senior "
                 "Hamas official.")
    nz_deck = ("The final count gave the ruling coalition 65 of 130 seats — "
               "one short of a majority.")
    ebola_deck = ("Congo's outbreak hit 12,021 cases and 5,904 deaths, "
                  "health data showed.")
    h3 = [block_height(d, "", t, dd, col3, 23, 18) for t, dd in
          [("Strikes kill 10 in Gaza", gaza_deck),
           ("Hung parliament in Wellington", nz_deck),
           ("Ebola passes 12,000 cases", ebola_deck)]]
    x3 = [M, M + col3 + 24, M + 2 * (col3 + 24)]
    draw_skyline_smoke(d, x3[0], row3_top, col3, 52)
    draw_ballot(d, x3[1], row3_top, col3, 52)
    draw_virus(d, x3[2] + col3 // 2, row3_top + 26, 22)
    ty3 = row3_top + 60
    kicker_headline_deck(d, x3[0], ty3, col3, "GAZA",
                         "Strikes kill 10 in Gaza", gaza_deck, 23, 18)
    kicker_headline_deck(d, x3[1], ty3, col3, "NEW ZEALAND",
                         "Hung parliament in Wellington", nz_deck, 23, 18)
    kicker_headline_deck(d, x3[2], ty3, col3, "HEALTH",
                         "Ebola passes 12,000 cases", ebola_deck, 23, 18)
    y = ty3 + max(h3)
    rule(d, M, y + 4, W - M, 2)
    y += 12

    # ---- in brief strip ----
    d.text((M, y), "IN BRIEF", font=font(SANS_BOLD, 18), fill=RED)
    y += 26
    briefs = [
        "KARACHI — Death toll in a building collapse rises to 7; 14 still missing.",
        "CAIRO — 31 killed as a fuel tanker overturns and catches fire on the Ring Road.",
        "USA — Thanksgiving storms cut power to nearly a million customers.",
        "G20 — Trump says he would welcome Putin at next month's summit in Florida.",
    ]
    bf = font(SANS, 17)
    for b in briefs:
        d.text((M + 16, y), "•", font=bf, fill=RED)
        y = para(d, M + 38, y, b, bf, W - 2 * M - 38, 21)
        y += 1
    rule(d, M, y + 4, W - M, 2)
    y += 12
    centre(d, y, "Compiled from wire reports published Friday 27 November 2026",
           font(SANS, 15), GREY)
    y += 20
    print("page bottom y =", y, "(limit 1014)")
    assert y <= 1014, "page overflowed"

    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size,
          os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
