import React, {useEffect, useMemo, useRef} from "react";
import * as THREE from "three";

export interface WebGLStageProps {
  width: number;
  height: number;
  normTime: number;
  spotXs: number[];
  showCones?: boolean;
  showDust?: boolean;
  showPlinths?: boolean;
  plinthY?: number;
  goldHex?: string;
}

const CONE_VERT = `
varying vec2 vUv;
varying vec3 vNormalView;
varying vec3 vPosView;
void main() {
  vUv = uv;
  vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
  vPosView = mvPos.xyz;
  vNormalView = normalize(normalMatrix * normal);
  gl_Position = projectionMatrix * mvPos;
}`;

const CONE_FRAG = `
uniform vec3 uColor;
uniform float uIntensity;
varying vec2 vUv;
varying vec3 vNormalView;
varying vec3 vPosView;
void main() {
  vec3 viewDir = normalize(-vPosView);
  float edge = pow(abs(dot(vNormalView, viewDir)), 1.65);
  float vertical = smoothstep(0.0, 0.88, vUv.y) * smoothstep(1.0, 0.72, vUv.y);
  float alpha = edge * vertical * uIntensity;
  gl_FragColor = vec4(uColor, alpha);
}`;

function buildDustPoints(count: number, goldHex: string): {points: THREE.Points; seeds: Float32Array} {
  const pos = new Float32Array(count * 3);
  const seeds = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    const t = i * 1.6180339;
    pos[i * 3] = ((Math.sin(t * 7.13) + 1) * 0.5 - 0.5) * 11.5;
    pos[i * 3 + 1] = ((Math.cos(t * 5.29) + 1) * 0.5 - 0.5) * 6.0;
    pos[i * 3 + 2] = Math.sin(t * 3.71) * 2.0;
    seeds[i * 3] = t;
    seeds[i * 3 + 1] = 0.25 + (i % 5) * 0.08;
    seeds[i * 3 + 2] = 0.4 + (i % 7) * 0.1;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({color: goldHex, size: 0.045, transparent: true, opacity: 0.48, blending: THREE.AdditiveBlending, depthWrite: false});
  return {points: new THREE.Points(geo, mat), seeds};
}

function addPlinthMesh(scene: THREE.Scene, xWorld: number, yWorld: number, goldHex: string): THREE.Group {
  const group = new THREE.Group();
  const body = new THREE.Mesh(
    new THREE.BoxGeometry(2.35, 1.05, 1.45),
    new THREE.MeshStandardMaterial({color: 0x26221d, roughness: 0.72, metalness: 0.18}),
  );
  const trim = new THREE.Mesh(
    new THREE.BoxGeometry(2.39, 0.032, 1.49),
    new THREE.MeshStandardMaterial({color: goldHex, roughness: 0.35, metalness: 0.75}),
  );
  trim.position.y = 0.525;
  const topSlab = new THREE.Mesh(
    new THREE.BoxGeometry(2.42, 0.065, 1.52),
    new THREE.MeshStandardMaterial({color: 0x1b1916, roughness: 0.6, metalness: 0.2}),
  );
  topSlab.position.y = 0.565;
  group.add(body, trim, topSlab);
  group.position.set(xWorld, yWorld - 0.57, 0);
  scene.add(group);
  return group;
}

function addConeBeam(scene: THREE.Scene, xWorld: number, goldHex: string): THREE.Mesh {
  const geo = new THREE.ConeGeometry(2.4, 7.6, 36, 1, true);
  const mat = new THREE.ShaderMaterial({
    vertexShader: CONE_VERT, fragmentShader: CONE_FRAG,
    uniforms: {uColor: {value: new THREE.Color(goldHex)}, uIntensity: {value: 0.17}},
    transparent: true, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false,
  });
  const cone = new THREE.Mesh(geo, mat);
  cone.position.set(xWorld, 1.25, -0.35);
  scene.add(cone);
  return cone;
}

