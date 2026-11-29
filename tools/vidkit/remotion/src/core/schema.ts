import {validateBridgeInput as validateRawBridge} from "./layoutMath.mjs";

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
  source_record?: [number, number, number];
}

export interface NicheThemePack {
  name: string;
  font_family: string;
  fonts: Record<string, string>;
  theme: ThemeTokens;
  subtitles: {size: number; bottom: number; edge: number; highlight: boolean};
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
  tone?: "land" | "sea";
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
  window: [number, number, number, number];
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
  reliefAsset?: string;
  reliefBounds?: [number, number, number, number];
  cameraPush?: number;
}

export interface ArtifactHeroProps {
  topCredit?: LocalizedText;
  topTag: LocalizedText;
  eyebrow: LocalizedText;
  title: LocalizedText;
  subtitle?: LocalizedText;
  specLines: LocalizedText[];
  imageAsset: string;
  backdrop?: string;
  cameraPush?: number;
  webgl?: boolean;
  specularSweep?: boolean;
}

export interface ComparisonSideSpec {
  eyebrow: LocalizedText;
  title: LocalizedText;
  catalog: LocalizedText;
  imageAsset: string;
}

export interface TwoObjectComparisonProps {
  variant?: "C1" | "C2" | "C3";
  topTag: LocalizedText;
  title: LocalizedText;
  ornament?: string;
  left: ComparisonSideSpec;
  right: ComparisonSideSpec;
  conclusion?: LocalizedText;
  footer?: LocalizedText;
  backdrop?: string;
  webgl?: boolean;
  specularSweep?: boolean;
}

export interface ArchivalPlateItemSpec {
  title: LocalizedText;
  subtitle: LocalizedText;
  imageAsset: string;
  aspect?: "portrait" | "wide";
}

export interface ArchivalPairedPlatesProps {
  variant?: "B1" | "B2" | "B3";
  frameStyle?: "archival" | "cutout";
  topTag: LocalizedText;
  title: LocalizedText;
  subtitle?: LocalizedText;
  left: ArchivalPlateItemSpec;
  right: ArchivalPlateItemSpec;
  sourcePill: LocalizedText;
  backdrop?: string;
}

export interface TimelineItemSpec {
  dateBadge: LocalizedText;
  heading: LocalizedText;
  detail: LocalizedText;
}

export interface TimelineEventCardProps {
  variant?: "A1" | "A2" | "A3";
  eyebrow: LocalizedText;
  title: LocalizedText;
  items: TimelineItemSpec[];
  statValue: LocalizedText;
  statLabel: LocalizedText;
  backdrop?: string;
  highlightBrush?: string;
}

export interface VillageMotionSpikeProps {
  title?: LocalizedText;
  segmentOffsetSec?: number;
  assets: {
    bgVillage: string;
    skyDusk: string;
    fgFence: string;
    stiltHuts: string;
    coconutPalm: string;
    smokePlume: string;
    dustPuff: string;
    jeepChassis: string;
    jeepWheel: string;
    oilLamp: string;
    walkFrames: string[];
  };
  frontWheelAnchor: [number, number];
  rearWheelAnchor: [number, number];
  jeepChassisSize: [number, number];
  wheelScaleVsIsolated: number;
}

export interface BridgeInputProps<P = HistoricalMapProps> {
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
  props: P;
}

export function validateBridgeInput<P = HistoricalMapProps>(raw: unknown): BridgeInputProps<P> {
  return validateRawBridge(raw) as BridgeInputProps<P>;
}
