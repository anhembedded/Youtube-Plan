import React, {useEffect, useState} from "react";
import {cancelRender, continueRender, delayRender} from "remotion";
import {NicheThemePack} from "./schema";

export const FONT_FAMILIES = {
  serif: "VidkitSerif",
  sans: "VidkitSans",
} as const;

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
}

function buildFontSpecs(themePack: NicheThemePack): FontSpec[] {
  const fonts = themePack.fonts || {};
  return [
    {family: FONT_FAMILIES.sans, file: fonts.sans || "BeVietnamPro-Regular.ttf", weight: "400", style: "normal"},
    {family: FONT_FAMILIES.sans, file: fonts.sans_bold || "BeVietnamPro-Bold.ttf", weight: "700", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif || "SourceSerif4-Regular.ttf", weight: "400", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif_semibold || "SourceSerif4-Semibold.ttf", weight: "600", style: "normal"},
    {family: FONT_FAMILIES.serif, file: fonts.serif_italic || "SourceSerif4-It.ttf", weight: "400", style: "italic"},
  ];
}

async function registerPackFonts(assetBaseUrl: string, themePack: NicheThemePack): Promise<void> {
  for (const s of buildFontSpecs(themePack)) {
    const url = `${assetBaseUrl}/fonts/${encodeURIComponent(s.file)}`;
    const face = new FontFace(s.family, `url("${url}")`, {weight: s.weight, style: s.style});
    document.fonts.add(await face.load());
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
