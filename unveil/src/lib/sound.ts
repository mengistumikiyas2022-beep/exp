// All sound is synthesised with Web Audio: no audio files to download, and
// nothing plays until the guest's own gesture (the hold) unlocks the context.

let ctx: AudioContext | null = null;
let master: GainNode | null = null;
let pad: { stop: () => void } | null = null;
let charge: { osc: OscillatorNode; gain: GainNode } | null = null;
let muted = false;

function ac(): AudioContext | null {
  if (muted) return null;
  if (!ctx) {
    const C = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (!C) return null;
    ctx = new C();
    master = ctx.createGain();
    master.gain.value = 0.55;
    master.connect(ctx.destination);
  }
  if (ctx.state === 'suspended') void ctx.resume();
  return ctx;
}

export function setMuted(m: boolean) {
  muted = m;
  if (master && ctx) master.gain.setTargetAtTime(m ? 0 : 0.55, ctx.currentTime, 0.05);
  if (m) stopCharge();
}
export const isMuted = () => muted;

export function startCharge() {
  const c = ac();
  if (!c || !master || charge) return;
  const osc = c.createOscillator();
  const gain = c.createGain();
  osc.type = 'sawtooth';
  osc.frequency.value = 70;
  const lp = c.createBiquadFilter();
  lp.type = 'lowpass';
  lp.frequency.value = 600;
  gain.gain.value = 0;
  gain.gain.setTargetAtTime(0.08, c.currentTime, 0.1);
  osc.connect(lp).connect(gain).connect(master);
  osc.start();
  charge = { osc, gain };
}

export function updateCharge(p: number) {
  if (!charge || !ctx) return;
  charge.osc.frequency.setTargetAtTime(70 + p * 260, ctx.currentTime, 0.05);
  charge.gain.gain.setTargetAtTime(0.05 + p * 0.1, ctx.currentTime, 0.05);
}

export function stopCharge() {
  if (!charge || !ctx) return;
  const { osc, gain } = charge;
  gain.gain.setTargetAtTime(0, ctx.currentTime, 0.06);
  osc.stop(ctx.currentTime + 0.4);
  charge = null;
}

/** A bright bell-like chord with a noise swell: the moment of reveal. */
export function playReveal() {
  stopCharge();
  const c = ac();
  if (!c || !master) return;
  const now = c.currentTime;
  // swell of filtered noise
  const buf = c.createBuffer(1, c.sampleRate * 1.6, c.sampleRate);
  const ch = buf.getChannelData(0);
  for (let i = 0; i < ch.length; i++) ch[i] = (Math.random() * 2 - 1) * (1 - i / ch.length) ** 2;
  const noise = c.createBufferSource();
  noise.buffer = buf;
  const bp = c.createBiquadFilter();
  bp.type = 'bandpass';
  bp.frequency.setValueAtTime(400, now);
  bp.frequency.exponentialRampToValueAtTime(6000, now + 1.2);
  const ng = c.createGain();
  ng.gain.value = 0.25;
  noise.connect(bp).connect(ng).connect(master);
  noise.start(now);
  // chord
  [523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => {
    const o = c.createOscillator();
    const g = c.createGain();
    o.type = i % 2 ? 'triangle' : 'sine';
    o.frequency.value = f;
    const t = now + 0.05 + i * 0.07;
    g.gain.setValueAtTime(0, t);
    g.gain.linearRampToValueAtTime(0.12, t + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 2.6);
    o.connect(g).connect(master!);
    o.start(t);
    o.stop(t + 2.8);
  });
}

/** A slow, quiet ambient pad built from detuned sines. */
export function startPad(rootHz = 130.81) {
  const c = ac();
  if (!c || !master || pad) return;
  const out = c.createGain();
  out.gain.value = 0;
  out.gain.setTargetAtTime(0.07, c.currentTime, 2);
  const lp = c.createBiquadFilter();
  lp.type = 'lowpass';
  lp.frequency.value = 900;
  out.connect(lp).connect(master);
  const oscs = [1, 1.5, 2, 2.52, 3].flatMap((m) =>
    [-4, 4].map((det) => {
      const o = c.createOscillator();
      o.type = 'sine';
      o.frequency.value = rootHz * m;
      o.detune.value = det;
      const g = c.createGain();
      g.gain.value = 0.18 / m;
      const lfo = c.createOscillator();
      lfo.frequency.value = 0.05 + Math.random() * 0.1;
      const lg = c.createGain();
      lg.gain.value = 0.08 / m;
      lfo.connect(lg).connect(g.gain);
      o.connect(g).connect(out);
      o.start();
      lfo.start();
      return [o, lfo];
    }),
  ).flat();
  pad = {
    stop: () => {
      out.gain.setTargetAtTime(0, c.currentTime, 0.5);
      oscs.forEach((o) => o.stop(c.currentTime + 2));
    },
  };
}

export function stopPad() {
  pad?.stop();
  pad = null;
}

export function buzz(pattern: number | number[]) {
  try {
    navigator.vibrate?.(pattern);
  } catch {
    /* unsupported */
  }
}
