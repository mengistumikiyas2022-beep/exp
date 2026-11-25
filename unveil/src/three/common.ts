import { useEffect, useMemo } from 'react';
import * as THREE from 'three';
import { monogram } from '../lib/image';
import type { Theme } from '../lib/themes';

/** Shared, mutable animation state written by the UI and read every frame. */
export interface Anim {
  charge: number; // 0..1 while the guest holds
  revealAt: number | null; // performance.now() of the reveal, or null while sealed
  reveal: number; // seconds since reveal, -1 while sealed (computed per frame)
  reduced: boolean; // prefers-reduced-motion
}

export const newAnim = (): Anim => ({ charge: 0, revealAt: null, reveal: -1, reduced: false });

export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOutCubic = (t: number) => 1 - (1 - t) ** 3;
export const easeInOutCubic = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
export const easeOutBack = (t: number) => {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2;
};
/** progress of a segment [start, start+dur] of the reveal timeline */
export const seg = (r: number, start: number, dur: number) => (r < 0 ? 0 : clamp((r - start) / dur));

export interface HeroProps {
  theme: Theme;
  anim: React.MutableRefObject<Anim>;
  seal: THREE.Texture;
}

/** Circular seal texture: the host's logo on a contrasting disc, or a monogram. */
export function useSealTexture(logo: string | undefined, label: string, theme: Theme): THREE.Texture {
  const tex = useMemo(() => {
    const light = '#fbf8f2';
    const c = monogram(label, theme.mode === 'light' ? theme.secondary : theme.metal, theme.mode === 'light' ? light : theme.primary);
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 4;
    if (logo) {
      const img = new Image();
      img.onload = () => {
        const ctx = c.getContext('2d')!;
        ctx.fillStyle = light;
        ctx.fillRect(0, 0, 512, 512);
        const pad = 92;
        const s = Math.min((512 - pad * 2) / img.width, (512 - pad * 2) / img.height);
        const w = img.width * s, h = img.height * s;
        ctx.drawImage(img, (512 - w) / 2, (512 - h) / 2, w, h);
        t.needsUpdate = true;
      };
      img.src = logo;
    } else if (document.fonts?.load) {
      // repaint once the display font has loaded
      void document.fonts.load('600 100px "Fraunces Variable"').then(() => {
        const fresh = monogram(label, theme.mode === 'light' ? theme.secondary : theme.metal, theme.mode === 'light' ? light : theme.primary);
        c.getContext('2d')!.drawImage(fresh, 0, 0);
        t.needsUpdate = true;
      });
    }
    return t;
  }, [logo, label, theme.metal, theme.primary, theme.secondary, theme.mode]);
  useEffect(() => () => tex.dispose(), [tex]);
  return tex;
}
