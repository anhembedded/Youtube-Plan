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

export const LocalFontProvider: React.FC<FontProviderProps> = ({
  assetBaseUrl,
  themePack,
  children,
}) => {
  const [handle] = useState(() => delayRender("Load local niche pack fonts"));
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let cancelled = false;
    const fonts = themePack.fonts || {};
    const specs: {family: string; file: string; weight: string; style: string}[] = [
      {
        family: FONT_FAMILIES.sans,
        file: fonts.sans || "BeVietnamPro-Regular.ttf",
        weight: "400",
        style: "normal",
      },
      {
        family: FONT_FAMILIES.sans,
        file: fonts.sans_bold || "BeVietnamPro-Bold.ttf",
        weight: "700",
        style: "normal",
      },
      {
        family: FONT_FAMILIES.serif,
        file: fonts.serif || "SourceSerif4-Regular.ttf",
        weight: "400",
        style: "normal",
      },
      {
        family: FONT_FAMILIES.serif,
        file: fonts.serif_semibold || "SourceSerif4-Semibold.ttf",
        weight: "600",
        style: "normal",
      },
      {
        family: FONT_FAMILIES.serif,
        file: fonts.serif_italic || "SourceSerif4-It.ttf",
        weight: "400",
        style: "italic",
      },
    ];

    async function loadAll() {
      try {
        for (const s of specs) {
          const url = `${assetBaseUrl}/fonts/${encodeURIComponent(s.file)}`;
          const face = new FontFace(s.family, `url("${url}")`, {
            weight: s.weight,
            style: s.style,
          });
          const loaded = await face.load();
          document.fonts.add(loaded);
        }
        await document.fonts.ready;
        if (!cancelled) {
          setReady(true);
          continueRender(handle);
        }
      } catch (err) {
        if (!cancelled) {
          cancelRender(err instanceof Error ? err : new Error(String(err)));
        }
      }
    }

    loadAll();
    return () => {
      cancelled = true;
    };
  }, [assetBaseUrl, handle, themePack]);

  if (!ready) {
    return null;
  }
  return <>{children}</>;
};
