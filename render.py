#!/usr/bin/env python3
"""Render the news-image-20261127 front page (1024x1024 PNG).

Draws a newspaper front page for Friday 27 November 2026 with Pillow
only: masthead, a lead story, six more stories in a 2x3 grid, and a
4-item ticker strip. Every illustration is drawn with Pillow shapes
(flat vector style); no photographs, no downloaded images.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
LEFT = MARGIN
RIGHT = W - MARGIN
CW = RIGHT - LEFT  # 952

PAPER = (248, 244, 233)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
RED = (176, 42, 48)
NAVY = (31, 58, 95)
GOLD = (212, 175, 55)
RULE = (120, 120, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap(d, text, fnt, max_w):
    """Greedy word wrap using measured text width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_lines(d, text, bold, sizes, max_w, max_lines):
    """Pick the largest font size whose wrap fits in max_lines lines.

    Returns (font, lines, size). Never silently drops a word: if even the
    smallest size needs more lines, the caller still gets all lines and
    must handle the overflow itself.
    """
    for size in sizes:
        fnt = font(bold, size)
        lines = wrap(d, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines, size
    last = sizes[-1]
    return font(bold, last), wrap(d, text, font(bold, last), max_w), last


def star_points(cx, cy, r_outer, r_inner, rot=-90.0):
    pts = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        ang = math.radians(rot + i * 36.0)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


# ---------------------------------------------------------------- illustrations
def ill_storm(d, x, y, w, h):
    """Thanksgiving storm: dark clouds, rain, leaning tree, power lines."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 232, 242))
    # storm clouds
    for cx, cy, rx, ry in [(0.30, 0.22, 0.34, 0.16), (0.62, 0.16, 0.36, 0.15),
                           (0.85, 0.26, 0.28, 0.13)]:
        d.ellipse([x + w * (cx - rx), y + h * (cy - ry),
                   x + w * (cx + rx), y + h * (cy + ry)], fill=(74, 84, 96))
    # lightning bolt
    d.polygon([(x + w * 0.52, y + h * 0.30), (x + w * 0.60, y + h * 0.30),
               (x + w * 0.55, y + h * 0.48), (x + w * 0.62, y + h * 0.48),
               (x + w * 0.48, y + h * 0.72), (x + w * 0.53, y + h * 0.50),
               (x + w * 0.47, y + h * 0.50)], fill=(240, 200, 40))
    # rain streaks
    for i in range(14):
        rx = x + w * (0.05 + 0.07 * i)
        ry = y + h * (0.45 + 0.03 * (i % 4))
        d.line([(rx, ry), (rx - 7, ry + 16)], fill=(91, 122, 153), width=2)
    # leaning tree
    d.polygon([(x + w * 0.16, y + h), (x + w * 0.20, y + h),
               (x + w * 0.30, y + h * 0.55), (x + w * 0.26, y + h * 0.55)],
              fill=(101, 67, 50))
    d.ellipse([x + w * 0.10, y + h * 0.34, x + w * 0.44, y + h * 0.62],
              fill=(46, 110, 62))
    # power pole and sagging line
    px = x + w * 0.78
    d.rectangle([px, y + h * 0.42, px + 6, y + h], fill=(90, 70, 55))
    d.rectangle([px - 22, y + h * 0.46, px + 28, y + h * 0.50], fill=(90, 70, 55))
    d.arc([x + w * 0.30, y + h * 0.30, x + w * 0.80, y + h * 0.62],
          start=20, end=160, fill=(60, 60, 60), width=2)
    # ground
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=(120, 140, 110))


def ill_nuclear(d, x, y, w, h):
    """Nuclear arsenal: missile on a launcher and an atom symbol."""
    d.rectangle([x, y, x + w, y + h], fill=(239, 230, 218))
    # ground line
    d.rectangle([x, y + h * 0.80, x + w, y + h * 0.84], fill=(150, 140, 125))
    # launcher base
    d.rectangle([x + w * 0.30, y + h * 0.74, x + w * 0.70, y + h * 0.82],
                fill=(80, 80, 80))
    # missile body, tilted
    d.polygon([(x + w * 0.40, y + h * 0.76), (x + w * 0.46, y + h * 0.76),
               (x + w * 0.60, y + h * 0.22), (x + w * 0.66, y + h * 0.22)],
              fill=(180, 180, 185))
    d.polygon([(x + w * 0.60, y + h * 0.22), (x + w * 0.66, y + h * 0.22),
               (x + w * 0.63, y + h * 0.10)], fill=(176, 42, 48))
    # fins
    d.polygon([(x + w * 0.40, y + h * 0.76), (x + w * 0.30, y + h * 0.70),
               (x + w * 0.38, y + h * 0.66)], fill=(120, 120, 125))
    # atom symbol (orbits)
    ax, ay, ar = x + w * 0.78, y + h * 0.34, 22
    d.ellipse([ax - ar, ay - ar // 2, ax + ar, ay + ar // 2],
              outline=(31, 58, 95), width=2)
    d.ellipse([ax - ar // 2, ay - ar, ax + ar // 2, ay + ar],
              outline=(31, 58, 95), width=2)
    d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=(176, 42, 48))
    # warning triangle
    d.polygon([(x + w * 0.10, y + h * 0.30), (x + w * 0.24, y + h * 0.30),
               (x + w * 0.17, y + h * 0.12)], fill=(240, 200, 40),
              outline=(26, 26, 26))
    d.text((x + w * 0.145, y + h * 0.16), "!", font=font(True, 13), fill=INK)


def ill_summit(d, x, y, w, h):
    """Trump-Putin: US and Russian flags facing each other over a document."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 237, 245))
    # US flag (stripes + canton)
    fx, fy, fw, fh = x + w * 0.06, y + h * 0.14, w * 0.38, h * 0.42
    for i in range(5):
        d.rectangle([fx, fy + fh * i / 5, fx + fw, fy + fh * (i + 1) / 5],
                    fill=(176, 42, 48) if i % 2 == 0 else (245, 245, 245))
    d.rectangle([fx, fy, fx + fw * 0.45, fy + fh * 0.55], fill=(31, 58, 95))
    for r in range(3):
        for c in range(3):
            d.ellipse([fx + 3 + c * 7, fy + 4 + r * 8,
                       fx + 7 + c * 7, fy + 8 + r * 8], fill=(255, 255, 255))
    # Russian tricolour
    gx, gy, gw, gh = x + w * 0.56, y + h * 0.14, w * 0.38, h * 0.42
    for i, col in enumerate([(245, 245, 245), (31, 90, 180), (200, 40, 40)]):
        d.rectangle([gx, gy + gh * i / 3, gx + gw, gy + gh * (i + 1) / 3],
                    fill=col)
    # table with a document
    d.rectangle([x + w * 0.08, y + h * 0.66, x + w * 0.92, y + h * 0.74],
                fill=(120, 85, 60))
    d.rectangle([x + w * 0.34, y + h * 0.56, x + w * 0.66, y + h * 0.68],
                fill=(255, 255, 255), outline=(26, 26, 26))
    for i in range(3):
        d.line([(x + w * 0.38, y + h * (0.60 + 0.03 * i)),
                (x + w * 0.62, y + h * (0.60 + 0.03 * i))],
               fill=(90, 90, 90), width=1)
    # two stylised figures (simple suited busts, no likeness)
    for cx, col in [(0.22, (31, 58, 95)), (0.78, (120, 40, 40))]:
        bx = x + w * cx
        d.ellipse([bx - 11, y + h * 0.80, bx + 11, y + h * 0.98], fill=col)
        d.ellipse([bx - 8, y + h * 0.74, bx + 8, y + h * 0.86],
                  fill=(232, 200, 170))


def ill_eu(d, x, y, w, h):
    """EU budget: circle of gold stars on blue, big euro sign, coin stack."""
    d.rectangle([x, y, x + w, y + h], fill=(31, 58, 95))
    cx, cy, r = x + w * 0.50, y + h * 0.42, min(w, h) * 0.34
    for i in range(12):
        ang = math.radians(-90 + i * 30)
        sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        d.polygon(star_points(sx, sy, 6, 2.5), fill=GOLD)
    d.text((cx - 13, cy - 17), "\u20ac", font=font(True, 34), fill=GOLD)
    # coin stack
    for i in range(3):
        cy0 = y + h * 0.86 - i * 7
        d.ellipse([x + w * 0.10, cy0, x + w * 0.30, cy0 + 10], fill=GOLD,
                  outline=(150, 120, 30))
    d.text((x + w * 0.36, y + h * 0.80), "\u20ac1.6tn",
           font=font(True, 15), fill=(255, 255, 255))


def ill_tides(d, x, y, w, h):
    """King tides: a big wave over shoreline houses."""
    d.rectangle([x, y, x + w, y + h], fill=(207, 227, 238))
    # sun
    d.ellipse([x + w * 0.72, y + h * 0.06, x + w * 0.88, y + h * 0.24],
              fill=(240, 200, 60))
    # big wave (bboxes clamped to the illustration box)
    d.pieslice([x + w * 0.05, y + h * 0.30, x + w * 0.75, y + h * 0.98],
               start=180, end=360, fill=(38, 110, 165))
    d.pieslice([x + w * 0.30, y + h * 0.42, x + w * 1.00, y + h * 0.98],
               start=180, end=360, fill=(70, 145, 195))
    d.ellipse([x + w * 0.05, y + h * 0.46, x + w * 0.55, y + h * 0.60],
              fill=(255, 255, 255))
    # shoreline houses, half flooded
    for i, hx in enumerate([0.62, 0.80]):
        bx = x + w * hx
        d.rectangle([bx, y + h * 0.68, bx + 20, y + h * 0.92], fill=(200, 120, 80))
        d.polygon([(bx - 3, y + h * 0.68), (bx + 23, y + h * 0.68),
                   (bx + 10, y + h * 0.56)], fill=(140, 60, 50))
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(38, 110, 165))


