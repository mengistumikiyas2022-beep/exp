import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { easeOutBack, lerp, seg, type HeroProps } from './common';

/** Where the medallion emerges from, and when, for each hero. */
export interface Emerge {
  from: [number, number, number];
  delay: number;
}

/**
 * The host's logo as a minted coin. It emerges from the opened object and
 * settles above the title, turning slowly so the metal rim catches the light.
 */
export function Medallion({ theme, anim, seal, emerge }: HeroProps & { emerge: Emerge }) {
  const g = useRef<THREE.Group>(null!);
  useFrame((s) => {
    const r = anim.current.reveal;
    const k = seg(r, emerge.delay, 1.3);
    const e = easeOutBack(k);
    const t = s.clock.elapsedTime;
    g.current.visible = k > 0;
    g.current.position.set(
      lerp(emerge.from[0], 0, e),
      lerp(emerge.from[1], 1.05, e) + Math.sin(t * 1.1) * 0.05 * k,
      lerp(emerge.from[2], 0.4, e),
    );
    g.current.scale.setScalar(Math.max(0.001, lerp(0.15, 1, e)));
    g.current.rotation.y = (1 - k) * Math.PI * 4 + Math.sin(t * 0.6) * 0.35;
    g.current.rotation.x = Math.sin(t * 0.8) * 0.06;
  });
  return (
    <group ref={g} visible={false}>
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.62, 0.62, 0.09, 72]} />
        <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.22} />
      </mesh>
      <mesh>
        <torusGeometry args={[0.6, 0.035, 16, 72]} />
        <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.15} />
      </mesh>
      <mesh position={[0, 0, 0.047]}>
        <circleGeometry args={[0.55, 64]} />
        <meshStandardMaterial map={seal} roughness={0.45} metalness={0.05} />
      </mesh>
      <mesh position={[0, 0, -0.047]} rotation={[0, Math.PI, 0]}>
        <circleGeometry args={[0.55, 64]} />
        <meshStandardMaterial map={seal} roughness={0.45} metalness={0.05} />
      </mesh>
    </group>
  );
}
