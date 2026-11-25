import { useMemo, useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';
import { clamp, seg, type HeroProps } from '../common';

export const rocketEmerge = { from: [0, -2.4, 0] as [number, number, number], delay: 1.5 };

export function Rocket({ theme, anim, seal }: HeroProps) {
  const root = useRef<THREE.Group>(null!);
  const flame = useRef<THREE.Group>(null!);
  const light = useRef<THREE.PointLight>(null!);

  const body = useMemo(() => {
    const pts = [
      [0, -1.0], [0.3, -1.0], [0.4, -0.7], [0.45, -0.2], [0.45, 0.3], [0.4, 0.7], [0.28, 1.05], [0.12, 1.3], [0, 1.38],
    ].map(([x, y]) => new THREE.Vector2(x, y));
    return new THREE.LatheGeometry(pts, 56);
  }, []);
  const fin = useMemo(() => {
    const s = new THREE.Shape();
    s.moveTo(0, 0);
    s.lineTo(0.42, -0.35);
    s.lineTo(0.42, -0.7);
    s.lineTo(0, -0.45);
    s.closePath();
    return new THREE.ExtrudeGeometry(s, { depth: 0.04, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 });
  }, []);

  useFrame((s) => {
    const { charge, reveal: r } = anim.current;
    const t = s.clock.elapsedTime;
    const shake = charge * charge * 0.035 + (r >= 0 ? 0.03 * (1 - seg(r, 0, 0.8)) : 0);
    const launchT = Math.max(0, r - 0.25);
    const y = r >= 0 ? 0.5 * 7 * launchT * launchT : 0;
    root.current.position.set(Math.sin(t * 47) * shake, -0.1 + y + Math.sin(t * 1.2) * 0.04, 0);
    root.current.rotation.set(0, t * 0.35, Math.sin(t * 53) * shake);
    root.current.visible = y < 12;
    const power = r >= 0 ? 1.6 : clamp(charge * 1.1);
    const flick = 0.85 + Math.sin(t * 60) * 0.08 + Math.sin(t * 23) * 0.07;
    flame.current.scale.set(0.5 + power * 0.5, Math.max(0.001, power * flick * 1.2), 0.5 + power * 0.5);
    light.current.intensity = power * 8 * flick;
  });

  const metal = <meshStandardMaterial color={theme.metal} metalness={1} roughness={0.25} />;
  return (
    <group ref={root} scale={0.82}>
      <mesh geometry={body}>
        <meshStandardMaterial color={theme.primary} metalness={0.35} roughness={0.32} />
      </mesh>
      <mesh position={[0, 0.78, 0]}>
        <cylinderGeometry args={[0.395, 0.4, 0.12, 56]} />
        <meshStandardMaterial color={theme.secondary} metalness={0.4} roughness={0.35} />
      </mesh>
      {/* porthole with the seal behind glass */}
      <group position={[0, 0.2, 0.43]}>
        <mesh>
          <torusGeometry args={[0.2, 0.04, 16, 40]} />
          {metal}
        </mesh>
        <mesh position={[0, 0, -0.005]}>
          <circleGeometry args={[0.2, 40]} />
          <meshStandardMaterial map={seal} roughness={0.25} metalness={0.1} />
        </mesh>
      </group>
      {[0, 1, 2].map((i) => (
        <group key={i} rotation={[0, (i * Math.PI * 2) / 3 + Math.PI / 3, 0]}>
          <mesh geometry={fin} position={[0.38, -0.35, -0.02]}>
            <meshStandardMaterial color={theme.secondary} metalness={0.4} roughness={0.35} />
          </mesh>
        </group>
      ))}
      <mesh position={[0, -1.08, 0]}>
        <cylinderGeometry args={[0.22, 0.3, 0.18, 32, 1, true]} />
        {metal}
      </mesh>
      <group ref={flame} position={[0, -1.17, 0]}>
        <mesh position={[0, -0.6, 0]} rotation={[Math.PI, 0, 0]}>
          <coneGeometry args={[0.28, 1.2, 24, 1, true]} />
          <meshBasicMaterial color={theme.secondary} transparent opacity={0.85} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
        </mesh>
        <mesh position={[0, -0.35, 0]} rotation={[Math.PI, 0, 0]}>
          <coneGeometry args={[0.14, 0.7, 20, 1, true]} />
          <meshBasicMaterial color="#fff6d8" transparent opacity={0.95} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
        </mesh>
      </group>
      <pointLight ref={light} position={[0, -1.6, 0.4]} color={theme.secondary} intensity={0} distance={7} />
    </group>
  );
}
