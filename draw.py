#!/usr/bin/env python3
"""Draw the 4 December 2026 front page of THE WORLD TODAY (1024x1024).

Everything is drawn with Pillow shapes and text; no photo or external
asset is used. Run: python3 draw.py  ->  writes entry.png next to it.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (163, 22, 33)
DARK = (31, 38, 52)
GREY = (96, 96, 90)
LIGHT = (226, 219, 202)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split():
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


def centre(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def rule(draw, y, weight=2, x0=36, x1=988):
    draw.line([(x0, y), (x1, y)], fill=INK, width=weight)


def skyline(draw, base, colour):
    """A jagged city silhouette along the bottom of the scene."""
    pts = [(36, base)]
    x = 36
    heights = [70, 110, 55, 130, 85, 150, 60, 100, 140, 75, 120, 65, 95]
    for h in heights:
        pts.append((x, base - h))
        x += 68
        pts.append((x, base - h))
        pts.append((x, base))
    pts.append((988, base))
    draw.polygon(pts, fill=colour)


def flames(draw, cx, base):
    """Layered flame tongues above a point on the ground line."""
    layers = [((255, 122, 26), 40, 62), ((255, 176, 32), 28, 44),
              ((255, 226, 110), 16, 28)]
    for colour, half, tall in layers:
        draw.polygon([(cx - half, base), (cx - half // 2, base - tall),
                      (cx, base - tall - 22), (cx + half // 2, base - tall),
                      (cx + half, base)], fill=colour)


def smoke(draw, cx, cy, r):
    for dx, dy, rr in [(-34, 6, 26), (0, -14, 32), (36, 2, 24),
                       (-12, -38, 26), (22, -30, 20)]:
        draw.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr,
                      cy + dy + rr], fill=(112, 112, 116))


def pagoda(draw, x, y, s):
    draw.rectangle([x + 6 * s, y + 46 * s, x + 84 * s, y + 56 * s], fill=RED)
    draw.polygon([(x + 2 * s, y + 48 * s), (x + 45 * s, y + 18 * s),
                  (x + 88 * s, y + 48 * s)], fill=RED)
    draw.rectangle([x + 16 * s, y + 56 * s, x + 74 * s, y + 74 * s],
                   fill=(70, 40, 40))
    draw.rectangle([x + 38 * s, y + 74 * s, x + 52 * s, y + 88 * s],
                   fill=(70, 40, 40))


def dunes(draw, x, y, s):
    draw.polygon([(x + 2 * s, y + 90 * s), (x + 34 * s, y + 48 * s),
                  (x + 90 * s, y + 90 * s)], fill=(214, 164, 94))
    draw.polygon([(x + 28 * s, y + 90 * s), (x + 62 * s, y + 60 * s),
                  (x + 90 * s, y + 90 * s)], fill=(190, 138, 66))
    draw.ellipse([x + 58 * s, y + 8 * s, x + 80 * s, y + 30 * s],
                 fill=(255, 176, 32))


def grain(draw, x, y, s):
    draw.line([(x + 45 * s, y + 88 * s), (x + 45 * s, y + 18 * s)],
              fill=(150, 110, 40), width=4)
    for dy in (18, 32, 46):
        draw.ellipse([x + 28 * s, y + dy * s, x + 44 * s, y + (dy + 16) * s],
                     fill=(196, 148, 52))
        draw.ellipse([x + 46 * s, y + dy * s, x + 62 * s, y + (dy + 16) * s],
                     fill=(196, 148, 52))


def chip(draw, x, y, s):
    draw.rectangle([x + 18 * s, y + 18 * s, x + 72 * s, y + 72 * s],
                   fill=DARK)
    draw.rectangle([x + 34 * s, y + 34 * s, x + 56 * s, y + 56 * s],
                   fill=(255, 176, 32))
    for i in range(3):
        px = x + (26 + i * 20) * s
        draw.line([(px, y + 6 * s), (px, y + 18 * s)], fill=DARK, width=4)
        draw.line([(px, y + 72 * s), (px, y + 84 * s)], fill=DARK, width=4)


def dome(draw, x, y, s):
    draw.rectangle([x + 8 * s, y + 62 * s, x + 82 * s, y + 88 * s],
                   fill=(90, 90, 96))
    draw.pieslice([x + 22 * s, y + 18 * s, x + 68 * s, y + 66 * s], 180, 360,
                  fill=(90, 90, 96))
    draw.rectangle([x + 42 * s, y + 6 * s, x + 48 * s, y + 20 * s],
                   fill=(90, 90, 96))
    draw.rectangle([x + 14 * s, y + 70 * s, x + 22 * s, y + 88 * s],
                   fill=PAPER)
    draw.rectangle([x + 68 * s, y + 70 * s, x + 76 * s, y + 88 * s],
                   fill=PAPER)


def chess(draw, x, y, s):
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * 22 * s, y + r * 22 * s,
                                x + (c + 1) * 22 * s, y + (r + 1) * 22 * s],
                               fill=INK)
    draw.ellipse([x + 8 * s, y + 2 * s, x + 30 * s, y + 24 * s],
                 fill=(255, 255, 255), outline=INK, width=2)
    draw.ellipse([x + 58 * s, y + 60 * s, x + 80 * s, y + 82 * s],
                 fill=INK)


def story_card(draw, x, y, w, icon, kicker, head, body):
    """One brief: small drawn picture, kicker, headline, one-line body."""
    draw.rectangle([x, y, x + 92, y + 92], outline=INK, width=2)
    icon(draw, x + 1, y + 1, 1)
    tx = x + 108
    draw.text((tx, y + 2), kicker, font=font(SANS_B, 15), fill=RED)
    hf = font(SERIF, 22)
    lines = wrap(draw, head, hf, w - 108)
    ly = y + 22
    for ln in lines[:2]:
        draw.text((tx, ly), ln, font=hf, fill=INK)
        ly += 25
    bf = font(SANS, 15)
    for ln in wrap(draw, body, bf, w - 108)[:2]:
        draw.text((tx, ly), ln, font=bf, fill=(52, 52, 48))
        ly += 18


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    rule(d, 26, 3)
    size = 88
    while d.textlength("THE WORLD TODAY", font=font(SERIF, size)) > 950:
        size -= 2
    centre(d, 40, "THE WORLD TODAY", font(SERIF, size))
    rule(d, 140, 2)
    centre(d, 150, "FRIDAY  4  DECEMBER  2026", font(SANS_B, 24))
    d.text((36, 152), "No. 338", font=font(SANS, 18), fill=GREY)
    rule(d, 184, 5)

    # ---- Lead headline ----
    hsize = 52
    while (d.textlength("STRIKES HIT FOR A THIRD DAY",
                        font=font(SERIF, hsize)) > 950):
        hsize -= 2
    centre(d, 198, "KYIV MOURNS AS RUSSIAN", font(SERIF, hsize))
    centre(d, 256, "STRIKES HIT FOR A THIRD DAY", font(SERIF, hsize))

    # ---- Lead picture: Kyiv at night, a building burning ----
    d.rectangle([36, 320, 988, 462], fill=(38, 44, 60))
    for sx, sy in [(120, 336), (300, 330), (520, 340), (700, 332),
                   (880, 338), (200, 350), (620, 346)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(240, 240, 220))
    skyline(d, 462, (24, 28, 40))
    d.rectangle([560, 392, 760, 462], fill=(52, 52, 58))
    for wy in (406, 428, 448):
        for wx in range(576, 748, 28):
            d.rectangle([wx, wy, wx + 12, wy + 12], fill=(255, 214, 120))
    flames(d, 640, 404)
    smoke(d, 692, 388, 30)
    d.line([(150, 462), (88, 336)], fill=(255, 226, 110), width=12)
    d.line([(880, 462), (936, 336)], fill=(255, 226, 110), width=12)
    d.rectangle([36, 462, 988, 466], fill=INK)
    cap = ("A shopping centre in Kyiv burns after a missile strike. "
           "At least five were killed; the city declared a day of mourning.")
    d.text((36, 474), cap, font=font(SANS, 16), fill=GREY)

    # ---- Lead standfirst ----
    lead = ("Russia attacked Ukraine for a third consecutive day, hitting the "
            "capital as rescue workers pulled survivors from the wreckage.")
    for i, ln in enumerate(wrap(d, lead, font(SERIF, 22), 952)):
        d.text((36, 500 + i * 28), ln, font=font(SERIF, 22), fill=INK)

    # ---- The day in brief ----
    rule(d, 566, 3)
    centre(d, 574, "—  THE DAY IN BRIEF  —", font(SANS_B, 20), fill=RED)
    rule(d, 602, 1)

    cards = [
        (pagoda, "BEIJING", "Kim ends China visit after Xi talks",
         "North Korea's leader wraps up his state visit to Beijing."),
        (dunes, "SUDAN", "UAE quits the Quad on Sudan",
         "Abu Dhabi leaves the peace group, citing differences over approach."),
        (grain, "AFRICA", "UN appeals for $2.8bn to fight hunger",
         "Guterres warns of famine risk across the Horn of Africa."),
        (chip, "WASHINGTON", "Nvidia grilled in the US Senate",
         "Jensen Huang faces senators as prosecutors subpoena the chipmaker."),
        (dome, "NEW DELHI", "India passes landmark bills",
         "Parliament clears women's reservation and delimitation bills."),
        (chess, "GENEVA", "Gukesh draws Game 7",
         "The world champion holds Sindarov; the title match stays level."),
    ]
    col_w, row_h = 476, 112
    for i, (icon, kick, head, body) in enumerate(cards):
        cx = 36 + (i % 2) * col_w
        cy = 616 + (i // 2) * row_h
        story_card(d, cx, cy, col_w, icon, kick, head, body)
        if i % 2 == 0:
            d.line([(512, cy + 4), (512, cy + row_h - 8)], fill=LIGHT, width=1)

    # ---- Footer ----
    rule(d, 950, 2)
    foot = ("ALSO:  Magnitude 5.5 quake shakes Turkey's Çorum  •  "
            "Storm floods Gaza displacement camps")
    centre(d, 960, foot, font(SANS, 15), fill=GREY)
    centre(d, 986, "THE WORLD TODAY  —  FRIDAY 4 DECEMBER 2026",
           font(SANS_B, 15))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
