#!/usr/bin/env python3
"""Render the news poster for Saturday 28 November 2026.

Draws a 1024x1024 newspaper-front-page style poster with PIL and writes
entry.png next to this script. All text was verified against AP, Reuters,
The Hindu, AAP, US Central Command and USGS reporting of 28 Nov 2026.
Run:  python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# --- palette ---
PAPER = (250, 247, 240)      # warm off-white
INK = (24, 24, 28)           # near-black text
NAVY = (20, 36, 61)          # masthead band
GOLD = (212, 175, 105)       # masthead accent
MUTED = (110, 108, 100)      # secondary text
RULE = (205, 200, 188)       # divider lines
RED = (178, 44, 38)
TEAL = (14, 116, 118)
SLATE = (52, 84, 138)
GREEN = (46, 125, 70)
PURPLE = (104, 74, 150)
STRIP_BG = (238, 233, 222)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_KICKER = font("DejaVuSans-Bold.ttf", 25)
F_SUB = font("DejaVuSans.ttf", 23)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 21)
F_ALSO_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_ALSO = font("DejaVuSans.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 17)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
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


def draw_blast(d, cx, cy, r, color):
    """Starburst explosion glyph."""
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 255))


def draw_ship(d, x0, y0, s, color):
    """Simple cargo ship glyph inside a tile starting at (x0, y0), size s."""
    # hull
    d.polygon([(x0 + 8, y0 + s * 0.62), (x0 + s - 8, y0 + s * 0.62),
               (x0 + s - 20, y0 + s * 0.86), (x0 + 20, y0 + s * 0.86)],
              fill=color)
    # containers
    d.rectangle([x0 + 20, y0 + s * 0.34, x0 + 40, y0 + s * 0.60], fill=color)
    d.rectangle([x0 + 44, y0 + s * 0.28, x0 + 64, y0 + s * 0.60], fill=color)
    d.rectangle([x0 + 68, y0 + s * 0.38, x0 + 84, y0 + s * 0.60], fill=color)
    # mast + flag
    d.line([x0 + s - 14, y0 + s * 0.18, x0 + s - 14, y0 + s * 0.62],
           fill=color, width=4)
    d.polygon([(x0 + s - 14, y0 + s * 0.18), (x0 + s - 2, y0 + s * 0.24),
               (x0 + s - 14, y0 + s * 0.30)], fill=color)
    # waves
    d.line([x0 + 10, y0 + s * 0.93, x0 + s - 10, y0 + s * 0.93],
           fill=color, width=4)


def draw_drone(d, cx, cy, s, color):
    """Quadcopter glyph."""
    arm = s * 0.32
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        px, py = cx + dx * arm, cy + dy * arm
        d.line([cx, cy, px, py], fill=color, width=5)
        d.ellipse([px - 13, py - 13, px + 13, py + 13], outline=color, width=4)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=color)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255))


def draw_ballot(d, x0, y0, s, color):
    """Ballot box with a check mark."""
    d.rectangle([x0 + s * 0.16, y0 + s * 0.42, x0 + s * 0.84, y0 + s * 0.88],
                outline=color, width=6)
    d.line([x0 + s * 0.34, y0 + s * 0.42, x0 + s * 0.66, y0 + s * 0.42],
           fill=color, width=5)
    d.line([x0 + s * 0.28, y0 + s * 0.62, x0 + s * 0.44, y0 + s * 0.78,
            x0 + s * 0.74, y0 + s * 0.34], fill=color, width=7, joint="curve")


def draw_columns(d, x0, y0, s, color):
    """Parliament / government building glyph."""
    d.polygon([(x0 + s * 0.08, y0 + s * 0.38), (x0 + s * 0.50, y0 + s * 0.12),
               (x0 + s * 0.92, y0 + s * 0.38)], fill=color)
    d.rectangle([x0 + s * 0.10, y0 + s * 0.42, x0 + s * 0.90, y0 + s * 0.48],
                fill=color)
    for i, fx in enumerate((0.16, 0.38, 0.60, 0.80)):
        d.rectangle([x0 + s * fx, y0 + s * 0.52, x0 + s * (fx + 0.07),
                     y0 + s * 0.80], fill=color)
    d.rectangle([x0 + s * 0.08, y0 + s * 0.82, x0 + s * 0.92, y0 + s * 0.88],
                fill=color)


STORIES = [
    {
        "tag": "AFGHANISTAN",
        "color": RED,
        "icon": "blast",
        "headline": "Blast beside school kills 7 pupils",
        "body": "An explosion at a mining-explosives depot next to a middle school "
                "in Asadabad, Kunar, killed seven students and injured about 97. "
                "Officials blame negligence.",
    },
    {
        "tag": "GULF  ·  US–IRAN",
        "color": TEAL,
        "icon": "ship",
        "headline": "US disables ship in Iran blockade",
        "body": "US aircraft struck the Palau-flagged Pacific Archer in the Gulf of "
                "Oman after it tried to run the blockade of Iranian ports. "
                "The crew was unharmed.",
    },
    {
        "tag": "UKRAINE",
        "color": SLATE,
        "icon": "drone",
        "headline": "Record drone night over Russia",
        "body": "Moscow says it shot down 1,246 Ukrainian drones overnight — a claim "
                "not independently verified. Kyiv offers a Black Sea ceasefire "
                "for grain exports.",
    },
    {
        "tag": "TAIWAN",
        "color": GREEN,
        "icon": "ballot",
        "headline": "Taiwan votes as China sends jets",
        "body": "Taiwan held local elections in 22 cities and counties, plus a "
                "referendum on nuclear power, as China sent 33 warplanes and "
                "8 warships around the island.",
    },
    {
        "tag": "AUSTRALIA",
        "color": PURPLE,
        "icon": "columns",
        "headline": "Victoria dumps Labor after 12 years",
        "body": "The Liberal–National Coalition won a landslide in Victoria. "
                "Jess Wilson, 36, becomes the state's first popularly elected "
                "female premier.",
    },
]

ALSO = [
    ("MYANMAR", "Airstrike on a village school kills at least 30 people."),
    ("KENYA", "Cult leader guilty over the deaths of 123 followers."),
    ("RUSSIA", "Magnitude 6.7 earthquake strikes Kamchatka."),
    ("GERMANY", "Bundestag passes a record €556bn budget for 2027."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    kicker = "T H E   W O R L D   I N   O N E   D A Y"
    kw = d.textlength(kicker, font=F_KICKER)
    d.text(((W - kw) / 2, 16), kicker, font=F_KICKER, fill=GOLD)
    date = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(date, font=F_TITLE)
    d.text(((W - dw) / 2, 58), date, font=F_TITLE, fill=(255, 255, 255))

    sub = "Five stories that defined the day — from Kunar to Taipei to Melbourne"
    sw = d.textlength(sub, font=F_SUB)
    d.text(((W - sw) / 2, 164), sub, font=F_SUB, fill=MUTED)

    # --- story rows ---
    top, row_h = 200, 128
    for i, s in enumerate(STORIES):
        y = top + i * row_h
        # icon tile
        d.rounded_rectangle([28, y, 124, y + 96], radius=14, fill=s["color"])
        if s["icon"] == "blast":
            draw_blast(d, 76, y + 48, 34, (255, 255, 255))
        elif s["icon"] == "ship":
            draw_ship(d, 28, y, 96, (255, 255, 255))
        elif s["icon"] == "drone":
            draw_drone(d, 76, y + 48, 96, (255, 255, 255))
        elif s["icon"] == "ballot":
            draw_ballot(d, 28, y, 96, (255, 255, 255))
        elif s["icon"] == "columns":
            draw_columns(d, 28, y, 96, (255, 255, 255))
        # tag + headline + body
        tx = 148
        d.text((tx, y - 2), s["tag"], font=F_TAG, fill=s["color"])
        d.text((tx, y + 22), s["headline"], font=F_HEAD, fill=INK)
        lines = wrap(d, s["body"], F_BODY, 1024 - tx - 28)
        for j, line in enumerate(lines[:2]):
            d.text((tx, y + 62 + j * 27), line, font=F_BODY, fill=(58, 56, 50))
        if i < len(STORIES) - 1:
            d.line([28, y + 112, W - 28, y + 112], fill=RULE, width=2)

    # --- also today strip ---
    ay = top + len(STORIES) * row_h + 6  # 846
    strip_h = 142
    d.rectangle([0, ay, W, ay + strip_h], fill=STRIP_BG)
    d.text((28, ay + 8), "ALSO TODAY", font=F_ALSO_HEAD, fill=INK)
    cell_w = (W - 56) // 2
    for i, (tag, text) in enumerate(ALSO):
        cx = 28 + (i % 2) * cell_w
        cy = ay + 34 + (i // 2) * 54
        prefix = tag + " — "
        pw = d.textlength(prefix, font=F_ALSO)
        # wrap body so the first line starts after the prefix, rest at cx
        words = text.split()
        lines, cur = [], ""
        first_w = cell_w - pw - 8
        for w in words:
            trial = (cur + " " + w).strip()
            limit = first_w if not lines else cell_w - 8
            if d.textlength(trial, font=F_ALSO) <= limit:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        d.text((cx, cy), prefix, font=F_ALSO, fill=INK)
        d.text((cx + pw, cy), lines[0], font=F_ALSO, fill=(58, 56, 50))
        if len(lines) > 1:
            d.text((cx, cy + 24), lines[1], font=F_ALSO, fill=(58, 56, 50))

    # --- footer ---
    foot = "Sources: AP · Reuters · The Hindu · AAP · US Central Command · USGS"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, ay + strip_h + 8), foot, font=F_FOOT, fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
