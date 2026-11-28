import {NicheThemePack} from "../core/schema";

export interface VellumSurfaceTokens {
  marginPaper: string;
  landHighlight: string;
  landLight: string;
  landWarm: string;
  seaBase: string;
  seaDeep: string;
  coastShadow: string;
  coastRim: string;
  coastStroke: string;
  borderDash: string;
  riverStroke: string;
  inkPrimary: string;
  inkSecondary: string;
  watermarkLand: string;
  watermarkSea: string;
  goldCore: string;
  goldHighlight: string;
  goldCasing: string;
  networkDark: string;
  routeBackdrop: string;
  spurCrimson: string;
  sphereFill: string;
  haloFill: string;
  markerFill: string;
  shadowDark: string;
  frameOuter: string;
  frameInner: string;
  legendFill: string;
  legendShadow: string;
  legendDivider: string;
  onSeaText: string;
  onSeaStroke: string;
  vignetteEdge: string;
  capsTrackingEm: number;
}

type Rgb = [number, number, number];

function rgbCss(rgb: Rgb, alpha?: number): string {
  return alpha === undefined ? `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})` : `rgba(${rgb[0]}, ${rgb[1]}, ${rgb[2]}, ${alpha})`;
}

function mixRgb(a: Rgb, b: Rgb, t: number): Rgb {
  return [
    Math.round(a[0] + (b[0] - a[0]) * t),
    Math.round(a[1] + (b[1] - a[1]) * t),
    Math.round(a[2] + (b[2] - a[2]) * t),
  ];
}

function resolveBaseSurfaceColors(t: NicheThemePack["theme"]) {
  const warmVellum = mixRgb(t.paper, t.accent, 0.22);
  const lightCream = mixRgb(warmVellum, t.text, 0.36);
  const deepVellum = mixRgb(t.paper, t.accent_deep, 0.24);
  const mineralSea = mixRgb(t.patina, t.paper, 0.36);
  const deepSea = mixRgb(t.patina, t.ink, 0.20);
  const sepiaInk = mixRgb(t.ink, t.accent_deep, 0.14);
  const crimson = t.source_record ?? mixRgb(t.accent_deep, t.ink, 0.28);
  return {warmVellum, lightCream, deepVellum, mineralSea, deepSea, sepiaInk, crimson};
}

export function resolveVellumTokens(pack: NicheThemePack): VellumSurfaceTokens {
  const t = pack.theme;
  const c = resolveBaseSurfaceColors(t);
  return {
    marginPaper: rgbCss(mixRgb(c.warmVellum, t.accent_deep, 0.08)),
    landHighlight: rgbCss(c.lightCream),
    landLight: rgbCss(c.warmVellum),
    landWarm: rgbCss(c.deepVellum),
    seaBase: rgbCss(c.mineralSea),
    seaDeep: rgbCss(c.deepSea),
    coastShadow: rgbCss(mixRgb(t.patina, t.ink, 0.44)),
    coastRim: rgbCss(c.lightCream),
    coastStroke: rgbCss(mixRgb(t.accent_deep, t.ink, 0.38)),
    borderDash: rgbCss(mixRgb(t.accent_deep, t.ink, 0.18), 0.52),
    riverStroke: rgbCss(mixRgb(t.patina, t.accent_deep, 0.45), 0.62),
    inkPrimary: rgbCss(c.sepiaInk),
    inkSecondary: rgbCss(mixRgb(c.sepiaInk, t.accent_deep, 0.22)),
    watermarkLand: rgbCss(mixRgb(t.accent_deep, t.ink, 0.32)),
    watermarkSea: rgbCss(mixRgb(t.ink, t.patina, 0.22)),
    goldCore: rgbCss(mixRgb(t.accent, mixRgb(t.accent, t.text, 0.25), 0.3)),
    goldHighlight: rgbCss(mixRgb(t.accent, t.text, 0.48)),
    goldCasing: rgbCss(mixRgb(t.accent_deep, t.ink, 0.48)),
    networkDark: rgbCss(mixRgb(t.ink, t.patina, 0.24)),
    routeBackdrop: rgbCss(c.lightCream),
    spurCrimson: rgbCss(c.crimson),
    sphereFill: rgbCss(mixRgb(t.accent, c.lightCream, 0.16)),
    haloFill: rgbCss(c.lightCream),
    markerFill: rgbCss(mixRgb(t.paper, t.text, 0.65)),
    shadowDark: rgbCss(t.ink),
    frameOuter: rgbCss(mixRgb(t.accent_deep, t.ink, 0.32)),
    frameInner: rgbCss(mixRgb(t.accent_deep, t.paper, 0.25)),
    legendFill: rgbCss(mixRgb(c.warmVellum, t.paper, 0.38), 0.95),
    legendShadow: rgbCss(t.ink, 0.2),
    legendDivider: rgbCss(mixRgb(t.accent_deep, t.ink, 0.25), 0.3),
    onSeaText: rgbCss(mixRgb(c.lightCream, t.text, 0.35)),
    onSeaStroke: rgbCss(mixRgb(t.ink, t.patina, 0.15)),
    vignetteEdge: rgbCss(mixRgb(t.ink, t.accent_deep, 0.3), 0.16),
    capsTrackingEm: t.caps_tracking ?? 0.12,
  };
}
