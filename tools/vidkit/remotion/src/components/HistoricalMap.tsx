import React, {useEffect, useMemo, useState} from "react";
import {geoPath} from "d3-geo";
import {
  AbsoluteFill,
  cancelRender,
  continueRender,
  delayRender,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import {
  buildSampledCurve,
  easeInOutCubic,
  easeOutCubic,
  segmentProgress,
  smoothStep,
} from "../core/Animation";
import {createMapProjection} from "../core/Layout";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES, LocalFontProvider} from "../core/Typography";
import {BridgeInputProps, LegendItemSpec, validateBridgeInput} from "../core/schema";
import {resolveVellumTokens} from "../presets/amn8Vellum";
import {
  CamelCaravanGlyph,
  GeodesicScaleCompass,
  JunkShipGlyph,
  MapLegendCard,
  RouteArrowhead,
} from "./HistoricalMapMotifs";

export const HISTORICAL_MAP_VERSION = "1.0.0";

// Exact geographic extent of cached `ne_50m_sr_eurasia.png`
const DEM_BOUNDS: [number, number, number, number] = [20, 155, -10, 65];

interface GisPayload {
  land: GeoJSON.FeatureCollection;
  lakes: GeoJSON.FeatureCollection | null;
  rivers: GeoJSON.FeatureCollection | null;
  borders: GeoJSON.FeatureCollection | null;
  demLoaded: boolean;
}

const DEFAULT_LEGEND: LegendItemSpec[] = [
  {
    tier: "gold",
    label: {
      en: "Main overland / sea relay",
      vi: "Trục tiếp sức đường bộ & đường biển",
    },
  },
  {
    tier: "dark",
    label: {
      en: "Overlapping network routes",
      vi: "Mạng lưới nhánh đan xen",
    },
  },
  {
    tier: "dashed",
    label: {
      en: "Maritime / secondary spur",
      vi: "Nhánh ốc đảo & hải trình phụ",
    },
  },
  {
    tier: "zone",
    label: {
      en: "Sphere of cultural contact",
      vi: "Vùng giao thoa tiếp xúc văn hóa",
    },
  },
];

function bboxIntersects(coords: unknown, win: [number, number, number, number]): boolean {
  let minLon = Infinity;
  let maxLon = -Infinity;
  let minLat = Infinity;
  let maxLat = -Infinity;
  const visit = (node: unknown): void => {
    if (!Array.isArray(node) || node.length === 0) return;
    if (typeof node[0] === "number" && typeof node[1] === "number") {
      const lon = node[0];
      const lat = node[1];
      if (lon < minLon) minLon = lon;
      if (lon > maxLon) maxLon = lon;
      if (lat < minLat) minLat = lat;
      if (lat > maxLat) maxLat = lat;
      return;
    }
    for (const child of node) visit(child);
  };
  visit(coords);
  const pad = 12;
  return !(
    maxLon < win[0] - pad ||
    minLon > win[1] + pad ||
    maxLat < win[2] - pad ||
    minLat > win[3] + pad
  );
}

