import type { Resolved } from './invite';

const stamp = (d: Date) => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
const esc = (s: string) => s.replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/[,;]/g, (m) => '\\' + m);

export function googleCalendarUrl(r: Resolved): string {
  const p = new URLSearchParams({
    action: 'TEMPLATE',
    text: r.title,
    dates: `${stamp(r.start)}/${stamp(r.end)}`,
    details: [r.inv.msg, r.inv.url].filter(Boolean).join('\n\n'),
    location: r.inv.loc ?? r.inv.url ?? '',
  });
  return `https://calendar.google.com/calendar/render?${p}`;
}

export function downloadIcs(r: Resolved): void {
  const lines = [
    'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Unveil//Invitation//EN', 'BEGIN:VEVENT',
    `UID:${stamp(r.start)}-${Math.random().toString(36).slice(2)}@unveil`,
    `DTSTAMP:${stamp(new Date())}`,
    `DTSTART:${stamp(r.start)}`,
    `DTEND:${stamp(r.end)}`,
    `SUMMARY:${esc(r.title)}`,
    r.inv.loc ? `LOCATION:${esc(r.inv.loc)}` : '',
    r.inv.msg || r.inv.url ? `DESCRIPTION:${esc([r.inv.msg, r.inv.url].filter(Boolean).join('\n\n'))}` : '',
    'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', `DESCRIPTION:${esc(r.title)} is tomorrow`, 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR',
  ].filter(Boolean);
  const blob = new Blob([lines.join('\r\n')], { type: 'text/calendar' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `${r.title.replace(/[^\w]+/g, '-').toLowerCase() || 'invite'}.ics`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

export function mapsUrl(loc: string): string {
  return `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(loc)}`;
}

export function formatWhen(r: Resolved): { date: string; time: string } {
  const date = r.start.toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
  const t = (d: Date) => d.toLocaleTimeString(undefined, { hour: 'numeric', minute: '2-digit' });
  return { date, time: `${t(r.start)} – ${t(r.end)}` };
}
