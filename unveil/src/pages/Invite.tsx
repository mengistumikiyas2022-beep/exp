import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { resolve, type Invite as InviteT, type Resolved } from '../lib/invite';
import { downloadIcs, formatWhen, googleCalendarUrl, mapsUrl } from '../lib/calendar';
import { isMuted, playReveal, setMuted, startPad, stopPad } from '../lib/sound';
import { newAnim } from '../three/common';
import { HoldButton } from '../ui/HoldButton';
import { Icon } from '../ui/Icon';
import { SafeStage } from '../ui/SafeStage';

const reducedMotion = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ?? false;

function themeVars(r: Resolved): React.CSSProperties {
  const t = r.theme;
  return {
    '--bg': t.bg, '--text': t.text, '--muted': t.muted, '--accent': t.accent, '--secondary': t.secondary, '--metal': t.metal,
    '--glass': t.mode === 'light' ? 'rgba(255,255,255,0.62)' : 'rgba(12,10,20,0.55)',
    '--line': t.mode === 'light' ? 'rgba(40,30,20,0.12)' : 'rgba(255,255,255,0.12)',
  } as React.CSSProperties;
}

function useCountdown(target: Date) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, []);
  const ms = Math.max(0, target.getTime() - now);
  return { past: ms === 0, d: Math.floor(ms / 864e5), h: Math.floor(ms / 36e5) % 24, m: Math.floor(ms / 6e4) % 60, s: Math.floor(ms / 1e3) % 60 };
}

function Countdown({ r }: { r: Resolved }) {
  const c = useCountdown(r.start);
  if (c.past) return <p className="cd-past">This event has started. See you there.</p>;
  const cells: [number, string][] = [[c.d, 'days'], [c.h, 'hours'], [c.m, 'min'], [c.s, 'sec']];
  return (
    <div className="countdown" role="timer" aria-label={`${c.d} days and ${c.h} hours to go`}>
      {cells.map(([v, l]) => (
        <div key={l} className="cd-cell">
          <span className="cd-num">{String(v).padStart(2, '0')}</span>
          <span className="cd-lbl">{l}</span>
        </div>
      ))}
    </div>
  );
}

type Answer = 'yes' | 'maybe' | 'no';

