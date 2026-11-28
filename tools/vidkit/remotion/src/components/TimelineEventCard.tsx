import React, {useMemo} from "react";
import {AbsoluteFill, Img, useCurrentFrame, useVideoConfig} from "remotion";
import {easeInOutCubic, easeOutCubic, segmentProgress} from "../core/Animation";
import {resolveText} from "../core/Localization";
import {FONT_FAMILIES, LocalFontProvider, pickDisplayFont} from "../core/Typography";
import {BridgeInputProps, TimelineEventCardProps, TimelineItemSpec, validateBridgeInput} from "../core/schema";
import {moodForVariant, resolveBgUrl, resolveMuseumTokens, resolveOrnUrl, VariantMood} from "../presets/amn8MuseumTheme";
import {BackdropImage} from "./MuseumChrome";

export const TIMELINE_EVENT_CARD_VERSION = "1.0.0";

const MilestoneRow: React.FC<{
  item: TimelineItemSpec; lang: string; scale: number; progress: number; mood: VariantMood; crimson: string;
}> = ({item, lang, scale, progress, mood, crimson}) => (
  <div style={{display: "flex", alignItems: "flex-start", gap: 22 * scale, opacity: progress, transform: `translateX(${((1 - progress) * -18 * scale).toFixed(2)}px)`}}>
    <div style={{
      width: 24 * scale, height: 24 * scale, marginTop: 8 * scale, transform: "rotate(45deg)",
      border: `${2 * scale}px solid ${mood.accentColor}`, backgroundColor: mood.isLight ? crimson : mood.accentColor,
      boxShadow: mood.isLight ? undefined : `0 0 18px ${mood.accentColor}`, flexShrink: 0,
    }} />
    <div>
      <div style={{display: "flex", alignItems: "center", gap: 14 * scale}}>
        <span style={{padding: `${4 * scale}px ${14 * scale}px`, borderRadius: 999 * scale, border: `${Math.max(1, 1.2 * scale)}px solid ${mood.accentColor}`, fontFamily: FONT_FAMILIES.sans, fontSize: 15 * scale, fontWeight: 700, letterSpacing: "0.14em", color: mood.accentColor}}>
          {resolveText(item.dateBadge, lang)}
        </span>
        <span style={{fontFamily: FONT_FAMILIES.serif, fontSize: 32 * scale, fontWeight: 600, color: mood.titleColor}}>{resolveText(item.heading, lang)}</span>
      </div>
      <div style={{fontFamily: FONT_FAMILIES.serif, fontSize: 25 * scale, lineHeight: 1.4, color: mood.bodyColor, marginTop: 8 * scale, maxWidth: 880 * scale, opacity: 0.92}}>
        {resolveText(item.detail, lang)}
      </div>
    </div>
  </div>
);

const TimelineRailAndStat: React.FC<{
  props: TimelineEventCardProps; lang: string; scale: number; railP: number; statP: number; mood: VariantMood; vellum: string; crimson: string; brushUrl: string;
}> = ({props, lang, scale, railP, statP, mood, vellum, crimson, brushUrl}) => (
  <>
    <div style={{position: "absolute", left: 112 * scale, top: 342 * scale, width: 1040 * scale, height: 3 * scale, backgroundColor: mood.ruleColor}}>
      <div style={{width: `${(railP * 100).toFixed(2)}%`, height: "100%", backgroundColor: mood.accentColor, boxShadow: `0 0 12px ${mood.accentColor}`}} />
      <div style={{
        position: "absolute", left: `${(railP * 100).toFixed(2)}%`, top: -7 * scale,
        width: 16 * scale, height: 16 * scale, borderRadius: "50%", backgroundColor: vellum,
        border: `${3 * scale}px solid ${mood.accentColor}`, transform: "translateX(-50%)", boxShadow: `0 0 22px ${mood.accentColor}`,
      }} />
    </div>
    <div style={{position: "absolute", right: 112 * scale, top: 446 * scale, width: 470 * scale, textAlign: "center", opacity: statP, transform: `scale(${(0.94 + 0.06 * statP).toFixed(4)})`}}>
      <Img src={brushUrl} style={{position: "absolute", left: "6%", top: "48%", width: "88%", opacity: 0.36, pointerEvents: "none"}} />
      <div style={{position: "relative", fontFamily: pickDisplayFont(lang), fontSize: 132 * scale, fontWeight: 700, color: mood.isLight ? crimson : mood.accentColor, lineHeight: 1.0, textShadow: "0 10px 28px rgba(0,0,0,0.65)"}}>
        {resolveText(props.statValue, lang)}
      </div>
      <div style={{position: "relative", fontFamily: FONT_FAMILIES.sans, fontSize: 22 * scale, fontWeight: 700, letterSpacing: "0.22em", color: mood.titleColor, marginTop: 14 * scale, textTransform: "uppercase"}}>
        {resolveText(props.statLabel, lang)}
      </div>
    </div>
  </>
);

