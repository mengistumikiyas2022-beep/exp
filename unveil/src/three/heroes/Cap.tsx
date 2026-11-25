import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { easeInOutCubic, lerp, seg, type HeroProps } from '../common';

export const capEmerge = { from: [0, 3.8, -0.5] as [number, number, number], delay: 1.0 };

export function Cap({ theme, anim, seal }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const tassel = useRef<THREE.Group>(null!);

  useFrame((s) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    const toss = seg(r, 0, 1.9);
    const arc = Math.sin(Math.PI * toss);
    const settle = easeInOutCubic(seg(r, 1.6, 1.0));
    const shake = charge * charge * 0.05;
    root.current.position.set(
      Math.sin(t * 43) * shake,
      -charge * 0.25 + arc * 3.6 + Math.sin(t * 1.3) * 0.05 * (1 - toss) - settle * 2.45,
      -arc * 0.6,
    );
    root.current.rotation.set(0.35 + toss * Math.PI * 2 + Math.sin(t * 0.8) * 0.05, t * 0.3 + toss * Math.PI * 5, Math.sin(t * 39) * shake);
    root.current.scale.setScalar(lerp(1, 0.78, settle));
    tassel.current.rotation.z = Math.sin(t * 2.2) * 0.25 + charge * Math.sin(t * 30) * 0.3;
    tassel.current.rotation.x = Math.sin(t * 1.7) * 0.15;
  });

  return (
    <group ref={root}>
      <mesh rotation={[0, Math.PI / 4, 0]} position={[0, 0.03, 0]}>
        <boxGeometry args={[1.85, 0.06, 1.85]} />
        <meshStandardMaterial color={theme.primary} roughness={0.6} />
      </mesh>
      <mesh position={[0, -0.27, 0]}>
        <cylinderGeometry args={[0.62, 0.56, 0.52, 48, 1, true]} />
        <meshStandardMaterial color={theme.primary} roughness={0.7} side={THREE.DoubleSide} />
      </mesh>
      {/* the seal is printed on top of the board */}
      <mesh position={[0, 0.062, 0]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[0.42, 48]} />
        <meshStandardMaterial map={seal} roughness={0.5} />
      </mesh>
      <mesh position={[0, 0.09, 0]}>
        <cylinderGeometry args={[0.06, 0.06, 0.05, 20]} />
        <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.25} />
      </mesh>
      <group ref={tassel} position={[0, 0.1, 0]}>
        <mesh position={[0.6, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.012, 0.012, 1.2, 6]} />
          <meshStandardMaterial color={theme.metal} metalness={0.8} roughness={0.3} />
        </mesh>
        <mesh position={[1.2, -0.3, 0]}>
          <cylinderGeometry args={[0.012, 0.012, 0.6, 6]} />
          <meshStandardMaterial color={theme.metal} metalness={0.8} roughness={0.3} />
        </mesh>
        <mesh position={[1.2, -0.68, 0]}>
          <coneGeometry args={[0.09, 0.32, 16]} />
          <meshStandardMaterial color={theme.metal} metalness={0.8} roughness={0.35} />
        </mesh>
      </group>
    </group>
  );
}
