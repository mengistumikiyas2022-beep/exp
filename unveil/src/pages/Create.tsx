import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import QRCode from 'qrcode';
import { EVENTS, EVENT_BY_KIND, HEROES, PARTICLES, type EventKind } from '../lib/events';
import { THEMES, brandTheme } from '../lib/themes';
import { blankInvite, inviteUrl, resolve, type Invite } from '../lib/invite';
import { extractPalette, prepareLogo } from '../lib/image';
import { formatWhen } from '../lib/calendar';
import { newAnim } from '../three/common';
import { SafeStage } from '../ui/SafeStage';
import { Glyph, Icon } from '../ui/Icon';

const DRAFT = 'unveil-draft-v1';
const STEPS = ['Occasion', 'Details', 'Look', 'Share'] as const;

function loadDraft(): Invite {
  try {
    const d = JSON.parse(localStorage.getItem(DRAFT) ?? 'null');
    if (d?.v === 1 && EVENT_BY_KIND[d.k as EventKind]) return d;
  } catch {
    /* ignore */
  }
  return blankInvite('birthday');
}

function CopyButton({ text, label = 'Copy' }: { text: string; label?: string }) {
  const [ok, setOk] = useState(false);
  return (
    <button
      type="button"
      className="btn ghost sm"
      onClick={async () => {
        await navigator.clipboard.writeText(text);
        setOk(true);
        setTimeout(() => setOk(false), 1600);
      }}
    >
      <Icon name={ok ? 'check' : 'copy'} size={16} /> {ok ? 'Copied' : label}
    </button>
  );
}

