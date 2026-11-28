import React from "react";
import {FONT_FAMILIES} from "../core/Typography";
import {resolveText, uiString} from "../core/Localization";
import {LegendItemSpec, LocalizedText} from "../core/schema";
import {VellumSurfaceTokens} from "../presets/amn8Vellum";

export const CamelCaravanGlyph: React.FC<{
  x: number;
  y: number;
  scale: number;
  color: string;
  opacity: number;
}> = ({x, y, scale, color, opacity}) => {
  if (opacity <= 0.01) return null;
  const singleCamel =
    "M -9 5 L -9 -1 C -9 -3 -7 -4 -6 -3 L -4 -6 C -3 -8 -1 -8 0 -5 C 1 -8 3 -8 4 -5 L 6 -2 L 8 -5 C 9 -7 10 -7 10 -5 L 9 -1 L 7 1 L 7 5 L 5.6 5 L 5.6 1.5 L 2 1.5 L 2 5 L 0.6 5 L 0.6 1.5 L -4 1.5 L -4 5 L -5.4 5 L -5.4 1.5 L -7.5 1.5 L -7.5 5 Z";
  return (
    <g transform={`translate(${x.toFixed(2)}, ${y.toFixed(2)}) scale(${(scale * 0.95).toFixed(3)})`} opacity={opacity}>
      <g transform="translate(-24, 1)">
        <path d={singleCamel} fill={color} />
      </g>
      <g transform="translate(0, 0)">
        <path d={singleCamel} fill={color} />
      </g>
      <g transform="translate(24, 1)">
        <path d={singleCamel} fill={color} />
      </g>
      <line x1="-35" y1="5.4" x2="35" y2="5.4" stroke={color} strokeWidth={0.9} strokeDasharray="2 2" opacity={0.65} />
    </g>
  );
};

export const JunkShipGlyph: React.FC<{
  x: number;
  y: number;
  scale: number;
  color: string;
  opacity: number;
}> = ({x, y, scale, color, opacity}) => {
  if (opacity <= 0.01) return null;
  return (
    <g transform={`translate(${x.toFixed(2)}, ${y.toFixed(2)}) scale(${(scale * 1.05).toFixed(3)})`} opacity={opacity}>
      {/* Hull */}
      <path d="M -16 3 L 16 3 L 11 10 L -12 10 Z" fill={color} />
      {/* Mast */}
      <line x1="0" y1="-15" x2="0" y2="3" stroke={color} strokeWidth={1.8} />
      {/* Battened junk sail */}
      <path d="M -1 -14 L 12 -9 L 10 1 L -1 1 Z" fill={color} opacity={0.92} />
      <path d="M -2 -11 L -10 -6 L -8 1 L -2 1 Z" fill={color} opacity={0.78} />
      {/* Sail battens */}
      <line x1="-1" y1="-9" x2="11" y2="-6" stroke="#F4E6CB" strokeWidth={0.7} opacity={0.55} />
      <line x1="-1" y1="-4" x2="10.5" y2="-2" stroke="#F4E6CB" strokeWidth={0.7} opacity={0.55} />
    </g>
  );
};

export const RouteArrowhead: React.FC<{
  x: number;
  y: number;
  angleDeg: number;
  scale: number;
  color: string;
  casing?: string;
  opacity: number;
}> = ({x, y, angleDeg, scale, color, casing, opacity}) => {
  if (opacity <= 0.01) return null;
  return (
    <g
      transform={`translate(${x.toFixed(2)}, ${y.toFixed(2)}) rotate(${angleDeg.toFixed(2)}) scale(${scale.toFixed(3)})`}
      opacity={opacity}
    >
      {casing ? (
        <path d="M -7 -5.2 L 5.5 0 L -7 5.2 L -4.2 0 Z" fill={casing} transform="scale(1.22)" />
      ) : null}
      <path d="M -6.2 -4.4 L 4.8 0 L -6.2 4.4 L -3.6 0 Z" fill={color} />
    </g>
  );
};

export const GeodesicScaleCompass: React.FC<{
  rightX: number;
  topY: number;
  pxPer1000Km: number;
  scale: number;
  lang: string;
  tokens: VellumSurfaceTokens;
}> = ({rightX, topY, pxPer1000Km, scale, lang, tokens}) => {
  const barW = pxPer1000Km * 2;
  const x0 = rightX - barW;
  const xMid = x0 + pxPer1000Km;
  const x2 = rightX;
  const barY = topY + 26 * scale;
  const tickH = 6 * scale;

  return (
    <g>
      {/* North pointer centered on 1,000 km midpoint like classic Oxford/Vox plates */}
      <text
        x={xMid}
        y={topY + 4 * scale}
        textAnchor="middle"
        fontFamily={FONT_FAMILIES.serif}
        fontWeight={600}
        fontSize={16 * scale}
        fill={tokens.inkPrimary}
      >
        {uiString("north", lang)}
      </text>
      <path
        d={`M ${xMid} ${topY + 8 * scale} L ${xMid - 3.5 * scale} ${topY + 17 * scale} L ${xMid + 3.5 * scale} ${topY + 17 * scale} Z`}
        fill={tokens.inkPrimary}
      />
      <line
        x1={xMid}
        y1={topY + 14 * scale}
        x2={xMid}
        y2={barY + tickH}
        stroke={tokens.inkPrimary}
        strokeWidth={1.3 * scale}
      />
      {/* Horizontal scale bar */}
      <line x1={x0} y1={barY} x2={x2} y2={barY} stroke={tokens.inkPrimary} strokeWidth={1.4 * scale} />
      <line x1={x0} y1={barY - tickH} x2={x0} y2={barY + tickH} stroke={tokens.inkPrimary} strokeWidth={1.4 * scale} />
      <line x1={x2} y1={barY - tickH} x2={x2} y2={barY + tickH} stroke={tokens.inkPrimary} strokeWidth={1.4 * scale} />

      <text
        x={x0}
        y={barY + 19 * scale}
        textAnchor="middle"
        fontFamily={FONT_FAMILIES.serif}
        fontSize={14.5 * scale}
        fill={tokens.inkPrimary}
      >
        0
      </text>
      <text
        x={xMid}
        y={barY + 19 * scale}
        textAnchor="middle"
        fontFamily={FONT_FAMILIES.serif}
        fontSize={14.5 * scale}
        fill={tokens.inkPrimary}
      >
        1,000
      </text>
      <text
        x={x2}
        y={barY + 19 * scale}
        textAnchor="middle"
        fontFamily={FONT_FAMILIES.serif}
        fontSize={14.5 * scale}
        fill={tokens.inkPrimary}
      >
        2,000 km
      </text>
    </g>
  );
};

