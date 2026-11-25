import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { easeInOutCubic, lerp, seg, type HeroProps } from '../common';

export const orbEmerge = { from: [0, 0, 0] as [number, number, number], delay: 0.5 };

const BEAMS = 6;

export function Orb({ theme, anim }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const ball = useRef<THREE.Mesh>(null!);
  const beams = useRef<THREE.Group>(null!);
  const spin = useRef(0);

  useFrame((s, dt) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    spin.current += dt * (0.35 + charge * 5 + (r >= 0 ? 1.1 : 0));
    ball.current.rotation.y = spin.current;
    const rise = easeInOutCubic(seg(r, 0.1, 1.4));
    root.current.position.set(0, lerp(Math.sin(t * 1.1) * 0.08, 2.75, rise), lerp(0, -1.5, rise));
    root.current.scale.setScalar(lerp(1 + charge * 0.12, 0.55, rise));
    beams.current.visible = r >= 0;
    beams.current.rotation.y = t * 0.6;
    beams.current.children.forEach((b, i) => {
      const m = (b as THREE.Mesh).material as THREE.MeshBasicMaterial;
      m.opacity = seg(r, 0.4, 1) * (0.1 + 0.06 * Math.sin(t * 2 + i));
    });
  });

  return (
    <group ref={root}>
      <mesh position={[0, 2.5, 0]}>
        <cylinderGeometry args={[0.01, 0.01, 3.2, 6]} />
        <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.3} />
      </mesh>
      <mesh ref={ball}>
        <icosahedronGeometry args={[0.95, 4]} />
        <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.12} flatShading envMapIntensity={1.6} />
      </mesh>
      <group ref={beams} visible={false}>
        {Array.from({ length: BEAMS }, (_, i) => {
          const a = (i / BEAMS) * Math.PI * 2;
          const col = [theme.primary, theme.secondary, theme.accent][i % 3];
          return (
            <mesh key={i} rotation={[Math.PI / 2 + 0.75, 0, a]} position={[0, 0, 0]}>
              <cylinderGeometry args={[0.02, 0.9, 9, 20, 1, true]} />
              <meshBasicMaterial color={col} transparent opacity={0} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} toneMapped={false} />
            </mesh>
          );
        })}
      </group>
    </group>
  );
}
