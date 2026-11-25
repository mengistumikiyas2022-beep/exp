import { blankInvite, toLocalInput, type Invite } from './invite';
import { EVENT_BY_KIND, type EventKind } from './events';

function at(days: number, hour: number, min = 0) {
  const d = new Date(Date.now() + days * 86400000);
  d.setHours(hour, min, 0, 0);
  return toLocalInput(d);
}

function demo(kind: EventKind, fields: Partial<Invite>): Invite {
  return { ...blankInvite(kind), msg: EVENT_BY_KIND[kind].messages[0], ...fields };
}

export const DEMOS: Invite[] = [
  demo('launch', { t: 'Introducing Nova', h: 'Northwind Labs', d: at(18, 19), loc: 'Hangar 9, Pier 70, San Francisco', url: 'https://example.com/live', dc: 'Smart casual' }),
  demo('wedding', { t: 'Hana & Dawit', h: 'Hana & Dawit', d: at(64, 16), loc: 'Entoto Park Pavilion, Addis Ababa', dc: 'Formal, garden friendly' }),
  demo('birthday', { t: "Maya's 30th", h: 'Maya', d: at(12, 20), loc: 'The Glasshouse Rooftop', dc: 'Something that sparkles' }),
  demo('graduation', { t: 'Class of 2026', h: 'Samuel', d: at(30, 14), loc: 'Great Hall, Main Campus' }),
  demo('conference', { t: 'Horizon Summit', h: 'Horizon Collective', d: at(45, 9), dur: 480, loc: 'Convention Centre, Hall B', url: 'https://example.com/agenda' }),
  demo('party', { t: 'Rooftop Saturday', h: 'Leo', d: at(5, 21), loc: '14th floor, 220 King St' }),
  demo('babyshower', { t: 'Baby Tesfaye is coming', h: 'Selam & Yonas', d: at(26, 13), loc: 'Our place' }),
  demo('gala', { t: 'The Annual Gala', h: 'Aurora Foundation', d: at(52, 19), loc: 'The Grand Ballroom', dc: 'Black tie' }),
];
