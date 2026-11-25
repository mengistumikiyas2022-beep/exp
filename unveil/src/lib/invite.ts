import { compressToEncodedURIComponent, decompressFromEncodedURIComponent } from 'lz-string';
import { EVENT_BY_KIND, type EventKind, type HeroId, type ParticleId } from './events';
import { THEME_BY_ID, brandTheme, type Theme } from './themes';

// The whole invitation lives in the URL fragment. Nothing is uploaded to a
// server, the fragment is never sent in HTTP requests, and the link works the
// moment it is created. Short keys keep links compact.
export interface Invite {
  v: 1;
  k: EventKind;
  t: string; // title
  h: string; // host
  d: string; // local start, "YYYY-MM-DDTHH:mm"
  dur?: number; // minutes
  loc?: string; // venue / address
  url?: string; // online link (stream, tickets, meeting)
  msg?: string;
  dc?: string; // dress code
  logo?: string; // small data URL, metadata stripped by canvas re-encode
  th: string; // theme id or 'brand'
  pal?: string[]; // brand colours from the logo
  pm?: 'dark' | 'light'; // brand theme mode
  hero?: HeroId;
  fx?: ParticleId;
  music?: boolean;
  rsvp?: string; // WhatsApp number or email for replies
  by?: string; // RSVP deadline, YYYY-MM-DD
}

export function blankInvite(kind: EventKind = 'birthday'): Invite {
  const spec = EVENT_BY_KIND[kind];
  const d = new Date(Date.now() + 1000 * 60 * 60 * 24 * 21);
  d.setHours(19, 0, 0, 0);
  return {
    v: 1, k: kind, t: '', h: '', d: toLocalInput(d), dur: 180,
    msg: spec.messages[0], th: spec.theme, music: true,
  };
}

export function toLocalInput(d: Date): string {
  const p = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}`;
}

export function encodeInvite(inv: Invite): string {
  const clean: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(inv)) {
    if (v === undefined || v === '' || (Array.isArray(v) && v.length === 0)) continue;
    clean[k] = typeof v === 'string' ? v.trim() : v;
  }
  return compressToEncodedURIComponent(JSON.stringify(clean));
}

export function decodeInvite(payload: string): Invite | null {
  try {
    const json = decompressFromEncodedURIComponent(payload);
    if (!json) return null;
    const obj = JSON.parse(json);
    if (obj?.v !== 1 || !EVENT_BY_KIND[obj.k as EventKind]) return null;
    return obj as Invite;
  } catch {
    return null;
  }
}

export function inviteUrl(inv: Invite, guest?: string): string {
  const base = location.href.split('#')[0];
  const g = guest?.trim() ? `&to=${encodeURIComponent(guest.trim())}` : '';
  return `${base}#/i/${encodeInvite(inv)}${g}`;
}

export interface Resolved {
  inv: Invite;
  theme: Theme;
  hero: HeroId;
  fx: ParticleId;
  verb: string;
  start: Date;
  end: Date;
  title: string;
  host: string;
}

export function resolve(inv: Invite): Resolved {
  const spec = EVENT_BY_KIND[inv.k];
  const theme =
    inv.th === 'brand' && inv.pal?.length ? brandTheme(inv.pal, inv.pm) : THEME_BY_ID[inv.th] ?? THEME_BY_ID[spec.theme];
  const start = new Date(inv.d);
  const end = new Date(start.getTime() + (inv.dur ?? 180) * 60000);
  return {
    inv, theme,
    hero: inv.hero ?? spec.hero,
    fx: inv.fx ?? spec.particles,
    verb: spec.verb,
    start, end,
    title: inv.t || spec.titlePlaceholder,
    host: inv.h,
  };
}
