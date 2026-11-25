import { useMemo, useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { easeInOutCubic, easeOutCubic, lerp, seg, type HeroProps } from '../common';

export const envelopeEmerge = { from: [0, 0.9, 0.3] as [number, number, number], delay: 1.25 };

const W = 2.2, H = 1.4;

function shape(points: [number, number][]) {
  const s = new THREE.Shape();
  points.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
  s.closePath();
  return new THREE.ShapeGeometry(s);
}

export function Envelope({ theme, anim, seal }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const flap = useRef<THREE.Group>(null!);
  const card = useRef<THREE.Group>(null!);
  const sealRef = useRef<THREE.Group>(null!);

  const pocket = useMemo(() => shape([[-W / 2, -H / 2], [W / 2, -H / 2], [W / 2, H / 2 - 0.12], [0, -0.08], [-W / 2, H / 2 - 0.12]]), []);
  const flapGeo = useMemo(() => shape([[-W / 2, 0], [W / 2, 0], [0, -0.88]]), []);
  const cardColor = '#fffaf1';
  // Paper is tinted toward the theme so the envelope reads against both light
  // and dark backdrops; the flap is a shade darker so its fold is visible.
  const { paper, flapTone, back, foil, flapEdges, pocketEdges } = useMemo(() => {
    const base = new THREE.Color(theme.primary).lerp(new THREE.Color(theme.secondary), theme.mode === 'light' ? 0.22 : 0.12);
    return {
      paper: base.getStyle(),
      flapTone: base.clone().multiplyScalar(0.93).getStyle(),
      back: base.clone().multiplyScalar(0.8).getStyle(),
      foil: theme.metal,
      flapEdges: new THREE.EdgesGeometry(flapGeo),
      pocketEdges: new THREE.EdgesGeometry(pocket),
    };
  }, [theme.primary, theme.secondary, theme.metal, theme.mode, flapGeo, pocket]);

  useFrame((s) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    const shake = charge * charge * 0.05;
    root.current.rotation.set(-0.12 + Math.sin(t * 0.7) * 0.06, Math.sin(t * 0.45) * 0.25, Math.sin(t * 38) * shake);
    // seal pops first
    const sk = seg(r, 0, 0.3);
    sealRef.current.scale.setScalar(Math.max(0.001, (1 + charge * 0.25) * (1 - easeOutCubic(sk))));
    sealRef.current.rotation.z = Math.sin(t * 45) * shake * 2 + sk * 3;
    // flap opens
    flap.current.rotation.x = -Math.PI * 0.94 * easeInOutCubic(seg(r, 0.15, 0.75)) - charge * 0.08;
    // card slides out then forward
    const up = easeOutCubic(seg(r, 0.6, 0.9));
    const fwd = easeInOutCubic(seg(r, 1.2, 0.8));
    card.current.position.set(0, lerp(0, 1.25, up) - fwd * 0.55, lerp(0.035, 0.6, fwd));
    card.current.rotation.x = lerp(0, -0.06, fwd);
    // envelope settles below once the card is out
    const sink = easeInOutCubic(seg(r, 1.4, 1.2));
    root.current.position.y = lerp(Math.sin(t * 1.1) * 0.05, -2.55, sink);
    root.current.scale.setScalar(lerp(1, 0.75, sink));
  });

  return (
    <group ref={root}>
      <mesh>
        <boxGeometry args={[W, H, 0.03]} />
        <meshStandardMaterial color={back} roughness={0.85} />
      </mesh>
      <group ref={card}>
        <mesh>
          <boxGeometry args={[W - 0.2, H - 0.16, 0.015]} />
          <meshStandardMaterial color={cardColor} roughness={0.7} />
        </mesh>
        <mesh position={[0, 0.06, 0.009]}>
          <circleGeometry args={[0.36, 48]} />
          <meshStandardMaterial map={seal} roughness={0.6} />
        </mesh>
        <mesh position={[0, -0.42, 0.009]}>
          <planeGeometry args={[1.1, 0.025]} />
          <meshStandardMaterial color={theme.metal} metalness={0.9} roughness={0.25} />
        </mesh>
      </group>
      <mesh geometry={pocket} position={[0, 0, 0.07]}>
        <meshStandardMaterial color={paper} roughness={0.8} side={THREE.DoubleSide} />
      </mesh>
      <lineSegments geometry={pocketEdges} position={[0, 0, 0.072]}>
        <lineBasicMaterial color={foil} transparent opacity={0.7} />
      </lineSegments>
      <group ref={flap} position={[0, H / 2, 0.08]}>
        <mesh geometry={flapGeo}>
          <meshStandardMaterial color={flapTone} roughness={0.75} side={THREE.FrontSide} />
        </mesh>
        {/* patterned liner on the inside of the flap, seen once it opens */}
        <mesh geometry={flapGeo} position={[0, 0, -0.004]}>
          <meshStandardMaterial color={theme.secondary} roughness={0.5} metalness={0.3} side={THREE.BackSide} />
        </mesh>
        <lineSegments geometry={flapEdges} position={[0, 0, 0.002]}>
          <lineBasicMaterial color={foil} />
        </lineSegments>
        <group ref={sealRef} position={[0, -0.8, 0.04]}>
          <mesh rotation={[Math.PI / 2, 0, 0]}>
            <cylinderGeometry args={[0.24, 0.26, 0.06, 40]} />
            <meshStandardMaterial color={theme.secondary} roughness={0.35} metalness={0.3} />
          </mesh>
          <mesh position={[0, 0, 0.032]}>
            <circleGeometry args={[0.19, 40]} />
            <meshStandardMaterial map={seal} roughness={0.5} />
          </mesh>
        </group>
      </group>
    </group>
  );
}
