import React, {useMemo} from "react";
import {AbsoluteFill, Img, useCurrentFrame, useVideoConfig} from "remotion";
import {easeInOutCubic, easeOutCubic, segmentProgress} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES, LocalFontProvider, pickDisplayFont} from "../core/Typography";
import {BridgeInputProps, TwoObjectComparisonProps, validateBridgeInput} from "../core/schema";
import {moodForVariant, resolveAssetUrl, resolveBgUrl, resolveMuseumTokens, resolveOrnUrl, VariantMood} from "../presets/amn8MuseumTheme";
import {AccentRuleBar, BackdropImage, FlankedTagRule, FloorSpotlightStage} from "./MuseumChrome";
import {MetallicSpecularSweep, MuseumWebGLStage} from "./MuseumWebGLStage";

export const TWO_OBJECT_COMPARISON_VERSION = "1.1.0";

const ComparisonColumn: React.FC<{
  side: "left" | "right"; imgSrc: string; eyebrow: string; title: string; catalog: string;
  isPlinth: boolean; hasWebgl: boolean; mood: VariantMood; displayFont: string; scale: number; progress: number; zoom: number; sweepNorm?: number;
}> = ({side, imgSrc, eyebrow, title, catalog, isPlinth, hasWebgl, mood, displayFont, scale, progress, zoom, sweepNorm}) => {
  const leftPx = side === "left" ? 130 : 1030;
  return (
    <div style={{position: "absolute", left: leftPx * scale, top: 210 * scale, width: 760 * scale, height: 610 * scale, opacity: progress}}>
      {!mood.isLight && <FloorSpotlightStage leftPct={4} widthPct={92} bottomPct={isPlinth ? 63 : 67} warmGlow={!isPlinth} />}
      {isPlinth && !hasWebgl && (
        <div style={{
          position: "absolute", left: "20%", right: "20%", top: "59%", height: "14%",
          background: "linear-gradient(180deg, #4C4233 0%, #241F18 100%)",
          borderTop: `${Math.max(1, 1.5 * scale)}px solid rgba(197,160,89,0.45)`, boxShadow: "0 18px 34px rgba(0,0,0,0.85)",
        }} />
      )}
      <div style={{
        position: "absolute", left: 0, right: 0, top: 0, height: 390 * scale,
        display: "flex", alignItems: "flex-end", justifyContent: "center",
        transform: `scale(${zoom.toFixed(4)}) translateY(${((1 - progress) * 14 * scale).toFixed(2)}px)`,
      }}>
        <div style={{position: "relative", width: "82%", height: "94%", display: "flex", alignItems: "flex-end", justifyContent: "center"}}>
          <Img src={imgSrc} style={{
            maxWidth: "100%", maxHeight: "100%", objectFit: "contain",
            filter: mood.isLight ? "drop-shadow(0 12px 18px rgba(45,35,20,0.28))" : "drop-shadow(0 12px 26px rgba(0,0,0,0.82))",
          }} />
          {sweepNorm !== undefined && <MetallicSpecularSweep normTime={sweepNorm} maskUrl={imgSrc} />}
        </div>
      </div>
      <div style={{position: "absolute", left: 0, right: 0, top: 438 * scale, textAlign: "center"}}>
        <div style={{fontFamily: FONT_FAMILIES.sans, fontSize: 16 * scale, fontWeight: 600, letterSpacing: "0.20em", color: mood.accentColor, textTransform: "uppercase"}}>{eyebrow}</div>
        <div style={{fontFamily: displayFont, fontSize: 36 * scale, fontWeight: 600, color: mood.titleColor, marginTop: 6 * scale}}>{title}</div>
        <div style={{fontFamily: FONT_FAMILIES.sans, fontSize: 16 * scale, letterSpacing: "0.14em", color: mood.bodyColor, marginTop: 6 * scale, opacity: 0.85}}>{catalog}</div>
        <div style={{marginTop: 12 * scale}}><AccentRuleBar color={mood.accentColor} widthPx={88} scale={scale} progress={progress} centered /></div>
      </div>
    </div>
  );
};

