import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Edges } from '@react-three/drei';
import * as THREE from 'three';
import { easeInOutCubic, lerp, seg, type HeroProps } from '../common';

export const monolithEmerge = { from: [0, 0, -0.2] as [number, number, number], delay: 0.55 };

export function Monolith({ theme, anim }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const left = useRef<THREE.Group>(null!);
  const right = useRef<THREE.Group>(null!);
  const seam = useRef<THREE.Mesh>(null!);
  const seamMat = useRef<THREE.MeshBasicMaterial>(null!);
  const light = useRef<THREE.PointLight>(null!);

  useFrame((s) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    const open = easeInOutCubic(seg(r, 0, 1.3));
    const shake = charge * charge * 0.02;
    root.current.rotation.y = Math.sin(t * 0.35) * 0.35 * (1 - open);
    root.current.position.set(Math.sin(t * 51) * shake, Math.sin(t * 0.9) * 0.05, 0);
    left.current.position.x = -0.31 - open * 1.9 - charge * 0.03;
    right.current.position.x = 0.31 + open * 1.9 + charge * 0.03;
    left.current.rotation.y = open * 0.55;
    right.current.rotation.y = -open * 0.55;
    left.current.position.z = right.current.position.z = -open * 1.2;
    const flash = seg(r, 0, 0.5);
    seam.current.scale.set(1 + charge * 3 + flash * 60, 1, 1);
    seamMat.current.opacity = Math.min(1, 0.25 + charge * 0.75) * (1 - seg(r, 0.4, 1.2));
    light.current.intensity = charge * 5 + (r >= 0 ? 12 * (1 - seg(r, 0.2, 2)) : 0);
    root.current.scale.setScalar(lerp(1, 1.05, open));
  });

  const glass = (
    <meshStandardMaterial color={theme.primary} metalness={0.85} roughness={0.14} envMapIntensity={2.6} emissive={theme.glow} emissiveIntensity={0.35} />
  );
  return (
    <group ref={root}>
      <group ref={left} position={[-0.31, 0, 0]}>
        <mesh>
          <boxGeometry args={[0.6, 2.7, 0.42]} />
          {glass}
          <Edges color={theme.secondary} threshold={15} />
        </mesh>
      </group>
      <group ref={right} position={[0.31, 0, 0]}>
        <mesh>
          <boxGeometry args={[0.6, 2.7, 0.42]} />
          {glass}
          <Edges color={theme.secondary} threshold={15} />
        </mesh>
      </group>
      <mesh ref={seam} position={[0, 0, 0.05]}>
        <planeGeometry args={[0.025, 2.7]} />
        <meshBasicMaterial ref={seamMat} color={theme.secondary} transparent opacity={0.3} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
      </mesh>
      <pointLight ref={light} position={[0, 0, 0.8]} color={theme.secondary} intensity={0} distance={7} />
    </group>
  );
}
