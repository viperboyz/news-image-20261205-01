#!/usr/bin/env python3
"""Compose the front-page image for news-image-20261205.

Builds entry.png (1024x1024) from four generated scene illustrations plus
crisp programmatic text: a masthead naming the day, one lead story and
three more, and a markets footer. Text is drawn with PIL (DejaVu) so every
word stays legible - nothing is left to the image generator to spell.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(os.path.dirname(ROOT), "news-image-20261205-01-assets", "scenes")

W, H = 1024, 1024
NAVY = (15, 42, 74)
GOLD = (255, 209, 102)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 90, 90)
RULE = (200, 200, 200)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def cover(im, tw, th):
    """Center-crop an image to the target aspect, then resize."""
    w, h = im.size
    s = max(tw / w, th / h)
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    x = (im.width - tw) // 2
    y = (im.height - th) // 2
    return im.crop((x, y, x + tw, y + th))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    page = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(page)

    # Masthead: the day, named loud.
    d.rectangle([0, 0, W, 100], fill=NAVY)
    f_small = font(FONT_B, 28)
    f_date = font(FONT_B, 46)
    d.text((W / 2, 16), "THE WORLD IN ONE DAY", font=f_small, fill=GOLD, anchor="ma")
    d.text((W / 2, 48), "SATURDAY, 5 DECEMBER 2026", font=f_date, fill="white", anchor="ma")

    # Lead story: Fujian tunnel fire.
    lead = cover(Image.open(os.path.join(SCENES, "tunnel.webp")).convert("RGB"), 992, 348)
    page.paste(lead, (16, 116))
    d.rectangle([16, 116, 1008, 464], outline=INK, width=2)
    d.text((16, 476), "CHINA  •  DISASTER", font=font(FONT_B, 20), fill=RED)
    d.text((16, 500), "TUNNEL FIRE IN CHINA KILLS 26", font=font(FONT_B, 46), fill=INK)
    d.text((16, 552), "A truck fire in a Fujian highway tunnel; 26 dead, mostly from smoke inhalation.",
           font=font(FONT_R, 23), fill=GREY)

    d.line([16, 596, 1008, 596], fill=RULE, width=2)

    cols = [
        ("jet.webp", "U.S.  •  STRAIT OF HORMUZ", "F-16 DOWN, PILOT RESCUED",
         "A U.S. fighter jet crashes near the Strait of Hormuz; a drone boat recovers the pilot."),
        ("mine.webp", "PAKISTAN", "HOSTAGES SEIZED AT COPPER MINE",
         "Separatists take about 30 hostages at the Reko Diq mine; five people killed."),
        ("mall.webp", "UKRAINE", "MISSILE HITS KYIV MALL",
         "A Russian strike on a Kyiv shopping centre kills at least four people."),
    ]
    for i, (img, kicker, head, cap) in enumerate(cols):
        x = 16 + i * 336
        pic = cover(Image.open(os.path.join(SCENES, img)).convert("RGB"), 320, 190)
        page.paste(pic, (x, 606))
        d.rectangle([x, 606, x + 320, 796], outline=INK, width=2)
        d.text((x, 804), kicker, font=font(FONT_B, 18), fill=RED)
        y = 824
        for line in wrap(d, head, font(FONT_B, 26), 320):
            d.text((x, y), line, font=font(FONT_B, 26), fill=INK)
            y += 28
        y += 2
        for line in wrap(d, cap, font(FONT_R, 18), 320):
            d.text((x, y), line, font=font(FONT_R, 18), fill=GREY)
            y += 21

    # Footer: the day's markets.
    d.line([16, 972, 1008, 972], fill=RULE, width=2)
    d.text((W / 2, 982), "MARKETS   •   S&P 500 -1.47%   •   NASDAQ -2.37%   •   NIKKEI -2.70%   •   BRENT $91.63",
           font=font(FONT_R, 18), fill=GREY, anchor="ma")

    out = os.path.join(ROOT, "entry.png")
    page.save(out, "PNG", optimize=True)
    if os.path.getsize(out) > 1048576:
        page.save(out, "JPEG", quality=88, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
