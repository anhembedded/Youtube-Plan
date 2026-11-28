import React from "react";
import {easeInOutCubic, easeOutCubic, segmentProgress, smoothStep} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES} from "../core/Typography";
import {MapStopSpec, MapZoneSpec} from "../core/schema";
import {VellumSurfaceTokens} from "../presets/amn8Vellum";
import {CamelCaravanGlyph, GeodesicScaleCompass, JunkShipGlyph, RouteArrowhead} from "./HistoricalMapMotifs";
import {MapGeometryMemo} from "./useGisPayload";

export const ContactSpheresLayer: React.FC<{
  zones: MapZoneSpec[];
  geometry: MapGeometryMemo;
  normTime: number;
  scale: number;
  tokens: VellumSurfaceTokens;
}> = ({zones, geometry, normTime, scale, tokens}) => (
  <g style={{mixBlendMode: "normal"}}>
    {zones.map((z) => {
      const center = geometry.projection([z.lon, z.lat]);
      if (!center) return null;
      const appear = smoothStep(segmentProgress(normTime, z.revealAt ?? 0.05, (z.revealAt ?? 0.05) + 0.18));
      if (appear <= 0.005) return null;
      const rPx = z.radiusDeg * geometry.degPxSample * (0.9 + 0.1 * appear);
      return (
        <g key={z.id} opacity={appear}>
          <circle cx={center[0]} cy={center[1]} r={rPx} fill="url(#contact-sphere-grad)" />
          <circle cx={center[0]} cy={center[1]} r={rPx * 0.92} fill="none" stroke={tokens.goldCore} strokeWidth={0.9 * scale} strokeOpacity={0.28} />
        </g>
      );
    })}
  </g>
);

const RouteStrokeGroup: React.FC<{
  tier: "gold" | "dark" | "dashed";
  dSub: string;
  scale: number;
  tokens: VellumSurfaceTokens;
}> = ({tier, dSub, scale, tokens}) => (
  <>
    {tier === "gold" && (
      <g filter="url(#route-shadow)">
        <path d={dSub} fill="none" stroke={tokens.goldCasing} strokeWidth={8.6 * scale} strokeLinecap="round" strokeLinejoin="round" />
        <path d={dSub} fill="none" stroke={tokens.goldCore} strokeWidth={5.2 * scale} strokeLinecap="round" strokeLinejoin="round" />
        <path d={dSub} fill="none" stroke={tokens.goldHighlight} strokeWidth={1.8 * scale} strokeLinecap="round" opacity={0.72} />
      </g>
    )}
    {tier === "dark" && (
      <>
        <path d={dSub} fill="none" stroke={tokens.routeBackdrop} strokeWidth={5.6 * scale} strokeLinecap="round" strokeLinejoin="round" opacity={0.62} />
        <path d={dSub} fill="none" stroke={tokens.networkDark} strokeWidth={3.35 * scale} strokeLinecap="round" strokeLinejoin="round" />
      </>
    )}
    {tier === "dashed" && (
      <>
        <path d={dSub} fill="none" stroke={tokens.routeBackdrop} strokeWidth={5.2 * scale} strokeDasharray={`${11.5 * scale} ${7.8 * scale}`} strokeLinecap="round" strokeLinejoin="round" opacity={0.55} />
        <path d={dSub} fill="none" stroke={tokens.spurCrimson} strokeWidth={3.25 * scale} strokeDasharray={`${11.5 * scale} ${7.8 * scale}`} strokeLinecap="round" strokeLinejoin="round" />
      </>
    )}
  </>
);

