export interface Theme {
  id: string;
  name: string;
  mode: 'dark' | 'light';
  bg: string; // scene background
  glow: string; // backdrop glow colour
  primary: string; // hero body
  secondary: string; // ribbons, trims
  accent: string; // highlights, particles
  metal: string; // medallion rim, foil
  text: string;
  muted: string;
}

export const THEMES: Theme[] = [
  { id: 'midnight', name: 'Midnight gold', mode: 'dark', bg: '#07060b', glow: '#2a1d52', primary: '#1b1730', secondary: '#f2c46d', accent: '#ff8fab', metal: '#f2c46d', text: '#f8f2e6', muted: '#b9b0c9' },
  { id: 'aurora', name: 'Aurora', mode: 'dark', bg: '#020d14', glow: '#0b4a52', primary: '#0f2633', secondary: '#5cf2c4', accent: '#8a7dff', metal: '#cfe9ff', text: '#eafcf7', muted: '#9cc2bd' },
  { id: 'neon', name: 'Neon night', mode: 'dark', bg: '#09001a', glow: '#3d0a5c', primary: '#ff2bd6', secondary: '#00e5ff', accent: '#ffe600', metal: '#e8e8ff', text: '#fff4fe', muted: '#c6a9d6' },
  { id: 'ember', name: 'Ember', mode: 'dark', bg: '#0f0503', glow: '#5a1a08', primary: '#f1ece6', secondary: '#ff6a2b', accent: '#ffc247', metal: '#ffc247', text: '#fff3ea', muted: '#d1ad9c' },
  { id: 'ocean', name: 'Deep ocean', mode: 'dark', bg: '#021220', glow: '#0a3b66', primary: '#4fb6f0', secondary: '#ffd166', accent: '#7ff0ff', metal: '#ffd166', text: '#eef8ff', muted: '#9dbbd1' },
  { id: 'ivory', name: 'Ivory', mode: 'light', bg: '#f3ece0', glow: '#ffffff', primary: '#fbf7ef', secondary: '#b8935a', accent: '#d97b93', metal: '#c9a25f', text: '#2b2118', muted: '#7a6b5c' },
  { id: 'sakura', name: 'Sakura', mode: 'light', bg: '#fbe9ee', glow: '#ffffff', primary: '#ffd6e0', secondary: '#e2668f', accent: '#9ad1d4', metal: '#d9a46b', text: '#3b1f2b', muted: '#8c6672' },
];

export const THEME_BY_ID: Record<string, Theme> = Object.fromEntries(THEMES.map((t) => [t.id, t]));

// ---- colour helpers -------------------------------------------------------

export function hexToRgb(hex: string): [number, number, number] {
  const h = hex.replace('#', '');
  const n = parseInt(h.length === 3 ? h.split('').map((c) => c + c).join('') : h, 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
}

export function rgbToHex(r: number, g: number, b: number): string {
  return '#' + [r, g, b].map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
}

export function rgbToHsl(r: number, g: number, b: number): [number, number, number] {
  r /= 255; g /= 255; b /= 255;
  const max = Math.max(r, g, b), min = Math.min(r, g, b);
  const l = (max + min) / 2;
  if (max === min) return [0, 0, l];
  const d = max - min;
  const s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
  let h = 0;
  if (max === r) h = (g - b) / d + (g < b ? 6 : 0);
  else if (max === g) h = (b - r) / d + 2;
  else h = (r - g) / d + 4;
  return [h / 6, s, l];
}

export function hslToHex(h: number, s: number, l: number): string {
  const hue2rgb = (p: number, q: number, t: number) => {
    if (t < 0) t += 1;
    if (t > 1) t -= 1;
    if (t < 1 / 6) return p + (q - p) * 6 * t;
    if (t < 1 / 2) return q;
    if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
    return p;
  };
  if (s === 0) return rgbToHex(l * 255, l * 255, l * 255);
  const q = l < 0.5 ? l * (1 + s) : l + s - l * s;
  const p = 2 * l - q;
  return rgbToHex(hue2rgb(p, q, h + 1 / 3) * 255, hue2rgb(p, q, h) * 255, hue2rgb(p, q, h - 1 / 3) * 255);
}

/** Build a full theme from up to three brand colours pulled from a logo. */
export function brandTheme(colors: string[], mode: 'dark' | 'light' = 'dark'): Theme {
  const base = colors[0] ?? '#f2c46d';
  const [h, s] = rgbToHsl(...hexToRgb(base));
  const second = colors[1] ?? hslToHex((h + 0.08) % 1, Math.max(s, 0.5), 0.6);
  const third = colors[2] ?? hslToHex((h + 0.5) % 1, Math.max(s, 0.6), 0.65);
  const sat = Math.min(0.55, s);
  if (mode === 'light') {
    return {
      id: 'brand', name: 'From your logo', mode,
      bg: hslToHex(h, sat * 0.5, 0.93), glow: '#ffffff', primary: hslToHex(h, sat * 0.4, 0.97),
      secondary: base, accent: third, metal: second, text: hslToHex(h, 0.35, 0.14), muted: hslToHex(h, 0.15, 0.42),
    };
  }
  return {
    id: 'brand', name: 'From your logo', mode,
    bg: hslToHex(h, sat * 0.8, 0.035), glow: hslToHex(h, sat, 0.18), primary: base,
    secondary: second, accent: third, metal: hslToHex(h, 0.35, 0.82), text: hslToHex(h, 0.25, 0.96), muted: hslToHex(h, 0.15, 0.72),
  };
}
