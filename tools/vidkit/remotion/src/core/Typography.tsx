import React, {useEffect, useState} from "react";
import {cancelRender, continueRender, delayRender} from "remotion";
import {NicheThemePack} from "./schema";

export const FONT_FAMILIES = {
  display: "VidkitDisplay",
  serif: "VidkitSerif",
  sans: "VidkitSans",
} as const;

export function pickDisplayFont(lang: string): string {
  return (lang || "en").toLowerCase().startsWith("vi") ? FONT_FAMILIES.serif : FONT_FAMILIES.display;
}

interface FontProviderProps {
  assetBaseUrl: string;
  themePack: NicheThemePack;
  children: React.ReactNode;
}

interface FontSpec {
  family: string;
  file: string;
  weight: string;
  style: string;
  optional?: boolean;
}

function buildFontSpecs(themePack: NicheThemePack): FontSpec[] {
  const fonts = themePack.fonts || {};
  return [
    {family: FONT_FAMILIES.sans, file: fonts.sans || "BeVietnamPro-Regular.ttf", weight: "400", style: "normal"},
    {family: FONT_FAMILIES.sans, file: fonts.sans_bold || "BeVietnamPro-Bold.ttf", weight: "700", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif || "SourceSerif4-Regular.ttf", weight: "400", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif_semibold || "SourceSerif4-Semibold.ttf", weight: "600", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif_italic || "SourceSerif4-It.ttf", weight: "400", style: "italic"},
    {family: FONT_FAMILIES.display, file: fonts.display || "Cinzel[wght].ttf", weight: "400 700", style: "normal", optional: true},
  ];
}

async function loadSingleFont(assetBaseUrl: string, spec: FontSpec): Promise<void> {
  const url = `${assetBaseUrl}/fonts/${encodeURIComponent(spec.file)}`;
  try {
    const face = new FontFace(spec.family, `url("${url}")`, {weight: spec.weight, style: spec.style});
    document.fonts.add(await face.load());
  } catch (err) {
    if (!spec.optional) throw err;
  }
}

async function registerPackFonts(assetBaseUrl: string, themePack: NicheThemePack): Promise<void> {
  for (const s of buildFontSpecs(themePack)) {
    await loadSingleFont(assetBaseUrl, s);
  }
  await document.fonts.ready;
}

export const LocalFontProvider: React.FC<FontProviderProps> = ({assetBaseUrl, themePack, children}) => {
  const [handle] = useState(() => delayRender("Load local niche pack fonts"));
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let cancelled = false;
    registerPackFonts(assetBaseUrl, themePack).then(
      () => {
        if (!cancelled) {
          setReady(true);
          continueRender(handle);
        }
      },
      (err) => {
        if (!cancelled) cancelRender(err instanceof Error ? err : new Error(String(err)));
      },
    );
    return () => {
      cancelled = true;
    };
  }, [assetBaseUrl, handle, themePack]);

  return ready ? <>{children}</> : null;
};
