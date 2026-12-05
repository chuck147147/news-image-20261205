#!/usr/bin/env python3
"""Typeset The Daily Ledger front page for Saturday 5 December 2026.

Reads three text-free woodcut illustrations (hero + two spot images) and the
verified headlines below, and lays out one 1024x1024 broadsheet page with
Pillow. No text is baked into any illustration; every word on the page is
drawn here, from the headlines listed in HEADLINES.

    python3 build_frontpage.py

Writes entry.png next to this script (and news.png, a byte-identical copy
kept for convenience). The page must stay inside the gate: 1024x1024 and
at most 1 MiB; the script prints the finished size and refuses to finish
quietly over the cap.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CONTENT = W - 2 * MARGIN          # 952
PAPER = (245, 238, 218)           # warm cream newsprint
INK = (26, 23, 18)               # near-black ink
RED = (160, 28, 20)              # accent red
GREY = (92, 86, 74)

HERO = "media-generation-news-image-20261205-hero-papua-0-2861697e-0409-4e0d-9df9-43e2471919ee.png"
SAROV = "media-generation-news-image-20261205-spot-sarov-0-fdaa7efb-58d8-4021-9a89-5fc7e52100f5.png"
KYIV = "media-generation-news-image-20261205-spot-kyiv-0-7d965d9a-1536-43fa-9efa-a92ae0a7329d.png"

FONT_DIR = "/usr/share/fonts/truetype"
MASTHEAD = f"{FONT_DIR}/noto/NotoSerifDisplay-Black.ttf"
SERIF_B = f"{FONT_DIR}/dejavu/DejaVuSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/dejavu/DejaVuSerif.ttf"
SANS_B = f"{FONT_DIR}/dejavu/DejaVuSans-Bold.ttf"
SANS = f"{FONT_DIR}/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tracked_width(draw, text, fnt, tracking):
    """Width of text drawn with `tracking` extra pixels between letters."""
    w = 0
    for ch in text:
        w += draw.textlength(ch, font=fnt) + tracking
    return w - tracking if text else 0


def draw_tracked(draw, xy, text, fnt, fill, tracking=0):
    """Draw text with letter-spacing; returns the x just past the last glyph."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def draw_centered_tracked(draw, cx, y, text, fnt, fill, tracking=0):
    w = tracked_width(draw, text, fnt, tracking)
    draw_tracked(draw, (cx - w / 2, y), text, fnt, fill, tracking)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fitted_picture(path, box_w, box_h, focus_y=0.5):
    """Open an illustration, centre-crop it to the box aspect, resize it.
    focus_y (0..1) slides the crop window vertically: 0.5 is centred, a
    smaller value keeps more of the top of the picture."""
    im = Image.open(path).convert("RGB")
    tw, th = im.size
    target = box_w / box_h
    if tw / th > target:  # too wide: trim the sides
        nw = int(th * target)
        left = (tw - nw) // 2
        im = im.crop((left, 0, left + nw, th))
    else:                 # too tall: trim top and bottom around focus_y
        nh = int(tw / target)
        top = int((th - nh) * focus_y)
        im = im.crop((0, top, tw, top + nh))
    return im.resize((box_w, box_h), Image.LANCZOS)


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    x0, x1 = MARGIN, W - MARGIN
    y = 24

    # ---- masthead ------------------------------------------------------
    mast = font(MASTHEAD, 64)
    draw_centered_tracked(d, W // 2, y, "THE DAILY LEDGER", mast, INK, tracking=4)
    y += 80
    rule(d, x0, y, x1, width=3)
    y += 6
    small = font(SANS_B, 14)
    draw_centered_tracked(d, W // 2, y,
                          "SATURDAY  •  WORLD NEWS IN ONE PAGE  •  ONE DAY, ONE PAGE",
                          small, GREY, tracking=2)
    y += 22
    rule(d, x0, y, x1, width=1)

    # ---- date band: black, the date in white, impossible to miss -------
    y += 10
    band_h = 64
    d.rectangle([x0, y, x1, y + band_h], fill=INK)
    date_font = font(SERIF_B, 44)
    draw_centered_tracked(d, W // 2, y + 10, "5 DECEMBER 2026", date_font, PAPER, tracking=3)
    y += band_h + 10

    # ---- lead story: Papua ---------------------------------------------
    kicker = font(SANS_B, 16)
    d.text((x0, y), "INDONESIA  —  THE DAY'S LEAD STORY", font=kicker, fill=RED)
    y += 22
    head = font(SERIF_B, 46)
    for line in ["AT LEAST 62 KILLED", "AS UNREST SWEEPS PAPUA"]:
        d.text((x0, y), line, font=head, fill=INK)
        y += 52
    y += 4
    hero = fitted_picture(HERO, CONTENT, 180, focus_y=0.35)
    page.paste(hero, (x0, y))
    d.rectangle([x0, y, x1, y + 180], outline=INK, width=2)
    y += 180 + 8
    body = font(SERIF, 20)
    deck = ("Unrest swept Indonesia's Papua region on Saturday, leaving at least "
            "62 people dead, officials said — the heaviest toll of the day.")
    y = draw_lines(d, x0, y, wrap(d, deck, body, CONTENT), body, INK, 26)
    y += 8
    rule(d, x0, y, x1, width=2)

    # ---- two stories side by side: Sarov | Kyiv ------------------------
    y += 10
    col_w = (CONTENT - 24) // 2
    col2_x = x0 + col_w + 24
    col_top = y

    # Sarov, left column
    cy = col_top
    d.text((x0, cy), "RUSSIA", font=kicker, fill=RED)
    cy += 22
    sarov_head = font(SERIF_B, 27)
    for line in wrap(d, "BLAST AT SAROV NUCLEAR CENTRE KILLS FIVE", sarov_head, col_w):
        d.text((x0, cy), line, font=sarov_head, fill=INK)
        cy += 32
    cy += 4
    pic_h = 118
    sarov_pic = fitted_picture(SAROV, col_w, pic_h)
    page.paste(sarov_pic, (x0, cy))
    d.rectangle([x0, cy, x0 + col_w, cy + pic_h], outline=INK, width=2)
    cy += pic_h + 8
    sarov_body = font(SERIF, 18)
    sarov_text = ("A fire and munitions blast at the Sarov nuclear research "
                  "centre killed five people.")
    cy = draw_lines(d, x0, cy, wrap(d, sarov_text, sarov_body, col_w),
                    sarov_body, INK, 23)

    # Kyiv, right column
    cy = col_top
    d.text((col2_x, cy), "UKRAINE", font=kicker, fill=RED)
    cy += 22
    kyiv_head = font(SERIF_B, 27)
    for line in wrap(d, "KYIV HIT FOR A THIRD DAY; 25 DEAD THIS WEEK", kyiv_head, col_w):
        d.text((col2_x, cy), line, font=kyiv_head, fill=INK)
        cy += 32
    cy += 4
    kyiv_pic = fitted_picture(KYIV, col_w, pic_h)
    page.paste(kyiv_pic, (col2_x, cy))
    d.rectangle([col2_x, cy, col2_x + col_w, cy + pic_h], outline=INK, width=2)
    cy += pic_h + 8
    kyiv_body = font(SERIF, 18)
    kyiv_text = ("Russian strikes hit Kyiv for a third straight day. A "
                 "shopping-mall strike on Thursday killed four.")
    cy = draw_lines(d, col2_x, cy, wrap(d, kyiv_text, kyiv_body, col_w),
                    kyiv_body, INK, 23)

    y = cy + 10
    rule(d, x0, y, x1, width=2)

    # ---- also today: three one-liners ----------------------------------
    y += 10
    d.text((x0, y), "ALSO TODAY", font=kicker, fill=RED)
    y += 22
    also = font(SERIF_B, 18)
    items = [
        "LAGARDE ELECTED CHAIR OF THE WORLD ECONOMIC FORUM.",
        "U.S. FORCES DESTROY SECOND IRANIAN SEA DRONE IN THE STRAIT OF HORMUZ.",
        "INDIA'S CENTRAL BANK RAISES ITS KEY RATE TO 6%.",
    ]
    for item in items:
        for line in wrap(d, item, also, CONTENT):
            d.text((x0, y), line, font=also, fill=INK)
            y += 23
        y += 3

    # ---- footer ---------------------------------------------------------
    y += 4
    rule(d, x0, y, x1, width=1)
    y += 7
    foot = font(SANS, 13)
    draw_centered_tracked(d, W // 2, y,
                          "THE DAILY LEDGER  •  5 DECEMBER 2026  •  EVERY STORY REPORTED ON 5 DECEMBER 2026",
                          foot, GREY, tracking=1)
    print(f"layout ends at y={y} (page height {H})")

    page.save("entry.png", optimize=True)
    page.save("news.png", optimize=True)
    import os
    size = os.path.getsize("entry.png")
    print(f"entry.png: {page.size[0]}x{page.size[1]}, {size:,} bytes "
          f"({'OK' if size <= 1048576 else 'OVER 1 MiB CAP'})")


if __name__ == "__main__":
    main()
