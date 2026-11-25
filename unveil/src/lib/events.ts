// The event catalog. Every kind of event maps to a "world": a hero object the
// guest opens, the particles that fill the air, a default palette and the verb
// used on the reveal button. Hosts can override any of these in the creator.

export type HeroId = 'gift' | 'envelope' | 'cap' | 'rocket' | 'monolith' | 'orb';
export type ParticleId = 'confetti' | 'petals' | 'stars' | 'sparks' | 'bubbles';

export type EventKind =
  | 'birthday'
  | 'wedding'
  | 'graduation'
  | 'launch'
  | 'conference'
  | 'babyshower'
  | 'anniversary'
  | 'party'
  | 'gala'
  | 'reunion';

export interface EventSpec {
  kind: EventKind;
  label: string;
  blurb: string;
  hero: HeroId;
  particles: ParticleId;
  theme: string;
  verb: string; // "Hold to ___"
  titlePlaceholder: string;
  hostLabel: string;
  messages: string[]; // starter copy the host can cycle through
}

export const EVENTS: EventSpec[] = [
  {
    kind: 'birthday',
    label: 'Birthday',
    blurb: 'A gift box that bursts into confetti',
    hero: 'gift',
    particles: 'confetti',
    theme: 'neon',
    verb: 'unwrap',
    titlePlaceholder: "Maya's 30th",
    hostLabel: 'Whose birthday?',
    messages: [
      'Another lap around the sun deserves a proper party. Come hungry, leave loud.',
      "Cake, music and everyone I like in one room. It wouldn't be the same without you.",
      "I'm turning a year older and I'd love to do it with you there.",
    ],
  },
  {
    kind: 'wedding',
    label: 'Wedding',
    blurb: 'A sealed envelope, petals in the air',
    hero: 'envelope',
    particles: 'petals',
    theme: 'ivory',
    verb: 'break the seal',
    titlePlaceholder: 'Hana & Dawit',
    hostLabel: 'The couple',
    messages: [
      'Together with our families, we would be honoured by your presence as we say yes to forever.',
      "We're getting married, and the day won't be complete without you.",
      'Two families, one table. Join us as we celebrate the beginning of our life together.',
    ],
  },
  {
    kind: 'graduation',
    label: 'Graduation',
    blurb: 'Toss the cap into a sky of stars',
    hero: 'cap',
    particles: 'stars',
    theme: 'midnight',
    verb: 'toss the cap',
    titlePlaceholder: 'Class of 2026',
    hostLabel: 'Graduate',
    messages: [
      'Four years, countless late nights, one walk across the stage. Celebrate with me.',
      "I did it. Now let's celebrate it properly.",
      'The tassel is turning. Join us for the ceremony and the party after.',
    ],
  },
  {
    kind: 'launch',
    label: 'Product launch',
    blurb: 'Ignite a rocket on a countdown',
    hero: 'rocket',
    particles: 'sparks',
    theme: 'ember',
    verb: 'ignite',
    titlePlaceholder: 'Introducing Nova',
    hostLabel: 'Company',
    messages: [
      "We've been building something in the dark. Be in the room when the lights come on.",
      'One night. One reveal. You are on the very short list.',
      'The countdown has started. Join us for the first look before anyone else.',
    ],
  },
  {
    kind: 'conference',
    label: 'Conference',
    blurb: 'A glass monolith splits open',
    hero: 'monolith',
    particles: 'sparks',
    theme: 'aurora',
    verb: 'enter',
    titlePlaceholder: 'Horizon Summit 2026',
    hostLabel: 'Organiser',
    messages: [
      'Two days of talks, workshops and the hallway conversations that matter most.',
      'The people building what comes next, in one room. Your seat is reserved.',
      'Ideas worth crossing a city for. Join the speakers, builders and dreamers.',
    ],
  },
  {
    kind: 'babyshower',
    label: 'Baby shower',
    blurb: 'A soft gift and floating bubbles',
    hero: 'gift',
    particles: 'bubbles',
    theme: 'sakura',
    verb: 'open',
    titlePlaceholder: 'Baby Tesfaye is coming',
    hostLabel: 'Parents-to-be',
    messages: [
      'A little one is on the way, and we would love to celebrate with you.',
      'Tiny socks, big love. Join us for an afternoon of games, food and good wishes.',
      'Help us welcome the newest member of the family.',
    ],
  },
  {
    kind: 'anniversary',
    label: 'Anniversary',
    blurb: 'A mirror orb that scatters light',
    hero: 'orb',
    particles: 'petals',
    theme: 'midnight',
    verb: 'begin',
    titlePlaceholder: '25 years of us',
    hostLabel: 'Hosted by',
    messages: [
      'Twenty-five years, and we still choose each other every day. Celebrate with us.',
      'Join us as we raise a glass to the years behind and the ones ahead.',
      'A milestone is only worth it with the people who made it. That means you.',
    ],
  },
  {
    kind: 'party',
    label: 'Party',
    blurb: 'A disco orb and neon confetti',
    hero: 'orb',
    particles: 'confetti',
    theme: 'neon',
    verb: 'drop the beat',
    titlePlaceholder: 'Rooftop Saturday',
    hostLabel: 'Host',
    messages: [
      'Good music, better people. Bring a friend and your best moves.',
      'No reason needed. Just come.',
      "The playlist is ready. The only thing missing is you.",
    ],
  },
  {
    kind: 'gala',
    label: 'Gala & awards',
    blurb: 'A black monolith with a seam of gold',
    hero: 'monolith',
    particles: 'stars',
    theme: 'midnight',
    verb: 'enter',
    titlePlaceholder: 'The Annual Gala',
    hostLabel: 'Hosted by',
    messages: [
      'An evening of recognition, dinner and celebration. Black tie.',
      'Join us as we honour the people who made this year remarkable.',
      'The finest evening of our calendar, and your name is on the list.',
    ],
  },
  {
    kind: 'reunion',
    label: 'Reunion',
    blurb: 'An old envelope, a new chapter',
    hero: 'envelope',
    particles: 'confetti',
    theme: 'ocean',
    verb: 'open',
    titlePlaceholder: 'Class of 2016, ten years on',
    hostLabel: 'Organised by',
    messages: [
      "It's been too long. Let's fill the room with the old crowd one more time.",
      'Same faces, new stories. Come catch up.',
      'Ten years later, the band is getting back together.',
    ],
  },
];

export const EVENT_BY_KIND: Record<EventKind, EventSpec> = Object.fromEntries(
  EVENTS.map((e) => [e.kind, e]),
) as Record<EventKind, EventSpec>;

export const HEROES: { id: HeroId; label: string }[] = [
  { id: 'gift', label: 'Gift box' },
  { id: 'envelope', label: 'Envelope' },
  { id: 'cap', label: 'Grad cap' },
  { id: 'rocket', label: 'Rocket' },
  { id: 'monolith', label: 'Monolith' },
  { id: 'orb', label: 'Mirror orb' },
];

export const PARTICLES: { id: ParticleId; label: string }[] = [
  { id: 'confetti', label: 'Confetti' },
  { id: 'petals', label: 'Petals' },
  { id: 'stars', label: 'Stars' },
  { id: 'sparks', label: 'Sparks' },
  { id: 'bubbles', label: 'Bubbles' },
];
