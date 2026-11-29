import React from "react";
import {Composition} from "remotion";
import {ARCHIVAL_PAIRED_PLATES_VERSION, ArchivalPairedPlates} from "./components/ArchivalPairedPlates";
import {ARTIFACT_HERO_VERSION, ArtifactHeroShowcase} from "./components/ArtifactHeroShowcase";
import {HISTORICAL_MAP_VERSION, HistoricalMap} from "./components/HistoricalMap";
import {TIMELINE_EVENT_CARD_VERSION, TimelineEventCard} from "./components/TimelineEventCard";
import {TWO_OBJECT_COMPARISON_VERSION, TwoObjectComparison} from "./components/TwoObjectComparison";
import {VILLAGE_MOTION_SPIKE_VERSION, VillageMotionSpike} from "./components/VillageMotionSpike";
import {BridgeInputProps} from "./core/schema";

const BASE_THEME: BridgeInputProps["themePack"] = {
  name: "AMN-8",
  font_family: "BeVietnamPro",
  fonts: {},
  theme: {
    background: [171, 171, 171],
    accent: [197, 160, 89],
    text: [232, 223, 201],
    stroke: [43, 46, 52],
    paper: [243, 234, 216],
    ink: [13, 15, 18],
    accent_deep: [87, 73, 53],
    patina: [127, 140, 141],
    source_record: [122, 31, 31],
    rule: [120, 120, 118],
    rule_weight: 1,
    caps_tracking: 0.12,
  },
  subtitles: {size: 48, bottom: 0.84, edge: 0.12, highlight: true},
};

function makeDefault<P>(component: string, componentVersion: string, props: P): BridgeInputProps<P> {
  return {
    schemaVersion: 1, component, componentVersion, width: 1920, height: 1080, fps: 30, frames: 90,
    alpha: "opaque", lang: "en", assetBaseUrl: "http://127.0.0.1:0", themePack: BASE_THEME, props,
  };
}

function calcBridgeMeta({props}: {props: Record<string, unknown>}) {
  const p = props as unknown as BridgeInputProps;
  return {
    width: Math.max(2, Math.round(p.width || 1920)),
    height: Math.max(2, Math.round(p.height || 1080)),
    fps: Math.max(1, Math.round(p.fps || 30)),
    durationInFrames: Math.max(1, Math.round(p.frames || 90)),
  };
}

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="HistoricalMap" component={HistoricalMap as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={90} fps={30} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("HistoricalMap", HISTORICAL_MAP_VERSION, {
        window: [38, 145, 16, 52], title: "Across Asia", routes: [{id: "r", tier: "gold", points: [[47, 34], [135, 34]]}],
        stops: [{id: "n", lon: 135, lat: 34, name: "NARA"}],
      }) as unknown as Record<string, unknown>} />
    <Composition id="ArtifactHeroShowcase" component={ArtifactHeroShowcase as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={90} fps={30} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("ArtifactHeroShowcase", ARTIFACT_HERO_VERSION, {
        topTag: "AMN-8 · EARLY JAPAN", eyebrow: "NARA, JAPAN · 8TH CENTURY", title: "Gigaku Mask",
        specLines: ["Carved & lacquered wood"], imageAsset: "VA-30a_mask-cutout.png",
      }) as unknown as Record<string, unknown>} />
    <Composition id="TwoObjectComparison" component={TwoObjectComparison as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={90} fps={30} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("TwoObjectComparison", TWO_OBJECT_COMPARISON_VERSION, {
        variant: "C1", topTag: "AMN-8 · PRECEDENTS", title: "Comparison",
        left: {eyebrow: "IRAN", title: "Royal Ewer", catalog: "CMA 1961.200", imageAsset: "VA-30b_ewer-cutout.png"},
        right: {eyebrow: "IRAN", title: "Winged Horses Plate", catalog: "MET 63.152", imageAsset: "VA-30c_plate-cutout.png"},
      }) as unknown as Record<string, unknown>} />
    <Composition id="ArchivalPairedPlates" component={ArchivalPairedPlates as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={90} fps={30} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("ArchivalPairedPlates", ARCHIVAL_PAIRED_PLATES_VERSION, {
        variant: "B1", topTag: "MEIJI REPLICAS", title: "Shoso-in Kugo Harps",
        left: {title: "Replica A", subtitle: "Tasseled", imageAsset: "VA-30d_kugo-left.png"},
        right: {title: "Replica B", subtitle: "Plain Timber", imageAsset: "VA-30e_kugo-right.png"},
        sourcePill: "SOURCE: Tokyo Imperial Museum (1900, PD)",
      }) as unknown as Record<string, unknown>} />
    <Composition id="TimelineEventCard" component={TimelineEventCard as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={90} fps={30} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("TimelineEventCard", TIMELINE_EVENT_CARD_VERSION, {
        variant: "A3", eyebrow: "756 CE · NARA", title: "Preserved Inside the Shoso-in Storehouse",
        items: [{dateBadge: "756 CE", heading: "Imperial Offering", detail: "Dedicated at Todai-ji"}],
        statValue: "~650", statLabel: "756 CE OFFERING",
      }) as unknown as Record<string, unknown>} />
    <Composition id="VillageMotionSpike" component={VillageMotionSpike as unknown as React.FC<Record<string, unknown>>}
      durationInFrames={720} fps={24} width={1920} height={1080} calculateMetadata={calcBridgeMeta}
      defaultProps={makeDefault("VillageMotionSpike", VILLAGE_MOTION_SPIKE_VERSION, {
        title: {vi: "SPIKE-01 · Làng Quê Chuyển Động"},
        segmentOffsetSec: 0,
        assets: {
          bgVillage: "bg_village_16x9.png",
          skyDusk: "sky_dusk_16x9.png",
          fgFence: "fg_village_fence_16x9.png",
          stiltHuts: "prop_stilt_huts.png",
          coconutPalm: "veg_coconut_palm.png",
          smokePlume: "vfx_smoke_plume.png",
          dustPuff: "vfx_dust_puff.png",
          jeepChassis: "vehicle_jeep_chassis.png",
          jeepWheel: "vehicle_jeep_wheel.png",
          oilLamp: "prop_oil_lamp.png",
          walkFrames: [
            "char_woman_walk_s01.png",
            "char_woman_walk_s02.png",
            "char_woman_walk_s03.png",
            "char_woman_walk_s04.png",
          ],
        },
        frontWheelAnchor: [177, 408],
        rearWheelAnchor: [724, 408],
        jeepChassisSize: [963, 525],
        wheelScaleVsIsolated: 0.9906,
      }) as unknown as Record<string, unknown>} />
  </>
);
