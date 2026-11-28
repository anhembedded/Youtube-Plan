import React from "react";
import {Img} from "remotion";
import {FONT_FAMILIES} from "../core/Typography";

export const BackdropImage: React.FC<{src: string; scaleFactor?: number; overlayGradient?: string}> = ({
  src, scaleFactor = 1.0, overlayGradient,
}) => (
  <div style={{position: "absolute", inset: 0, overflow: "hidden"}}>
    <Img src={src} style={{width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scaleFactor.toFixed(4)})`}} />
    {overlayGradient && <div style={{position: "absolute", inset: 0, background: overlayGradient}} />}
  </div>
);

export const FlankedTagRule: React.FC<{
  tag: string; accent: string; scale: number; topPx: number; fontSize?: number; reveal?: number;
}> = ({tag, accent, scale, topPx, fontSize = 18, reveal = 1}) => (
  <div style={{
    position: "absolute", top: topPx * scale, left: 72 * scale, right: 72 * scale,
    display: "flex", alignItems: "center", gap: 22 * scale, opacity: reveal,
  }}>
    <div style={{flex: 1, height: Math.max(1, 1.3 * scale), background: `linear-gradient(90deg, transparent, ${accent})`}} />
    <span style={{
      fontFamily: FONT_FAMILIES.sans, fontSize: fontSize * scale, fontWeight: 600,
      letterSpacing: `${(0.24 * 1).toFixed(2)}em`, color: accent, textTransform: "uppercase", whiteSpace: "nowrap",
    }}>{tag}</span>
    <div style={{flex: 1, height: Math.max(1, 1.3 * scale), background: `linear-gradient(90deg, ${accent}, transparent)`}} />
  </div>
);

export const AccentRuleBar: React.FC<{color: string; widthPx: number; scale: number; progress?: number; centered?: boolean}> = ({
  color, widthPx, scale, progress = 1, centered = false,
}) => (
  <div style={{
    width: widthPx * scale * progress, height: Math.max(2, 2.5 * scale),
    backgroundColor: color, margin: centered ? "0 auto" : undefined,
  }} />
);

export const FloorSpotlightStage: React.FC<{
  leftPct: number; widthPct: number; bottomPct: number; warmGlow?: boolean;
}> = ({leftPct, widthPct, bottomPct, warmGlow = true}) => (
  <div style={{position: "absolute", left: `${leftPct}%`, width: `${widthPct}%`, top: `${bottomPct - 6}%`, height: "18%", pointerEvents: "none"}}>
    {warmGlow && (
      <div style={{
        position: "absolute", inset: "0% -10% -14% -10%",
        background: "radial-gradient(ellipse at center, rgba(197,160,89,0.34) 0%, rgba(197,160,89,0.10) 48%, transparent 76%)",
      }} />
    )}
    <div style={{
      position: "absolute", left: "12%", right: "12%", top: "24%", height: "42%",
      background: "radial-gradient(ellipse at center, rgba(0,0,0,0.92) 0%, rgba(0,0,0,0.52) 55%, transparent 80%)",
      filter: "blur(7px)",
    }} />
  </div>
);

export const SourcePillBar: React.FC<{
  text: string; accent: string; textColor: string; bgFill: string; scale: number; bottomPx: number; opacity?: number;
}> = ({text, accent, textColor, bgFill, scale, bottomPx, opacity = 1}) => (
  <div style={{
    position: "absolute", bottom: bottomPx * scale, left: 72 * scale, right: 72 * scale,
    display: "flex", alignItems: "center", gap: 18 * scale, opacity,
  }}>
    <div style={{flex: 1, height: Math.max(1, 1.2 * scale), background: `linear-gradient(90deg, transparent, ${accent})`}} />
    <div style={{
      padding: `${7 * scale}px ${22 * scale}px`, border: `${Math.max(1, 1.2 * scale)}px solid ${accent}`,
      borderRadius: 999 * scale, backgroundColor: bgFill,
      fontFamily: FONT_FAMILIES.sans, fontSize: 15 * scale, color: textColor, letterSpacing: "0.03em", whiteSpace: "nowrap",
    }}>{text}</div>
    <div style={{flex: 1, height: Math.max(1, 1.2 * scale), background: `linear-gradient(90deg, ${accent}, transparent)`}} />
  </div>
);