const RouteEntryLayer: React.FC<{
  entry: MapGeometryMemo["routeCurves"][number];
  normTime: number;
  scale: number;
  tokens: VellumSurfaceTokens;
}> = ({entry: {spec, curve}, normTime, scale, tokens}) => {
  const sAt = spec.startAt ?? 0.04;
  const eAt = spec.endAt ?? 0.78;
  const prog = smoothStep(segmentProgress(normTime, sAt, eAt));
  const dSub = curve.partialPath(prog);
  if (!dSub) return null;
  const [m0, m1] = spec.motifProgressRange ?? [0.35, 0.58];
  const mStart = sAt + (eAt - sAt) * m0;
  const mEnd = Math.min(1, sAt + (eAt - sAt) * m1 + 0.08);
  const motifPt = curve.pointAt(Math.min(prog, m0 + (m1 - m0) * easeInOutCubic(segmentProgress(normTime, mStart, mEnd))));
  const motifVis = spec.motif ? smoothStep(segmentProgress(prog, m0 - 0.05, m0 + 0.05)) : 0;
  const arrowColor = spec.tier === "gold" ? tokens.goldCore : spec.tier === "dark" ? tokens.networkDark : tokens.spurCrimson;
  const tipPt = prog > 0.03 && prog < 0.985 ? curve.pointAt(prog) : null;
  return (
    <g>
      <RouteStrokeGroup tier={spec.tier} dSub={dSub} scale={scale} tokens={tokens} />
      {(spec.arrows ?? []).filter((u) => prog >= u + 0.03).map((u, idx) => {
        const pt = curve.pointAt(u);
        return (
          <RouteArrowhead key={idx} x={pt.x} y={pt.y} angleDeg={pt.angleDeg} scale={scale * (spec.tier === "gold" ? 1.15 : 0.9)}
            color={arrowColor} casing={spec.tier === "gold" ? tokens.goldCasing : undefined} opacity={smoothStep(segmentProgress(prog, u, u + 0.06))} />
        );
      })}
      {tipPt && (
        <RouteArrowhead x={tipPt.x} y={tipPt.y} angleDeg={tipPt.angleDeg} scale={scale * (spec.tier === "gold" ? 1.25 : 0.95)}
          color={arrowColor} casing={spec.tier === "gold" ? tokens.goldCasing : tokens.routeBackdrop} opacity={smoothStep(segmentProgress(prog, 0.03, 0.08))} />
      )}
      {spec.motif === "camels" && <CamelCaravanGlyph x={motifPt.x} y={motifPt.y - 8 * scale} scale={scale} color={tokens.inkPrimary} opacity={motifVis} />}
      {spec.motif === "ship" && <JunkShipGlyph x={motifPt.x} y={motifPt.y + 22 * scale} scale={scale} color={tokens.inkPrimary} sailHighlight={tokens.routeBackdrop} opacity={motifVis} bobPx={Math.sin(normTime * Math.PI * 10) * 1.4 * scale} />}
    </g>
  );
};

export const RoutesAndMotifsLayer: React.FC<{
  geometry: MapGeometryMemo;
  normTime: number;
  scale: number;
  tokens: VellumSurfaceTokens;
}> = ({geometry, normTime, scale, tokens}) => (
  <>
    {geometry.routeCurves.map((entry) => (
      <RouteEntryLayer key={entry.spec.id} entry={entry} normTime={normTime} scale={scale} tokens={tokens} />
    ))}
  </>
);

const HubStopMarker: React.FC<{
  stop: MapStopSpec;
  pt: [number, number];
  appear: number;
  scale: number;
  lang: string;
  tokens: VellumSurfaceTokens;
}> = ({stop, pt, appear, scale, lang, tokens}) => {
  const [ox, oy] = stop.labelOffset ?? [0, -34];
  const lx = pt[0] + ox * scale;
  const ly = pt[1] + oy * scale;
  const anchor = stop.align === "left" ? "start" : stop.align === "right" ? "end" : "middle";
  const subText = resolveText(stop.subname, lang);
  const noteLines = resolveText(stop.note, lang).split("\n").map((s) => s.trim()).filter(Boolean);
  const onSea = stop.tone === "sea";
  const labelFill = onSea ? tokens.onSeaText : tokens.inkPrimary;
  const textStyle = onSea ? {paintOrder: "stroke" as const, stroke: tokens.onSeaStroke, strokeWidth: `${3.2 * scale}px`, strokeLinejoin: "round" as const} : undefined;
  return (
    <g opacity={appear}>
      {appear < 0.99 && (
        <circle cx={pt[0]} cy={pt[1]} r={(9 + 14 * appear) * scale} fill="none" stroke={tokens.goldCore} strokeWidth={1.6 * scale} opacity={(1 - appear) * 0.72} />
      )}
      <circle cx={pt[0]} cy={pt[1] + 1.5 * scale} r={9.4 * scale} fill={tokens.shadowDark} fillOpacity={0.25} />
      <circle cx={pt[0]} cy={pt[1]} r={8.6 * scale * (0.72 + 0.28 * appear)} fill={tokens.markerFill} stroke={tokens.goldCasing} strokeWidth={2.2 * scale} />
      <circle cx={pt[0]} cy={pt[1]} r={3.7 * scale * (0.72 + 0.28 * appear)} fill={tokens.inkPrimary} />
      <g filter={onSea ? undefined : "url(#vellum-text-halo)"} style={textStyle}>
        <text x={lx} y={ly} textAnchor={anchor} fontFamily={FONT_FAMILIES.sans} fontWeight={700} fontSize={18.8 * scale} letterSpacing="0.06em" fill={labelFill}>
          {resolveText(stop.name, lang)}
        </text>
        {subText ? <text x={lx} y={ly + 19.5 * scale} textAnchor={anchor} fontFamily={FONT_FAMILIES.sans} fontWeight={700} fontSize={16.5 * scale} letterSpacing="0.05em" fill={labelFill}>{subText}</text> : null}
        {noteLines.map((line, nIdx) => (
          <text key={nIdx} x={lx} y={ly + (subText ? 38.5 : 19.5) * scale + nIdx * 17.5 * scale} textAnchor={anchor} fontFamily={FONT_FAMILIES.serif} fontStyle="italic" fontSize={17.2 * scale} fill={labelFill}>
            {line}
          </text>
        ))}
      </g>
    </g>
  );
};

