import {NicheThemePack} from "../core/schema";

const BG_FILES: Record<string, string> = {
  "BG-01": "BG-01_dark-museum.png",
  "BG-02": "BG-02_parchment.png",
  "BG-03": "BG-03_indigo-pattern.png",
  "BG-04": "BG-04_architecture-blur.png",
  "BG-05": "BG-05_ink-landscape.png",
  "BG-06": "BG-06_asia-map.png",
  "BG-07": "BG-07_stone-texture.png",
  "BG-08": "BG-08_washed-paper.png",
};

const ORN_FILES: Record<string, string> = {
  "ORN-01": "ORN-01_cloud.png",
  "ORN-02": "ORN-02_seigaiha.png",
  "ORN-03": "ORN-03_blossom.png",
  "ORN-04": "ORN-04_lotus.png",
  "ORN-05": "ORN-05_key-fret.png",
  "ORN-06": "ORN-06_medallion.png",
  "ORN-07": "ORN-07_brush-stroke.png",
  "ORN-08": "ORN-08_torn-paper.png",
};

export interface MuseumTokens {
  darkBg: string;
  slate: string;
  bronze: string;
  gold: string;
  cream: string;
  vellum: string;
  patina: string;
  crimson: string;
}

function rgbStr(rgb: [number, number, number] | undefined, fallback: string): string {
  return rgb ? `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})` : fallback;
}

export function resolveMuseumTokens(pack: NicheThemePack): MuseumTokens {
  const t = pack.theme;
  return {
    darkBg: rgbStr(t.ink, "#0D0F12"),
    slate: rgbStr(t.stroke, "#2B2E34"),
    bronze: rgbStr(t.accent_deep, "#574935"),
    gold: rgbStr(t.accent, "#C5A059"),
    cream: rgbStr(t.text, "#E8DFC9"),
    vellum: rgbStr(t.paper, "#F3EAD8"),
    patina: rgbStr(t.patina, "#7F8C8D"),
    crimson: rgbStr(t.source_record, "#7A1F1F"),
  };
}

export function resolveBgUrl(assetBaseUrl: string, ref?: string, fallbackId = "BG-01"): string {
  const key = ref && ref.startsWith("bg:") ? ref.slice(3) : (ref || fallbackId);
  const bgFile = BG_FILES[key];
  if (bgFile) return `${assetBaseUrl}/niche/Channel/visual-assets/bg/${encodeURIComponent(bgFile)}`;
  return `${assetBaseUrl}/assets/${encodeURIComponent(key)}`;
}

export function resolveOrnUrl(assetBaseUrl: string, ref = "ORN-03"): string {
  const key = ref.startsWith("orn:") ? ref.slice(4) : ref;
  const ornFile = ORN_FILES[key];
  if (ornFile) return `${assetBaseUrl}/niche/Channel/visual-assets/ornaments/${encodeURIComponent(ornFile)}`;
  return `${assetBaseUrl}/niche/Channel/visual-assets/ornaments/${encodeURIComponent(key)}`;
}

export function resolveAssetUrl(assetBaseUrl: string, file: string): string {
  return `${assetBaseUrl}/assets/${encodeURIComponent(file)}`;
}

export interface VariantMood {
  isLight: boolean;
  bgId: string;
  titleColor: string;
  bodyColor: string;
  accentColor: string;
  ruleColor: string;
}

export function moodForVariant(variant: string, tk: MuseumTokens): VariantMood {
  if (variant === "A2" || variant === "B2" || variant === "C2") {
    return {
      isLight: true,
      bgId: variant === "B2" ? "BG-05" : "BG-02",
      titleColor: tk.darkBg,
      bodyColor: tk.bronze,
      accentColor: tk.bronze,
      ruleColor: "rgba(87, 73, 53, 0.45)",
    };
  }
  const bgId = variant === "A3" ? "BG-04" : variant === "B3" ? "BG-03" : "BG-01";
  return {
    isLight: false,
    bgId,
    titleColor: tk.vellum,
    bodyColor: tk.cream,
    accentColor: tk.gold,
    ruleColor: "rgba(197, 160, 89, 0.50)",
  };
}
