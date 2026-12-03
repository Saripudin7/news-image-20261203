#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a one-day world-news infographic.

Run once, locally, to produce entry.png. The graded entrypoint (main.py)
only copies the pre-rendered PNG, because the grading sandbox has no Pillow.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 32, 44)
NAVY = (18, 38, 66)
GOLD = (198, 148, 52)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
GREY = (90, 96, 108)
CARD = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

f_masthead = ImageFont.truetype(SERIF_B, 48)
f_date = ImageFont.truetype(SANS_B, 24)
f_kicker = ImageFont.truetype(SANS_B, 20)
f_tag = ImageFont.truetype(SANS_B, 19)
f_head = ImageFont.truetype(SANS_B, 27)
f_body = ImageFont.truetype(SANS, 21)
f_ticker = ImageFont.truetype(SANS_B, 21)
f_footer = ImageFont.truetype(SANS, 17)


def fit_font(path, size, text, max_w, draw):
    """Largest font size (<= size) whose rendering of text fits max_w."""
    while size > 10:
        font = ImageFont.truetype(path, size)
        if draw.textlength(text, font=font) <= max_w:
            return font
        size -= 1
    return ImageFont.truetype(path, 10)


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, x, y, s, color):
    d.ellipse([x, y, x + s, y + s], outline=color, width=4)
    d.ellipse([x + s * 0.28, y, x + s * 0.72, y + s], outline=color, width=3)
    d.line([x, y + s / 2, x + s, y + s / 2], fill=color, width=3)
    d.arc([x, y + s * 0.18, x + s, y + s * 0.82], 200, 340, fill=color, width=3)
    d.arc([x, y + s * 0.18, x + s, y + s * 0.82], 20, 160, fill=color, width=3)


def draw_satellite(d, x, y, s, color):
    d.rectangle([x + s * 0.38, y + s * 0.35, x + s * 0.62, y + s * 0.65],
                fill=color)
    d.rectangle([x, y + s * 0.42, x + s * 0.32, y + s * 0.58], fill=color)
    d.rectangle([x + s * 0.68, y + s * 0.42, x + s, y + s * 0.58], fill=color)
    d.line([x + s * 0.5, y + s * 0.35, x + s * 0.5, y + s * 0.1],
           fill=color, width=4)
    d.ellipse([x + s * 0.42, y, x + s * 0.58, y + s * 0.16],
              outline=color, width=3)


def draw_house(d, x, y, s, color):
    d.polygon([(x, y + s * 0.45), (x + s * 0.5, y), (x + s, y + s * 0.45)],
              fill=color)
    d.rectangle([x + s * 0.15, y + s * 0.45, x + s * 0.85, y + s * 0.95],
                outline=color, width=4)
    d.line([x + s * 0.15, y + s * 0.45, x + s * 0.85, y + s * 0.45],
           fill=color, width=4)
    d.rectangle([x + s * 0.42, y + s * 0.62, x + s * 0.58, y + s * 0.95],
                fill=color)


def draw_document(d, x, y, s, color):
    d.rectangle([x + s * 0.2, y, x + s * 0.8, y + s], outline=color, width=4)
    for i, ly in enumerate((0.22, 0.40, 0.58, 0.76)):
        ln = 0.5 if i < 3 else 0.32
        d.line([x + s * 0.32, y + s * ly, x + s * (0.32 + ln), y + s * ly],
               fill=color, width=4)


def draw_talks(d, x, y, s, color):
    d.rounded_rectangle([x, y + s * 0.05, x + s * 0.62, y + s * 0.55],
                        radius=10, outline=color, width=4)
    d.polygon([(x + s * 0.18, y + s * 0.55), (x + s * 0.30, y + s * 0.55),
               (x + s * 0.14, y + s * 0.78)], fill=color)
    d.rounded_rectangle([x + s * 0.38, y + s * 0.45, x + s, y + s * 0.95],
                        radius=10, outline=color, width=4)
    d.polygon([(x + s * 0.82, y + s * 0.95), (x + s * 0.70, y + s * 0.95),
               (x + s * 0.86, y + s * 0.72)], fill=color)


def draw_parliament(d, x, y, s, color):
    d.rectangle([x, y + s * 0.8, x + s, y + s * 0.95], fill=color)
    d.rectangle([x + s * 0.1, y + s * 0.55, x + s * 0.9, y + s * 0.8],
                outline=color, width=4)
    for cx in (0.22, 0.38, 0.54, 0.70, 0.86):
        d.line([x + s * (cx - 0.04), y + s * 0.58,
                x + s * (cx - 0.04), y + s * 0.78], fill=color, width=4)
    d.pieslice([x + s * 0.25, y + s * 0.05, x + s * 0.75, y + s * 0.6],
               180, 360, fill=color)
    d.line([x + s * 0.5, y, x + s * 0.5, y - s * 0.08], fill=color, width=4)