export const HubStopsLayer: React.FC<{
  stops: MapStopSpec[];
  geometry: MapGeometryMemo;
  normTime: number;
  scale: number;
  lang: string;
  tokens: VellumSurfaceTokens;
}> = ({stops, geometry, normTime, scale, lang, tokens}) => (
  <>
    {stops.map((stop) => {
      const pt = geometry.projection([stop.lon, stop.lat]);
      if (!pt) return null;
      const appear = easeOutCubic(segmentProgress(normTime, stop.revealAt ?? 0.02, (stop.revealAt ?? 0.02) + 0.14));
      return appear > 0.005 ? <HubStopMarker key={stop.id} stop={stop} pt={pt} appear={appear} scale={scale} lang={lang} tokens={tokens} /> : null;
    })}
  </>
);

export const CartoucheChrome: React.FC<{
  width: number;
  height: number;
  margin: number;
  scale: number;
  lang: string;
  pxPer1000Km: number;
  titleAlpha: number;
  title: string;
  subtitle: string;
  isTransparent: boolean;
  tokens: VellumSurfaceTokens;
}> = ({width, height, margin, scale, lang, pxPer1000Km, titleAlpha, title, subtitle, isTransparent, tokens}) => (
  <>
    <svg width={width} height={height} style={{position: "absolute", left: 0, top: 0, pointerEvents: "none"}}>
      {!isTransparent && (
        <>
          <rect x={margin} y={margin} width={width - margin * 2} height={height - margin * 2} fill="none" stroke={tokens.frameOuter} strokeWidth={1.8 * scale} />
          <rect x={margin + 5 * scale} y={margin + 5 * scale} width={width - margin * 2 - 10 * scale} height={height - margin * 2 - 10 * scale} fill="none" stroke={tokens.frameInner} strokeWidth={0.9 * scale} />
        </>
      )}
      <g opacity={titleAlpha}>
        <GeodesicScaleCompass rightX={width - 54 * scale} topY={56 * scale} pxPer1000Km={pxPer1000Km} scale={scale} lang={lang} tokens={tokens} />
      </g>
    </svg>
    <div style={{position: "absolute", left: 72 * scale, top: 54 * scale, maxWidth: 630 * scale, opacity: titleAlpha, textShadow: isTransparent ? "none" : `0 0 ${10 * scale}px ${tokens.haloFill}`}}>
      <div style={{fontFamily: FONT_FAMILIES.serif, fontWeight: 600, fontSize: 52 * scale, lineHeight: 1.04, letterSpacing: "-0.01em", color: tokens.inkPrimary, whiteSpace: "pre-line"}}>
        {title}
      </div>
      {subtitle ? <div style={{marginTop: 12 * scale, fontFamily: FONT_FAMILIES.serif, fontStyle: "italic", fontSize: 18.5 * scale, lineHeight: 1.32, color: tokens.inkSecondary, maxWidth: 560 * scale}}>{subtitle}</div> : null}
    </div>
  </>
);
