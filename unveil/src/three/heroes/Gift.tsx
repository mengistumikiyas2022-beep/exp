import { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { RoundedBox } from '@react-three/drei';
import * as THREE from 'three';
import { easeInOutCubic, easeOutCubic, lerp, seg, type HeroProps } from '../common';

export const giftEmerge = { from: [0, 0.4, 0] as [number, number, number], delay: 0.45 };

export function Gift({ theme, anim, seal }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const lid = useRef<THREE.Group>(null!);
  const beam = useRef<THREE.Group>(null!);
  const beamMat = useRef<THREE.MeshBasicMaterial>(null!);
  const light = useRef<THREE.PointLight>(null!);

  useFrame((s) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    const shake = charge * charge * 0.07;
    root.current.rotation.set(Math.sin(t * 37) * shake * 0.5, t * 0.25 + Math.sin(t * 0.5) * 0.3, Math.sin(t * 41) * shake);
    const lidK = easeOutCubic(seg(r, 0, 1.1));
    lid.current.position.set(lidK * 1.6, 0.68 + charge * 0.06 + Math.sin(t * 50) * shake * 0.4 + lidK * 3.4, lidK * 0.8);
    lid.current.rotation.set(-lidK * 1.2, 0, -lidK * 1.9);
    const sink = easeInOutCubic(seg(r, 0.6, 1.4));
    root.current.position.y = lerp(Math.sin(t * 1.2) * 0.06, -2.45, sink);
    root.current.scale.setScalar(lerp(1, 0.78, sink));
    const b = seg(r, 0.05, 0.4);
    beam.current.visible = r >= 0;
    beam.current.scale.set(1, Math.max(0.01, b), 1);
    beamMat.current.opacity = (theme.mode === 'light' ? 0.12 : 0.35) * b * (1 - seg(r, 1.4, 1.5));
    light.current.intensity = charge * 6 + (r >= 0 ? 14 * (1 - seg(r, 0.3, 2)) : 0);
  });

  const ribbon = <meshStandardMaterial color={theme.secondary} metalness={0.55} roughness={0.28} />;
  return (
    <group ref={root}>
      <RoundedBox args={[1.3, 1.1, 1.3]} radius={0.05} smoothness={3}>
        <meshStandardMaterial color={theme.primary} roughness={0.45} metalness={0.1} />
      </RoundedBox>
      <mesh>
        <boxGeometry args={[0.24, 1.115, 1.315]} />
        {ribbon}
      </mesh>
      <mesh>
        <boxGeometry args={[1.315, 1.115, 0.24]} />
        {ribbon}
      </mesh>
      {/* gift tag carries the seal */}
      <mesh position={[0.42, -0.18, 0.66]} rotation={[0, 0, -0.18]}>
        <circleGeometry args={[0.2, 40]} />
        <meshStandardMaterial map={seal} roughness={0.5} />
      </mesh>
      <group ref={lid} position={[0, 0.68, 0]}>
        <RoundedBox args={[1.42, 0.26, 1.42]} radius={0.05} smoothness={3}>
          <meshStandardMaterial color={theme.primary} roughness={0.45} metalness={0.1} />
        </RoundedBox>
        <mesh>
          <boxGeometry args={[0.25, 0.27, 1.43]} />
          {ribbon}
        </mesh>
        <mesh>
          <boxGeometry args={[1.43, 0.27, 0.25]} />
          {ribbon}
        </mesh>
        {[-1, 1].map((sd) => (
          <mesh key={sd} position={[sd * 0.2, 0.28, 0]} rotation={[Math.PI / 2, sd * 0.5, 0]} scale={[1.5, 1, 0.9]}>
            <torusGeometry args={[0.15, 0.06, 14, 32]} />
            {ribbon}
          </mesh>
        ))}
        <mesh position={[0, 0.2, 0]}>
          <sphereGeometry args={[0.1, 20, 16]} />
          {ribbon}
        </mesh>
      </group>
      <group ref={beam} position={[0, 0.55, 0]} visible={false}>
        <mesh position={[0, 2.5, 0]}>
          <cylinderGeometry args={[1.5, 0.55, 5, 40, 1, true]} />
          <meshBasicMaterial ref={beamMat} color={theme.accent} transparent opacity={0} blending={theme.mode === 'light' ? THREE.NormalBlending : THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} toneMapped={false} />
        </mesh>
      </group>
      <pointLight ref={light} position={[0, 0.8, 0]} color={theme.accent} intensity={0} distance={6} />
    </group>
  );
}
