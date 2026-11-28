import React, {useMemo} from "react";
import {AbsoluteFill, Img, useCurrentFrame, useVideoConfig} from "remotion";
import {easeInOutCubic, easeOutCubic, segmentProgress} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES, LocalFontProvider, pickDisplayFont} from "../core/Typography";
import {ArchivalPairedPlatesProps, BridgeInputProps, validateBridgeInput} from "../core/schema";
import {moodForVariant, resolveAssetUrl, resolveBgUrl, resolveMuseumTokens, resolveOrnUrl, VariantMood} from "../presets/amn8MuseumTheme";
import {AccentRuleBar, BackdropImage, FlankedTagRule, SourcePillBar} from "./MuseumChrome";
import {MuseumWebGLStage} from "./MuseumWebGLStage";

export const ARCHIVAL_PAIRED_PLATES_VERSION = "1.2.0";

const FramedArchivalCard: React.FC<{
  side: "left" | "right"; imgSrc: string; title: string; subtitle: string; frameStyle: "archival" | "cutout";
  aspect: "portrait" | "wide"; mood: VariantMood; tkVellum: string; scale: number; progress: number; zoom: number;
}> = ({side, imgSrc, title, subtitle, frameStyle, aspect, mood, tkVellum, scale, progress, zoom}) => {
  const leftPx = side === "left" ? 180 : 1030;
  const isCutout = frameStyle === "cutout";
  const boxW = isCutout ? 340 : aspect === "wide" ? 460 : 248;
  const boxH = !isCutout && aspect === "wide" ? 378 : 472;
  const padV = !isCutout && aspect === "wide" ? 47 : 0;
  const bgFill = isCutout ? "transparent" : mood.isLight ? tkVellum : "rgba(13, 15, 18, 0.72)";
  const boxShadow = mood.isLight ? "0 14px 28px rgba(45,35,20,0.22)" : isCutout ? "0 16px 38px rgba(0,0,0,0.48)" : "0 0 64px rgba(197,160,89,0.16), 0 22px 44px rgba(0,0,0,0.85)";
  return (
    <div style={{position: "absolute", left: leftPx * scale, top: 205 * scale, width: 710 * scale, opacity: progress}}>
      <div style={{
        width: boxW * scale, height: boxH * scale, margin: `${padV * scale}px auto`,
        border: `${Math.max(1, (isCutout ? 1.5 : 2) * scale)}px solid ${isCutout ? "rgba(197,160,89,0.55)" : mood.accentColor}`,
        boxShadow, overflow: "hidden", position: "relative", background: bgFill,
      }}>
        <Img src={imgSrc} style={{
          width: "100%", height: "100%", objectFit: "contain", transform: `scale(${zoom.toFixed(4)})`,
          filter: isCutout ? "drop-shadow(0 18px 26px rgba(0,0,0,0.85))" : undefined,
        }} />
      </div>
      <div style={{marginTop: 22 * scale, textAlign: "center"}}>
        <div style={{fontFamily: FONT_FAMILIES.serif, fontSize: 31 * scale, fontWeight: 600, color: mood.titleColor}}>{title}</div>
        <div style={{fontFamily: FONT_FAMILIES.serif, fontStyle: "italic", fontSize: 22 * scale, color: mood.bodyColor, marginTop: 6 * scale, opacity: 0.9}}>{subtitle}</div>
        <div style={{marginTop: 14 * scale}}><AccentRuleBar color={mood.accentColor} widthPx={88} scale={scale} progress={progress} centered /></div>
      </div>
    </div>
  );
};

