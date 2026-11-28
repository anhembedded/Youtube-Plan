import React from "react";
import {VellumSurfaceTokens} from "../presets/amn8Vellum";
import {MapGeometryMemo} from "./useGisPayload";

const VellumGradientDefs: React.FC<{tokens: VellumSurfaceTokens}> = ({tokens}) => (
  <>
    <radialGradient id="sea-grad" cx="55%" cy="52%" r="68%">
      <stop offset="0%" stopColor={tokens.seaBase} />
      <stop offset="100%" stopColor={tokens.seaDeep} />
    </radialGradient>
    <radialGradient id="vellum-land-grad" cx="48%" cy="44%" r="68%">
      <stop offset="0%" stopColor={tokens.landHighlight} />
      <stop offset="65%" stopColor={tokens.landLight} />
      <stop offset="100%" stopColor={tokens.landWarm} />
    </radialGradient>
    <radialGradient id="contact-sphere-grad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor={tokens.sphereFill} stopOpacity={0.34} />
      <stop offset="70%" stopColor={tokens.sphereFill} stopOpacity={0.24} />
      <stop offset="92%" stopColor={tokens.sphereFill} stopOpacity={0.11} />
      <stop offset="100%" stopColor={tokens.sphereFill} stopOpacity={0} />
    </radialGradient>
    <radialGradient id="museum-vignette" cx="52%" cy="46%" r="72%">
      <stop offset="56%" stopColor={tokens.vignetteEdge} stopOpacity={0} />
      <stop offset="100%" stopColor={tokens.vignetteEdge} stopOpacity={1} />
    </radialGradient>
  </>
);

const VellumFilterDefs: React.FC<{tokens: VellumSurfaceTokens; scale: number}> = ({tokens, scale}) => (
  <>
    <filter id="dem-relief-curve" colorInterpolationFilters="sRGB">
      <feComponentTransfer>
        <feFuncR type="linear" slope="1.52" intercept="-0.26" />
        <feFuncG type="linear" slope="1.50" intercept="-0.27" />
        <feFuncB type="linear" slope="1.44" intercept="-0.29" />
      </feComponentTransfer>
    </filter>
    <filter id="paper-grain" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves={3} seed={17} result="noise" />
      <feColorMatrix type="matrix" values="0 0 0 0 0.42  0 0 0 0 0.31  0 0 0 0 0.16  0 0 0 0.055 0" />
    </filter>
    <filter id="coast-bathymetry" x="-5%" y="-5%" width="110%" height="110%">
      <feGaussianBlur stdDeviation={5.5 * scale} />
    </filter>
    <filter id="route-shadow" x="-10%" y="-15%" width="120%" height="130%">
      <feDropShadow dx={0} dy={2.2 * scale} stdDeviation={2.4 * scale} floodColor={tokens.shadowDark} floodOpacity={0.32} />
    </filter>
    <filter id="vellum-text-halo" x="-20%" y="-20%" width="140%" height="140%">
      <feMorphology in="SourceAlpha" operator="dilate" radius={1.3 * scale} result="dilated" />
      <feGaussianBlur in="dilated" stdDeviation={1.15 * scale} result="blurred" />
      <feFlood floodColor={tokens.haloFill} floodOpacity={0.96} result="haloColor" />
      <feComposite in="haloColor" in2="blurred" operator="in" result="halo" />
      <feMerge>
        <feMergeNode in="halo" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </>
);

export const HistoricalMapDefs: React.FC<{
  tokens: VellumSurfaceTokens;
  geometry: MapGeometryMemo;
  scale: number;
}> = ({tokens, geometry, scale}) => (
  <defs>
    <VellumGradientDefs tokens={tokens} />
    <clipPath id="land-clip">
      <path d={geometry.landPath} />
    </clipPath>
    <VellumFilterDefs tokens={tokens} scale={scale} />
    {geometry.arcLabels.map((al) => (
      <path key={al.spec.id} id={`arc-${al.spec.id}`} d={al.curve.d} fill="none" />
    ))}
  </defs>
);
