import { useCallback, useEffect, useRef, useState } from 'react';
import type { Anim } from '../three/common';
import { buzz, startCharge, stopCharge, updateCharge } from '../lib/sound';

const HOLD_MS = 1300;

/**
 * Press and hold to open. The charge feeds the 3D scene (the object shakes,
 * the flame grows, the seam glows), the audio and the vibration motor, so the
 * guest feels the build-up in three senses. A keyboard press opens instantly.
 */
export function HoldButton({ anim, verb, onReveal, tone }: { anim: React.MutableRefObject<Anim>; verb: string; onReveal: () => void; tone: 'dark' | 'light' }) {
  const [progress, setProgress] = useState(0);
  const [hint, setHint] = useState(false);
  const holding = useRef(false);
  const downAt = useRef(0);
  const raf = useRef(0);
  const last = useRef(0);
  const done = useRef(false);

  const finish = useCallback(() => {
    if (done.current) return;
    done.current = true;
    holding.current = false;
    anim.current.charge = 0;
    buzz([30, 40, 80]);
    onReveal();
  }, [anim, onReveal]);

  const tick = useCallback(
    (now: number) => {
      const dt = now - (last.current || now);
      last.current = now;
      const a = anim.current;
      a.charge = holding.current ? Math.min(1, a.charge + dt / HOLD_MS) : Math.max(0, a.charge - dt / 400);
      setProgress(a.charge);
      updateCharge(a.charge);
      if (holding.current && Math.random() < a.charge * 0.25) buzz(8);
      if (a.charge >= 1) return finish();
      if (holding.current || a.charge > 0) raf.current = requestAnimationFrame(tick);
    },
    [anim, finish],
  );

  const start = () => {
    if (done.current) return;
    holding.current = true;
    downAt.current = performance.now();
    last.current = 0;
    setHint(false);
    startCharge();
    cancelAnimationFrame(raf.current);
    raf.current = requestAnimationFrame(tick);
  };
  const end = () => {
    if (!holding.current) return;
    holding.current = false;
    stopCharge();
    if (performance.now() - downAt.current < 300) setHint(true);
    cancelAnimationFrame(raf.current);
    raf.current = requestAnimationFrame(tick);
  };

  useEffect(() => () => cancelAnimationFrame(raf.current), []);

  const C = 2 * Math.PI * 34;
  return (
    <div className={`hold ${tone}`}>
      <button
        className="hold-btn"
        onPointerDown={(e) => {
          (e.target as HTMLElement).setPointerCapture?.(e.pointerId);
          start();
        }}
        onPointerUp={end}
        onPointerCancel={end}
        onContextMenu={(e) => e.preventDefault()}
        onKeyDown={(e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            finish();
          }
        }}
        aria-label={`Open the invitation (${verb})`}
      >
        <svg viewBox="0 0 80 80" aria-hidden="true">
          <circle cx="40" cy="40" r="34" className="ring-bg" />
          <circle cx="40" cy="40" r="34" className="ring" strokeDasharray={C} strokeDashoffset={C * (1 - progress)} />
        </svg>
        <span className="hold-dot" style={{ transform: `scale(${0.55 + progress * 0.45})` }} />
      </button>
      <p className="hold-label" aria-hidden="true">
        {hint ? 'Keep holding…' : <>Press &amp; hold to {verb}</>}
      </p>
    </div>
  );
}
