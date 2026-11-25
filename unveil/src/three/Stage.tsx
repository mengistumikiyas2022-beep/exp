import { Suspense, useMemo, useRef, useState } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { Environment, Lightformer, PerformanceMonitor, Sparkles, Stars } from '@react-three/drei';
import { Bloom, EffectComposer, Vignette } from '@react-three/postprocessing';
import * as THREE from 'three';
import type { Resolved } from '../lib/invite';
import type { Theme } from '../lib/themes';
import type { HeroId } from '../lib/events';
import { lerp, useSealTexture, type Anim, type HeroProps } from './common';
import { Medallion, type Emerge } from './Medallion';
import { Particles } from './Particles';
import { Gift, giftEmerge } from './heroes/Gift';
import { Envelope, envelopeEmerge } from './heroes/Envelope';
import { Cap, capEmerge } from './heroes/Cap';
import { Rocket, rocketEmerge } from './heroes/Rocket';
import { Monolith, monolithEmerge } from './heroes/Monolith';
import { Orb, orbEmerge } from './heroes/Orb';

const HERO: Record<HeroId, [(p: HeroProps) => React.JSX.Element, Emerge]> = {
  gift: [Gift, giftEmerge],
  envelope: [Envelope, envelopeEmerge],
  cap: [Cap, capEmerge],
  rocket: [Rocket, rocketEmerge],
  monolith: [Monolith, monolithEmerge],
  orb: [Orb, orbEmerge],
};

/** Advances the reveal clock before any other frame callback runs. */
function Clock({ anim }: { anim: React.MutableRefObject<Anim> }) {
  useFrame(() => {
    const a = anim.current;
    a.reveal = a.revealAt === null ? -1 : Math.max(0, (performance.now() - a.revealAt) / 1000);
  }, -2);
  return null;
}

/** Camera follows the pointer (or device tilt) and pulls back after the reveal. */
function Rig({ anim, framing }: { anim: React.MutableRefObject<Anim>; framing: 'center' | 'top' }) {
  const { camera, size, pointer } = useThree();
  const look = useMemo(() => new THREE.Vector3(), []);
  useFrame((_, dt) => {
    const portrait = size.width / size.height < 0.85;
    const open = anim.current.reveal >= 0 ? Math.min(1, anim.current.reveal / 1.6) : 0;
    const dist = (portrait ? 8.6 : 6.4) + open * 0.9;
    const k = 1 - Math.exp(-dt * 2.5);
    // While sealed the copy and hold button cover the lower third, so aim the
    // camera below the object to lift it into the free space above.
    const visibleH = 2 * dist * Math.tan(((camera as THREE.PerspectiveCamera).fov * Math.PI) / 360);
    const sealedLift = framing === 'top' ? -0.05 : -0.15;
    const yOff = framing === 'top' ? -0.6 * open : 0;
    camera.position.x = lerp(camera.position.x, pointer.x * 0.9, k);
    camera.position.y = lerp(camera.position.y, 0.25 + pointer.y * 0.5 + open * 0.4, k);
    camera.position.z = lerp(camera.position.z, dist, k);
    look.set(0, lerp(sealedLift * visibleH, 0.5, open) + yOff, 0);
    camera.lookAt(look);
  });
  return null;
}

/** A big inverted sphere with a soft radial glow behind the hero. */
function Backdrop({ theme }: { theme: Theme }) {
  const mat = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        uniforms: { uBg: { value: new THREE.Color(theme.bg) }, uGlow: { value: new THREE.Color(theme.glow) }, uTime: { value: 0 } },
        vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
        fragmentShader: `uniform vec3 uBg; uniform vec3 uGlow; uniform float uTime; varying vec3 vP;
          float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
          void main(){
            float facing = max(0.0, -vP.z);
            float glow = pow(facing, 3.0) * (0.85 + 0.15 * sin(uTime * 0.3 + vP.y * 3.0));
            float horizon = exp(-abs(vP.y + 0.05) * 5.0) * 0.35;
            vec3 c = mix(uBg, uGlow, clamp(glow + horizon * facing, 0.0, 1.0));
            c += (h(gl_FragCoord.xy) - 0.5) / 255.0 * 2.0; // dither against banding
            gl_FragColor = vec4(c, 1.0);
          }`,
      }),
    [theme.bg, theme.glow],
  );
  useFrame((s) => (mat.uniforms.uTime.value = s.clock.elapsedTime));
  return (
    <mesh material={mat} renderOrder={-1}>
      <sphereGeometry args={[40, 32, 16]} />
    </mesh>
  );
}

