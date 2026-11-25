import { useLayoutEffect, useMemo, useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import type { ParticleId } from '../lib/events';
import type { Theme } from '../lib/themes';
import type { Anim } from './common';

const BOUNDS = { x: 6.5, yTop: 4.2, yBot: -3.6, zNear: 2.2, zFar: -4.5 };

interface Cfg {
  geo: () => THREE.BufferGeometry;
  fall: number; // +down, -up (units / s)
  sway: number;
  spin: number;
  size: [number, number];
  additive?: boolean;
  material: 'basic' | 'standard' | 'glass';
}

const CFG: Record<ParticleId, Cfg> = {
  confetti: { geo: () => new THREE.PlaneGeometry(0.07, 0.13), fall: 0.7, sway: 0.5, spin: 5, size: [0.8, 1.3], material: 'standard' },
  petals: {
    geo: () => {
      const g = new THREE.CircleGeometry(0.08, 10);
      g.scale(0.65, 1.15, 1);
      return g;
    },
    fall: 0.35, sway: 0.9, spin: 1.6, size: [0.8, 1.4], material: 'standard',
  },
  stars: { geo: () => new THREE.OctahedronGeometry(0.035), fall: -0.12, sway: 0.15, spin: 1, size: [0.5, 1.6], additive: true, material: 'basic' },
  sparks: { geo: () => new THREE.BoxGeometry(0.012, 0.11, 0.012), fall: -0.9, sway: 0.25, spin: 0, size: [0.6, 1.3], additive: true, material: 'basic' },
  bubbles: { geo: () => new THREE.SphereGeometry(0.07, 14, 10), fall: -0.3, sway: 0.4, spin: 0, size: [0.6, 1.8], material: 'glass' },
};

/**
 * One instanced mesh drives every particle style. Before the reveal only a
 * quarter of the particles drift; at the reveal every particle bursts from the
 * hero and then eases into the ambient flow.
 */
export function Particles({ kind, theme, anim, count }: { kind: ParticleId; theme: Theme; anim: React.MutableRefObject<Anim>; count: number }) {
  const cfg = CFG[kind];
  const mesh = useRef<THREE.InstancedMesh>(null!);
  const geo = useMemo(() => cfg.geo(), [cfg]);
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const lastBurst = useRef(-2);

  const data = useMemo(() => {
    const rnd = (a: number, b: number) => a + Math.random() * (b - a);
    return Array.from({ length: count }, (_, i) => ({
      p: new THREE.Vector3(rnd(-BOUNDS.x, BOUNDS.x), rnd(BOUNDS.yBot, BOUNDS.yTop), rnd(BOUNDS.zFar, BOUNDS.zNear)),
      b: new THREE.Vector3(), // burst velocity
      rot: new THREE.Euler(rnd(0, 6), rnd(0, 6), rnd(0, 6)),
      rv: new THREE.Vector3(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)),
      phase: rnd(0, Math.PI * 2),
      speed: rnd(0.6, 1.4),
      size: rnd(cfg.size[0], cfg.size[1]),
      ambient: i < count * 0.25,
    }));
  }, [count, cfg]);

  // per-instance colours from the theme
  useLayoutEffect(() => {
    const pal =
      kind === 'petals'
        ? [theme.accent, '#ffffff', theme.secondary, '#ffd6e0']
        : kind === 'sparks'
          ? [theme.secondary, theme.accent, '#ffffff']
          : kind === 'stars'
            ? [theme.metal, '#ffffff', theme.accent]
            : [theme.primary, theme.secondary, theme.accent, theme.metal];
    const c = new THREE.Color();
    data.forEach((_, i) => mesh.current.setColorAt(i, c.set(pal[i % pal.length])));
    if (mesh.current.instanceColor) mesh.current.instanceColor.needsUpdate = true;
  }, [data, theme, kind]);

  useFrame((s, dtRaw) => {
    const dt = Math.min(dtRaw, 0.05) * (anim.current.reduced ? 0.3 : 1);
    const r = anim.current.reveal;
    const t = s.clock.elapsedTime;
    // trigger burst once per reveal
    if (r >= 0 && r < 0.2 && lastBurst.current < 0) {
      lastBurst.current = 1;
      for (const d of data) {
        d.p.set((Math.random() - 0.5) * 0.4, 0.2 + (Math.random() - 0.5) * 0.4, 0.2);
        const dir = new THREE.Vector3(Math.random() - 0.5, Math.random() * 0.9 - 0.2, Math.random() - 0.35).normalize();
        d.b.copy(dir).multiplyScalar(3 + Math.random() * 5.5);
      }
    }
    if (r < 0) lastBurst.current = -1;
    const active = r >= 0;
    const damp = Math.exp(-2.2 * dt);
    for (let i = 0; i < data.length; i++) {
      const d = data[i];
      const visible = active || d.ambient;
      d.p.addScaledVector(d.b, dt);
      d.b.multiplyScalar(damp);
      d.p.y -= cfg.fall * d.speed * dt;
      d.p.x += Math.sin(t * 0.9 + d.phase) * cfg.sway * dt;
      if (d.p.y < BOUNDS.yBot) d.p.y = BOUNDS.yTop;
      if (d.p.y > BOUNDS.yTop) d.p.y = BOUNDS.yBot;
      if (d.p.x > BOUNDS.x) d.p.x = -BOUNDS.x;
      if (d.p.x < -BOUNDS.x) d.p.x = BOUNDS.x;
      d.rot.x += d.rv.x * cfg.spin * dt;
      d.rot.y += d.rv.y * cfg.spin * dt;
      d.rot.z += d.rv.z * cfg.spin * dt;
      dummy.position.copy(d.p);
      dummy.rotation.copy(d.rot);
      const tw = kind === 'stars' ? 0.6 + 0.4 * Math.sin(t * 3 + d.phase) : 1;
      dummy.scale.setScalar(visible ? d.size * tw : 0.0001);
      if (kind === 'sparks') dummy.rotation.set(0, 0, d.b.lengthSq() > 0.5 ? Math.atan2(d.b.y, d.b.x) - Math.PI / 2 : Math.sin(t + d.phase) * 0.2);
      dummy.updateMatrix();
      mesh.current.setMatrixAt(i, dummy.matrix);
    }
    mesh.current.instanceMatrix.needsUpdate = true;
  });

  return (
    <instancedMesh ref={mesh} args={[geo, undefined, count]} frustumCulled={false}>
      {cfg.material === 'basic' && (
        <meshBasicMaterial toneMapped={false} transparent opacity={0.95} blending={cfg.additive ? THREE.AdditiveBlending : THREE.NormalBlending} depthWrite={false} />
      )}
      {cfg.material === 'standard' && <meshStandardMaterial side={THREE.DoubleSide} roughness={0.5} metalness={0.25} />}
      {cfg.material === 'glass' && <meshStandardMaterial transparent opacity={0.35} roughness={0.05} metalness={0.6} depthWrite={false} />}
    </instancedMesh>
  );
}
