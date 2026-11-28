import React, {useMemo} from "react";
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from "remotion";
import {easeInOutCubic, easeOutCubic, segmentProgress} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {LocalFontProvider} from "../core/Typography";
import {BridgeInputProps, LegendItemSpec, validateBridgeInput} from "../core/schema";
import {resolveVellumTokens} from "../presets/amn8Vellum";
import {HistoricalMapBaseLayers} from "./HistoricalMapBaseLayers";
import {HistoricalMapDefs} from "./HistoricalMapDefs";
import {MapLegendCard} from "./HistoricalMapMotifs";
import {CartoucheChrome, ContactSpheresLayer, HubStopsLayer, RoutesAndMotifsLayer} from "./HistoricalMapOverlays";
import {buildMapGeometry, useGisPayload} from "./useGisPayload";

export const HISTORICAL_MAP_VERSION = "1.1.0";

const DEFAULT_LEGEND: LegendItemSpec[] = [
  {tier: "gold", label: {en: "Main overland / sea relay", vi: "Trục tiếp sức đường bộ & đường biển"}},
  {tier: "dark", label: {en: "Overlapping network routes", vi: "Mạng lưới nhánh đan xen"}},
  {tier: "dashed", label: {en: "Maritime / secondary spur", vi: "Nhánh ốc đảo & hải trình phụ"}},
  {tier: "zone", label: {en: "Sphere of cultural contact", vi: "Vùng giao thoa tiếp xúc văn hóa"}},
];

export const HistoricalMap: React.FC<BridgeInputProps> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput(rawInput), [rawInput]);
  const {assetBaseUrl, themePack, props, lang, alpha} = input;
  const {width, height, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const gis = useGisPayload(assetBaseUrl, props);
  const tokens = useMemo(() => resolveVellumTokens(themePack), [themePack]);
  const scale = width / 1920;
  const margin = Math.round(18 * scale);
  const geometry = useMemo(() => buildMapGeometry(gis, props, width, height, margin), [gis, props, width, height, margin]);
  if (!gis) return null;

  const normTime = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const camZoom = 1 + (props.cameraPush ?? 0.028) * easeInOutCubic(normTime);
  const vw = width / camZoom;
  const vh = height / camZoom;
  const vx = 0.54 * (width - vw);
  const vy = 0.48 * (height - vh);
  const isTransparent = alpha === "straight_rgba";

  return (
    <LocalFontProvider assetBaseUrl={assetBaseUrl} themePack={themePack}>
      <AbsoluteFill style={{backgroundColor: isTransparent ? "transparent" : tokens.marginPaper, overflow: "hidden"}}>
        <div style={{position: "absolute", left: margin, top: margin, width: width - margin * 2, height: height - margin * 2, overflow: "hidden"}}>
          <svg width={width} height={height} viewBox={`${vx.toFixed(3)} ${vy.toFixed(3)} ${vw.toFixed(3)} ${vh.toFixed(3)}`} shapeRendering="geometricPrecision" style={{position: "absolute", left: -margin, top: -margin}}>
            <HistoricalMapDefs tokens={tokens} geometry={geometry} scale={scale} />
            <HistoricalMapBaseLayers width={width} height={height} scale={scale} lang={lang} demUrl={`${assetBaseUrl}/gis/${encodeURIComponent(props.reliefAsset || "ne_50m_sr_eurasia.png")}`} demLoaded={gis.demLoaded} isTransparent={isTransparent} tokens={tokens} geometry={geometry} />
            <ContactSpheresLayer zones={props.zones ?? []} geometry={geometry} normTime={normTime} scale={scale} tokens={tokens} />
            <RoutesAndMotifsLayer geometry={geometry} normTime={normTime} scale={scale} tokens={tokens} />
            <HubStopsLayer stops={props.stops} geometry={geometry} normTime={normTime} scale={scale} lang={lang} tokens={tokens} />
            {!isTransparent && <rect x={0} y={0} width={width} height={height} filter="url(#paper-grain)" pointerEvents="none" />}
          </svg>
        </div>
        <CartoucheChrome width={width} height={height} margin={margin} scale={scale} lang={lang} pxPer1000Km={geometry.pxPer1000Km}
          titleAlpha={easeOutCubic(segmentProgress(normTime, 0, 0.14))} title={resolveText(props.title, lang)} subtitle={resolveText(props.subtitle, lang)} isTransparent={isTransparent} tokens={tokens} />
        <MapLegendCard box={props.legendBox ?? [0.695, 0.685, 0.966, 0.895]} width={width} height={height} scale={scale} lang={lang}
          title={props.legendTitle} items={props.legendItems ?? DEFAULT_LEGEND} note={props.legendNote} tokens={tokens} opacity={easeOutCubic(segmentProgress(normTime, 0, 0.14))} />
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
