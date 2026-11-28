import {geoProjection, GeoProjection} from "d3-geo";
import {resolveText} from "./Localization";
import {BridgeInputProps} from "./schema";

export interface ExportedLayoutBox {
  id: string;
  role: string;
  box: [number, number, number, number];
}

/**
 * Builds an equidistant cylindrical projection (`standard parallel = midLat`)
 * whose `[lon0..lon1]` width fills `innerW` edge-to-edge and centers `[lat0..lat1]`
 * vertically, avoiding D3 spherical polygon winding inversion.
 */
export function createMapProjection(
  windowBounds: [number, number, number, number],
  width: number,
  height: number,
  margin: number
): GeoProjection {
  const [lon0, lon1, lat0, lat1] = windowBounds;
  const innerW = width - margin * 2;
  const innerH = height - margin * 2;
  const midLon = (lon0 + lon1) / 2;
  const midLat = (lat0 + lat1) / 2;
  const cosPhi = Math.cos((midLat * Math.PI) / 180);
  const dLonRad = ((lon1 - lon0) * Math.PI) / 180;
  const dLatRad = ((lat1 - lat0) * Math.PI) / 180;
  const scaleX = innerW / (dLonRad * cosPhi);
  const scaleY = innerH / dLatRad;
  const projScale = Math.max(scaleX, scaleY);

  return geoProjection((lambda: number, phi: number) => [lambda * cosPhi, phi])
    .center([midLon, midLat])
    .scale(projScale)
    .translate([width / 2, height / 2]);
}

function clampBox(x0: number, y0: number, x1: number, y1: number): [number, number, number, number] {
  const cx0 = Math.max(0.005, Math.min(0.985, x0));
  const cy0 = Math.max(0.005, Math.min(0.985, y0));
  const cx1 = Math.max(cx0 + 0.01, Math.min(0.995, x1));
  const cy1 = Math.max(cy0 + 0.01, Math.min(0.995, y1));
  return [
    Number(cx0.toFixed(4)),
    Number(cy0.toFixed(4)),
    Number(cx1.toFixed(4)),
    Number(cy1.toFixed(4)),
  ];
}

export function computeHistoricalMapLayoutBoxes(input: BridgeInputProps): ExportedLayoutBox[] {
  const {width, height, props, lang} = input;
  const boxes: ExportedLayoutBox[] = [];

  boxes.push({
    id: "title_cartouche",
    role: "title",
    box: clampBox(0.055, 0.048, 0.395, 0.215),
  });

  boxes.push({
    id: "compass_scale",
    role: "ornament",
    box: clampBox(0.825, 0.052, 0.968, 0.125),
  });

  const lb = props.legendBox ?? [0.695, 0.685, 0.966, 0.895];
  boxes.push({
    id: "legend_box",
    role: "legend",
    box: clampBox(lb[0], lb[1], lb[2], lb[3]),
  });

  const scale = width / 1920;
  const margin = Math.round(18 * scale);
  const proj = createMapProjection(props.window, width, height, margin);

  for (const stop of props.stops) {
    const pt = proj([stop.lon, stop.lat]);
    if (!pt) continue;
    const [ox, oy] = stop.labelOffset ?? [0, -34];
    const cx = pt[0] + ox * scale;
    const cy = pt[1] + oy * scale;
    const labelStr = resolveText(stop.name, lang);
    const halfW = Math.max(58, labelStr.length * 6.5) * scale;
    const halfH = (stop.note ? 30 : 18) * scale;
    const align = stop.align ?? "center";
    const px0 = align === "left" ? cx : align === "right" ? cx - halfW * 2 : cx - halfW;
    const px1 = px0 + halfW * 2;
    boxes.push({
      id: `stop_${stop.id}`,
      role: "label",
      box: clampBox(px0 / width, (cy - halfH) / height, px1 / width, (cy + halfH) / height),
    });
  }

  return boxes;
}