function Rsvp({ r, guest }: { r: Resolved; guest: string }) {
  const key = `unveil-rsvp-${r.title}-${r.inv.d}`;
  const saved = useMemo(() => {
    try {
      return JSON.parse(localStorage.getItem(key) ?? 'null') as { a: Answer; name: string; n: number } | null;
    } catch {
      return null;
    }
  }, [key]);
  const [answer, setAnswer] = useState<Answer | null>(saved?.a ?? null);
  const [name, setName] = useState(saved?.name ?? guest);
  const [count, setCount] = useState(saved?.n ?? 1);
  const [note, setNote] = useState('');
  const [sent, setSent] = useState(!!saved);
  const [err, setErr] = useState('');

  const contact = r.inv.rsvp?.trim() ?? '';
  const isEmail = contact.includes('@');
  const phone = contact.replace(/[^\d]/g, '');
  const words: Record<Answer, string> = { yes: "I'll be there", maybe: 'Maybe', no: "Can't make it" };

  const submit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!answer) return setErr('Choose an answer first.');
    if (!name.trim()) return setErr('Add your name so the host knows who replied.');
    setErr('');
    const text = `RSVP for ${r.title}: ${words[answer]}${answer !== 'no' && count > 1 ? ` (${count} people)` : ''}. ${name.trim()}${note.trim() ? `\n\n${note.trim()}` : ''}`;
    try {
      localStorage.setItem(key, JSON.stringify({ a: answer, name: name.trim(), n: count }));
    } catch {
      /* private mode */
    }
    if (contact && isEmail) location.href = `mailto:${contact}?subject=${encodeURIComponent('RSVP: ' + r.title)}&body=${encodeURIComponent(text)}`;
    else if (phone.length >= 7) window.open(`https://wa.me/${phone}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
    setSent(true);
  };

  if (sent && answer) {
    return (
      <div className="card rsvp-done">
        <div className="done-mark"><Icon name="check" size={22} /></div>
        <h3>{answer === 'yes' ? "You're on the list" : answer === 'maybe' ? 'Noted as a maybe' : 'Thanks for letting them know'}</h3>
        <p className="muted">
          {contact ? `Your reply opened in ${isEmail ? 'your email app' : 'WhatsApp'}. Send it to finish.` : 'Your answer is saved on this device.'}
        </p>
        {answer !== 'no' && (
          <div className="row">
            <a className="btn ghost" href={googleCalendarUrl(r)} target="_blank" rel="noopener">
              <Icon name="calendar" /> Google Calendar
            </a>
            <button className="btn ghost" onClick={() => downloadIcs(r)}>
              <Icon name="download" /> Apple / Outlook
            </button>
          </div>
        )}
        <button className="linkish" onClick={() => setSent(false)}>Change my answer</button>
      </div>
    );
  }

  return (
    <form className="card rsvp" onSubmit={submit} noValidate>
      <h3>Will you come?</h3>
      {r.inv.by && <p className="muted small">Please reply by {new Date(r.inv.by + 'T12:00').toLocaleDateString(undefined, { month: 'long', day: 'numeric' })}</p>}
      <div className="seg" role="radiogroup" aria-label="Your answer">
        {(Object.keys(words) as Answer[]).map((a) => (
          <button type="button" key={a} role="radio" aria-checked={answer === a} className={answer === a ? 'on' : ''} onClick={() => { setAnswer(a); setErr(''); }}>
            {words[a]}
          </button>
        ))}
      </div>
      <label className="field">
        <span>Your name</span>
        <input value={name} onChange={(e) => setName(e.target.value)} autoComplete="name" placeholder="First and last name" />
      </label>
      {answer !== 'no' && (
        <div className="field">
          <span id="cnt">How many people, including you?</span>
          <div className="stepper" aria-labelledby="cnt">
            <button type="button" onClick={() => setCount((c) => Math.max(1, c - 1))} aria-label="Fewer people">−</button>
            <output aria-live="polite">{count}</output>
            <button type="button" onClick={() => setCount((c) => Math.min(12, c + 1))} aria-label="More people">+</button>
          </div>
        </div>
      )}
      <label className="field">
        <span>Note for the host <em>(optional)</em></span>
        <textarea rows={2} value={note} onChange={(e) => setNote(e.target.value)} placeholder="Dietary needs, a song request, a hello…" />
      </label>
      {err && <p className="err" role="alert">{err}</p>}
      <button className="btn primary wide" type="submit">
        {contact ? (isEmail ? 'Send reply by email' : 'Send reply on WhatsApp') : 'Save my reply'} <Icon name="arrowRight" />
      </button>
    </form>
  );
}

export default function Invite({ inv, guest }: { inv: InviteT; guest: string }) {
  const r = useMemo(() => resolve(inv), [inv]);
  const anim = useRef(newAnim());
  const [phase, setPhase] = useState<'sealed' | 'open'>('sealed');
  const [showContent, setShowContent] = useState(false);
  const [muted, setMutedS] = useState(isMuted());
  const when = formatWhen(r);

  const reveal = useCallback(() => {
    anim.current.revealAt = performance.now();
    setPhase('open');
    playReveal();
    if (r.inv.music !== false) setTimeout(() => startPad(), 900);
    setTimeout(() => setShowContent(true), 1500);
  }, [r.inv.music]);

  const skip = () => {
    anim.current.revealAt = performance.now() - 8000;
    setPhase('open');
    setShowContent(true);
  };

  const replay = () => {
    anim.current.revealAt = null;
    setShowContent(false);
    setPhase('sealed');
    window.scrollTo({ top: 0 });
    stopPad();
  };

  useEffect(() => {
    anim.current.reduced = reducedMotion();
    if (anim.current.reduced) skip();
    document.title = `${r.title} · You're invited`;
    const meta = document.querySelector('meta[name="theme-color"]');
    meta?.setAttribute('content', r.theme.bg);
    return () => stopPad();
  }, [r]);

  const toggleMute = () => {
    setMuted(!muted);
    setMutedS(!muted);
  };

  const share = async () => {
    const url = location.href.replace(/&to=[^&]*/, '');
    if (navigator.share) await navigator.share({ title: r.title, url }).catch(() => {});
    else await navigator.clipboard.writeText(url);
  };

  return (
    <div className={`invite ${r.theme.mode} is-${phase}`} style={themeVars(r)}>
      <a href="#details" className="skip" onClick={skip}>Skip to details</a>
      <div className="stage-fixed">
        <SafeStage r={r} anim={anim} />
      </div>

      <header className="inv-top">
        <span className="brandmark" aria-hidden="true">unveil</span>
        <div className="row">
          {phase === 'open' && (
            <button className="icon-btn" onClick={replay} aria-label="Replay the opening">
              <Icon name="replay" />
            </button>
          )}
          <button className="icon-btn" onClick={toggleMute} aria-label={muted ? 'Turn sound on' : 'Turn sound off'}>
            <Icon name={muted ? 'mute' : 'sound'} />
          </button>
        </div>
      </header>

      {phase === 'sealed' && (
        <section className="sealed" aria-label="Invitation">
          <p className="eyebrow">{guest ? `${guest}, you're invited` : "You're invited"}</p>
          <p className="sealed-from">{r.host ? <>from <strong>{r.host}</strong></> : 'to something special'}</p>
          <HoldButton anim={anim} verb={r.verb} onReveal={reveal} tone={r.theme.mode} />
        </section>
      )}

      <main className={`content ${showContent ? 'in' : ''}`} id="details" aria-hidden={!showContent}>
        <section className="hero-copy">
          <p className="eyebrow">{guest ? `${guest}, you're invited to` : "You're invited to"}</p>
          <h1 className="title">{r.title}</h1>
          {r.host && r.host !== r.title && <p className="host">Hosted by {r.host}</p>}
          <p className="when-line">{when.date} · {when.time}</p>
          <Countdown r={r} />
          <a href="#more" className="scroll-cue" aria-label="Scroll to the details">
            <span />
          </a>
        </section>

        <section className="details" id="more">
          {r.inv.msg && (
            <div className="card message">
              <p>{r.inv.msg}</p>
              {r.host && <p className="sig">{r.host}</p>}
            </div>
          )}
          <div className="card">
            <div className="d-row">
              <Icon name="calendar" size={20} />
              <div>
                <h3>{when.date}</h3>
                <p className="muted">{when.time}</p>
              </div>
            </div>
            <div className="row">
              <a className="btn ghost" href={googleCalendarUrl(r)} target="_blank" rel="noopener">Google Calendar</a>
              <button className="btn ghost" onClick={() => downloadIcs(r)}>Apple / Outlook</button>
            </div>
          </div>
          {(r.inv.loc || r.inv.url) && (
            <div className="card">
              {r.inv.loc && (
                <div className="d-row">
                  <Icon name="pin" size={20} />
                  <div>
                    <h3>{r.inv.loc}</h3>
                    <a className="linkish" href={mapsUrl(r.inv.loc)} target="_blank" rel="noopener">Open in maps</a>
                  </div>
                </div>
              )}
              {r.inv.url && (
                <div className="d-row">
                  <Icon name="link" size={20} />
                  <div>
                    <h3>Online</h3>
                    <a className="linkish" href={r.inv.url} target="_blank" rel="noopener">{r.inv.url.replace(/^https?:\/\//, '')}</a>
                  </div>
                </div>
              )}
            </div>
          )}
          {r.inv.dc && (
            <div className="card d-row">
              <Icon name="shirt" size={20} />
              <div>
                <h3>Dress code</h3>
                <p className="muted">{r.inv.dc}</p>
              </div>
            </div>
          )}
          <Rsvp r={r} guest={guest} />
          <div className="inv-foot">
            <button className="btn ghost" onClick={share}><Icon name="share" /> Share this invitation</button>
            <a className="made" href={location.href.split('#')[0] + '#/'}>Made with <strong>Unveil</strong>. Create yours, free.</a>
          </div>
        </section>
      </main>
    </div>
  );
}