export const MapLegendCard: React.FC<{
  box: [number, number, number, number];
  width: number;
  height: number;
  scale: number;
  lang: string;
  title?: LocalizedText;
  items: LegendItemSpec[];
  note?: LocalizedText;
  tokens: VellumSurfaceTokens;
  opacity: number;
}> = ({box, width, height, scale, lang, title, items, note, tokens, opacity}) => {
  const x = box[0] * width;
  const y = box[1] * height;
  const w = (box[2] - box[0]) * width;
  const h = (box[3] - box[1]) * height;
  const heading = title ? resolveText(title, lang) : uiString("legend", lang);
  const footNote = note ? resolveText(note, lang) : uiString("defaultNote", lang);

  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        width: w,
        height: h,
        backgroundColor: tokens.legendFill,
        border: `${Math.max(1, 1.5 * scale)}px solid ${tokens.frameOuter}`,
        borderRadius: 5 * scale,
        boxShadow: `0 ${4 * scale}px ${16 * scale}px rgba(34, 22, 8, 0.20), inset 0 0 0 ${1.5 * scale}px rgba(255, 249, 236, 0.72)`,
        padding: `${13 * scale}px ${18 * scale}px ${11 * scale}px`,
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        opacity,
      }}
    >
      <div>
        <div
          style={{
            fontFamily: FONT_FAMILIES.sans,
            fontWeight: 700,
            fontSize: 16.5 * scale,
            letterSpacing: `${tokens.capsTrackingEm}em`,
            color: tokens.inkPrimary,
            borderBottom: `${Math.max(1, 1.1 * scale)}px solid ${tokens.frameInner}`,
            paddingBottom: 5 * scale,
            marginBottom: 9 * scale,
          }}
        >
          {heading}
        </div>
        <div style={{display: "flex", flexDirection: "column", gap: 7.5 * scale}}>
          {items.map((item, idx) => (
            <div key={idx} style={{display: "flex", alignItems: "center", gap: 12 * scale}}>
              <svg width={44 * scale} height={18 * scale} style={{flexShrink: 0, overflow: "visible"}}>
                {item.tier === "gold" && (
                  <>
                    <line x1={2 * scale} y1={9 * scale} x2={42 * scale} y2={9 * scale} stroke={tokens.goldCasing} strokeWidth={5.2 * scale} strokeLinecap="round" />
                    <line x1={2 * scale} y1={9 * scale} x2={42 * scale} y2={9 * scale} stroke={tokens.goldCore} strokeWidth={3.0 * scale} strokeLinecap="round" />
                  </>
                )}
                {item.tier === "dark" && (
                  <line x1={2 * scale} y1={9 * scale} x2={42 * scale} y2={9 * scale} stroke={tokens.networkDark} strokeWidth={2.4 * scale} strokeLinecap="round" />
                )}
                {item.tier === "dashed" && (
                  <line
                    x1={2 * scale}
                    y1={9 * scale}
                    x2={42 * scale}
                    y2={9 * scale}
                    stroke={tokens.spurCrimson}
                    strokeWidth={2.2 * scale}
                    strokeDasharray={`${5.5 * scale} ${4 * scale}`}
                    strokeLinecap="round"
                  />
                )}
                {item.tier === "zone" && (
                  <circle
                    cx={22 * scale}
                    cy={9 * scale}
                    r={8 * scale}
                    fill={tokens.sphereFill}
                    fillOpacity={0.55}
                    stroke={tokens.goldCore}
                    strokeWidth={1 * scale}
                  />
                )}
              </svg>
              <span
                style={{
                  fontFamily: FONT_FAMILIES.serif,
                  fontSize: 16 * scale,
                  lineHeight: 1.18,
                  color: tokens.inkPrimary,
                }}
              >
                {resolveText(item.label, lang)}
              </span>
            </div>
          ))}
        </div>
      </div>

      <div
        style={{
          fontFamily: FONT_FAMILIES.serif,
          fontStyle: "italic",
          fontSize: 12.8 * scale,
          lineHeight: 1.22,
          color: tokens.inkSecondary,
          borderTop: `${Math.max(1, 0.8 * scale)}px solid rgba(138, 111, 68, 0.30)`,
          paddingTop: 5 * scale,
        }}
      >
        {footNote}
      </div>
    </div>
  );
};