function initSceneObjects(width: number, height: number, props: WebGLStageProps) {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(34, width / Math.max(1, height), 0.1, 50);
  camera.position.set(0, 0.35, 10.2);
  scene.add(new THREE.AmbientLight(0xf3ead8, 0.45));
  const key = new THREE.DirectionalLight(0xffe4b5, 2.2);
  key.position.set(1.5, 6.0, 4.5);
  scene.add(key);

  const gold = props.goldHex || "#C5A059";
  const worldSpanX = 10.6;
  const cones = props.showCones !== false ? props.spotXs.map((nx) => addConeBeam(scene, (nx - 0.5) * worldSpanX, gold)) : [];
  const plinths = props.showPlinths ? props.spotXs.map((nx) => addPlinthMesh(scene, (nx - 0.5) * worldSpanX, props.plinthY ?? -1.05, gold)) : [];
  const dust = props.showDust !== false ? buildDustPoints(55, gold) : null;
  if (dust) scene.add(dust.points);
  return {scene, camera, cones, plinths, dust};
}

function updateFramePose(objs: ReturnType<typeof initSceneObjects>, normTime: number): void {
  objs.camera.position.x = Math.sin(normTime * Math.PI * 0.65) * 0.22;
  objs.camera.position.y = 0.35 + normTime * 0.08;
  objs.camera.lookAt(0, -0.1, 0);
  if (objs.dust) {
    const posAttr = objs.dust.points.geometry.getAttribute("position") as THREE.BufferAttribute;
    const seeds = objs.dust.seeds;
    for (let i = 0; i < posAttr.count; i++) {
      const s = seeds[i * 3];
      const baseY = ((Math.cos(s * 5.29) + 1) * 0.5 - 0.5) * 6.0;
      posAttr.setY(i, baseY + Math.sin(normTime * 4.5 + s) * 0.22);
    }
    posAttr.needsUpdate = true;
  }
}

export const MuseumWebGLStage: React.FC<WebGLStageProps> = (props) => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const spotKey = useMemo(() => props.spotXs.join(","), [props.spotXs]);
  const stateRef = useRef<{renderer: THREE.WebGLRenderer; objs: ReturnType<typeof initSceneObjects>} | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    let renderer: THREE.WebGLRenderer;
    try {
      renderer = new THREE.WebGLRenderer({canvas, alpha: true, antialias: true, preserveDrawingBuffer: true});
    } catch {
      return;
    }
    renderer.setSize(props.width, props.height, false);
    const objs = initSceneObjects(props.width, props.height, props);
    stateRef.current = {renderer, objs};
    updateFramePose(objs, props.normTime);
    renderer.render(objs.scene, objs.camera);
    return () => {
      renderer.dispose();
      stateRef.current = null;
    };
  }, [props.width, props.height, spotKey, props.showCones, props.showDust, props.showPlinths, props.plinthY, props.goldHex]);

  useEffect(() => {
    const cur = stateRef.current;
    if (!cur) return;
    updateFramePose(cur.objs, props.normTime);
    cur.renderer.render(cur.objs.scene, cur.objs.camera);
  }, [props.normTime]);

  return <canvas ref={canvasRef} width={props.width} height={props.height} style={{position: "absolute", inset: 0, width: "100%", height: "100%", pointerEvents: "none"}} />;
};

export const MetallicSpecularSweep: React.FC<{normTime: number; maskUrl?: string}> = ({normTime, maskUrl}) => {
  const sweepX = -40 + normTime * 180;
  const maskCss: React.CSSProperties = maskUrl ? {
    WebkitMaskImage: `url("${maskUrl}")`, maskImage: `url("${maskUrl}")`,
    WebkitMaskSize: "contain", maskSize: "contain",
    WebkitMaskRepeat: "no-repeat", maskRepeat: "no-repeat",
    WebkitMaskPosition: "center", maskPosition: "center",
  } : {};
  return (
    <div style={{position: "absolute", inset: 0, overflow: "hidden", pointerEvents: "none", mixBlendMode: "screen", ...maskCss}}>
      <div style={{
        position: "absolute", top: "-20%", bottom: "-20%", left: `${sweepX}%`, width: "28%",
        background: "linear-gradient(108deg, transparent 0%, rgba(232,223,201,0.08) 35%, rgba(240,214,150,0.28) 50%, rgba(232,223,201,0.08) 65%, transparent 100%)",
        transform: "skewX(-18deg)",
      }} />
    </div>
  );
};