def ill_migration(d, x, y, w, h):
    """UK net migration: bars falling, big red down arrow, suitcase."""
    d.rectangle([x, y, x + w, y + h], fill=(237, 235, 227))
    # descending bars
    base = y + h * 0.86
    for i, bh in enumerate([0.52, 0.42, 0.30, 0.16]):
        bx = x + w * (0.10 + i * 0.17)
        d.rectangle([bx, base - h * bh, bx + 16, base], fill=(31, 58, 95))
    d.line([(x + w * 0.08, base), (x + w * 0.78, base)], fill=INK, width=2)
    # down arrow
    d.polygon([(x + w * 0.82, y + h * 0.16), (x + w * 0.94, y + h * 0.16),
               (x + w * 0.94, y + h * 0.52), (x + w * 1.00, y + h * 0.52),
               (x + w * 0.88, y + h * 0.72), (x + w * 0.76, y + h * 0.52),
               (x + w * 0.82, y + h * 0.52)], fill=(176, 42, 48))
    # suitcase (headline already carries "30-YEAR LOW"; no text here,
    # so nothing can spill into the headline/sub-line zone)
    d.rectangle([x + w * 0.10, y + h * 0.66, x + w * 0.34, y + h * 0.86],
                fill=(150, 100, 60), outline=(26, 26, 26))
    d.arc([x + w * 0.17, y + h * 0.56, x + w * 0.27, y + h * 0.68],
          start=180, end=360, fill=(26, 26, 26), width=2)