const ArchivalHeaderChrome: React.FC<{
  topTag: string; title: string; subtitle: string; lang: string; mood: VariantMood; scale: number; progress: number;
}> = ({topTag, title, subtitle, lang, mood, scale, progress}) => (
  <>
    <FlankedTagRule tag={topTag} accent={mood.accentColor} scale={scale} topPx={32} fontSize={16} reveal={progress} />
    <div style={{position: "absolute", top: 62 * scale, left: 100 * scale, right: 100 * scale, textAlign: "center", fontFamily: pickDisplayFont(lang), fontSize: 44 * scale, fontWeight: 600, color: mood.titleColor, opacity: progress}}>
      {title}
    </div>
    {subtitle && (
      <div style={{position: "absolute", top: 118 * scale, left: 100 * scale, right: 100 * scale, textAlign: "center", fontFamily: FONT_FAMILIES.serif, fontStyle: "italic", fontSize: 30 * scale, color: mood.bodyColor, opacity: 0.92 * progress}}>
        {subtitle}
      </div>
    )}
    <div style={{position: "absolute", top: 170 * scale, left: 0, right: 0}}><AccentRuleBar color={mood.accentColor} widthPx={260} scale={scale} progress={progress} centered /></div>
    <div style={{position: "absolute", left: "50%", top: 205 * scale, height: 590 * scale, width: Math.max(1, 1.3 * scale), background: `linear-gradient(180deg, transparent, ${mood.ruleColor}, transparent)`, opacity: progress}} />
  </>
);

export const ArchivalPairedPlates: React.FC<BridgeInputProps<ArchivalPairedPlatesProps>> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput<ArchivalPairedPlatesProps>(rawInput), [rawInput]);
  const props = input.props;
  const variant = props.variant || "B1";
  const {width, height, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const scale = width / 1920;
  const tk = useMemo(() => resolveMuseumTokens(input.themePack), [input.themePack]);
  const mood = useMemo(() => moodForVariant(variant, tk), [variant, tk]);
  const norm = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const headP = easeOutCubic(segmentProgress(norm, 0.0, 0.18));
  const zoom = 1 + 0.03 * easeInOutCubic(norm);
  const frameStyle = props.frameStyle || "archival";
  const darkGrad = "radial-gradient(circle at 50% 42%, rgba(197,160,89,0.06) 0%, rgba(13,15,18,0.62) 78%)";

  return (
    <LocalFontProvider assetBaseUrl={input.assetBaseUrl} themePack={input.themePack}>
      <AbsoluteFill style={{backgroundColor: mood.isLight ? tk.vellum : tk.darkBg, overflow: "hidden"}}>
        <BackdropImage src={resolveBgUrl(input.assetBaseUrl, props.backdrop, mood.bgId)} scaleFactor={1 + 0.012 * norm} overlayGradient={mood.isLight ? undefined : darkGrad} />
        {!mood.isLight && <MuseumWebGLStage width={width} height={height} normTime={norm} spotXs={[0.28, 0.72]} showCones={false} showDust goldHex={tk.gold} />}
        {variant === "B3" && <Img src={resolveOrnUrl(input.assetBaseUrl, "ORN-02")} style={{position: "absolute", bottom: -24 * scale, right: 32 * scale, width: 280 * scale, opacity: 0.22}} />}
        <ArchivalHeaderChrome topTag={resolveText(props.topTag, input.lang)} title={resolveText(props.title, input.lang)} subtitle={resolveText(props.subtitle, input.lang)} lang={input.lang} mood={mood} scale={scale} progress={headP} />
        <FramedArchivalCard side="left" imgSrc={resolveAssetUrl(input.assetBaseUrl, props.left.imageAsset)} title={resolveText(props.left.title, input.lang)} subtitle={resolveText(props.left.subtitle, input.lang)} frameStyle={frameStyle} aspect={props.left.aspect || "portrait"} mood={mood} tkVellum={tk.vellum} scale={scale} progress={easeOutCubic(segmentProgress(norm, 0.08, 0.34))} zoom={zoom} />
        <FramedArchivalCard side="right" imgSrc={resolveAssetUrl(input.assetBaseUrl, props.right.imageAsset)} title={resolveText(props.right.title, input.lang)} subtitle={resolveText(props.right.subtitle, input.lang)} frameStyle={frameStyle} aspect={props.right.aspect || "portrait"} mood={mood} tkVellum={tk.vellum} scale={scale} progress={easeOutCubic(segmentProgress(norm, 0.26, 0.52))} zoom={zoom} />
        <SourcePillBar text={resolveText(props.sourcePill, input.lang)} accent={mood.accentColor} textColor={mood.titleColor} bgFill={mood.isLight ? "rgba(243,234,216,0.9)" : "rgba(13,15,18,0.85)"} scale={scale} bottomPx={188} opacity={easeOutCubic(segmentProgress(norm, 0.44, 0.66))} />
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
