import { Component, lazy, Suspense, type ReactNode } from 'react';
import type { StageProps } from '../three/Stage';

const Stage = lazy(() => import('../three/Stage'));

export function hasWebGL(): boolean {
  try {
    const c = document.createElement('canvas');
    return !!(c.getContext('webgl2') || c.getContext('webgl'));
  } catch {
    return false;
  }
}

class Boundary extends Component<{ fallback: ReactNode; children: ReactNode }, { failed: boolean }> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  render() {
    return this.state.failed ? this.props.fallback : this.props.children;
  }
}

/** A still, CSS-only poster used when WebGL is missing or the scene fails. */
export function Poster({ r }: { r: StageProps['r'] }) {
  const t = r.theme;
  return (
    <div
      className="poster"
      style={{ background: `radial-gradient(circle at 50% 38%, ${t.glow}, ${t.bg} 70%)` }}
      aria-hidden="true"
    >
      <div className="poster-seal" style={{ borderColor: t.metal, background: '#fbf8f2' }}>
        {r.inv.logo ? <img src={r.inv.logo} alt="" /> : <span style={{ color: t.secondary }}>{(r.host || r.title).slice(0, 1)}</span>}
      </div>
    </div>
  );
}

/** Loads the 3D scene lazily, so the page and its details render first. */
export function SafeStage(props: StageProps) {
  const poster = <Poster r={props.r} />;
  if (!hasWebGL()) return poster;
  return (
    <Boundary fallback={poster}>
      <Suspense fallback={<div className="stage-loading" style={{ background: props.r.theme.bg }} />}>
        <Stage {...props} />
      </Suspense>
    </Boundary>
  );
}