def ill_fire(d, x, y, w, h):
    """Cairo tanker fire: tanker truck under big flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(243, 226, 211))
    # smoke
    for cx, cy, r in [(0.22, 0.18, 0.12), (0.40, 0.12, 0.14), (0.60, 0.18, 0.12)]:
        d.ellipse([x + w * (cx - r), y + h * (cy - r),
                   x + w * (cx + r), y + h * (cy + r)], fill=(120, 120, 120))
    # flames
    d.polygon([(x + w * 0.30, y + h * 0.62), (x + w * 0.36, y + h * 0.30),
               (x + w * 0.44, y + h * 0.52), (x + w * 0.50, y + h * 0.24),
               (x + w * 0.58, y + h * 0.50), (x + w * 0.66, y + h * 0.34),
               (x + w * 0.72, y + h * 0.62)], fill=(230, 90, 30))
    d.polygon([(x + w * 0.40, y + h * 0.62), (x + w * 0.46, y + h * 0.42),
               (x + w * 0.52, y + h * 0.58), (x + w * 0.58, y + h * 0.44),
               (x + w * 0.62, y + h * 0.62)], fill=(245, 190, 40))
    # tanker truck
    d.rectangle([x + w * 0.10, y + h * 0.62, x + w * 0.72, y + h * 0.80],
                fill=(200, 200, 205), outline=(26, 26, 26))
    d.polygon([(x + w * 0.72, y + h * 0.62), (x + w * 0.90, y + h * 0.62),
               (x + w * 0.90, y + h * 0.80), (x + w * 0.72, y + h * 0.80)],
              fill=(176, 42, 48))
    d.rectangle([x + w * 0.76, y + h * 0.66, x + w * 0.86, y + h * 0.72],
                fill=(207, 227, 238))
    for wx in (0.22, 0.48, 0.80):
        cx = x + w * wx
        d.ellipse([cx - 9, y + h * 0.78, cx + 9, y + h * 0.96], fill=(26, 26, 26))
        d.ellipse([cx - 3, y + h * 0.84, cx + 3, y + h * 0.90], fill=(150, 150, 150))
    d.rectangle([x, y + h * 0.94, x + w, y + h], fill=(90, 90, 90))


# ---------------------------------------------------------------- page layout
STORIES = [
    # (headline, sub-line, illustration)
    ("KIM VOWS TO EXPAND NUCLEAR ARSENAL",
     "North Korea's leader pledges a bigger nuclear programme despite Trump's diplomatic overture.",
     ill_nuclear),
    ("TRUMP: I TOLD PUTIN TO PULL BACK",
     "President says he pressed the Russian leader to end military aggression across Europe.",
     ill_summit),
    ("EU LEADERS WRESTLE OVER \u20ac1.6TN BUDGET",
     "Summit debates the 2028\u20132034 budget and funding for Ukraine before elections loom.",
     ill_eu),
    ("KING TIDES FLOOD CALIFORNIA COAST",
     "El Ni\u00f1o and huge swells swamp the shoreline on Thanksgiving.",
     ill_tides),
    ("UK NET MIGRATION AT 30-YEAR LOW",
     "Net migration falls to its lowest in almost three decades outside the pandemic.",
     ill_migration),
    ("31 KILLED IN CAIRO TANKER FIRE",
     "A fuel tanker crash sets off a huge blaze on a highway near the Egyptian capital.",
     ill_fire),
]

LEAD_HEADLINE = "THANKSGIVING STORM BATTERS US EAST COAST"
LEAD_SUB = ("Winds of up to 70 mph cut power to hundreds of thousands "
            "and disrupt holiday flights.")

TICKER = [
    "Russian strikes on Ukraine kill 5, cause power outages",
    "Tanker carrying diesel capsizes off Ibiza",
    "Ex-Spain central bank head named next ECB chief",
    "Lithuania threatens to revoke Taiwan office status",
]


def draw_cell(d, x, y, w, h, headline, sub, ill):
    """One grid cell: illustration left, headline + sub-line right."""
    d.rectangle([x, y, x + w, y + h], outline=(180, 180, 170), width=1)
    iw, ih = 128, 104
    ill(d, x + 10, y + 14, iw, ih)
    tx = x + 150
    tw = w - 150 - 10  # 464 - 160 = 304
    # Headline: shrink 20 -> 18 px if it would need a 3rd line, so no
    # word is ever dropped by truncation.
    hf, hl, hsize = fit_lines(d, headline, True, (20, 19, 18), tw, 2)
    ty = draw_lines(d, hl, tx, y + 12, hf, INK, hsize + 5)
    # Sub-line: try 15 px, fall back to 14 px if it needs a 4th line.
    ssize = 15
    sf = font(False, ssize)
    sl = wrap(d, sub, sf, tw)
    if len(sl) > 3:
        ssize = 14
        sf = font(False, ssize)
        sl = wrap(d, sub, sf, tw)[:3]
    else:
        sl = sl[:3]
    draw_lines(d, sl, tx, ty + 4, sf, MUTED, ssize + 4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    title_f = font(True, 70)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 30), title, font=title_f, fill=INK)
    d.line([(LEFT, 122), (RIGHT, 122)], fill=RULE, width=2)
    date_f = font(True, 25)
    date = "FRIDAY, 27 NOVEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 132), date, font=date_f, fill=RED)
    d.line([(LEFT, 168), (RIGHT, 168)], fill=INK, width=3)
    d.line([(LEFT, 174), (RIGHT, 174)], fill=INK, width=1)

    # ---- lead story ----
    # Text block is vertically centred in the box: kicker + 2-line
    # headline + 2-line sub take ~174 px of the 254 px box, so start
    # the kicker ~40 px below the box top instead of 12 px.
    ly0, ly1 = 186, 440
    d.rectangle([LEFT, ly0, RIGHT, ly1], outline=(180, 180, 170), width=1)
    d.text((LEFT + 20, ly0 + 40), "LEAD STORY", font=font(True, 16), fill=RED)
    # Headline width is the full gap to the illustration (620 - 56 = 564);
    # shrink 30 -> 26 px if it would need a 3rd line.
    hf, hl, hsize = fit_lines(d, LEAD_HEADLINE, True, (30, 28, 26), 556, 2)
    ty = draw_lines(d, hl, LEFT + 20, ly0 + 66, hf, INK, hsize + 8)
    sf = font(False, 18)
    sl = wrap(d, LEAD_SUB, sf, 556)[:3]
    draw_lines(d, sl, LEFT + 20, ty + 8, sf, MUTED, 24)
    ill_storm(d, 620, ly0 + 14, 348, 226)

    # ---- grid of six stories ----
    d.line([(LEFT, 452), (RIGHT, 452)], fill=RULE, width=1)
    rows_y = [466, 612, 758]
    row_h = 132
    cols_x = [LEFT, 524]
    for i, (headline, sub, ill) in enumerate(STORIES):
        draw_cell(d, cols_x[i % 2], rows_y[i // 2], 464, row_h,
                  headline, sub, ill)

    # ---- ticker strip ----
    ty0, ty1 = 902, 988
    d.rectangle([LEFT, ty0, RIGHT, ty1], fill=NAVY)
    tf = font(False, 15)
    y = ty0 + 6
    for item in TICKER:
        d.ellipse([LEFT + 14, y + 5, LEFT + 22, y + 13], fill=GOLD)
        d.text((LEFT + 30, y), item, font=tf, fill=(255, 255, 255))
        y += 20

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
