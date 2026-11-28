import React, {useMemo} from "react";
import {AbsoluteFill, Img, useCurrentFrame, useVideoConfig} from "remotion";
import {easeInOutCubic, easeOutCubic, segmentProgress} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES, LocalFontProvider, pickDisplayFont} from "../core/Typography";
import {ArtifactHeroProps, BridgeInputProps, validateBridgeInput} from "../core/schema";
import {resolveAssetUrl, resolveBgUrl, resolveMuseumTokens} from "../presets/amn8MuseumTheme";
import {AccentRuleBar, BackdropImage, FlankedTagRule, FloorSpotlightStage} from "./MuseumChrome";
import {MetallicSpecularSweep, MuseumWebGLStage} from "./MuseumWebGLStage";

export const ARTIFACT_HERO_VERSION = "1.1.0";

const HeroLeftPlaque: React.FC<{
  props: ArtifactHeroProps; lang: string; gold: string; cream: string; vellum: string; scale: number; progress: number;
}> = ({props, lang, gold, cream, vellum, scale, progress}) => {
  const subtitle = resolveText(props.subtitle, lang);
  return (
    <div style={{
      position: "absolute", left: 112 * scale, top: 280 * scale, width: 790 * scale,
      opacity: progress, transform: `translateY(${((1 - progress) * 18 * scale).toFixed(2)}px)`,
    }}>
      <AccentRuleBar color={gold} widthPx={88} scale={scale} progress={progress} />
      <div style={{fontFamily: FONT_FAMILIES.sans, fontSize: 20 * scale, fontWeight: 600, letterSpacing: "0.22em", color: gold, textTransform: "uppercase", marginTop: 22 * scale}}>
        {resolveText(props.eyebrow, lang)}
      </div>
      <div style={{fontFamily: pickDisplayFont(lang), fontSize: 78 * scale, fontWeight: 600, lineHeight: 1.06, color: vellum, marginTop: 14 * scale}}>
        {resolveText(props.title, lang)}
      </div>
      {subtitle && <div style={{fontFamily: FONT_FAMILIES.serif, fontSize: 38 * scale, fontStyle: "italic", color: cream, marginTop: 10 * scale, opacity: 0.94}}>{subtitle}</div>}
      <div style={{marginTop: 32 * scale, display: "flex", flexDirection: "column", gap: 8 * scale}}>
        {(props.specLines || []).map((s, idx) => (
          <div key={idx} style={{fontFamily: FONT_FAMILIES.serif, fontSize: 25 * scale, lineHeight: 1.38, color: cream, opacity: 0.88}}>{resolveText(s, lang)}</div>
        ))}
      </div>
      <div style={{marginTop: 34 * scale}}><AccentRuleBar color={gold} widthPx={88} scale={scale} progress={progress} /></div>
    </div>
  );
};

const HeroArtifactStage: React.FC<{artSrc: string; camZoom: number; artReveal: number; scale: number; sweepNorm?: number}> = ({artSrc, camZoom, artReveal, scale, sweepNorm}) => (
  <>
    <FloorSpotlightStage leftPct={51} widthPct={40} bottomPct={81} warmGlow />
    <div style={{
      position: "absolute", right: 118 * scale, top: 116 * scale, width: 760 * scale, height: 760 * scale,
      display: "flex", alignItems: "center", justifyContent: "center",
      opacity: artReveal, transform: `scale(${camZoom.toFixed(4)})`,
    }}>
      <div style={{position: "relative", width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center"}}>
        <Img src={artSrc} style={{maxWidth: "100%", maxHeight: "100%", objectFit: "contain", filter: "drop-shadow(0 22px 36px rgba(0,0,0,0.88))"}} />
        {sweepNorm !== undefined && <MetallicSpecularSweep normTime={sweepNorm} maskUrl={artSrc} />}
      </div>
    </div>
  </>
);

export const ArtifactHeroShowcase: React.FC<BridgeInputProps<ArtifactHeroProps>> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput<ArtifactHeroProps>(rawInput), [rawInput]);
  const props = input.props;
  const {width, height, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const scale = width / 1920;
  const tk = useMemo(() => resolveMuseumTokens(input.themePack), [input.themePack]);
  const norm = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const reveal = easeOutCubic(segmentProgress(norm, 0.0, 0.22));
  const credit = resolveText(props.topCredit, input.lang);
  const heroOverlay = "linear-gradient(180deg, rgba(13,15,18,0.18) 0%, rgba(13,15,18,0.38) 65%, rgba(13,15,18,0.86) 100%), radial-gradient(circle at 72% 48%, rgba(197,160,89,0.08) 0%, rgba(13,15,18,0.62) 74%)";

  return (
    <LocalFontProvider assetBaseUrl={input.assetBaseUrl} themePack={input.themePack}>
      <AbsoluteFill style={{backgroundColor: tk.darkBg, overflow: "hidden"}}>
        <BackdropImage src={resolveBgUrl(input.assetBaseUrl, props.backdrop, "BG-01")} scaleFactor={1 + 0.015 * norm} overlayGradient={heroOverlay} />
        {props.webgl !== false && <MuseumWebGLStage width={width} height={height} normTime={norm} spotXs={[0.72]} showCones showDust goldHex={tk.gold} />}
        {credit && (
          <div style={{position: "absolute", top: 30 * scale, left: 0, right: 0, textAlign: "center", fontFamily: FONT_FAMILIES.serif, fontStyle: "italic", fontSize: 20 * scale, color: tk.cream, opacity: 0.85 * reveal}}>
            {credit}
          </div>
        )}
        <FlankedTagRule tag={resolveText(props.topTag, input.lang)} accent={tk.gold} scale={scale} topPx={74} reveal={reveal} />
        <HeroLeftPlaque props={props} lang={input.lang} gold={tk.gold} cream={tk.cream} vellum={tk.vellum} scale={scale} progress={reveal} />
        <HeroArtifactStage artSrc={resolveAssetUrl(input.assetBaseUrl, props.imageAsset)} camZoom={1 + (props.cameraPush ?? 0.032) * easeInOutCubic(norm)} artReveal={easeOutCubic(segmentProgress(norm, 0.04, 0.30))} scale={scale} sweepNorm={props.specularSweep !== false ? norm : undefined} />
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
