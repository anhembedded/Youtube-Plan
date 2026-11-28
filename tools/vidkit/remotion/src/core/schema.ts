export type LocalizedText = string | Record<string, string>;

export interface ThemeTokens {
  background: [number, number, number];
  accent: [number, number, number];
  text: [number, number, number];
  stroke: [number, number, number];
  paper: [number, number, number];
  ink: [number, number, number];
  accent_deep: [number, number, number];
  patina: [number, number, number];
  rule: [number, number, number];
  rule_weight: number;
  caps_tracking: number;
}

export interface NicheThemePack {
  name: string;
  font_family: string;
  fonts: Record<string, string>;
  theme: ThemeTokens;
  subtitles: {
    size: number;
    bottom: number;
    edge: number;
    highlight: boolean;
  };
}

export interface MapZoneSpec {
  id: string;
  lon: number;
  lat: number;
  radiusDeg: number;
  revealAt?: number;
}

export interface MapRouteSpec {
  id: string;
  tier: "gold" | "dark" | "dashed";
  points: [number, number][];
  startAt?: number;
  endAt?: number;
  arrows?: number[];
  motif?: "camels" | "ship";
  motifProgressRange?: [number, number];
}

export interface MapStopSpec {
  id: string;
  lon: number;
  lat: number;
  name: LocalizedText;
  subname?: LocalizedText;
  note?: LocalizedText;
  labelOffset?: [number, number];
  align?: "left" | "center" | "right";
  revealAt?: number;
}

export interface RegionArcLabelSpec {
  id: string;
  text: LocalizedText;
  points: [number, number][];
  kind: "region" | "sea";
}

export interface LegendItemSpec {
  tier: "gold" | "dark" | "dashed" | "zone";
  label: LocalizedText;
}

export interface HistoricalMapProps {
  window: [number, number, number, number]; // [lonMin, lonMax, latMin, latMax]
  title: LocalizedText;
  subtitle?: LocalizedText;
  zones?: MapZoneSpec[];
  routes: MapRouteSpec[];
  stops: MapStopSpec[];
  regionLabels?: RegionArcLabelSpec[];
  legendTitle?: LocalizedText;
  legendItems?: LegendItemSpec[];
  legendNote?: LocalizedText;
  legendBox?: [number, number, number, number];
  showBorders?: boolean;
  showRivers?: boolean;
  showLakes?: boolean;
  showRelief?: boolean;
  cameraPush?: number;
}

export interface BridgeInputProps {
  schemaVersion: 1;
  component: string;
  componentVersion: string;
  width: number;
  height: number;
  fps: number;
  frames: number;
  alpha: "opaque" | "straight_rgba";
  lang: string;
  assetBaseUrl: string;
  themePack: NicheThemePack;
  props: HistoricalMapProps;
}

function assertFinite(val: unknown, name: string): number {
  if (typeof val !== "number" || !Number.isFinite(val)) {
    throw new Error(`Invalid or missing numeric field '${name}': got ${JSON.stringify(val)}`);
  }
  return val;
}

export function validateBridgeInput(raw: unknown): BridgeInputProps {
  if (!raw || typeof raw !== "object") {
    throw new Error("Bridge input must be a non-null object");
  }
  const obj = raw as Record<string, unknown>;
  if (obj.schemaVersion !== 1) {
    throw new Error(`Unsupported bridge schemaVersion: ${String(obj.schemaVersion)}`);
  }
  if (typeof obj.component !== "string" || !obj.component.trim()) {
    throw new Error("Bridge input missing non-empty 'component'");
  }
  const width = assertFinite(obj.width, "width");
  const height = assertFinite(obj.height, "height");
  const fps = assertFinite(obj.fps, "fps");
  const frames = assertFinite(obj.frames, "frames");
  if (width < 2 || height < 2 || fps <= 0 || frames < 1) {
    throw new Error(`Invalid composition dimensions: ${width}x${height} @ ${fps}fps (${frames} frames)`);
  }
  if (obj.alpha !== "opaque" && obj.alpha !== "straight_rgba") {
    throw new Error(`Invalid alpha mode '${String(obj.alpha)}'`);
  }
  const pack = obj.themePack as NicheThemePack | undefined;
  if (!pack || !pack.theme || !Array.isArray(pack.theme.accent) || !Array.isArray(pack.theme.paper)) {
    throw new Error("Bridge input missing NichePack design tokens ('themePack.theme')");
  }
  if (obj.component === "HistoricalMap") {
    const p = obj.props as HistoricalMapProps | undefined;
    if (!p || !Array.isArray(p.window) || p.window.length !== 4) {
      throw new Error("HistoricalMap requires props.window = [lonMin, lonMax, latMin, latMax]");
    }
    const [lon0, lon1, lat0, lat1] = p.window.map((v, i) => assertFinite(v, `window[${i}]`));
    if (lon0 >= lon1 || lat0 >= lat1 || lon0 < -180 || lon1 > 180 || lat0 < -90 || lat1 > 90) {
      throw new Error(`HistoricalMap window out of geographic bounds: [${lon0}, ${lon1}, ${lat0}, ${lat1}]`);
    }
    if (!Array.isArray(p.routes) || p.routes.length === 0) {
      throw new Error("HistoricalMap requires at least one route in props.routes");
    }
    for (const r of p.routes) {
      if (!Array.isArray(r.points) || r.points.length < 2) {
        throw new Error(`Route '${r.id}' must contain at least 2 [lon, lat] coordinates`);
      }
    }
    if (!Array.isArray(p.stops) || p.stops.length === 0) {
      throw new Error("HistoricalMap requires at least one hub stop in props.stops");
    }
  }
  return obj as unknown as BridgeInputProps;
}
