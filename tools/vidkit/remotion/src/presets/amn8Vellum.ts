import {NicheThemePack} from "../core/schema";

export interface VellumSurfaceTokens {
  marginPaper: string;
  landLight: string;
  landWarm: string;
  seaBase: string;
  seaDeep: string;
  coastStroke: string;
  borderDash: string;
  riverStroke: string;
  inkPrimary: string;
  inkSecondary: string;
  goldCore: string;
  goldHighlight: string;
  goldCasing: string;
  networkDark: string;
  spurCrimson: string;
  sphereFill: string;
  frameOuter: string;
  frameInner: string;
  legendFill: string;
  capsTrackingEm: number;
}

function rgbCss(rgb: [number, number, number], alpha?: number): string {
  return alpha === undefined
    ? `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`
    : `rgba(${rgb[0]}, ${rgb[1]}, ${rgb[2]}, ${alpha})`;
}

function mixRgb(a: [number, number, number], b: [number, number, number], t: number): [number, number, number] {
  return [
    Math.round(a[0] + (b[0] - a[0]) * t),
    Math.round(a[1] + (b[1] - a[1]) * t),
    Math.round(a[2] + (b[2] - a[2]) * t),
  ];
}

/**
 * Derives historical vellum cartographic tokens directly from NichePack (`pack.json`)
 * so `pack.json` stays the single source of truth for palette and typography metrics.
 */
export function resolveVellumTokens(pack: NicheThemePack): VellumSurfaceTokens {
  const t = pack.theme;
  const warmVellum = mixRgb(t.paper, t.accent, 0.22);
  const deepVellum = mixRgb(t.paper, t.accent_deep, 0.24);
  const mineralSea = mixRgb(t.patina, t.paper, 0.56);
  const deepSea = mixRgb(t.patina, t.paper, 0.34);
  const sepiaInk = mixRgb(t.ink, t.accent_deep, 0.16);

  return {
    marginPaper: rgbCss(mixRgb(warmVellum, t.accent_deep, 0.08)),
    landLight: rgbCss(warmVellum),
    landWarm: rgbCss(deepVellum),
    seaBase: rgbCss(mineralSea),
    seaDeep: rgbCss(deepSea),
    coastStroke: rgbCss(mixRgb(t.accent_deep, t.ink, 0.35)),
    borderDash: rgbCss(mixRgb(t.accent_deep, t.ink, 0.18), 0.56),
    riverStroke: rgbCss(mixRgb(t.patina, t.accent_deep, 0.45), 0.62),
    inkPrimary: rgbCss(sepiaInk),
    inkSecondary: rgbCss(mixRgb(sepiaInk, t.accent_deep, 0.28)),
    goldCore: rgbCss(mixRgb(t.accent, [212, 158, 44], 0.48)),
    goldHighlight: rgbCss(mixRgb(t.accent, [246, 214, 128], 0.55)),
    goldCasing: rgbCss(mixRgb(t.accent_deep, t.ink, 0.48)),
    networkDark: rgbCss(mixRgb(t.ink, [58, 46, 56], 0.38)),
    spurCrimson: "#9D4327",
    sphereFill: rgbCss(mixRgb(t.accent, [224, 158, 58], 0.52)),
    frameOuter: rgbCss(mixRgb(t.accent_deep, t.ink, 0.32)),
    frameInner: rgbCss(mixRgb(t.accent_deep, t.paper, 0.25)),
    legendFill: rgbCss(mixRgb(warmVellum, t.paper, 0.38), 0.95),
    capsTrackingEm: t.caps_tracking ?? 0.12,
  };
}