export const HistoricalMap: React.FC<BridgeInputProps> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput(rawInput), [rawInput]);
  const {assetBaseUrl, themePack, props, lang, alpha} = input;
  const {width, height, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();

  const [gisHandle] = useState(() => delayRender("Load Natural Earth GIS & DEM relief"));
  const [gis, setGis] = useState<GisPayload | null>(null);

  const demUrl = `${assetBaseUrl}/gis/ne_50m_sr_eurasia.png`;

  useEffect(() => {
    let cancelled = false;
    async function fetchOptJson(name: string): Promise<GeoJSON.FeatureCollection | null> {
      const res = await fetch(`${assetBaseUrl}/gis/${name}`);
      if (!res.ok) return null;
      return (await res.json()) as GeoJSON.FeatureCollection;
    }

    async function loadGis() {
      try {
        const landRes = await fetch(`${assetBaseUrl}/gis/ne_50m_land.geojson`);
        if (!landRes.ok) {
          throw new Error(`Missing required GIS land layer: HTTP ${landRes.status}`);
        }
        const land = (await landRes.json()) as GeoJSON.FeatureCollection;
        const [lakes, rivers, borders] = await Promise.all([
          props.showLakes !== false ? fetchOptJson("ne_50m_lakes.geojson") : Promise.resolve(null),
          props.showRivers !== false
            ? fetchOptJson("ne_50m_rivers_lake_centerlines.geojson")
            : Promise.resolve(null),
          props.showBorders !== false
            ? fetchOptJson("ne_50m_admin_0_boundary_lines_land.geojson")
            : Promise.resolve(null),
        ]);

        let demLoaded = false;
        if (props.showRelief !== false) {
          await new Promise<void>((resolve) => {
            const img = new Image();
            img.crossOrigin = "anonymous";
            img.onload = () => {
              demLoaded = true;
              resolve();
            };
            img.onerror = () => resolve();
            img.src = demUrl;
          });
        }

        if (!cancelled) {
          setGis({land, lakes, rivers, borders, demLoaded});
          continueRender(gisHandle);
        }
      } catch (err) {
        if (!cancelled) {
          cancelRender(err instanceof Error ? err : new Error(String(err)));
        }
      }
    }

    loadGis();
    return () => {
      cancelled = true;
    };
  }, [assetBaseUrl, demUrl, gisHandle, props.showBorders, props.showLakes, props.showRelief, props.showRivers]);

  const tokens = useMemo(() => resolveVellumTokens(themePack), [themePack]);
  const scale = width / 1920;
  const margin = Math.round(18 * scale);
  const innerW = width - margin * 2;
  const innerH = height - margin * 2;

  const geometryMemo = useMemo(() => {
    const [lon0, , lat0, lat1] = props.window;
    const projection = createMapProjection(props.window, width, height, margin);
    const pathGen = geoPath(projection);

    // Geodesic 1,000 km pixel width at central latitude
    const midLat = (lat0 + lat1) / 2;
    const degPer1000Km = 1000 / (111.32 * Math.cos((midLat * Math.PI) / 180));
    const pA = projection([lon0 + 10, midLat]) ?? [0, 0];
    const pB = projection([lon0 + 10 + degPer1000Km, midLat]) ?? [100, 0];
    const pxPer1000Km = Math.abs(pB[0] - pA[0]);

    // Exact DEM image rectangle in projected pixel space
    const demTL = projection([DEM_BOUNDS[0], DEM_BOUNDS[3]]) ?? [0, 0];
    const demBR = projection([DEM_BOUNDS[1], DEM_BOUNDS[2]]) ?? [width, height];

    // Precompute route curves
    const routeCurves = props.routes.map((r) => {
      const pts = r.points
        .map(([lon, lat]) => projection([lon, lat]))
        .filter((p): p is [number, number] => p !== null);
      return {
        spec: r,
        curve: buildSampledCurve(pts, 0.45, 32),
      };
    });

    // Precompute curved region / sea paths
    const arcLabels = (props.regionLabels ?? []).map((rl) => {
      const pts = rl.points
        .map(([lon, lat]) => projection([lon, lat]))
        .filter((p): p is [number, number] => p !== null);
      return {
        spec: rl,
        curve: buildSampledCurve(pts, 0.45, 20),
      };
    });

    let landPath = "";
    let lakePaths: string[] = [];
    let riverPaths: string[] = [];
    let borderPaths: string[] = [];

    if (gis) {
      landPath = gis.land.features
        .filter((f) => f.geometry && bboxIntersects((f.geometry as GeoJSON.Polygon).coordinates, props.window))
        .map((f) => pathGen(f) ?? "")
        .join(" ");

      if (gis.lakes) {
        lakePaths = gis.lakes.features
          .filter((f) => {
            const sr = Number((f.properties as Record<string, unknown> | null)?.scalerank ?? 2);
            return sr <= 3 && f.geometry && bboxIntersects((f.geometry as GeoJSON.Polygon).coordinates, props.window);
          })
          .map((f) => pathGen(f) ?? "")
          .filter(Boolean);
      }

      if (gis.rivers) {
        riverPaths = gis.rivers.features
          .filter((f) => {
            const propsObj = (f.properties as Record<string, unknown> | null) ?? {};
            const sr = Number(propsObj.scalerank ?? 9);
            const fclass = String(propsObj.featurecla ?? "River");
            return (
              sr <= 5 &&
              fclass.includes("River") &&
              f.geometry &&
              bboxIntersects((f.geometry as GeoJSON.LineString).coordinates, props.window)
            );
          })
          .map((f) => pathGen(f) ?? "")
          .filter(Boolean);
      }

      if (gis.borders) {
        borderPaths = gis.borders.features
          .filter((f) => f.geometry && bboxIntersects((f.geometry as GeoJSON.LineString).coordinates, props.window))
          .map((f) => pathGen(f) ?? "")
          .filter(Boolean);
      }
    }

    return {
      projection,
      pxPer1000Km,
      demRect: {
        x: demTL[0],
        y: demTL[1],
        w: demBR[0] - demTL[0],
        h: demBR[1] - demTL[1],
      },
      routeCurves,
      arcLabels,
      landPath,
      lakePaths,
      riverPaths,
      borderPaths,
    };
  }, [gis, height, innerH, innerW, margin, props.regionLabels, props.routes, props.window, width]);

  if (!gis) {
    return null;
  }

  const normTime = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const camZoom = 1 + (props.cameraPush ?? 0.028) * easeInOutCubic(normTime);
  const titleAlpha = easeOutCubic(segmentProgress(normTime, 0.0, 0.14));
  const legendAlpha = easeOutCubic(segmentProgress(normTime, 0.08, 0.24));
  const legendBox = props.legendBox ?? [0.695, 0.685, 0.966, 0.895];

  const degPxSample = (() => {
    const p0 = geometryMemo.projection([85, 36]) ?? [0, 0];
    const p1 = geometryMemo.projection([86, 36]) ?? [15, 0];
    return Math.abs(p1[0] - p0[0]);
  })();

  const isTransparent = alpha === "straight_rgba";

  return (
    <LocalFontProvider assetBaseUrl={assetBaseUrl} themePack={themePack}>
      <AbsoluteFill
        style={{
          backgroundColor: isTransparent ? "transparent" : tokens.marginPaper,
          overflow: "hidden",
        }}
      >
        {/* Map viewport clipped cleanly inside the double-ruled cartouche */}
        <div
          style={{
            position: "absolute",
            left: margin,
            top: margin,
            width: innerW,
            height: innerH,
            overflow: "hidden",
          }}
        >
          <svg
            width={width}
            height={height}
            viewBox={`0 0 ${width} ${height}`}
            style={{
              position: "absolute",
              left: -margin,
              top: -margin,
              transform: `scale(${camZoom.toFixed(5)})`,
              transformOrigin: "54% 48%",
            }}
          >
            <defs>
              <radialGradient id="sea-grad" cx="55%" cy="52%" r="68%">
                <stop offset="0%" stopColor={tokens.seaBase} />
                <stop offset="100%" stopColor={tokens.seaDeep} />
              </radialGradient>

              <radialGradient id="vellum-land-grad" cx="48%" cy="44%" r="68%">
                <stop offset="0%" stopColor="#F6E8CE" />
                <stop offset="65%" stopColor={tokens.landLight} />
                <stop offset="100%" stopColor={tokens.landWarm} />
              </radialGradient>

              <radialGradient id="contact-sphere-grad" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stopColor={tokens.sphereFill} stopOpacity={0.44} />
                <stop offset="72%" stopColor={tokens.sphereFill} stopOpacity={0.34} />
                <stop offset="94%" stopColor={tokens.sphereFill} stopOpacity={0.18} />
                <stop offset="100%" stopColor={tokens.sphereFill} stopOpacity={0} />
              </radialGradient>

              <clipPath id="land-clip">
                <path d={geometryMemo.landPath} />
              </clipPath>

              {/* Curves DEM relief so flatlands stay clean bright parchment while mountains carve crisp relief */}
              <filter id="dem-relief-curve" colorInterpolationFilters="sRGB">
                <feComponentTransfer>
                  <feFuncR type="linear" slope="1.52" intercept="-0.26" />
                  <feFuncG type="linear" slope="1.50" intercept="-0.27" />
                  <feFuncB type="linear" slope="1.44" intercept="-0.29" />
                </feComponentTransfer>
              </filter>

              <filter id="paper-grain" x="0%" y="0%" width="100%" height="100%">
                <feTurbulence
                  type="fractalNoise"
                  baseFrequency="0.65"
                  numOctaves={3}
                  seed={17}
                  result="noise"
                />
                <feColorMatrix
                  type="matrix"
                  values="0 0 0 0 0.42  0 0 0 0 0.31  0 0 0 0 0.16  0 0 0 0.055 0"
                />
              </filter>

              <filter id="coast-bathymetry" x="-5%" y="-5%" width="110%" height="110%">
                <feGaussianBlur stdDeviation={5.5 * scale} />
              </filter>

              <filter id="route-shadow" x="-10%" y="-15%" width="120%" height="130%">
                <feDropShadow
                  dx={0}
                  dy={2.2 * scale}
                  stdDeviation={2.4 * scale}
                  floodColor="#241608"
                  floodOpacity={0.32}
                />
              </filter>

              {/* Soft feathered vellum halo for crisp legibility over coastlines without ugly sticker outlines */}
              <filter id="vellum-text-halo" x="-25%" y="-25%" width="150%" height="150%">
                <feMorphology in="SourceAlpha" operator="dilate" radius={1.6 * scale} result="dilated" />
                <feGaussianBlur in="dilated" stdDeviation={2.4 * scale} result="blurred" />
                <feFlood floodColor="#F4E5CA" floodOpacity={0.86} result="haloColor" />
                <feComposite in="haloColor" in2="blurred" operator="in" result="halo" />
                <feMerge>
                  <feMergeNode in="halo" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>

              {geometryMemo.arcLabels.map((al) => (
                <path key={al.spec.id} id={`arc-${al.spec.id}`} d={al.curve.d} fill="none" />
              ))}
            </defs>

            {/* 1. Ocean & Coastal Bathymetric Shelf */}
            {!isTransparent && (
              <>
                <rect x={0} y={0} width={width} height={height} fill="url(#sea-grad)" />
                <path
                  d={geometryMemo.landPath}
                  fill="none"
                  stroke="#6D6A60"
                  strokeWidth={11 * scale}
                  opacity={0.26}
                  filter="url(#coast-bathymetry)"
                />
                <path
                  d={geometryMemo.landPath}
                  fill="none"
                  stroke="#E5DEC9"
                  strokeWidth={3.2 * scale}
                  opacity={0.28}
                />
              </>
            )}

            {/* 2. Parchment Landmass + Real Natural Earth 50m DEM Shaded Relief */}
            {!isTransparent && (
              <>
                <path d={geometryMemo.landPath} fill="url(#vellum-land-grad)" />
                {gis.demLoaded && (
                  <image
                    href={demUrl}
                    x={geometryMemo.demRect.x}
                    y={geometryMemo.demRect.y}
                    width={geometryMemo.demRect.w}
                    height={geometryMemo.demRect.h}
                    preserveAspectRatio="none"
                    clipPath="url(#land-clip)"
                    filter="url(#dem-relief-curve)"
                    opacity={0.45}
                    style={{mixBlendMode: "multiply"}}
                  />
                )}
              </>
            )}

            {/* 3. Major Silk Road Rivers, Inland Seas/Lakes, and Reference Borders */}
            <g clipPath="url(#land-clip)">
              {geometryMemo.riverPaths.map((d, idx) => (
                <path
                  key={`rv-${idx}`}
                  d={d}
                  fill="none"
                  stroke={tokens.riverStroke}
                  strokeWidth={0.95 * scale}
                  strokeLinecap="round"
                />
              ))}
              {geometryMemo.borderPaths.map((d, idx) => (
                <path
                  key={`bd-${idx}`}
                  d={d}
                  fill="none"
                  stroke={tokens.borderDash}
                  strokeWidth={0.95 * scale}
                  strokeDasharray={`${3.8 * scale} ${3.8 * scale}`}
                />
              ))}
            </g>

            {!isTransparent &&
              geometryMemo.lakePaths.map((d, idx) => (
                <path
                  key={`lk-${idx}`}
                  d={d}
                  fill={tokens.seaBase}
                  stroke={tokens.coastStroke}
                  strokeWidth={0.85 * scale}
                />
              ))}

            {!isTransparent && (
              <path
                d={geometryMemo.landPath}
                fill="none"
                stroke={tokens.coastStroke}
                strokeWidth={1.25 * scale}
                strokeLinejoin="round"
              />
            )}

            {/* 4. Curved Macro Region & Sea Watermark Typography */}
            {geometryMemo.arcLabels.map((al) => {
              const isSea = al.spec.kind === "sea";
              return (
                <text
                  key={`txt-${al.spec.id}`}
                  fontFamily={FONT_FAMILIES.serif}
                  fontStyle={isSea ? "italic" : "normal"}
                  fontWeight={isSea ? 400 : 600}
                  fontSize={(isSea ? 13.5 : 15) * scale}
                  letterSpacing={`${(isSea ? 0.22 : 0.34).toFixed(2)}em`}
                  fill={isSea ? "#464B48" : "#7A6343"}
                  opacity={isSea ? 0.56 : 0.42}
                >
                  <textPath href={`#arc-${al.spec.id}`} startOffset="50%" textAnchor="middle">
                    {resolveText(al.spec.text, lang)}
                  </textPath>
                </text>
              );
            })}

            {/* 5. Overlapping Cultural Contact Spheres */}
            <g style={{mixBlendMode: isTransparent ? "normal" : "multiply"}}>
              {(props.zones ?? []).map((z) => {
                const center = geometryMemo.projection([z.lon, z.lat]);
                if (!center) return null;
                const appear = smoothStep(segmentProgress(normTime, z.revealAt ?? 0.05, (z.revealAt ?? 0.05) + 0.18));
                if (appear <= 0.005) return null;
                const rPx = z.radiusDeg * degPxSample * (0.9 + 0.1 * appear);
                return (
                  <g key={z.id} opacity={appear}>
                    <circle cx={center[0]} cy={center[1]} r={rPx} fill="url(#contact-sphere-grad)" />
                    <circle
                      cx={center[0]}
                      cy={center[1]}
                      r={rPx * 0.92}
                      fill="none"
                      stroke={tokens.goldCore}
                      strokeWidth={0.9 * scale}
                      strokeOpacity={0.24}
                    />
                  </g>
                );
              })}
            </g>

            {/* 6. Progressive Multi-Tier Routes & Period Motifs */}
            {geometryMemo.routeCurves.map(({spec, curve}) => {
              const prog = smoothStep(segmentProgress(normTime, spec.startAt ?? 0.04, spec.endAt ?? 0.78));
              const dSub = curve.partialPath(prog);
              if (!dSub) return null;

              const arrows = (spec.arrows ?? []).filter((u) => prog >= u + 0.03);
              const motifRange = spec.motifProgressRange ?? [0.35, 0.58];
              const motifU =
                motifRange[0] + (motifRange[1] - motifRange[0]) * easeInOutCubic(normTime);
              const motifVisible = spec.motif ? smoothStep(segmentProgress(prog, motifRange[0] - 0.06, motifRange[0] + 0.06)) : 0;
              const motifPt = curve.pointAt(Math.min(prog, motifU));

              return (
                <g key={spec.id}>
                  {spec.tier === "gold" && (
                    <g filter="url(#route-shadow)">
                      <path
                        d={dSub}
                        fill="none"
                        stroke={tokens.goldCasing}
                        strokeWidth={7.4 * scale}
                        strokeLinecap="round"
                        strokeLinejoin="round"
                      />
                      <path
                        d={dSub}
                        fill="none"
                        stroke={tokens.goldCore}
                        strokeWidth={4.4 * scale}
                        strokeLinecap="round"
                        strokeLinejoin="round"
                      />
                      <path
                        d={dSub}
                        fill="none"
                        stroke={tokens.goldHighlight}
                        strokeWidth={1.3 * scale}
                        strokeLinecap="round"
                        opacity={0.68}
                      />
                    </g>
                  )}

                  {spec.tier === "dark" && (
                    <>
                      <path
                        d={dSub}
                        fill="none"
                        stroke="#F4E6CB"
                        strokeWidth={4.0 * scale}
                        strokeLinecap="round"
                        opacity={0.45}
                      />
                      <path
                        d={dSub}
                        fill="none"
                        stroke={tokens.networkDark}
                        strokeWidth={2.35 * scale}
                        strokeLinecap="round"
                      />
                    </>
                  )}

                  {spec.tier === "dashed" && (
                    <path
                      d={dSub}
                      fill="none"
                      stroke={tokens.spurCrimson}
                      strokeWidth={2.15 * scale}
                      strokeDasharray={`${6.8 * scale} ${5.0 * scale}`}
                      strokeLinecap="round"
                    />
                  )}

                  {arrows.map((u, aIdx) => {
                    const pt = curve.pointAt(u);
                    const aOpacity = smoothStep(segmentProgress(prog, u, u + 0.06));
                    return (
                      <RouteArrowhead
                        key={`arr-${aIdx}`}
                        x={pt.x}
                        y={pt.y}
                        angleDeg={pt.angleDeg}
                        scale={scale * (spec.tier === "gold" ? 1.15 : 0.9)}
                        color={
                          spec.tier === "gold"
                            ? tokens.goldCore
                            : spec.tier === "dark"
                              ? tokens.networkDark
                              : tokens.spurCrimson
                        }
                        casing={spec.tier === "gold" ? tokens.goldCasing : undefined}
                        opacity={aOpacity}
                      />
                    );
                  })}

                  {spec.motif === "camels" && (
                    <CamelCaravanGlyph
                      x={motifPt.x}
                      y={motifPt.y - 8 * scale}
                      scale={scale}
                      color="#4A3219"
                      opacity={motifVisible}
                    />
                  )}
                  {spec.motif === "ship" && (
                    <JunkShipGlyph
                      x={motifPt.x}
                      y={motifPt.y + 16 * scale}
                      scale={scale}
                      color="#4A3219"
                      opacity={motifVisible}
                    />
                  )}
                </g>
              );
            })}

            {/* 7. Hub Bullseye Markers & Haloed Typography */}
            {props.stops.map((stop) => {
              const pt = geometryMemo.projection([stop.lon, stop.lat]);
              if (!pt) return null;
              const appear = easeOutCubic(
                segmentProgress(normTime, stop.revealAt ?? 0.02, (stop.revealAt ?? 0.02) + 0.14)
              );
              if (appear <= 0.005) return null;

              const [ox, oy] = stop.labelOffset ?? [0, -34];
              const lx = pt[0] + ox * scale;
              const ly = pt[1] + oy * scale;
              const anchor =
                stop.align === "left" ? "start" : stop.align === "right" ? "end" : "middle";
              const nameText = resolveText(stop.name, lang);
              const subText = resolveText(stop.subname, lang);
              const noteLines = resolveText(stop.note, lang)
                .split("\n")
                .map((s) => s.trim())
                .filter(Boolean);

              return (
                <g key={stop.id} opacity={appear}>
                  {/* Double-ring museum marker */}
                  <circle
                    cx={pt[0]}
                    cy={pt[1] + 1.5 * scale}
                    r={9.4 * scale}
                    fill="rgba(32, 20, 8, 0.25)"
                  />
                  <circle
                    cx={pt[0]}
                    cy={pt[1]}
                    r={8.6 * scale * (0.72 + 0.28 * appear)}
                    fill="#FCF6E8"
                    stroke={tokens.goldCasing}
                    strokeWidth={2.2 * scale}
                  />
                  <circle
                    cx={pt[0]}
                    cy={pt[1]}
                    r={3.7 * scale * (0.72 + 0.28 * appear)}
                    fill={tokens.inkPrimary}
                  />

                  {/* Crisp haloed hub title + italic historical gloss */}
                  <g filter="url(#vellum-text-halo)">
                    <text
                      x={lx}
                      y={ly}
                      textAnchor={anchor}
                      fontFamily={FONT_FAMILIES.sans}
                      fontWeight={700}
                      fontSize={16.5 * scale}
                      letterSpacing="0.06em"
                      fill={tokens.inkPrimary}
                    >
                      {nameText}
                    </text>
                    {subText ? (
                      <text
                        x={lx}
                        y={ly + 18 * scale}
                        textAnchor={anchor}
                        fontFamily={FONT_FAMILIES.sans}
                        fontWeight={700}
                        fontSize={15 * scale}
                        letterSpacing="0.05em"
                        fill={tokens.inkPrimary}
                      >
                        {subText}
                      </text>
                    ) : null}
                    {noteLines.map((line, nIdx) => (
                      <text
                        key={nIdx}
                        x={lx}
                        y={ly + (subText ? 35 : 17.5) * scale + nIdx * 15.5 * scale}
                        textAnchor={anchor}
                        fontFamily={FONT_FAMILIES.serif}
                        fontStyle="italic"
                        fontSize={14.8 * scale}
                        fill={tokens.inkSecondary}
                      >
                        {line}
                      </text>
                    ))}
                  </g>
                </g>
              );
            })}

            {/* Subtle organic cotton-vellum paper fiber grain across plate */}
            {!isTransparent && (
              <rect
                x={0}
                y={0}
                width={width}
                height={height}
                filter="url(#paper-grain)"
                pointerEvents="none"
              />
            )}
          </svg>
        </div>

        {/* 8. Editorial Title Block, Geodesic Compass/Scale, Double-Ruled Frame & Legend */}
        <svg
          width={width}
          height={height}
          style={{position: "absolute", left: 0, top: 0, pointerEvents: "none"}}
        >
          {!isTransparent && (
            <>
              <rect
                x={margin}
                y={margin}
                width={innerW}
                height={innerH}
                fill="none"
                stroke={tokens.frameOuter}
                strokeWidth={1.8 * scale}
              />
              <rect
                x={margin + 5 * scale}
                y={margin + 5 * scale}
                width={innerW - 10 * scale}
                height={innerH - 10 * scale}
                fill="none"
                stroke={tokens.frameInner}
                strokeWidth={0.9 * scale}
              />
            </>
          )}

          <g opacity={titleAlpha}>
            <GeodesicScaleCompass
              rightX={width - 54 * scale}
              topY={56 * scale}
              pxPer1000Km={geometryMemo.pxPer1000Km}
              scale={scale}
              lang={lang}
              tokens={tokens}
            />
          </g>
        </svg>

        {/* Top-left editorial serif title & italic deck */}
        <div
          style={{
            position: "absolute",
            left: 112 * scale,
            top: 54 * scale,
            maxWidth: 630 * scale,
            opacity: titleAlpha,
            textShadow: isTransparent
              ? "none"
              : `0 0 ${10 * scale}px rgba(244, 230, 203, 0.92), 0 0 ${4 * scale}px rgba(244, 230, 203, 0.95)`,
          }}
        >
          <div
            style={{
              fontFamily: FONT_FAMILIES.serif,
              fontWeight: 600,
              fontSize: 52 * scale,
              lineHeight: 1.04,
              letterSpacing: "-0.01em",
              color: tokens.inkPrimary,
              whiteSpace: "pre-line",
            }}
          >
            {resolveText(props.title, lang)}
          </div>
          {props.subtitle ? (
            <div
              style={{
                marginTop: 12 * scale,
                fontFamily: FONT_FAMILIES.serif,
                fontStyle: "italic",
                fontSize: 18.5 * scale,
                lineHeight: 1.32,
                color: tokens.inkSecondary,
                maxWidth: 560 * scale,
              }}
            >
              {resolveText(props.subtitle, lang)}
            </div>
          ) : null}
        </div>

        {/* Ornate Legend Card */}
        <MapLegendCard
          box={legendBox}
          width={width}
          height={height}
          scale={scale}
          lang={lang}
          title={props.legendTitle}
          items={props.legendItems ?? DEFAULT_LEGEND}
          note={props.legendNote}
          tokens={tokens}
          opacity={legendAlpha}
        />
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
