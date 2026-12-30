"""Final cut of a Chombe's Block World film.

Draws the Amharic title and end cards straight onto the lens-passed frames (each letter drops in
with a bounce, in rainbow colours with a thick outline, then bobs gently), then muxes the frames
with the soundtrack: short fade in and out, loudness at -16 LUFS, H.264 that stays under 100 MB.

  python film_cut.py <meta.json> <frames_dir> <audio.wav> <out.mp4>
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(os.path.dirname(HERE), 'assets', 'fonts', 'NotoSansEthiopic.ttf')
RAINBOW = [(239, 68, 68), (249, 146, 32), (250, 204, 21), (74, 196, 90), (59, 130, 246), (168, 85, 247)]


def font(size):
    try:
        return ImageFont.truetype(FONT, size, index=0)
    except Exception:
        return ImageFont.load_default()


def bounce(u):
    """0 -> 1 with an overshoot, for letters dropping in."""
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    return 1 - math.cos(u * math.pi * 2.5) * math.exp(-u * 5.0)


def text_row(draw, text, cx, cy, size, t, t_in, colours, wave=8, stroke=None, fill_seq=True, step=0.07,
             stroke_col=(255, 255, 255)):
    f = font(size)
    stroke = stroke if stroke is not None else max(4, size // 9)
    widths = [draw.textlength(ch, font=f) for ch in text]
    total = sum(widths) + 0.04 * size * (len(text) - 1)
    x = cx - total / 2
    k = 0
    for ch, w in zip(text, widths):
        if ch.strip():
            u = (t - t_in - step * k) / 0.55
            s = bounce(u)
            if s > 0:
                dy = (1 - s) * -size * 1.6 + math.sin(t * 3.2 + k * 0.7) * wave
                col = colours[k % len(colours)] if fill_seq else colours[0]
                # soft shadow, outline, fill
                draw.text((x + size * 0.05, cy + dy + size * 0.07), ch, font=f, fill=(20, 14, 40, 110), anchor='lm',
                          stroke_width=stroke, stroke_fill=(20, 14, 40, 110))
                draw.text((x, cy + dy), ch, font=f, fill=col + (255,), anchor='lm',
                          stroke_width=stroke, stroke_fill=stroke_col + (255,))
            k += 1
        x += w + 0.04 * size
    return total


def card_image(kind, text, W, H, t, t0, t1, title=None):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if kind.startswith('badge'):
        # a floor badge, top left: a pill in the floor's colour slides in, the words drop in
        col = RAINBOW[int(kind[5:] or 0) % 6]
        size = int(H * 0.055)
        f = font(size)
        tw = d.textlength(text, font=f)
        pw, ph = tw + size * 1.6, size * 1.75
        u = min(1.0, max(0.0, (t - t0) / 0.45))
        x0 = W * 0.035 - (1 - bounce(u)) * (pw + W * 0.05)
        y0 = H * 0.06
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle((x0 + size * 0.08, y0 + size * 0.12, x0 + pw + size * 0.08, y0 + ph + size * 0.12),
                             radius=int(ph / 2), fill=(20, 14, 40, 110))
        sd.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=int(ph / 2), fill=col + (255,),
                             outline=(255, 255, 255, 255), width=max(3, size // 9))
        img = Image.alpha_composite(img, sh)
        d = ImageDraw.Draw(img)
        if u > 0.3:
            dark = tuple(int(c * 0.45) for c in col)
            text_row(d, text, x0 + pw / 2, y0 + ph / 2, size, t, t0 + 0.25, [(255, 255, 255)], wave=2,
                     stroke=max(3, size // 12), step=0.03, stroke_col=dark)
    elif kind == 'title':
        text_row(d, text, W / 2, H * 0.36, int(H * 0.15), t, t0 + 0.2, RAINBOW)
        sub = 'ጮምቤ ልጆች'
        text_row(d, sub, W / 2, H * 0.56, int(H * 0.06), t, t0 + 1.0, [(255, 214, 102)], wave=3)
    else:
        # end card: a soft vignette band so the name reads over any shot
        band = Image.new('L', (W, H), 0)
        bd = ImageDraw.Draw(band)
        bd.rounded_rectangle((W * 0.22, H * 0.30, W * 0.78, H * 0.70), radius=int(H * 0.06), fill=150)
        band = band.filter(__import__('PIL.ImageFilter', fromlist=['GaussianBlur']).GaussianBlur(H * 0.03))
        u = min(1, max(0, (t - t0) / 0.5))
        shade = Image.new('RGBA', (W, H), (30, 20, 60, 0))
        shade.putalpha(band.point(lambda v: int(v * u)))
        img = Image.alpha_composite(img, shade)
        d = ImageDraw.Draw(img)
        text_row(d, text, W / 2, H * 0.44, int(H * 0.12), t, t0 + 0.2, RAINBOW)
        line = 'ደህና ሁኑ! በሚቀጥለው ታሪክ እንገናኝ'
        text_row(d, line, W / 2, H * 0.60, int(H * 0.045), t, t0 + 0.7, [(255, 255, 255)], wave=2, step=0.025)
    # fade the whole card out over its last 0.4 s
    a = min(1.0, max(0.0, (t1 - t) / 0.4))
    if a < 1:
        r, g, b, al = img.split()
        img = Image.merge('RGBA', (r, g, b, al.point(lambda v: int(v * a))))
    return img


def composite(path, card):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    deep = im.dtype == np.uint16
    f = im.astype(np.float32) / (65535.0 if deep else 255.0)
    c = np.asarray(card).astype(np.float32) / 255.0
    rgb = c[..., :3][..., ::-1]
    a = c[..., 3:4]
    f[..., :3] = f[..., :3] * (1 - a) + rgb * a
    cv2.imwrite(path, (f * (65535.0 if deep else 255.0)).astype(im.dtype))


def main():
    meta = json.load(open(sys.argv[1]))
    frames, audio, out = sys.argv[2], sys.argv[3], sys.argv[4]
    fps = meta.get('fps', 24)
    n = meta['frames']
    probe = cv2.imread(os.path.join(frames, 'f00001.png'), cv2.IMREAD_UNCHANGED)
    H, W = probe.shape[:2]
    for (t0, t1, kind, text) in meta.get('cards', []):
        for fi in range(int(t0 * fps) + 1, min(n, int(t1 * fps)) + 1):
            t = (fi - 1) / fps
            p = os.path.join(frames, f'f{fi:05d}.png')
            if os.path.exists(p):
                composite(p, card_image(kind, text, W, H, t, t0, t1))
    dur = n / fps
    vf = f"fade=t=in:st=0:d=0.6,fade=t=out:st={dur - 0.8:.3f}:d=0.8,format=yuv420p"
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', os.path.join(frames, 'f%05d.png'),
           '-i', audio, '-filter_complex', f"[0:v]{vf}[vo];[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5[ao]",
           '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '5M', '-bufsize', '10M',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{dur:.3f}', out]
    subprocess.run(cmd, check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
