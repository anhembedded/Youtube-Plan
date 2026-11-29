import React, {useMemo} from "react";
import {AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig} from "remotion";
import {clamp01, easeInOutCubic, smoothStep} from "../core/Animation";
import {BridgeInputProps, VillageMotionSpikeProps, validateBridgeInput} from "../core/schema";

export const VILLAGE_MOTION_SPIKE_VERSION = "1.0.0";

function assetUrl(baseUrl: string, name: string): string {
  return `${baseUrl}/assets/${encodeURIComponent(name)}`;
}

function seededRand(seed: number): number {
  const x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
}

const GroundShadow: React.FC<{cx: number; cy: number; rx: number; ry: number; opacity: number}> = ({
  cx, cy, rx, ry, opacity,
}) => (
  <div
    style={{
      position: "absolute",
      left: cx - rx,
      top: cy - ry,
      width: rx * 2,
      height: ry * 2,
      borderRadius: "50%",
      background: `radial-gradient(ellipse at center, rgba(37, 40, 32, ${opacity.toFixed(3)}) 0%, rgba(37, 40, 32, 0) 72%)`,
      pointerEvents: "none",
    }}
  />
);

const SmokeEmitter: React.FC<{
  src: string; originX: number; originY: number; tSec: number; scale: number; visibility: number;
}> = ({src, originX, originY, tSec, scale, visibility}) => {
  const puffs = [0, 1, 2, 3, 4];
  const cycle = 4.6;
  return (
    <>
      {puffs.map((i) => {
        const phase = ((tSec + i * (cycle / puffs.length)) % cycle) / cycle;
        const driftX = (seededRand(i + 11) - 0.25) * 32 * phase + Math.sin(phase * Math.PI * 2 + i) * 7;
        const riseY = -125 * phase;
        const sc = (0.16 + 0.17 * phase) * scale;
        const op = Math.sin(phase * Math.PI) * 0.72 * visibility;
        return (
          <Img
            key={i}
            src={src}
            style={{
              position: "absolute",
              left: (originX + driftX) * scale,
              top: (originY + riseY) * scale,
              width: 265 * sc,
              height: 646 * sc,
              transform: `translate(-50%, -88%) rotate(${(Math.sin(phase * 4 + i) * 4).toFixed(2)}deg)`,
              opacity: op,
              pointerEvents: "none",
            }}
          />
        );
      })}
    </>
  );
};

const DustTrail: React.FC<{
  src: string; rearWheelX: number; groundY: number; tSec: number; scale: number; active: number;
}> = ({src, rearWheelX, groundY, tSec, scale, active}) => {
  if (active <= 0.01) return null;
  const puffs = [0, 1, 2];
  const cycle = 1.6;
  return (
    <>
      {puffs.map((i) => {
        const phase = ((tSec + i * (cycle / puffs.length)) % cycle) / cycle;
        const x = rearWheelX + 26 + phase * 95;
        const y = groundY - 8 - phase * 18;
        const sc = (0.14 + 0.16 * phase) * scale;
        const op = Math.sin(phase * Math.PI) * 0.65 * active;
        return (
          <Img
            key={i}
            src={src}
            style={{
              position: "absolute",
              left: x * scale,
              top: y * scale,
              width: 759 * sc,
              height: 247 * sc,
              transform: "translate(-25%, -80%)",
              opacity: op,
              pointerEvents: "none",
            }}
          />
        );
      })}
    </>
  );
};

