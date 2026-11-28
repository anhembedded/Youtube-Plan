import React from "react";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES} from "../core/Typography";
import {VellumSurfaceTokens} from "../presets/amn8Vellum";
import {MapGeometryMemo} from "./useGisPayload";

const VellumLandAndDem: React.FC<{
  width: number;
  height: number;
  scale: number;
  demUrl: string;
  demLoaded: boolean;
  tokens: VellumSurfaceTokens;
  geometry: MapGeometryMemo;
}> = ({width, height, scale, demUrl, demLoaded, tokens, geometry}) => (
  <>
    <rect x={0} y={0} width={width} height={height} fill="url(#sea-grad)" />
    <path d={geometry.landPath} fill="none" stroke={tokens.coastShadow} strokeWidth={11 * scale} opacity={0.26} filter="url(#coast-bathymetry)" />
    <path d={geometry.landPath} fill="none" stroke={tokens.coastRim} strokeWidth={3.2 * scale} opacity={0.28} />
    <path d={geometry.landPath} fill="url(#vellum-land-grad)" />
    {demLoaded && (
      <image
        href={demUrl}
        x={geometry.demRect.x}
        y={geometry.demRect.y}
        width={geometry.demRect.w}
        height={geometry.demRect.h}
        preserveAspectRatio="none"
        clipPath="url(#land-clip)"
        filter="url(#dem-relief-curve)"
        opacity={0.39}
        style={{mixBlendMode: "multiply"}}
      />
    )}
  </>
);

const HydrologyAndBorders: React.FC<{
  scale: number;
  isTransparent: boolean;
  tokens: VellumSurfaceTokens;
  geometry: MapGeometryMemo;
}> = ({scale, isTransparent, tokens, geometry}) => (
  <>
    <g clipPath="url(#land-clip)">
      {geometry.riverPaths.map((d, idx) => (
        <path key={`rv-${idx}`} d={d} fill="none" stroke={tokens.riverStroke} strokeWidth={1.25 * scale} strokeLinecap="round" strokeOpacity={0.86} />
      ))}
      {geometry.borderPaths.map((d, idx) => (
        <path key={`bd-${idx}`} d={d} fill="none" stroke={tokens.borderDash} strokeWidth={1.3 * scale} strokeDasharray={`${5.2 * scale} ${4.6 * scale}`} strokeLinecap="round" strokeOpacity={0.8} />
      ))}
    </g>
    {!isTransparent &&
      geometry.lakePaths.map((d, idx) => (
        <path key={`lk-${idx}`} d={d} fill={tokens.seaBase} stroke={tokens.coastStroke} strokeWidth={1.25 * scale} strokeLinejoin="round" strokeOpacity={0.88} />
      ))}
    {!isTransparent && <path d={geometry.landPath} fill="none" stroke={tokens.coastStroke} strokeWidth={1.65 * scale} strokeLinecap="round" strokeLinejoin="round" strokeOpacity={0.88} />}
  </>
);

const CurvedWatermarksLayer: React.FC<{
  scale: number;
  lang: string;
  tokens: VellumSurfaceTokens;
  geometry: MapGeometryMemo;
}> = ({scale, lang, tokens, geometry}) => (
  <>
    {geometry.arcLabels.map((al) => {
      const isSea = al.spec.kind === "sea";
      return (
        <text
          key={`txt-${al.spec.id}`}
          fontFamily={FONT_FAMILIES.serif}
          fontStyle={isSea ? "italic" : "normal"}
          fontWeight={isSea ? 400 : 600}
          fontSize={(isSea ? 13.5 : 15) * scale}
          letterSpacing={`${(isSea ? 0.22 : 0.34).toFixed(2)}em`}
          fill={isSea ? tokens.watermarkSea : tokens.watermarkLand}
          opacity={isSea ? 0.62 : 0.42}
        >
          <textPath href={`#arc-${al.spec.id}`} startOffset="50%" textAnchor="middle">
            {resolveText(al.spec.text, lang)}
          </textPath>
        </text>
      );
    })}
  </>
);

export const HistoricalMapBaseLayers: React.FC<{
  width: number;
  height: number;
  scale: number;
  lang: string;
  demUrl: string;
  demLoaded: boolean;
  isTransparent: boolean;
  tokens: VellumSurfaceTokens;
  geometry: MapGeometryMemo;
}> = ({width, height, scale, lang, demUrl, demLoaded, isTransparent, tokens, geometry}) => (
  <>
    {!isTransparent && (
      <VellumLandAndDem width={width} height={height} scale={scale} demUrl={demUrl} demLoaded={demLoaded} tokens={tokens} geometry={geometry} />
    )}
    <HydrologyAndBorders scale={scale} isTransparent={isTransparent} tokens={tokens} geometry={geometry} />
    <CurvedWatermarksLayer scale={scale} lang={lang} tokens={tokens} geometry={geometry} />
    {!isTransparent && <rect x={0} y={0} width={width} height={height} fill="url(#museum-vignette)" pointerEvents="none" />}
  </>
);