const ComparisonHeaderChrome: React.FC<{
  topTag: string; title: string; ornUrl: string; displayFont: string; mood: VariantMood; scale: number; progress: number;
}> = ({topTag, title, ornUrl, displayFont, mood, scale, progress}) => (
  <>
    <FlankedTagRule tag={topTag} accent={mood.accentColor} scale={scale} topPx={42} fontSize={17} reveal={progress} />
    <div style={{position: "absolute", top: 76 * scale, left: 80 * scale, right: 80 * scale, textAlign: "center", fontFamily: displayFont, fontSize: 52 * scale, fontWeight: 600, color: mood.titleColor, opacity: progress}}>
      {title}
    </div>
    <div style={{position: "absolute", top: 158 * scale, left: 210 * scale, right: 210 * scale, display: "flex", alignItems: "center", gap: 18 * scale, opacity: progress}}>
      <div style={{flex: 1, height: Math.max(1, 1.4 * scale), background: `linear-gradient(90deg, transparent, ${mood.accentColor})`}} />
      <Img src={ornUrl} style={{width: 28 * scale, height: 28 * scale, objectFit: "contain"}} />
      <div style={{flex: 1, height: Math.max(1, 1.4 * scale), background: `linear-gradient(90deg, ${mood.accentColor}, transparent)`}} />
    </div>
    <div style={{position: "absolute", left: "50%", top: 222 * scale, height: 550 * scale, width: Math.max(1, 1.4 * scale), background: `linear-gradient(180deg, transparent, ${mood.ruleColor}, transparent)`, opacity: progress}} />
  </>
);

export const TwoObjectComparison: React.FC<BridgeInputProps<TwoObjectComparisonProps>> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput<TwoObjectComparisonProps>(rawInput), [rawInput]);
  const props = input.props;
  const variant = props.variant || "C1";
  const {width, height, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const scale = width / 1920;
  const tk = useMemo(() => resolveMuseumTokens(input.themePack), [input.themePack]);
  const mood = useMemo(() => moodForVariant(variant, tk), [variant, tk]);
  const norm = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const headP = easeOutCubic(segmentProgress(norm, 0.0, 0.18));
  const zoom = 1 + 0.028 * easeInOutCubic(norm);
  const displayFont = pickDisplayFont(input.lang);
  const useWebgl = props.webgl !== false && !mood.isLight;
  const darkGrad = "radial-gradient(circle at 50% 45%, rgba(197,160,89,0.06) 0%, rgba(13,15,18,0.58) 76%)";

  return (
    <LocalFontProvider assetBaseUrl={input.assetBaseUrl} themePack={input.themePack}>
      <AbsoluteFill style={{backgroundColor: mood.isLight ? tk.vellum : tk.darkBg, overflow: "hidden"}}>
        <BackdropImage src={resolveBgUrl(input.assetBaseUrl, props.backdrop, mood.bgId)} scaleFactor={1 + 0.015 * norm} overlayGradient={mood.isLight ? undefined : darkGrad} />
        {useWebgl && <MuseumWebGLStage width={width} height={height} normTime={norm} spotXs={[0.265, 0.735]} showCones showDust showPlinths={variant === "C3"} plinthY={-0.31} goldHex={tk.gold} />}
        <ComparisonHeaderChrome topTag={resolveText(props.topTag, input.lang)} title={resolveText(props.title, input.lang)} ornUrl={resolveOrnUrl(input.assetBaseUrl, props.ornament || "ORN-03")} displayFont={displayFont} mood={mood} scale={scale} progress={headP} />
        <ComparisonColumn side="left" imgSrc={resolveAssetUrl(input.assetBaseUrl, props.left.imageAsset)} eyebrow={resolveText(props.left.eyebrow, input.lang)} title={resolveText(props.left.title, input.lang)} catalog={resolveText(props.left.catalog, input.lang)} isPlinth={variant === "C3"} hasWebgl={useWebgl} mood={mood} displayFont={displayFont} scale={scale} progress={easeOutCubic(segmentProgress(norm, 0.06, 0.30))} zoom={zoom} sweepNorm={props.specularSweep !== false && !mood.isLight ? norm : undefined} />
        <ComparisonColumn side="right" imgSrc={resolveAssetUrl(input.assetBaseUrl, props.right.imageAsset)} eyebrow={resolveText(props.right.eyebrow, input.lang)} title={resolveText(props.right.title, input.lang)} catalog={resolveText(props.right.catalog, input.lang)} isPlinth={variant === "C3"} hasWebgl={useWebgl} mood={mood} displayFont={displayFont} scale={scale} progress={easeOutCubic(segmentProgress(norm, 0.24, 0.50))} zoom={zoom} sweepNorm={props.specularSweep !== false && !mood.isLight ? norm : undefined} />
        {props.conclusion && (
          <div style={{position: "absolute", top: 822 * scale, left: 240 * scale, right: 240 * scale, textAlign: "center", fontFamily: FONT_FAMILIES.serif, fontStyle: "italic", fontSize: 32 * scale, color: mood.accentColor, opacity: easeOutCubic(segmentProgress(norm, 0.44, 0.68))}}>
            {resolveText(props.conclusion, input.lang)}
          </div>
        )}
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
