const P: Record<string, string> = {
  calendar: 'M4 6.5h16v13H4zM4 10.5h16M8 3.5v4M16 3.5v4',
  pin: 'M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11zM12 12.2a2.2 2.2 0 1 0 0-4.4 2.2 2.2 0 0 0 0 4.4z',
  link: 'M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1',
  sound: 'M4 9.5h4l5-4v13l-5-4H4zM16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12',
  mute: 'M4 9.5h4l5-4v13l-5-4H4zM17 9.5l5 5M22 9.5l-5 5',
  replay: 'M4 12a8 8 0 1 0 2.4-5.7M4 4.5v4h4',
  share: 'M12 15V3.5M7.5 8 12 3.5 16.5 8M5 12.5v7h14v-7',
  copy: 'M9 9h11v11H9zM5 15H4V4h11v1',
  check: 'M5 12.5l4.5 4.5L19 7.5',
  upload: 'M12 15.5V4M7.5 8.5 12 4l4.5 4.5M4.5 15v4.5h15V15',
  sparkle: 'M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z',
  download: 'M12 4v11.5M7.5 11 12 15.5 16.5 11M4.5 19.5h15',
  arrowRight: 'M5 12h14M13 6l6 6-6 6',
  arrowLeft: 'M19 12H5M11 6l-6 6 6 6',
  qr: 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2h-2zM14 18h2v2h-2zM18 18h2v2h-2z',
  users: 'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2.5 20c.5-3.6 3.2-5.5 6.5-5.5s6 1.9 6.5 5.5M16 4.3a3.5 3.5 0 0 1 0 6.4M18.5 14.8c1.8.7 2.8 2.4 3 5.2',
  message: 'M4 5h16v11H9l-5 4z',
  eye: 'M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12zM12 14.8a2.8 2.8 0 1 0 0-5.6 2.8 2.8 0 0 0 0 5.6z',
  close: 'M6 6l12 12M18 6 6 18',
  shirt: 'M8.5 4 4 6.5l2 4 2-1V20h8V9.5l2 1 2-4L15.5 4a3.5 3.5 0 0 1-7 0z',
};

export function Icon({ name, size = 18, className }: { name: keyof typeof P | string; size?: number; className?: string }) {
  return (
    <svg className={className} width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.7} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={P[name] ?? ''} />
    </svg>
  );
}

/** Little line drawings of each hero object, used in pickers. */
const G: Record<string, string> = {
  gift: 'M5 11h14v9H5zM4 7.5h16V11H4zM12 7.5V20M12 7.5c-1-3-5-4-5-1.5S12 7.5 12 7.5zM12 7.5c1-3 5-4 5-1.5S12 7.5 12 7.5z',
  envelope: 'M3.5 6h17v12h-17zM3.5 6l8.5 7 8.5-7M12 13v0',
  cap: 'M2.5 9.5 12 5l9.5 4.5L12 14zM6.5 11.5V16c1.5 1.5 3.5 2 5.5 2s4-.5 5.5-2v-4.5M19.5 10.5v5',
  rocket: 'M12 3c3 2.5 4 6 4 9.5V16H8v-3.5C8 9 9 5.5 12 3zM8 13l-3 3v3l3-2M16 13l3 3v3l-3-2M10.5 19.5 12 22l1.5-2.5M12 9.5a1.3 1.3 0 1 0 0 .1',
  monolith: 'M8 3h8v18H8zM12 3v18',
  orb: 'M12 3v3M12 13.5a5.5 5.5 0 1 0 0-.01M7 13.5h10M12 8v11M8.2 9.8 15.8 17.2M15.8 9.8 8.2 17.2',
};

export function Glyph({ id, size = 28 }: { id: string; size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.4} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={G[id] ?? ''} />
    </svg>
  );
}
