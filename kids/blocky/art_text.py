"""Adds the channel name to the rendered channel art.

  python3 art_text.py logo   <render.png> <out.png>     -> 800x800 profile picture
  python3 art_text.py banner <render.png> <out.jpg>     -> 2560x1440 banner (name inside the 1235x338 safe area)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(os.path.dirname(HERE), 'assets', 'fonts', 'NotoSansEthiopic.ttf')
NAME = 'ጮምቤ ልጆች'
COLS = [(255, 196, 40), (255, 120, 60), (90, 200, 255), (120, 220, 90)]   # one colour per letter


def font(size, weight=b'Black'):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def letters(img, cx, cy, text, size, outline, bounce=0.06):
    """Each letter in its own colour, gently bouncing, with a thick dark outline and a soft drop shadow."""
    f = font(size)
    d0 = ImageDraw.Draw(img)
    ws = [d0.textlength(ch, font=f) for ch in text]
    x = cx - sum(ws) / 2
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    k = 0
    for ch, w in zip(text, ws):
        dy = (-1 if k % 2 else 1) * bounce * size * 0.5 if ch != ' ' else 0
        if ch != ' ':
            ds.text((x + size * 0.06, cy + dy + size * 0.08), ch, font=f, fill=(20, 10, 40, 150), anchor='lm',
                    stroke_width=outline, stroke_fill=(20, 10, 40, 150))
            dl.text((x, cy + dy), ch, font=f, fill=COLS[k % len(COLS)] + (255,), anchor='lm',
                    stroke_width=outline, stroke_fill=(36, 22, 70, 255))
            k += 1
        x += w
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size * 0.04)))
    img.alpha_composite(lay)


def plaque(img, box, r):
    """A soft cream sign board with a wooden rim, behind the name."""
    x0, y0, x1, y1 = box
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x1 + 10, y1 + 16), r, fill=(30, 20, 10, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, r, fill=(138, 86, 44, 255))
    m = max(8, (y1 - y0) // 16)
    d.rounded_rectangle((x0 + m, y0 + m, x1 - m, y1 - m), r - m, fill=(255, 246, 222, 245))


def logo(src, out):
    im = Image.open(src).convert('RGBA').resize((800, 800), Image.LANCZOS)
    # a warm ribbon across the bottom third, kept inside the circle YouTube shows
    plaque(im, (118, 516, 682, 662), 64)
    letters(im, 400, 584, NAME, 84, 6, bounce=0.05)
    im.convert('RGB').save(out, quality=95)


def banner(src, out):
    im = Image.open(src).convert('RGBA')
    assert im.size == (2560, 1440), im.size
    # safe area: x 662..1897, y 551..889. The sign sits inside it, between the two kids.
    plaque(im, (872, 566, 1688, 874), 60)
    letters(im, 1280, 684, NAME, 132, 8, bounce=0.05)
    f = font(56, b'Bold')
    d = ImageDraw.Draw(im)
    d.text((1280, 812), 'የልጆች ታሪኮች በአማርኛ', font=f, fill=(70, 46, 110, 255), anchor='mm')
    im.convert('RGB').save(out, quality=93)


if __name__ == '__main__':
    {'logo': logo, 'banner': banner}[sys.argv[1]](sys.argv[2], sys.argv[3])