export const VillageMotionSpike: React.FC<BridgeInputProps<VillageMotionSpikeProps>> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput<VillageMotionSpikeProps>(rawInput), [rawInput]);
  const {width, fps} = useVideoConfig();
  const frame = useCurrentFrame();
  const scale = width / 1920;
  const props = input.props;
  const t = (props.segmentOffsetSec || 0) + frame / fps;

  // 1. CameraRig: deliberate slow establishing push (0-8s), lateral drift (8-20s), evening hold (20-30s)
  const camZoom =
    t <= 8
      ? interpolate(t, [0, 8], [1.0, 1.055])
      : t <= 20
        ? interpolate(t, [8, 20], [1.055, 1.03])
        : interpolate(t, [20, 30], [1.03, 1.07]);
  const camPanX =
    t <= 8
      ? interpolate(easeInOutCubic(t / 8), [0, 1], [18, -14])
      : t <= 20
        ? interpolate(easeInOutCubic((t - 8) / 12), [0, 1], [-14, 16])
        : interpolate(easeInOutCubic((t - 20) / 10), [0, 1], [16, -6]);
  const camPanY = interpolate(t, [0, 30], [6, -10]);

  // 2. WindMotion: multi-harmonic breeze on palm & foreground
  const windDeg = Math.sin(t * 1.35) * 1.45 + Math.sin(t * 2.8 + 0.7) * 0.45;
  const fgWindX = Math.sin(t * 1.6 + 0.3) * 5.5;

  // 3. ColorGrade & Dusk Transition (20-30s)
  const duskFactor = smoothStep(clamp01((t - 19.2) / 5.8));
  const bgBrightness = 1.0 - duskFactor * 0.44;
  const bgSaturate = 1.0 - duskFactor * 0.22;
  const skyDuskOpacity = duskFactor * 0.84;

  // 4. WalkCycle (7.5s -> 19.5s along dirt road diagonal, facing RIGHT with perspective scale & anti-slip steps)
  const walkU = clamp01((t - 7.5) / 12.0);
  const walkVisible = t >= 7.2 && t <= 20.5 ? smoothStep(clamp01((t - 7.2) / 0.6)) * (1 - smoothStep(clamp01((t - 19.6) / 0.8))) : 0;
  const walkX = interpolate(walkU, [0, 1], [1185, 1510]);
  const walkY = interpolate(walkU, [0, 1], [678, 955]);
  const walkScale = interpolate(walkU, [0, 1], [0.35, 0.78]);
  // 1 cycle = 4 discrete poses (~0.78s full cycle -> ~5.1 px stride match along path)
  const stepPeriod = 0.82;
  const stepPhase = (t % stepPeriod) / stepPeriod;
  const activeWalkIdx = Math.floor(stepPhase * 4) % 4;
  const hipBobPx = activeWalkIdx === 1 || activeWalkIdx === 3 ? -4.5 * walkScale : 0;

  // 5. VehicleMotion (10.0s -> 19.2s: Jeep drives diagonally forward-left strictly along dirt lane behind walker)
  const jeepU = clamp01((t - 10.0) / 9.2);
  const jeepVisible = t >= 9.7 && t <= 19.6 ? smoothStep(clamp01((t - 9.7) / 0.5)) * (1 - smoothStep(clamp01((t - 19.0) / 0.6))) : 0;
  const jeepScale = interpolate(jeepU, [0, 1], [0.22, 0.295]);
  const jeepX = interpolate(jeepU, [0, 1], [1375, 1085]);
  const jeepY = interpolate(jeepU, [0, 1], [542, 658]) + Math.sin(t * 16.0) * 0.7;
  const [cw, ch] = props.jeepChassisSize;
  const [fx, fy] = props.frontWheelAnchor;
  const [rx, ry] = props.rearWheelAnchor;
  const wheelScale = jeepScale * props.wheelScaleVsIsolated;
  const wheelCircumPx = Math.max(40, 235 * wheelScale * Math.PI);
  const jeepTravelPx = Math.hypot(1375 - jeepX, jeepY - 542);
  const wheelSpinDeg = -(jeepTravelPx / wheelCircumPx) * 360;

  // 6. Oil Lamp DynamicLighting (20.6s -> 30.0s seated cleanly on left stilt-hut veranda deck)
  const lampOn = smoothStep(clamp01((t - 20.6) / 1.4));
  const flicker = 1.0 + Math.sin(frame * 0.48) * 0.08 + Math.cos(frame * 1.17) * 0.05;
  const lampX = 274;
  const lampY = 582;

  const a = props.assets;
  const sceneFilter = `brightness(${bgBrightness.toFixed(3)}) saturate(${bgSaturate.toFixed(3)})`;

  return (
    <AbsoluteFill style={{backgroundColor: "#252820", overflow: "hidden"}}>
      {/* World camera container */}
      <AbsoluteFill
        style={{
          transform: `translate(${(camPanX * scale).toFixed(2)}px, ${(camPanY * scale).toFixed(2)}px) scale(${camZoom.toFixed(4)})`,
          transformOrigin: "50% 54%",
        }}
      >
        {/* Layer 0: Base Day Village */}
        <AbsoluteFill style={{filter: sceneFilter}}>
          <Img
            src={assetUrl(input.assetBaseUrl, a.bgVillage)}
            style={{width: "100%", height: "100%", objectFit: "cover"}}
          />
        </AbsoluteFill>

        {/* Layer 1: Twilight Sky Gradient Blend (20-30s) */}
        {skyDuskOpacity > 0.01 && (
          <AbsoluteFill
            style={{
              opacity: skyDuskOpacity,
              transform: `translate(${(-camPanX * 0.35 * scale).toFixed(2)}px, 0px)`,
              WebkitMaskImage: "linear-gradient(to bottom, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.68) 34%, rgba(0,0,0,0) 56%)",
              maskImage: "linear-gradient(to bottom, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.68) 34%, rgba(0,0,0,0) 56%)",
            }}
          >
            <Img src={assetUrl(input.assetBaseUrl, a.skyDusk)} style={{width: "100%", height: "100%", objectFit: "cover"}} />
          </AbsoluteFill>
        )}

        {/* Layer 2: Midground Stilt Huts + Chimney Smoke */}
        <div style={{position: "absolute", inset: 0, filter: sceneFilter, transform: `translateX(${(-camPanX * 0.25 * scale).toFixed(2)}px)`}}>
          <SmokeEmitter
            src={assetUrl(input.assetBaseUrl, a.smokePlume)}
            originX={442}
            originY={485}
            tSec={t}
            scale={scale}
            visibility={1 - duskFactor * 0.45}
          />
          <Img
            src={assetUrl(input.assetBaseUrl, a.stiltHuts)}
            style={{
              position: "absolute",
              left: 148 * scale,
              top: 472 * scale,
              width: 390 * scale,
              height: "auto",
            }}
          />
          {/* Porch Oil Lamp anchored directly inside Layer 2 stilt-huts parallax plane */}
          {lampOn > 0.01 && (
            <>
              <div
                style={{
                  position: "absolute",
                  left: (lampX - 240) * scale,
                  top: (lampY - 260) * scale,
                  width: 480 * scale,
                  height: 480 * scale,
                  borderRadius: "50%",
                  opacity: lampOn * 0.85 * flicker,
                  mixBlendMode: "screen",
                  background:
                    "radial-gradient(circle, rgba(255, 200, 110, 0.82) 0%, rgba(224, 130, 58, 0.38) 38%, rgba(163, 87, 64, 0) 72%)",
                  pointerEvents: "none",
                }}
              />
              <Img
                src={assetUrl(input.assetBaseUrl, a.oilLamp)}
                style={{
                  position: "absolute",
                  left: lampX * scale,
                  top: lampY * scale,
                  width: 19 * scale,
                  height: "auto",
                  transform: "translate(-50%, -100%)",
                  opacity: lampOn,
                }}
              />
            </>
          )}
        </div>

        {/* Layer 3: Driving Military Jeep (Chassis + Independent Spinning Wheels + Dust) */}
        {jeepVisible > 0.01 && (
          <div style={{position: "absolute", inset: 0, opacity: jeepVisible, filter: sceneFilter}}>
            <GroundShadow
              cx={(jeepX + cw * jeepScale * 0.48) * scale}
              cy={(jeepY + (fy + 42) * jeepScale) * scale}
              rx={158 * (jeepScale / 0.34) * scale}
              ry={15 * (jeepScale / 0.34) * scale}
              opacity={0.44}
            />
            <DustTrail
              src={assetUrl(input.assetBaseUrl, a.dustPuff)}
              rearWheelX={jeepX + rx * jeepScale}
              groundY={jeepY + (ry + 36) * jeepScale}
              tSec={t}
              scale={scale}
              active={jeepVisible}
            />
            <Img
              src={assetUrl(input.assetBaseUrl, a.jeepChassis)}
              style={{
                position: "absolute",
                left: jeepX * scale,
                top: jeepY * scale,
                width: cw * jeepScale * scale,
                height: ch * jeepScale * scale,
              }}
            />
            {[
              {key: "front", ax: fx, ay: fy},
              {key: "rear", ax: rx, ay: ry},
            ].map((wSpec) => (
              <Img
                key={wSpec.key}
                src={assetUrl(input.assetBaseUrl, a.jeepWheel)}
                style={{
                  position: "absolute",
                  left: (jeepX + wSpec.ax * jeepScale) * scale,
                  top: (jeepY + wSpec.ay * jeepScale) * scale,
                  width: 235 * wheelScale * scale,
                  height: 235 * wheelScale * scale,
                  transform: `translate(-50%, -50%) rotate(${wheelSpinDeg.toFixed(2)}deg)`,
                }}
              />
            ))}
          </div>
        )}

        {/* Layer 4: Coconut Palm with WindMotion */}
        <Img
          src={assetUrl(input.assetBaseUrl, a.coconutPalm)}
          style={{
            position: "absolute",
            left: 1320 * scale,
            top: 120 * scale,
            width: 475 * scale,
            height: "auto",
            filter: sceneFilter,
            transform: `rotate(${windDeg.toFixed(2)}deg)`,
            transformOrigin: "37% 99%",
          }}
        />

        {/* Layer 5: Woman WalkCycle (Anti-slip contact poses + ground shadow) */}
        {walkVisible > 0.01 && (
          <div style={{position: "absolute", inset: 0, opacity: walkVisible, filter: sceneFilter}}>
            <GroundShadow
              cx={walkX * scale}
              cy={(walkY - 4) * scale}
              rx={52 * (walkScale / 0.74) * scale}
              ry={12 * (walkScale / 0.74) * scale}
              opacity={0.42}
            />
            {a.walkFrames.slice(0, 4).map((wf, idx) => (
              <Img
                key={wf}
                src={assetUrl(input.assetBaseUrl, wf)}
                style={{
                  position: "absolute",
                  left: walkX * scale,
                  top: (walkY + hipBobPx) * scale,
                  width: 269 * walkScale * scale,
                  height: 480 * walkScale * scale,
                  transform: "translate(-50%, -100%)",
                  opacity: idx === activeWalkIdx ? 1 : 0,
                }}
              />
            ))}
          </div>
        )}

        {/* Cool twilight vignette tint in evening */}
        {duskFactor > 0.01 && (
          <AbsoluteFill
            style={{
              opacity: duskFactor * 0.28,
              background: "radial-gradient(ellipse at 50% 52%, rgba(25,35,45,0) 24%, rgba(18,24,30,0.85) 100%)",
              pointerEvents: "none",
            }}
          />
        )}

        {/* Layer 7: Foreground Occlusion Grass & Fence (Deepest Parallax + Gentle Wind) */}
        <AbsoluteFill
          style={{
            filter: sceneFilter,
            transform: `translateX(${((camPanX * 0.32 + fgWindX) * scale).toFixed(2)}px) scale(1.03)`,
            transformOrigin: "50% 100%",
            pointerEvents: "none",
          }}
        >
          <Img src={assetUrl(input.assetBaseUrl, a.fgFence)} style={{width: "100%", height: "100%", objectFit: "cover"}} />
        </AbsoluteFill>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
