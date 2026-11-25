import { rgbToHex, rgbToHsl } from './themes';

function loadImage(src: string): Promise<HTMLImageElement> {
  return new Promise((res, rej) => {
    const img = new Image();
    img.onload = () => res(img);
    img.onerror = rej;
    img.src = src;
  });
}

/**
 * Downscale an uploaded logo and re-encode it. Drawing to a canvas strips EXIF
 * (including GPS) metadata, and the small size keeps share links short.
 */
export async function prepareLogo(file: File, max = 160): Promise<string> {
  const url = URL.createObjectURL(file);
  try {
    const img = await loadImage(url);
    const scale = Math.min(1, max / Math.max(img.width, img.height));
    const w = Math.max(1, Math.round(img.width * scale));
    const h = Math.max(1, Math.round(img.height * scale));
    const c = document.createElement('canvas');
    c.width = w;
    c.height = h;
    c.getContext('2d')!.drawImage(img, 0, 0, w, h);
    const webp = c.toDataURL('image/webp', 0.82);
    return webp.startsWith('data:image/webp') ? webp : c.toDataURL('image/png');
  } finally {
    URL.revokeObjectURL(url);
  }
}

/**
 * Pull up to three brand colours from a logo. Pixels are bucketed, then each
 * bucket is scored by frequency weighted toward saturated colours, since logos
 * are often mostly white or black with a small, important brand colour.
 */
export async function extractPalette(dataUrl: string): Promise<string[]> {
  const img = await loadImage(dataUrl);
  const S = 48;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d', { willReadFrequently: true })!;
  ctx.drawImage(img, 0, 0, S, S);
  const { data } = ctx.getImageData(0, 0, S, S);
  const buckets = new Map<number, { r: number; g: number; b: number; n: number }>();
  for (let i = 0; i < data.length; i += 4) {
    if (data[i + 3] < 140) continue;
    const r = data[i], g = data[i + 1], b = data[i + 2];
    const key = ((r >> 4) << 8) | ((g >> 4) << 4) | (b >> 4);
    const bk = buckets.get(key) ?? { r: 0, g: 0, b: 0, n: 0 };
    bk.r += r; bk.g += g; bk.b += b; bk.n++;
    buckets.set(key, bk);
  }
  const scored = [...buckets.values()]
    .map((bk) => {
      const r = bk.r / bk.n, g = bk.g / bk.n, b = bk.b / bk.n;
      const [h, s, l] = rgbToHsl(r, g, b);
      const vivid = s * (1 - Math.abs(l - 0.5) * 1.6);
      return { hex: rgbToHex(r, g, b), h, s, l, score: bk.n * (0.15 + vivid * vivid * 4) };
    })
    .sort((a, b) => b.score - a.score);

  const picked: typeof scored = [];
  for (const col of scored) {
    const distinct = picked.every((p) => {
      const dh = Math.min(Math.abs(p.h - col.h), 1 - Math.abs(p.h - col.h));
      return dh > 0.07 || Math.abs(p.l - col.l) > 0.28;
    });
    if (distinct) picked.push(col);
    if (picked.length === 3) break;
  }
  // Prefer a vivid colour first so the brand theme has a real hue to build on.
  picked.sort((a, b) => b.s * (1 - Math.abs(b.l - 0.5)) - a.s * (1 - Math.abs(a.l - 0.5)));
  return picked.map((p) => p.hex);
}

/** A monogram seal for invitations without a logo. */
export function monogram(text: string, fg: string, bg: string): HTMLCanvasElement {
  const c = document.createElement('canvas');
  c.width = c.height = 512;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, 512, 512);
  ctx.strokeStyle = fg;
  ctx.globalAlpha = 0.5;
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.arc(256, 256, 214, 0, Math.PI * 2);
  ctx.stroke();
  ctx.globalAlpha = 1;
  const initials =
    text
      .replace(/[^\p{L}\p{N}&\s]/gu, ' ')
      .split(/\s+|&/)
      .filter(Boolean)
      .slice(0, 2)
      .map((w) => w[0]!.toUpperCase())
      .join(text.includes('&') ? '&' : '') || '✦';
  ctx.fillStyle = fg;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  const size = initials.length > 2 ? 150 : 210;
  ctx.font = `600 ${size}px "Fraunces Variable", Georgia, serif`;
  ctx.fillText(initials, 256, 270);
  return c;
}