export interface StageProps {
  r: Resolved;
  anim: React.MutableRefObject<Anim>;
  framing?: 'center' | 'top';
  quality?: 'auto' | 'low';
  className?: string;
}

export default function Stage({ r, anim, framing = 'center', quality = 'auto', className }: StageProps) {
  const { theme } = r;
  const [low, setLow] = useState(
    quality === 'low' || (navigator.hardwareConcurrency ?? 8) <= 4 || ((navigator as { deviceMemory?: number }).deviceMemory ?? 8) <= 3,
  );
  const [dpr, setDpr] = useState(low ? 1 : Math.min(2, window.devicePixelRatio));
  const seal = useSealTexture(r.inv.logo, r.host || r.title, theme);
  const [HeroC, emerge] = HERO[r.hero];
  const light = theme.mode === 'light';
  const envKey = `${theme.primary}${theme.secondary}${theme.accent}${theme.bg}`;
  const failCount = useRef(0);

  return (
    <Canvas
      className={className}
      dpr={dpr}
      camera={{ position: [0, 0.3, 7], fov: 38, near: 0.1, far: 120 }}
      gl={{ antialias: !low, powerPreference: 'high-performance', alpha: false }}
      onCreated={(state) => {
        const { gl } = state;
        if (import.meta.env.DEV) (window as unknown as { __stage: unknown }).__stage = { state, anim };
        gl.toneMapping = THREE.ACESFilmicToneMapping;
        gl.toneMappingExposure = light ? 1.0 : 1.1;
      }}
    >
      <PerformanceMonitor
        onDecline={() => {
          failCount.current++;
          setDpr((d) => Math.max(0.75, d * 0.75));
          if (failCount.current >= 2) setLow(true);
        }}
      />
      <color attach="background" args={[theme.bg]} />
      <fog attach="fog" args={[theme.bg, 9, 28]} />
      <Clock anim={anim} />
      <Rig anim={anim} framing={framing} />
      <Backdrop theme={theme} />
      <ambientLight intensity={light ? 0.9 : 0.35} />
      <directionalLight position={[3, 5, 4]} intensity={light ? 2.2 : 1.8} color="#ffffff" />
      <pointLight position={[-4, 1, 2]} intensity={18} distance={12} color={theme.secondary} />
      <pointLight position={[4, -1, 1]} intensity={14} distance={12} color={theme.accent} />
      <Suspense fallback={null}>
        <Environment key={envKey} resolution={128} frames={1}>
          <color attach="background" args={[light ? '#f3eee6' : '#05040a']} />
          <Lightformer form="rect" intensity={3} position={[0, 5, -2]} scale={[10, 2, 1]} color="#ffffff" />
          <Lightformer form="rect" intensity={4} position={[-5, 1, 1]} rotation-y={Math.PI / 2} scale={[6, 3, 1]} color={theme.secondary} />
          <Lightformer form="rect" intensity={4} position={[5, 0, 1]} rotation-y={-Math.PI / 2} scale={[6, 3, 1]} color={theme.accent} />
          <Lightformer form="ring" intensity={2} position={[0, 0, 6]} scale={3} color="#ffffff" />
        </Environment>
      </Suspense>
      {!light && <Stars radius={30} depth={20} count={low ? 600 : 1800} factor={3} saturation={0} fade speed={0.6} />}
      <Sparkles count={low ? 30 : 70} scale={[7, 4, 4]} size={light ? 3 : 2.4} speed={0.35} color={theme.accent} opacity={0.7} />
      <group position={[0, -0.05, 0]}>
        <HeroC theme={theme} anim={anim} seal={seal} />
        <Medallion theme={theme} anim={anim} seal={seal} emerge={emerge} />
      </group>
      <Particles key={`${r.fx}${envKey}`} kind={r.fx} theme={theme} anim={anim} count={low ? 160 : 420} />
      {!low && (
        <EffectComposer multisampling={0}>
          <Bloom mipmapBlur intensity={light ? 0.35 : 0.85} luminanceThreshold={light ? 0.95 : 0.7} luminanceSmoothing={0.2} />
          <Vignette darkness={light ? 0.25 : 0.55} offset={0.3} />
        </EffectComposer>
      )}
    </Canvas>
  );
}
