import React from "react";
import {Composition} from "remotion";
import {HistoricalMap, HISTORICAL_MAP_VERSION} from "./components/HistoricalMap";
import {BridgeInputProps} from "./core/schema";

const DEFAULT_INPUT: BridgeInputProps = {
  schemaVersion: 1,
  component: "HistoricalMap",
  componentVersion: HISTORICAL_MAP_VERSION,
  width: 1920,
  height: 1080,
  fps: 30,
  frames: 90,
  alpha: "opaque",
  lang: "en",
  assetBaseUrl: "http://127.0.0.1:0",
  themePack: {
    name: "AMN-8",
    font_family: "BeVietnamPro",
    fonts: {},
    theme: {
      background: [171, 171, 171],
      accent: [206, 175, 91],
      text: [255, 255, 255],
      stroke: [20, 20, 20],
      paper: [243, 240, 233],
      ink: [31, 31, 33],
      accent_deep: [150, 122, 52],
      patina: [104, 114, 98],
      rule: [120, 120, 118],
      rule_weight: 1,
      caps_tracking: 0.12,
    },
    subtitles: {
      size: 48,
      bottom: 0.84,
      edge: 0.12,
      highlight: true,
    },
  },
  props: {
    window: [38, 145, 16, 52],
    title: "A Multi-Stage Relay\nAcross Asia.",
    routes: [
      {
        id: "main",
        tier: "gold",
        points: [
          [47.09, 34.39],
          [135.8, 34.69],
        ],
      },
    ],
    stops: [
      {
        id: "nara",
        lon: 135.8,
        lat: 34.69,
        name: "NARA",
      },
    ],
  },
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="HistoricalMap"
        component={HistoricalMap as unknown as React.FC<Record<string, unknown>>}
        durationInFrames={90}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={DEFAULT_INPUT as unknown as Record<string, unknown>}
        calculateMetadata={({props}) => {
          const p = props as unknown as BridgeInputProps;
          return {
            width: Math.max(2, Math.round(p.width || 1920)),
            height: Math.max(2, Math.round(p.height || 1080)),
            fps: Math.max(1, Math.round(p.fps || 30)),
            durationInFrames: Math.max(1, Math.round(p.frames || 90)),
          };
        }}
      />
    </>
  );
};