export default function Create() {
  const [inv, setInv] = useState<Invite>(loadDraft);
  const [step, setStep] = useState(0);
  const [busy, setBusy] = useState(false);
  const [msgIdx, setMsgIdx] = useState(0);
  const [guests, setGuests] = useState('');
  const [qr, setQr] = useState<string | null>(null);
  const anim = useRef(newAnim());
  const fileRef = useRef<HTMLInputElement>(null);
  const spec = EVENT_BY_KIND[inv.k];
  const r = useMemo(() => resolve(inv), [inv]);
  const url = useMemo(() => inviteUrl(inv), [inv]);
  const when = formatWhen(r);

  const set = <K extends keyof Invite>(k: K, v: Invite[K]) => setInv((p) => ({ ...p, [k]: v }));

  useEffect(() => {
    try {
      localStorage.setItem(DRAFT, JSON.stringify(inv));
    } catch {
      /* quota or private mode */
    }
  }, [inv]);

  // Plays the full sequence in the preview: a short charge, then the reveal.
  const play = useCallback(() => {
    const a = anim.current;
    a.revealAt = null;
    const t0 = performance.now();
    const ramp = (now: number) => {
      const k = (now - t0) / 900;
      a.charge = Math.min(1, k);
      if (k < 1) requestAnimationFrame(ramp);
      else {
        a.charge = 0;
        a.revealAt = performance.now();
      }
    };
    requestAnimationFrame(ramp);
  }, []);

  useEffect(() => {
    play();
  }, [inv.k, inv.hero, play]);

  useEffect(() => {
    if (step !== 3) return;
    if (url.length > 2600) return setQr(null);
    QRCode.toDataURL(url, { margin: 1, width: 480, errorCorrectionLevel: 'L', color: { dark: '#0b0a10', light: '#ffffff' } })
      .then(setQr)
      .catch(() => setQr(null));
  }, [url, step]);

  const pickKind = (k: EventKind) => {
    const s = EVENT_BY_KIND[k];
    setInv((p) => ({
      ...p, k, hero: undefined, fx: undefined,
      th: p.th === 'brand' ? 'brand' : s.theme,
      msg: !p.msg || EVENTS.some((e) => e.messages.includes(p.msg!)) ? s.messages[0] : p.msg,
    }));
    setMsgIdx(0);
  };

  const onLogo = async (file?: File | null) => {
    if (!file || !file.type.startsWith('image/')) return;
    setBusy(true);
    try {
      const logo = await prepareLogo(file);
      const pal = await extractPalette(logo);
      setInv((p) => ({ ...p, logo, pal, th: pal.length ? 'brand' : p.th }));
    } finally {
      setBusy(false);
    }
  };

  const nextMsg = () => {
    const i = (msgIdx + 1) % spec.messages.length;
    setMsgIdx(i);
    set('msg', spec.messages[i]);
  };

  const guestLinks = guests
    .split('\n')
    .map((g) => g.trim())
    .filter(Boolean)
    .slice(0, 200)
    .map((g) => ({ name: g, url: inviteUrl(inv, g) }));

  const canShare = !!inv.d;
  const brand = inv.pal?.length ? brandTheme(inv.pal, inv.pm) : null;

  return (
    <div className="studio">
      <aside className="panel">
        <header className="panel-head">
          <a href="#/" className="brandmark">unveil</a>
          <ol className="steps">
            {STEPS.map((s, i) => (
              <li key={s}>
                <button className={i === step ? 'on' : i < step ? 'done' : ''} onClick={() => setStep(i)} aria-current={i === step ? 'step' : undefined}>
                  <span className="n">{i < step ? <Icon name="check" size={12} /> : i + 1}</span>
                  <span className="l">{s}</span>
                </button>
              </li>
            ))}
          </ol>
        </header>

        <div className="panel-body">
          {step === 0 && (
            <section>
              <h2>What are we celebrating?</h2>
              <p className="muted">Each occasion gets its own world. You can change everything later.</p>
              <div className="kinds">
                {EVENTS.map((e) => (
                  <button key={e.kind} className={`kind ${inv.k === e.kind ? 'on' : ''}`} onClick={() => pickKind(e.kind)} aria-pressed={inv.k === e.kind}>
                    <Glyph id={e.hero} />
                    <strong>{e.label}</strong>
                    <span>{e.blurb}</span>
                  </button>
                ))}
              </div>
            </section>
          )}

          {step === 1 && (
            <section className="form">
              <h2>The essentials</h2>
              <div
                className={`drop ${busy ? 'busy' : ''}`}
                onClick={() => fileRef.current?.click()}
                onDragOver={(e) => e.preventDefault()}
                onDrop={(e) => {
                  e.preventDefault();
                  void onLogo(e.dataTransfer.files[0]);
                }}
                role="button"
                tabIndex={0}
                onKeyDown={(e) => (e.key === 'Enter' || e.key === ' ') && fileRef.current?.click()}
              >
                {inv.logo ? (
                  <>
                    <img src={inv.logo} alt="Your logo" className="drop-logo" />
                    <div>
                      <strong>Logo added</strong>
                      {inv.pal?.length ? (
                        <p className="muted small">
                          Colours found:{' '}
                          {inv.pal.map((c) => (
                            <i key={c} className="chip" style={{ background: c }} title={c} />
                          ))}
                        </p>
                      ) : null}
                      <button type="button" className="linkish" onClick={(e) => { e.stopPropagation(); setInv((p) => ({ ...p, logo: undefined, pal: undefined, th: p.th === 'brand' ? spec.theme : p.th })); }}>
                        Remove
                      </button>
                    </div>
                  </>
                ) : (
                  <>
                    <span className="drop-icon"><Icon name="upload" size={22} /></span>
                    <div>
                      <strong>{busy ? 'Reading your logo…' : 'Add a logo or photo'}</strong>
                      <p className="muted small">It becomes the seal guests break open, and we build the colours from it. Optional.</p>
                    </div>
                  </>
                )}
                <input ref={fileRef} type="file" accept="image/*" hidden onChange={(e) => void onLogo(e.target.files?.[0])} />
              </div>

              <label className="field">
                <span>Event name</span>
                <input value={inv.t} onChange={(e) => set('t', e.target.value)} placeholder={spec.titlePlaceholder} maxLength={60} />
              </label>
              <label className="field">
                <span>{spec.hostLabel}</span>
                <input value={inv.h} onChange={(e) => set('h', e.target.value)} placeholder="Name shown on the invitation" maxLength={50} />
              </label>
              <div className="two">
                <label className="field">
                  <span>Starts</span>
                  <input type="datetime-local" value={inv.d} onChange={(e) => set('d', e.target.value)} />
                </label>
                <label className="field">
                  <span>Lasts</span>
                  <select value={inv.dur ?? 180} onChange={(e) => set('dur', Number(e.target.value))}>
                    {[60, 90, 120, 180, 240, 300, 480, 720].map((m) => (
                      <option key={m} value={m}>{m < 60 ? `${m} min` : `${m / 60} hours`}</option>
                    ))}
                  </select>
                </label>
              </div>
              <label className="field">
                <span>Where</span>
                <input value={inv.loc ?? ''} onChange={(e) => set('loc', e.target.value)} placeholder="Venue name and address" maxLength={120} />
              </label>
              <label className="field">
                <span>Online link <em>(optional)</em></span>
                <input type="url" value={inv.url ?? ''} onChange={(e) => set('url', e.target.value)} placeholder="Livestream, tickets or meeting link" />
              </label>
              <div className="field">
                <span className="field-row">
                  <label htmlFor="msg">Message</label>
                  <button type="button" className="linkish" onClick={nextMsg}><Icon name="sparkle" size={14} /> Write it for me</button>
                </span>
                <textarea id="msg" rows={3} value={inv.msg ?? ''} onChange={(e) => set('msg', e.target.value)} maxLength={400} />
              </div>
            </section>
          )}

          {step === 2 && (
            <section className="form">
              <h2>Set the mood</h2>
              <div className="field">
                <span>Palette</span>
                <div className="swatches">
                  {brand && (
                    <button className={`swatch ${inv.th === 'brand' ? 'on' : ''}`} onClick={() => set('th', 'brand')} aria-pressed={inv.th === 'brand'}>
                      <i style={{ background: `conic-gradient(${brand.primary} 0 33%, ${brand.secondary} 0 66%, ${brand.accent} 0)` }} />
                      <span>From your logo</span>
                    </button>
                  )}
                  {THEMES.map((t) => (
                    <button key={t.id} className={`swatch ${inv.th === t.id ? 'on' : ''}`} onClick={() => set('th', t.id)} aria-pressed={inv.th === t.id}>
                      <i style={{ background: `radial-gradient(circle at 35% 35%, ${t.secondary}, ${t.glow} 55%, ${t.bg})` }} />
                      <span>{t.name}</span>
                    </button>
                  ))}
                </div>
                {inv.th === 'brand' && (
                  <div className="seg small-seg">
                    {(['dark', 'light'] as const).map((m) => (
                      <button key={m} className={(inv.pm ?? 'dark') === m ? 'on' : ''} onClick={() => set('pm', m)}>{m === 'dark' ? 'Night' : 'Day'}</button>
                    ))}
                  </div>
                )}
              </div>
              <div className="field">
                <span>The object guests open</span>
                <div className="chips">
                  {HEROES.map((h) => (
                    <button key={h.id} className={`chipbtn ${r.hero === h.id ? 'on' : ''}`} onClick={() => set('hero', h.id === spec.hero ? undefined : h.id)} aria-pressed={r.hero === h.id}>
                      <Glyph id={h.id} size={20} /> {h.label}
                    </button>
                  ))}
                </div>
              </div>
              <div className="field">
                <span>In the air</span>
                <div className="chips">
                  {PARTICLES.map((p) => (
                    <button key={p.id} className={`chipbtn ${r.fx === p.id ? 'on' : ''}`} onClick={() => set('fx', p.id === spec.particles ? undefined : p.id)} aria-pressed={r.fx === p.id}>
                      {p.label}
                    </button>
                  ))}
                </div>
              </div>
              <label className="toggle">
                <input type="checkbox" checked={inv.music !== false} onChange={(e) => set('music', e.target.checked)} />
                <span>Ambient sound after the reveal (guests can mute it)</span>
              </label>
              <label className="field">
                <span>Dress code <em>(optional)</em></span>
                <input value={inv.dc ?? ''} onChange={(e) => set('dc', e.target.value)} placeholder="Black tie, all white, come as you are…" maxLength={60} />
              </label>
            </section>
          )}

          {step === 3 && (
            <section className="form">
              <h2>Replies and sharing</h2>
              <label className="field">
                <span>Where should replies go?</span>
                <input value={inv.rsvp ?? ''} onChange={(e) => set('rsvp', e.target.value)} placeholder="WhatsApp number with country code, or an email" />
                <small className="muted">Guests answer in one tap. Replies arrive in your WhatsApp or inbox. Guests never make an account.</small>
              </label>
              <label className="field">
                <span>Reply by <em>(optional)</em></span>
                <input type="date" value={inv.by ?? ''} onChange={(e) => set('by', e.target.value)} />
              </label>

              <div className="share-box">
                <div className="share-url">
                  <Icon name="link" />
                  <input readOnly value={url} onFocus={(e) => e.target.select()} aria-label="Invitation link" />
                </div>
                <div className="row wrap">
                  <CopyButton text={url} label="Copy link" />
                  <a className="btn ghost sm" href={url} target="_blank" rel="noopener"><Icon name="eye" size={16} /> Open as a guest</a>
                  {'share' in navigator && (
                    <button className="btn ghost sm" onClick={() => navigator.share({ title: r.title, text: `You're invited: ${r.title}`, url }).catch(() => {})}>
                      <Icon name="share" size={16} /> Share
                    </button>
                  )}
                  <a className="btn ghost sm" href={`https://wa.me/?text=${encodeURIComponent(`You're invited: ${r.title}\n${url}`)}`} target="_blank" rel="noopener">
                    <Icon name="message" size={16} /> WhatsApp
                  </a>
                </div>
                {qr ? (
                  <div className="qr">
                    <img src={qr} alt="QR code for the invitation" />
                    <div>
                      <strong>QR code</strong>
                      <p className="muted small">Print it on a table card or a poster.</p>
                      <a className="btn ghost sm" href={qr} download="invitation-qr.png"><Icon name="download" size={16} /> Download</a>
                    </div>
                  </div>
                ) : (
                  <p className="muted small">The link is too long for a QR code because it includes your logo. Remove the logo to get a QR code.</p>
                )}
              </div>

              <label className="field">
                <span><Icon name="users" size={15} /> Personal links <em>(optional)</em></span>
                <textarea rows={3} value={guests} onChange={(e) => setGuests(e.target.value)} placeholder={'One name per line\nSara\nDaniel'} />
                <small className="muted">Each guest is greeted by name and their RSVP is pre-filled.</small>
              </label>
              {guestLinks.length > 0 && (
                <div className="guest-links">
                  <div className="row between">
                    <strong>{guestLinks.length} personal link{guestLinks.length > 1 ? 's' : ''}</strong>
                    <CopyButton text={guestLinks.map((g) => `${g.name}: ${g.url}`).join('\n\n')} label="Copy all" />
                  </div>
                  <ul>
                    {guestLinks.map((g) => (
                      <li key={g.name}>
                        <span>{g.name}</span>
                        <CopyButton text={g.url} />
                      </li>
                    ))}
                  </ul>
                </div>
              )}
              <p className="muted small privacy">
                Private by design: everything about this invitation is stored inside the link itself. Nothing is uploaded, and guests are never tracked.
              </p>
            </section>
          )}
        </div>

        <footer className="panel-foot">
          <button className="btn ghost" onClick={() => setStep((s) => Math.max(0, s - 1))} disabled={step === 0}>
            <Icon name="arrowLeft" /> Back
          </button>
          {step < 3 ? (
            <button className="btn primary" onClick={() => setStep((s) => s + 1)}>
              {step === 2 ? 'Get the link' : 'Next'} <Icon name="arrowRight" />
            </button>
          ) : (
            <a className="btn primary" href={url} target="_blank" rel="noopener" aria-disabled={!canShare}>
              Preview as a guest <Icon name="arrowRight" />
            </a>
          )}
        </footer>
      </aside>

      <section className="preview" aria-label="Live preview" style={{ background: r.theme.bg }}>
        <SafeStage r={r} anim={anim} framing="top" />
        <div className={`preview-copy ${r.theme.mode}`} style={{ color: r.theme.text }}>
          <p className="eyebrow" style={{ color: r.theme.secondary }}>You're invited to</p>
          <h3 className="title sm">{r.title}</h3>
          <p className="when-line" style={{ color: r.theme.muted }}>{when.date}</p>
        </div>
        <div className="preview-tools">
          <span className="live-dot">Live preview</span>
          <button className="btn glass sm" onClick={play}><Icon name="replay" size={16} /> Play the opening</button>
        </div>
      </section>
    </div>
  );
}
