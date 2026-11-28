import {LocalizedText} from "./schema";

const UI_STRINGS: Record<string, Record<string, string>> = {
  legend: {
    en: "LEGEND",
    vi: "CHÚ GIẢI",
  },
  defaultNote: {
    en: "Note: Present-day geography for reference only (Natural Earth PD).",
    vi: "Ghi chú: Địa hình và ranh giới hiện đại chỉ để đối chiếu vị trí (Natural Earth PD).",
  },
  north: {
    en: "N",
    vi: "B",
  },
};

export function resolveText(value: LocalizedText | undefined, lang: string): string {
  if (!value) {
    return "";
  }
  if (typeof value === "string") {
    return value;
  }
  const normalized = (lang || "en").toLowerCase();
  if (normalized in value) {
    return value[normalized];
  }
  const shortLang = normalized.split("-")[0];
  if (shortLang in value) {
    return value[shortLang];
  }
  return value.en ?? Object.values(value)[0] ?? "";
}

export function uiString(key: keyof typeof UI_STRINGS, lang: string): string {
  const entry = UI_STRINGS[key];
  if (!entry) {
    return key;
  }
  const shortLang = (lang || "en").toLowerCase().split("-")[0];
  return entry[shortLang] ?? entry.en;
}
