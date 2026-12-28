"""Camera/lens pass for the code-rendered Chombe frames (the "Still Water" idea: a clean render is
too perfect, so we put it through a simulated lens and sensor).

  python kids/pixar3d/lens.py <in_frames_dir> <out_frames_dir> [--scale 1920x1080]

Per frame: soft multi-scale bloom with a warm halation fringe, radial chromatic aberration,
a touch of barrel distortion, a gentle vignette and temporal, luminance-aware film grain.
"""
import os, sys, glob
import numpy as np
import cv2


def srgb_to_lin(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)


def lin_to_srgb(x):
    x = np.clip(x, 0, None)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)


def maps(w, h, k1=0.012, ca=0.0011):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = (w - 1) / 2, (h - 1) / 2
    nx, ny = (xx - cx) / cx, (yy - cy) / cx
    r2 = nx * nx + ny * ny
    out = []
    for s in (1 + ca, 1.0, 1 - ca):
        f = (1 + k1 * r2) * s / (1 + k1 * 0.6)
        out.append(((nx * f) * cx + cx, (ny * f) * cx + cy))
    vig = 1 - 0.28 * np.clip(r2 / 1.6, 0, 1) ** 1.4
    return out, vig.astype(np.float32)


def process(img, m, vig, rng, frame):
    h, w = img.shape[:2]
    lin = srgb_to_lin(img)
    # bloom + halation from the bright parts
    bright = np.clip(lin - 0.55, 0, None)
    bloom = np.zeros_like(lin)
    for sig, wt in ((w / 320, 0.5), (w / 110, 0.35), (w / 40, 0.25)):
        bloom += cv2.GaussianBlur(bright, (0, 0), sig) * wt
    lin = lin + bloom * 0.30
    hal = cv2.GaussianBlur(bright[..., 0:1].repeat(3, 2) if bright.ndim == 3 else bright, (0, 0), w / 260)
    lin = lin + hal * np.array([0.06, 0.02, 0.0], np.float32)
    # chromatic aberration + barrel distortion
    ch = []
    for c in range(3):
        mx, my = m[c]
        ch.append(cv2.remap(lin[..., c], mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT))
    lin = np.stack(ch, -1)
    lin *= vig[..., None]
    out = lin_to_srgb(lin)
    # film grain: stronger in the mids, varies every frame
    g = rng.standard_normal((h // 2, w // 2)).astype(np.float32)
    g = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
    lum = out.mean(-1, keepdims=True)
    out = out + g[..., None] * 0.016 * (0.35 + 1.3 * lum * (1 - lum))
    return np.clip(out, 0, 1)


_M = {}


def _one(args):
    f, dst, scale, i = args
    img = cv2.imread(f, cv2.IMREAD_UNCHANGED)[..., :3][..., ::-1]
    img = img.astype(np.float32) / (65535.0 if img.dtype == np.uint16 else 255.0)
    if scale and (img.shape[1], img.shape[0]) != scale:
        img = cv2.resize(img, scale, interpolation=cv2.INTER_LANCZOS4)
    key = (img.shape[1], img.shape[0])
    if key not in _M:
        _M[key] = maps(*key)
    m, vig = _M[key]
    frame = int(os.path.basename(f)[1:6]) if os.path.basename(f)[1:6].isdigit() else i
    rng = np.random.default_rng(1000 + frame)
    out = process(img, m, vig, rng, frame)
    cv2.imwrite(os.path.join(dst, os.path.basename(f)), (out[..., ::-1] * 65535).astype(np.uint16))


def main():
    import multiprocessing as mp
    src, dst = sys.argv[1], sys.argv[2]
    scale = None
    if '--scale' in sys.argv:
        scale = tuple(int(x) for x in sys.argv[sys.argv.index('--scale') + 1].split('x'))
    os.makedirs(dst, exist_ok=True)
    files = sorted(glob.glob(os.path.join(src, '*.png')))
    cv2.setNumThreads(1)
    with mp.Pool(os.cpu_count() or 2) as pool:
        for _ in pool.imap_unordered(_one, [(f, dst, scale, i) for i, f in enumerate(files)], chunksize=4):
            pass
    print(f'lens pass: {len(files)} frames')


if __name__ == '__main__':
    main()
