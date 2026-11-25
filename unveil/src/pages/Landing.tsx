import { useEffect, useMemo, useRef, useState } from 'react';
import { DEMOS } from '../lib/demos';
import { EVENT_BY_KIND } from '../lib/events';
import { inviteUrl, resolve } from '../lib/invite';
import { newAnim } from '../three/common';
import { SafeStage } from '../ui/SafeStage';
import { Glyph, Icon } from '../ui/Icon';

const CYCLE_MS = 7000;

const POINTS: [string, string, string][] = [
  ['sparkle', 'A moment, not a message', 'Guests press and hold to break the seal. The object shakes, hums and opens. People screenshot it and open it again.'],
  ['users', 'No app. No account. No ads.', 'Guests tap a link and they are in. Replies take one tap and land in your WhatsApp or inbox.'],
  ['eye', 'Your brand, built in', 'Drop in a logo. We pull its colours, mint it into a 3D seal and light the whole scene to match.'],
  ['link', 'Private by design', 'The whole invitation lives inside the link. Nothing is uploaded, nothing is tracked, and photo location data is stripped.'],
  ['calendar', 'Everything guests need', 'Live countdown, one-tap calendar, maps, dress code and RSVP. The details sit in plain text you can read before any animation.'],
  ['sound', 'Works on every phone', 'The scene lowers its own detail on older phones and falls back to a still poster without 3D. Reduced motion is respected.'],
];

export default function Landing() {
  const [i, setI] = useState(0);
  const anim = useRef(newAnim());
  const r = useMemo(() => resolve(DEMOS[i]), [i]);
  const paused = useRef(false);

  useEffect(() => {
    const a = anim.current;
    a.revealAt = null;
    const t0 = performance.now();
    let raf = 0;
    const ramp = (now: number) => {
      const k = (now - t0 - 900) / 1100;
      a.charge = Math.max(0, Math.min(1, k));
      if (k < 1) raf = requestAnimationFrame(ramp);
      else {
        a.charge = 0;
        a.revealAt = performance.now();
      }
    };
    raf = requestAnimationFrame(ramp);
    const id = setTimeout(() => !paused.current && setI((n) => (n + 1) % DEMOS.length), CYCLE_MS);
    return () => {
      cancelAnimationFrame(raf);
      clearTimeout(id);
    };
  }, [i]);

  const spec = EVENT_BY_KIND[r.inv.k];

  return (
    <div className="landing">
      <section className="l-hero" style={{ background: r.theme.bg }}>
        <div className="l-stage">
          <SafeStage r={r} anim={anim} framing="top" />
        </div>
        <header className="l-nav">
          <span className="brandmark">unveil</span>
          <a className="btn glass sm" href="#/create">Create an invitation</a>
        </header>
        <div className="l-copy">
          <h1>
            Invitations people <em>open twice.</em>
          </h1>
          <p>Add your logo and answer four questions. Your guests get a link to a 3D world they press to open, built for your event.</p>
          <div className="row wrap center">
            <a className="btn primary lg" href="#/create">
              Create yours, free <Icon name="arrowRight" />
            </a>
            <a className="btn glass lg" href={inviteUrl(DEMOS[i]).replace(location.href.split('#')[0], '')}>
              Open this sample
            </a>
          </div>
          <div className="demo-dots" role="tablist" aria-label="Sample invitations">
            {DEMOS.map((d, n) => (
              <button
                key={n}
                role="tab"
                aria-selected={n === i}
                aria-label={EVENT_BY_KIND[d.k].label}
                className={n === i ? 'on' : ''}
                onClick={() => setI(n)}
              />
            ))}
          </div>
          <p className="demo-label">
            <Glyph id={r.hero} size={16} /> {spec.label}: {r.title}
          </p>
        </div>
      </section>

      <section className="l-section">
        <h2>Three minutes, start to finish</h2>
        <ol className="how">
          <li>
            <span>1</span>
            <h3>Pick the occasion</h3>
            <p>Birthday, wedding, launch, graduation, gala and more. Each one has its own world.</p>
          </li>
          <li>
            <span>2</span>
            <h3>Add the essentials</h3>
            <p>Name, date, place and your logo or photo. We write a first message for you if you want.</p>
          </li>
          <li>
            <span>3</span>
            <h3>Send one link</h3>
            <p>Share it in any chat, print the QR code, or make personal links that greet each guest by name.</p>
          </li>
        </ol>
      </section>

      <section className="l-section">
        <h2>A world for every occasion</h2>
        <div className="gallery">
          {DEMOS.map((d) => {
            const rr = resolve(d);
            return (
              <a
                key={d.k}
                className="g-card"
                href={inviteUrl(d).replace(location.href.split('#')[0], '')}
                style={{ background: `radial-gradient(circle at 50% 30%, ${rr.theme.glow}, ${rr.theme.bg} 75%)`, color: rr.theme.text }}
              >
                <span className="g-glyph" style={{ color: rr.theme.secondary }}><Glyph id={rr.hero} size={40} /></span>
                <strong>{EVENT_BY_KIND[d.k].label}</strong>
                <span style={{ color: rr.theme.muted }}>{EVENT_BY_KIND[d.k].blurb}</span>
              </a>
            );
          })}
        </div>
      </section>

      <section className="l-section">
        <h2>Built for the people you invite</h2>
        <div className="points">
          {POINTS.map(([ic, h, p]) => (
            <div key={h} className="point">
              <Icon name={ic} size={22} />
              <h3>{h}</h3>
              <p>{p}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="l-cta">
        <h2>Your next invitation is three minutes away.</h2>
        <a className="btn primary lg" href="#/create">Start creating <Icon name="arrowRight" /></a>
      </section>
      <footer className="l-foot">
        <span className="brandmark">unveil</span>
        <span className="muted small">Free for guests, always. No ads, no tracking.</span>
      </footer>
    </div>
  );
}