export const TimelineEventCard: React.FC<BridgeInputProps<TimelineEventCardProps>> = (rawInput) => {
  const input = useMemo(() => validateBridgeInput<TimelineEventCardProps>(rawInput), [rawInput]);
  const props = input.props;
  const variant = props.variant || "A3";
  const {width, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const scale = width / 1920;
  const tk = useMemo(() => resolveMuseumTokens(input.themePack), [input.themePack]);
  const mood = useMemo(() => moodForVariant(variant, tk), [variant, tk]);
  const norm = durationInFrames > 1 ? frame / (durationInFrames - 1) : 1;
  const headP = easeOutCubic(segmentProgress(norm, 0.0, 0.2));
  const overlay = variant === "A3" ? "linear-gradient(90deg, rgba(13,15,18,0.88) 0%, rgba(13,15,18,0.68) 54%, rgba(13,15,18,0.22) 100%)" : undefined;

  return (
    <LocalFontProvider assetBaseUrl={input.assetBaseUrl} themePack={input.themePack}>
      <AbsoluteFill style={{backgroundColor: mood.isLight ? tk.vellum : tk.darkBg, overflow: "hidden"}}>
        <BackdropImage src={resolveBgUrl(input.assetBaseUrl, props.backdrop, mood.bgId)} scaleFactor={1 + 0.03 * norm} overlayGradient={overlay} />
        <div style={{position: "absolute", left: 112 * scale, top: 104 * scale, right: 112 * scale, opacity: headP}}>
          <div style={{fontFamily: FONT_FAMILIES.sans, fontSize: 20 * scale, fontWeight: 600, letterSpacing: "0.22em", color: mood.accentColor, textTransform: "uppercase"}}>{resolveText(props.eyebrow, input.lang)}</div>
          <div style={{fontFamily: pickDisplayFont(input.lang), fontSize: 58 * scale, fontWeight: 600, color: mood.titleColor, marginTop: 12 * scale, maxWidth: 1520 * scale}}>{resolveText(props.title, input.lang)}</div>
        </div>
        <TimelineRailAndStat props={props} lang={input.lang} scale={scale} railP={easeInOutCubic(segmentProgress(norm, 0.14, 0.86))} statP={easeOutCubic(segmentProgress(norm, 0.22, 0.56))} mood={mood} vellum={tk.vellum} crimson={tk.crimson} brushUrl={resolveOrnUrl(input.assetBaseUrl, props.highlightBrush || "ORN-07")} />
        <div style={{position: "absolute", left: 112 * scale, top: 404 * scale, display: "flex", flexDirection: "column", gap: 46 * scale}}>
          {(props.items || []).map((item, idx) => (
            <MilestoneRow key={idx} item={item} lang={input.lang} scale={scale} mood={mood} crimson={tk.crimson} progress={easeOutCubic(segmentProgress(norm, 0.14 + idx * 0.2, 0.36 + idx * 0.2))} />
          ))}
        </div>
      </AbsoluteFill>
    </LocalFontProvider>
  );
};