ICONS = {
    "globe": draw_globe,
    "satellite": draw_satellite,
    "house": draw_house,
    "document": draw_document,
    "talks": draw_talks,
    "parliament": draw_parliament,
}

STORIES = [
    ("ASIA", (178, 34, 34), "globe",
     "Kim Jong Un in Beijing",
     "North Korea's leader makes his first state visit to China "
     "in 15 years; Xi Jinping pledges stronger ties."),
    ("EUROPE", (18, 76, 138), "satellite",
     "Germany's \u20ac6.7bn space shield",
     "Berlin plans a \u20ac6.7 billion space-defence package to "
     "protect satellites and troops, papers show."),
    ("MIDDLE EAST", (146, 94, 20), "house",
     "Israel razes six settler outposts",
     "Troops demolish outposts in the West Bank in a rare "
     "crackdown on settler attacks on Palestinians."),
    ("AMERICAS", (24, 110, 74), "document",
     "Senate passes Epstein files bill",
     "The US Senate unanimously passes a bill forcing release "
     "of more Epstein records; it now goes to Trump."),
    ("DIPLOMACY", (96, 48, 138), "talks",
     "Putin in 5-hour Ukraine talks",
     "Russia's president meets US envoys for about five hours "
     "on a possible outline to end the war."),
    ("SOUTH ASIA", (178, 34, 34), "parliament",
     "India redraws its parliament",
     "Lok Sabha passes the Delimitation Bill 363\u2013166, raising "
     "seats to 850 with a 33% women's quota."),
]

TICKER = ("MARKETS  \u2022  Brent crude above $96  \u2022  Sensex \u2212852  "
          "\u2022  Yen breaks 160 per $  \u2022  Chelsea 2\u20131 Palace  "
          "\u2022  India\u2013NZ Test drawn")


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=GOLD)
    d.text((512, 22), "THE WORLD IN ONE DAY", font=f_kicker,
           fill=GOLD, anchor="ma")
    d.text((512, 52), "THURSDAY 3 DECEMBER 2026", font=f_masthead,
           fill=WHITE, anchor="ma")
    subtitle = "Six stories that defined the day"
    sub_font = fit_font(SANS_B, 26, subtitle, 980, d)
    d.text((512, 130), subtitle, font=sub_font,
           fill=(210, 214, 222), anchor="ma")

    # --- Story cards: 2 columns x 3 rows -------------------------------
    margin, gap = 24, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 218
    top0 = 196
    for i, (tag, color, icon, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gap)
        y0 = top0 + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                            outline=(214, 208, 192), width=2)
        d.rectangle([x0, y0 + 10, x0 + 8, y1 - 10], fill=color)
        # tag chip
        tw = d.textlength(tag, font=f_tag) + 20
        d.rounded_rectangle([x0 + 22, y0 + 16, x0 + 22 + tw, y0 + 46],
                            radius=6, fill=color)
        d.text((x0 + 32, y0 + 21), tag, font=f_tag, fill=WHITE)
        # icon, top right
        ICONS[icon](d, x1 - 66, y0 + 14, 44, color)
        # headline (up to 2 lines)
        lines = wrap(d, head, f_head, cw - 44)
        hy = y0 + 60
        for line in lines[:2]:
            d.text((x0 + 22, hy), line, font=f_head, fill=INK)
            hy += 32
        # body
        blines = wrap(d, body, f_body, cw - 44)
        by = hy + 6
        for line in blines[:3]:
            d.text((x0 + 22, by), line, font=f_body, fill=GREY)
            by += 27

    # --- Ticker strip ---------------------------------------------------
    ty0 = top0 + 3 * ch + 2 * gap + 16
    d.rectangle([0, ty0, W, ty0 + 62], fill=NAVY)
    tick_font = fit_font(SANS_B, 21, TICKER, 990, d)
    d.text((512, ty0 + 17), TICKER, font=tick_font, fill=WHITE, anchor="ma")

    # --- Footer ---------------------------------------------------------
    d.text((512, ty0 + 78),
           "Sources: Reuters, CNN, BBC, IANS, Associated Press  \u2022  "
           "All events of 3 December 2026",
           font=f_footer, fill=GREY, anchor="ma")

    img.save(path, "PNG", optimize=True)
    return os.path.getsize(path)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    size = render(out)
    print(f"wrote {out} ({size} bytes)")
